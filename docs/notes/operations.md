# Operations Notes

**Author:** HAMAILI Ahmed-Imad

This note keeps the day-to-day commands separate from the main README.

## First checks after startup

```bash
docker compose ps
curl http://localhost:9090/-/ready
curl http://localhost:9115/-/healthy
curl http://localhost:9093/-/healthy
```

## Prometheus pages to inspect

```text
http://localhost:9090/targets
http://localhost:9090/rules
http://localhost:9090/alerts
```

## Useful PromQL checks

```promql
up
probe_success
probe_duration_seconds
100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100
```

## Common troubleshooting

If Grafana starts but the dashboard has no data, check the Prometheus datasource first.

If HTTP probes fail, open Blackbox Exporter directly:

```text
http://localhost:9115/probe?target=http://prometheus:9090/-/ready&module=http_2xx
```

If Node Exporter looks empty on Windows, remember that Docker Desktop exposes metrics from its internal Linux VM, not from the Windows kernel itself.
