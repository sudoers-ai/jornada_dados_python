#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh e pelo conferir. So LE o ambiente.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

[ -f .env ] && set -a && . ./.env && set +a
PORTA_APP="${PORTA_APP:-9302}"
PORTA_API="${PORTA_API:-9301}"

SERVICOS="postgres api app"
container() { echo "jornada_dados_python_$1"; }

saude() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{if eq .State.Status "running"}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}{{else}}{{.State.Status}}{{end}}' "$(container "$1")" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}

no_app() { docker compose exec -T -e PORTA_APP="$PORTA_APP" -e PORTA_API="$PORTA_API" app "$@"; }

exigir_no_ar() {
  local s criados=0 fora=""
  if ! docker info >/dev/null 2>&1; then
    echo; echo -e "  ${R}❌${F} O Docker nao esta respondendo. Ele esta aberto? (make verificar)"; echo; return 1
  fi
  for s in $SERVICOS; do
    [ "$(saude "$s")" != ausente ] && criados=$((criados + 1))
  done
  if [ "$criados" = 0 ]; then
    echo; echo -e "  ${R}❌${F} Nenhum servico no ar. Suba o ambiente com ${N}make subir${F} e confira de novo."; echo; return 1
  fi
  for s in $SERVICOS; do
    case "$(saude "$s")" in healthy|starting) ;; *) fora="$fora $s" ;; esac
  done
  if [ -n "$fora" ]; then
    echo; echo -e "  ${R}❌${F} Fora do ar:$fora. Rode ${N}make subir${F} (estado: make status)"; echo; return 1
  fi
  bash scripts/esperar.sh || return 1
}
