# InfraPilot — Infrastructure Monitoring & Automation Platform

InfraPilot is a homelab infrastructure monitoring and automation platform built using open-source technologies.

The project provides centralized visibility into Linux and Windows systems, Docker containers, infrastructure availability, and resource utilization. It also includes Python-based health checks and automated alert notifications through Telegram.

The goal is to build a lightweight, modular infrastructure management platform while developing practical skills in Linux administration, monitoring, automation, networking, and DevOps.

## Architecture

For a detailed architecture diagram and component explanation, see the [InfraPilot Architecture Documentation](docs/architecture.md).

### Infrastructure Overview

![InfraPilot Infrastructure Overview](docs/images/infrastructure-overview.png)

The dashboard provides real-time visibility into Linux, Windows, and Docker resource utilization and service status.


## Monitoring Evidence

### Windows Server Monitoring

![Windows Monitoring](docs/images/windows-monitoring.png)

Windows CPU, memory, disk utilization, and network traffic monitoring.

### Docker Container Monitoring

![Docker Monitoring](docs/images/docker-monitoring.png)

Container resource utilization, including CPU and memory usage.

### Prometheus Monitoring Targets

![Prometheus Targets](docs/images/prometheus-targets.png)

Prometheus scrape target health and exporter availability.

### Uptime Kuma Service Monitoring

![Uptime Kuma](docs/images/uptime-kuma.png)

Service availability monitoring for the InfraPilot infrastructure.


InfraPilot uses the following architecture:

```mermaid
flowchart TD
    A[Linux Ubuntu Server] --> B[Node Exporter]
    C[Windows Server] --> D[Windows Exporter]
    E[Docker Containers] --> F[cAdvisor]

    B --> G[Prometheus]
    D --> G
    F --> G

    G --> H[Grafana Dashboards]

    A --> I[Python Health Check]
    G --> I
    I --> J[Alert Detection]
    J --> K[Telegram Notifications]

    L[Uptime Kuma] --> M[Service Availability Monitoring]
```

## Technology Stack

| Category | Technologies |
|---|---|
| Operating Systems | Ubuntu Server, Windows |
| Containerization | Docker, Docker Compose |
| Metrics Collection | Prometheus |
| Visualization | Grafana |
| Linux Monitoring | Node Exporter |
| Windows Monitoring | Windows Exporter |
| Container Monitoring | cAdvisor |
| Availability Monitoring | Uptime Kuma |
| Automation | Python, Bash, Cron |
| Notifications | Telegram |
| Version Control | Git, GitHub |

## Implemented Features

### Infrastructure Monitoring
- Linux server CPU, memory, disk, and network monitoring.
- Windows system resource monitoring.
- Docker container CPU and memory monitoring.
- Centralized metrics collection using Prometheus.
- Grafana dashboards for infrastructure visibility.

### Service Availability
- Availability monitoring using Uptime Kuma.
- HTTP and network checks for infrastructure services.
- Monitoring of Prometheus, Grafana, cAdvisor, and Windows Exporter.

### Python Automation
- Automated infrastructure health checks.
- Prometheus API integration.
- CPU and memory threshold detection.
- Monitoring target availability checks.
- Alert deduplication and recovery detection.
- Telegram notifications for infrastructure alerts.
- Scheduled execution using Cron.

### Network Connectivity Monitoring
- External connectivity checks from the Ubuntu server.
- Consecutive failure detection.
- Consecutive recovery detection.
- Persistent network monitoring state.

## Project Structure

```text
InfraPilot/
├── automation/
│   ├── ansible/
│   ├── bash/
│   └── python/
│       └── health_check.py
├── infrastructure/
│   ├── docker/
│   │   └── docker-compose.yml
│   ├── grafana/
│   │   └── provisioning/
│   └── prometheus/
│       └── prometheus.yml
├── exporters/
│   ├── linux/
│   └── windows/
├── scripts/
├── docs/
├── logs/
└── README.md
```

## Deployment

### Requirements
- Ubuntu Server
- Docker Engine
- Docker Compose
- Python 3
- Git

### Start Infrastructure Services

Clone the repository:

```bash
git clone https://github.com/danyahd/InfraPilot.git
cd InfraPilot
```

Start the Docker services:

```bash
cd infrastructure/docker
docker compose up -d
```

Check running containers:

```bash
docker ps
```

### Access Monitoring Interfaces

The dashboards are configured for local access through SSH tunnels.

| Service | Local URL |
|---|---|
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |
| Uptime Kuma | http://localhost:3001 |

### Python Health Checks

Run the health check manually:

```bash
python3 automation/python/health_check.py
```

The script collects metrics from Prometheus, evaluates infrastructure health, records reports, and generates notifications when configured alert conditions are met.

## Security

- Monitoring interfaces are bound to localhost.
- Remote administration uses SSH.
- Tailscale provides secure remote network access.
- Sensitive configuration is stored outside Git tracking.
- Environment files and monitoring logs are excluded through `.gitignore`.

## Roadmap

- [ ] Ansible infrastructure automation.
- [ ] Automated configuration management.
- [ ] Infrastructure backup automation.
- [ ] Improved network outage monitoring using external monitoring.
- [ ] Expanded Grafana dashboards.
- [ ] Centralized operational documentation.
- [ ] Infrastructure recovery procedures.

## Project Status

InfraPilot is an evolving homelab project. Core monitoring, container orchestration, Python health checks, and Telegram alerting have been implemented. Additional automation and operational capabilities are under development.

## Author

**Danyahd**

GitHub: https://github.com/danyahd

---

*Built as a hands-on infrastructure engineering and automation project.*

## Automation

InfraPilot uses Ansible to automate Ubuntu system inspection,
Docker management, container health monitoring, and recovery.

### Implemented capabilities

- Ubuntu system health inspection.
- Docker service status monitoring.
- Docker health checks for Prometheus, Grafana, Node Exporter,
  cAdvisor, and Uptime Kuma.
- Automated recovery of stopped or missing approved containers.
- Automatic restart of unhealthy containers.
- Post-recovery health checks and state verification.
- Validation of container recovery results.

See the [Ansible Automation Documentation](docs/ansible-automation.md)
for architecture details, playbooks, execution instructions, and validation results.

## Technology Stack

- Ubuntu Server
- Docker & Docker Compose
- Prometheus
- Grafana
- Node Exporter
- Windows Exporter
- cAdvisor
- Uptime Kuma
- Python
- Ansible
- Bash
- Git & GitHub
