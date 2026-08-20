#!/usr/bin/env bash
set -euo pipefail
IN="$1"
BASE="${IN%.gjf}"
nohup g09 < "$IN" > "${BASE}.log" 2>&1 &
echo $! > "${BASE}.pid"
echo "Started PID $(cat "${BASE}.pid")"
echo "Monitor: tail -f ${BASE}.log"
