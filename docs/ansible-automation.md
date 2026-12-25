
# InfraPilot - Ansible Automation

## Overview

InfraPilot uses Ansible to automate infrastructure inspection,
Docker management, and container recovery on an Ubuntu Server.

The automation is organized into reusable roles and dedicated playbooks.

## Architecture

### Inventory
- Defines the managed Ubuntu infrastructure.
- Uses an Ansible inventory file to identify target hosts.

### Roles

#### System Health
- Displays server hostname.
- Retrieves operating system information.
- Checks CPU architecture.
- Reports installed memory.
- Checks root filesystem usage.
- Reports system uptime.

#### Docker Management
- Checks Docker service status.
- Retrieves running container information.
- Inspects individual container health.
- Distinguishes healthy containers from containers without health checks.

#### Docker Recovery
- Monitors an explicit list of approved InfraPilot containers.
- Detects stopped containers.
- Restarts existing stopped containers.
- Verifies container recovery.
- Leaves running containers untouched.

## Playbooks

| Playbook | Purpose |
|---|---|
| system_health.yml | Ubuntu system inspection |
| system_maintenance.yml | System and Docker maintenance |
| docker_management.yml | Docker monitoring and inspection |
| docker_recovery.yml | Automated container recovery |

## Execution

Run commands from the Ansible directory:

```bash
cd ~/infrapilot/automation/ansible
```

System health:

```bash
ansible-playbook -i inventory/hosts.ini playbooks/system_health.yml
```

Docker management:

```bash
ansible-playbook -i inventory/hosts.ini playbooks/docker_management.yml --ask-become-pass
```

Docker recovery:

```bash
ansible-playbook -i inventory/hosts.ini playbooks/docker_recovery.yml --ask-become-pass
```

## Recovery Validation

A temporary Docker container was deliberately stopped to validate
the recovery workflow.

Ansible successfully:
1. Detected the stopped container.
2. Restarted the container.
3. Verified that it was running again.
4. Left already-running containers untouched.

The temporary test container was removed after validation.

## Design Principles

- Reusable Ansible roles.
- Explicit container recovery allowlist.
- Idempotent operations.
- Separation of monitoring and recovery.
- Verification after recovery actions.
- Controlled automation of infrastructure services.
