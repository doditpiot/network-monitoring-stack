# Network Monitoring Stack

**Author:** HAMAILI Ahmed-Imad

This project is a small monitoring stack for hosts, containers and network-facing services. It uses Prometheus for metrics collection, Grafana for dashboards, Node Exporter for host metrics, cAdvisor for container metrics, Blackbox Exporter for active HTTP/TCP probes, and Alertmanager for local alert visibility.

The goal is not only to start a set of containers. The repository also shows how the pieces are wired together: what is scraped, how network probes are executed, how alerts are evaluated, and where to change the target list when a new service or device has to be monitored.

![Monitoring architecture](docs/figures/monitoring-architecture.png)

## What this stack monitors

The default configuration gives four useful views immediately after startup:

- host health: CPU, memory, filesystem and network traffic from Node Exporter;
- container health: running containers and container CPU usage from cAdvisor;
- service reachability: HTTP and TCP checks through Blackbox Exporter;
- alert state: Prometheus rules routed to Alertmanager.

The stack is intentionally written as a lab that can be extended. You can keep the local targets for testing, then add routers, switches, servers, dashboards, APIs or public endpoints in the target files.

## Repository layout

```text
.
├── docker-compose.yml
├── prometheus/
│   ├── prometheus.yml
│   ├── file_sd/
│   │   ├── http_targets.yml
│   │   └── tcp_targets.yml
│   └── rules/
│       └── alerts.yml
├── blackbox/
│   └── blackbox.yml
├── alertmanager/
│   └── alertmanager.yml
├── grafana/
│   ├── provisioning/
│   └── dashboards/
├── scripts/
│   ├── windows/
│   └── linux/
├── tools/
├── docs/
│   ├── figures/
│   ├── screenshots/
│   └── notes/
└── examples/
```

## Services and ports

| Service | Local URL | Role |
|---|---:|---|
| Grafana | `http://localhost:3000` | Dashboards and visual exploration |
| Prometheus | `http://localhost:9090` | Metrics database, PromQL and alert rules |
| Alertmanager | `http://localhost:9093` | Alert routing and alert state |
| Node Exporter | `http://localhost:9100/metrics` | Host-level metrics |
| cAdvisor | `http://localhost:8081` | Container metrics |
| Blackbox Exporter | `http://localhost:9115` | HTTP/TCP/ICMP probe exporter |

Default Grafana login:

```text
Username: admin
Password: admin
```

## Quick start

### Windows

```bat
cd C:\Git_Project_push\network-monitoring-stack
scripts\windows\validate.bat
scripts\windows\start.bat
```

### Linux/macOS

```bash
cd ~/Git_Project_push/network-monitoring-stack
chmod +x scripts/linux/*.sh
scripts/linux/validate.sh
scripts/linux/start.sh
```

Then open:

```text
http://localhost:3000
```

Grafana automatically loads the Prometheus datasource and the `Network Monitoring Overview` dashboard.

## Validation before running

The repository includes a lightweight validator:

```bash
python tools/validate_project.py
```

It checks that the YAML files are valid, that the Grafana dashboard JSON is readable, that the Prometheus file discovery targets exist, and that the important project paths are present.

The validation output produced during project preparation is included here:

![Validation output](docs/screenshots/validation-output.png)

## How Prometheus collects data

Prometheus works by scraping HTTP endpoints. Each exporter exposes metrics under `/metrics`, and Prometheus periodically pulls them.

![Prometheus scrape flow](docs/figures/prometheus-scrape-flow.png)

The stack uses these scrape jobs:

| Job | Target | Purpose |
|---|---|---|
| `prometheus` | `prometheus:9090` | Prometheus self-monitoring |
| `node-exporter` | `node-exporter:9100` | Host CPU, memory, disk and network |
| `cadvisor` | `cadvisor:8080` | Docker container metrics |
| `blackbox-http` | Blackbox probe endpoint | HTTP reachability and latency |
| `blackbox-tcp` | Blackbox probe endpoint | TCP port availability |

## Adding HTTP checks

Edit:

```text
prometheus/file_sd/http_targets.yml
```

Example:

```yaml
- targets:
    - https://example.org
    - http://192.168.1.1
  labels:
    probe_type: http
    environment: lab
```

Reload Prometheus without restarting the stack:

```bash
curl -X POST http://localhost:9090/-/reload
```

Or restart only Prometheus:

```bash
docker compose restart prometheus
```

## Adding TCP checks

Edit:

```text
prometheus/file_sd/tcp_targets.yml
```

Example:

```yaml
- targets:
    - 192.168.1.10:22
    - 192.168.1.20:443
  labels:
    probe_type: tcp
    environment: lab
```

TCP probes are useful for SSH, HTTPS, MQTT, database ports, custom APIs, routers or internal services.

## Alerting rules

Alert rules are stored in:

```text
prometheus/rules/alerts.yml
```

The default rules cover:

- a Prometheus scrape target that is down;
- a Blackbox probe that fails;
- slow HTTP probes;
- low disk space;
- high CPU usage.

![Alert flow](docs/figures/alert-flow.png)

Alertmanager is configured locally. It does not send email, Slack or webhooks by default. That keeps the lab safe to run without external accounts. Notification receivers can be added later in `alertmanager/alertmanager.yml`.

## Dashboard

The Grafana dashboard is provisioned from:

```text
grafana/dashboards/network-monitoring-overview.json
```

It contains panels for:

- total targets up;
- HTTP probe success;
- TCP probe success;
- active alerts;
- CPU usage;
- memory usage;
- HTTP latency;
- container CPU usage;
- filesystem free space;
- network traffic.

The dashboard is loaded automatically by Grafana on startup.

## Operational commands

Start the stack:

```bash
docker compose up -d
```

Show services:

```bash
docker compose ps
```

Follow logs:

```bash
docker compose logs -f prometheus grafana blackbox-exporter alertmanager
```

Stop the stack:

```bash
docker compose down
```

Delete persisted metrics and dashboards state:

```bash
docker compose down -v
```

## Notes on host monitoring

Node Exporter is mounted with access to the host filesystem. This allows Prometheus to collect real host-level metrics instead of only the container filesystem view. On Docker Desktop, some metrics represent the Linux VM used internally by Docker Desktop rather than the Windows host itself.

For a real Linux server, the same stack gives direct host metrics.

## Notes on network device monitoring

This repository focuses on HTTP/TCP reachability and host/container metrics. For routers and switches, the next natural step is SNMP monitoring. The usual extension is to add SNMP Exporter and scrape devices through their SNMP community or SNMPv3 credentials.

SNMP was left out of the default stack because it requires device-specific configuration. The monitoring base is ready for it: add the exporter, add a scrape job, then create device dashboards.

## GitHub description

```text
Docker-based network monitoring stack using Prometheus, Grafana, Node Exporter, cAdvisor, Blackbox Exporter and Alertmanager for host, container and service checks.
```
