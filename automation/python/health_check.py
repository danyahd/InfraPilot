
import json
import urllib.request
import urllib.parse
import os
import subprocess

from datetime import datetime
from pathlib import Path

PROMETHEUS_URL = "http://localhost:9090"

LOG_DIR = Path.home() / "infrapilot" / "logs"
LOG_FILE = LOG_DIR / "health_reports.log"
ALERT_LOG = LOG_DIR / "alerts.log"

CPU_THRESHOLD = 80
RAM_THRESHOLD = 85

ALERT_STATE_FILE = LOG_DIR / "active_alerts.json"
NETWORK_STATE_FILE = LOG_DIR / "network_state.json"

def query_prometheus(query):
    """
    Send a query to Prometheus and return the results.
    """
    params = urllib.parse.urlencode({"query": query})
    url = f"{PROMETHEUS_URL}/api/v1/query?{params}"

    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data["data"]["result"]

def get_metric_value(query):
    """
    Return the first numeric value from a Prometheus query.
    """

    results = query_prometheus(query)

    if not results:
        return None

    return float(results[0]["value"][1])

def get_cpu_usage():
    query = """
    100 * (
        1 - avg(
            rate(node_cpu_seconds_total{mode="idle"}[5m])
        )
    )
    """

    return get_metric_value(query)


def get_ram_usage():
    query = """
    100 * (
        1 - node_memory_MemAvailable_bytes
        / node_memory_MemTotal_bytes
    )
    """

    return get_metric_value(query)

def get_windows_cpu_usage():
    query = """
    100 * (1 - avg by (instance) (
        rate(windows_cpu_time_seconds_total{mode="idle"}[5m])
    ))
    """

    return get_metric_value(query)


def get_windows_ram_usage():
    query = """
    100 * (
        1 -
        windows_memory_physical_free_bytes
        /
        windows_memory_physical_total_bytes
    )
    """

    return get_metric_value(query)

def check_internet():
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "3", "1.1.1.1"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return result.returncode == 0
    except Exception:
        return False

def check_internet_status():
    NETWORK_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)

    if NETWORK_STATE_FILE.exists():
        with NETWORK_STATE_FILE.open("r", encoding="utf-8") as file:
            state = json.load(file)
    else:
        state = {
            "consecutive_failures": 0,
            "consecutive_successes": 0,
            "is_down": False
        }

    if check_internet():
        state["consecutive_successes"] += 1
        state["consecutive_failures"] = 0

        if state["consecutive_successes"] >= 2:
            state["is_down"] = False

    else:
        state["consecutive_failures"] += 1
        state["consecutive_successes"] = 0

        if state["consecutive_failures"] >= 3:
            state["is_down"] = True

    with NETWORK_STATE_FILE.open("w", encoding="utf-8") as file:
        json.dump(state, file, indent=4)

    return state["is_down"]

def save_report(report):
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(f"\n{'=' * 50}\n")
        file.write(f"Health Check: {timestamp}\n")
        file.write(report)
        file.write("\n")

def send_telegram_message(message):
    env_file = Path.home() / "infrapilot" / ".env"

    config = {}

    for line in env_file.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            key, value = line.split("=", 1)
            config[key.strip()] = value.strip()

    token = config.get("TELEGRAM_BOT_TOKEN")
    chat_id = config.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise ValueError("Telegram configuration is missing.")

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    payload = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message
    }).encode()

    request = urllib.request.Request(url, data=payload)

    with urllib.request.urlopen(request, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))

def check_alerts(targets, resources):
    current_alerts = {}

    internet_down = check_internet_status()

    if internet_down:
        current_alerts["network:internet"] = (
            "CRITICAL: Internet connection is DOWN"
        )

    # Check monitoring targets
    for target in targets:
        job = target["metric"].get("job", "unknown")
        instance = target["metric"].get("instance", "unknown")
        status = float(target["value"][1])

        if status == 0:
            key = f"target:{job}:{instance}"
            current_alerts[key] = (
                f"CRITICAL: {job} ({instance}) is DOWN"
            )

    # Check CPU and RAM thresholds
    for name, value in resources.items():
        if value is None:
            continue

        if "CPU" in name and value > CPU_THRESHOLD:
            key = f"cpu:{name}"
            current_alerts[key] = (
                f"WARNING: {name} is high ({value:.2f}%)"
            )


    # Load previously active alerts
    if ALERT_STATE_FILE.exists():
        with ALERT_STATE_FILE.open("r", encoding="utf-8") as file:
            previous_alerts = json.load(file)
    else:
        previous_alerts = {}

    events = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Detect new alerts
    for key, message in current_alerts.items():
        if key not in previous_alerts:
            events.append(message)

    # Detect recovered alerts
    for key, message in previous_alerts.items():
        if key not in current_alerts:
            events.append(f"RECOVERED: {message}")

    # Save new alert state
    with ALERT_STATE_FILE.open("w", encoding="utf-8") as file:
        json.dump(current_alerts, file, indent=4)

    # Record only new alerts and recoveries
    if events:
        with ALERT_LOG.open("a", encoding="utf-8") as file:
            for event in events:
                file.write(f"[{timestamp}] {event}\n")

        message = "🚨 InfraPilot Alert\n\n" + "\n".join(events)

        try:
            send_telegram_message(message)
        except Exception as error:
            print(f"Telegram notification failed: {error}")

    return events


def main():
    report = []

    report.append("==============================")
    report.append("     INFRAPILOT HEALTH CHECK")
    report.append("==============================")

    targets = query_prometheus("up")

    report.append("\nMonitoring Targets:\n")

    for target in targets:
        job = target["metric"].get("job", "unknown")
        instance = target["metric"].get("instance", "unknown")
        status = float(target["value"][1])

        result = "UP" if status == 1 else "DOWN"

        report.append(f"{job} ({instance}): {result}")

    cpu = get_cpu_usage()
    ram = get_ram_usage()

    report.append("\nLinux Server Resources:")

    if cpu is not None:
        report.append(f"CPU Usage: {cpu:.2f}%")

    if ram is not None:
        report.append(f"RAM Usage: {ram:.2f}%")

    windows_cpu = get_windows_cpu_usage()
    windows_ram = get_windows_ram_usage()

    resources = {
        "Ubuntu CPU": cpu,
        "Ubuntu RAM": ram,
        "Windows CPU": windows_cpu,
        "Windows RAM": windows_ram,
    }

    alerts = check_alerts(targets, resources)

    report.append("\nAlerts:")

    if alerts:
        for alert in alerts:
            report.append(alert)
    else:
        report.append("No issues detected.")

    report.append("\nWindows Server Resources:")

    if windows_cpu is not None:
        report.append(f"CPU Usage: {windows_cpu:.2f}%")

    if windows_ram is not None:
        report.append(f"RAM Usage: {windows_ram:.2f}%")

    report_text = "\n".join(report)

    print(report_text)
    save_report(report_text)

if __name__ == "__main__":
    main()
