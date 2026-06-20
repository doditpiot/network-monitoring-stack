#!/usr/bin/env bash
# Author: HAMAILI Ahmed-Imad
# Stop the monitoring stack without deleting persisted volumes.

set -euo pipefail
cd "$(dirname "$0")/../.."
docker compose down
