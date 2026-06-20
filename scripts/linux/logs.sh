#!/usr/bin/env bash
# Author: HAMAILI Ahmed-Imad
# Follow logs for the main monitoring services.

set -euo pipefail
cd "$(dirname "$0")/../.."
docker compose logs -f prometheus grafana blackbox-exporter alertmanager
