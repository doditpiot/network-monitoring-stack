#!/usr/bin/env bash
# Author: HAMAILI Ahmed-Imad
# Start the monitoring stack with Docker Compose.

set -euo pipefail
cd "$(dirname "$0")/../.."
docker compose up -d
printf '\nStack started.\n'
printf 'Grafana:      http://localhost:3000\n'
printf 'Prometheus:   http://localhost:9090\n'
printf 'Alertmanager: http://localhost:9093\n'
