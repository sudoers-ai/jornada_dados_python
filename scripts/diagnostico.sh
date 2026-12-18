#!/usr/bin/env bash
# make diagnostico - junta o que o instrutor precisa para te ajudar.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
echo "=== docker version ==="; docker --version 2>&1; docker compose version 2>&1
echo "=== servicos ==="; for s in $SERVICOS; do echo "$s: $(saude "$s")"; done
echo "=== docker compose ps ==="; docker compose ps 2>&1
echo "=== ultimas linhas dos logs ==="
for s in $SERVICOS; do echo "--- $s ---"; docker compose logs --tail 15 "$s" 2>&1; done
echo "=== placar ==="; no_app python -m liga.trilha status 2>&1 || true
