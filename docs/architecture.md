
# InfraPilot Architecture

## 1. Overview

InfraPilot is a homelab infrastructure monitoring and automation platform deployed across an Ubuntu server and a Windows machine.

It uses open-source tools to collect infrastructure metrics, visualize system performance, monitor service availability, and automate health checks.

## 2. Architecture Diagram

```mermaid
flowchart TB
    subgraph INFRA["Infrastructure Layer"]
        UB["Ubuntu Server"]
        WIN["Windows Machine"]
        DOCKER["Docker Containers"]
    end

    subgraph MON["Monitoring Layer"]
        NE["Node Exporter"]
        WE["Windows Exporter"]
        CAD["cAdvisor"]
        PROM["Prometheus"]
    end

    subgraph VIS["Visualization and Availability"]
        GRAF["Grafana"]
        KUMA["Uptime Kuma"]
    end

    subgraph AUTO["Automation Layer"]
        PY["Python Health Check"]
        CRON["Cron Scheduler"]
        TG["Telegram Bot"]
    end

    UB --> NE
    WIN --> WE
    DOCKER --> CAD

    NE --> PROM
    WE --> PROM
    CAD --> PROM

    PROM --> GRAF
    PROM --> PY
    CRON --> PY

    PY --> TG

    KUMA -. "HTTP / Ping checks" .-> UB
    KUMA -. "HTTP checks" .-> PROM
    KUMA -. "HTTP checks" .-> GRAF
    KUMA -. "HTTP checks" .-> CAD
    KUMA -. "HTTP checks" .-> WE

    classDef infra fill:#334155,color:#fff,stroke:#64748b
    classDef monitor fill:#164e63,color:#fff,stroke:#0891b2
    classDef visual fill:#365314,color:#fff,stroke:#65a30d
    classDef automation fill:#713f12,color:#fff,stroke:#d97706

    class UB,WIN,DOCKER infra
    class NE,WE,CAD,PROM monitor
    class GRAF,KUMA visual
    class PY,CRON,TG automation
```

## 3. Architecture Components

### Infrastructure Layer
- Ubuntu Server hosting the monitoring stack.
- Docker Engine and Docker Compose.
- Windows machine monitored remotely.

### Monitoring Layer
- Prometheus: metrics collection and storage.
- Node Exporter: Linux system metrics.
- Windows Exporter: Windows system metrics.
- cAdvisor: Docker container metrics.

### Visualization and Availability
- Grafana: infrastructure dashboards and metric visualization.
- Uptime Kuma: service availability monitoring.

### Automation Layer
- Python: automated infrastructure health checks.
- Cron: scheduled script execution.
- Telegram Bot: alert and recovery notifications.

### Planned Automation
- Ansible: configuration management and infrastructure automation.
- Bash: administrative and operational scripts.

## 4. Data Flow

1. Exporters expose system and container metrics.
2. Prometheus scrapes and stores the metrics.
3. Grafana queries Prometheus to display dashboards.
4. Python queries the Prometheus API to evaluate infrastructure health.
5. Cron schedules Python health checks.
6. Python sends Telegram notifications when configured alert conditions occur.
7. Uptime Kuma independently checks service availability.

## 5. Design Principles

- Modular architecture.
- Separation of monitoring and automation.
- Containerized deployment.
- Secure access to monitoring services.
- Centralized infrastructure visibility.
- Lightweight resource utilization.
