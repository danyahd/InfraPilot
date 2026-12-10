# InfraPilot Architecture

## 1. Overview

InfraPilot is an infrastructure monitoring and automation platform deployed in a homelab environment.

## 2. Architecture Components

### Infrastructure Layer
- Ubuntu Server
- Docker Engine
- Linux and Windows machines

### Monitoring Layer
- Prometheus
- Node Exporter
- Windows Exporter
- cAdvisor

### Visualization Layer
- Grafana
- Uptime Kuma

### Automation Layer
- Python
- Bash
- Ansible

## 3. Data Flow

1. Exporters collect system metrics.
2. Prometheus retrieves and stores metrics.
3. Grafana queries Prometheus.
4. Administrators visualize infrastructure health through dashboards.
5. Automation scripts perform administrative tasks independently.

## 4. Design Principles

- Modular architecture.
- Separation of monitoring and automation.
- Containerized deployment.
- Secure access to monitoring services.
- Centralized infrastructure visibility.
