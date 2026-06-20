#!/usr/bin/env bash
# Author: HAMAILI Ahmed-Imad
# Install the Python dependency used by the local validator.

set -euo pipefail
cd "$(dirname "$0")/../.."
python3 -m pip install -r requirements.txt
