#!/usr/bin/env bash
set -euo pipefail

# Usage: ./run_g09.sh input.gjf
IN="$1"
BASE="${IN%.gjf}"
echo "Running Gaussian09: $IN"
g09 < "$IN" > "${BASE}.log"
echo "Finished. Output: ${BASE}.log"
