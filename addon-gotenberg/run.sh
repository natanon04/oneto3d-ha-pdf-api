#!/bin/sh
set -e
OPTIONS=/data/options.json
LOG_LEVEL=info
API_TIMEOUT=30s
if [ -r "$OPTIONS" ]; then
  parsed=$(jq -r '.log_level // empty' "$OPTIONS" 2>/dev/null || true)
  timeout=$(jq -r '.api_timeout // empty' "$OPTIONS" 2>/dev/null || true)
  case "$parsed" in
    debug|info|warn|error) LOG_LEVEL=$parsed ;;
  esac
  if [ -n "$timeout" ] && [ "$timeout" != "null" ]; then
    API_TIMEOUT=$timeout
  fi
fi
echo "Oneto3D Gotenberg starting log_level=${LOG_LEVEL} api_timeout=${API_TIMEOUT}"
if [ "$(id -u)" = "0" ] && command -v gosu >/dev/null 2>&1; then
  exec gosu gotenberg gotenberg --api-port=3000 --log-level="$LOG_LEVEL" --api-timeout="$API_TIMEOUT"
fi
exec gotenberg --api-port=3000 --log-level="$LOG_LEVEL" --api-timeout="$API_TIMEOUT"
