#!/bin/sh
set -e
OPTIONS=/data/options.json
LOG_LEVEL=info
API_TIMEOUT=30s
if [ -r "$OPTIONS" ]; then
  LOG_LEVEL=$(jq -r '.log_level // "info"' "$OPTIONS")
  API_TIMEOUT=$(jq -r '.api_timeout // "30s"' "$OPTIONS")
fi
LEVEL=$(printf '%s' "$LOG_LEVEL" | tr '[:lower:]' '[:upper:]')
if [ "$(id -u)" = "0" ] && command -v gosu >/dev/null 2>&1; then
  exec gosu gotenberg gotenberg --api-port=3000 --log-level="$LEVEL" --api-timeout="$API_TIMEOUT"
fi
exec gotenberg --api-port=3000 --log-level="$LEVEL" --api-timeout="$API_TIMEOUT"
