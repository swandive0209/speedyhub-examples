#!/usr/bin/env bash
# curl through a SpeedyHub residential proxy.
#   export SPEEDYHUB_USER=... SPEEDYHUB_PASS=...
#   bash examples.sh
set -euo pipefail
: "${SPEEDYHUB_USER:?set SPEEDYHUB_USER}" "${SPEEDYHUB_PASS:?set SPEEDYHUB_PASS}"
HOST="${SPEEDYHUB_HOST:-uk-direct.speedyhub.net}"
PORT="${SPEEDYHUB_PORT:-20811}"

echo "# 1) One-off request (random session -> fresh IP)"
curl -sS --max-time 30 -x "http://${HOST}:${PORT}" \
  -U "${SPEEDYHUB_USER}+$(openssl rand -hex 4):${SPEEDYHUB_PASS}" \
  https://api.ipify.org; echo

echo "# 2) Sticky session (same session ID twice -> same IP)"
for _ in 1 2; do
  curl -sS --max-time 30 -x "http://${HOST}:${PORT}" \
    -U "${SPEEDYHUB_USER}+sticky01:${SPEEDYHUB_PASS}" https://api.ipify.org; echo
done

echo "# 3) Pick a country by gateway host (Japan)"
curl -sS --max-time 30 -x "http://jp-direct.speedyhub.net:20207" \
  -U "${SPEEDYHUB_USER}+$(openssl rand -hex 4):${SPEEDYHUB_PASS}" \
  https://api.ipify.org; echo

# 4) Account API (needs SPEEDYHUB_API_KEY from Dashboard -> MCP; paid plans)
if [[ -n "${SPEEDYHUB_API_KEY:-}" ]]; then
  echo "# 4) Usage and gateways via the account API"
  curl -sS -H "x-api-key: ${SPEEDYHUB_API_KEY}" https://speedyhub.io/api/me/usage; echo
  curl -sS -H "x-api-key: ${SPEEDYHUB_API_KEY}" https://speedyhub.io/api/me/gateways | head -c 400; echo
fi
