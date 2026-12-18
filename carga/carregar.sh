#!/usr/bin/env bash
# ==========================================================================
# Gera os dados da Liga (semente fixa) dentro do container app.
#   carregar.sh            gera o que falta
#   carregar.sh --limpar   apaga a tabela e os arquivos e refaz
# ==========================================================================
set -uo pipefail
cd /app
V="\033[92m"; F="\033[0m"

if [ "${1:-}" = "--limpar" ]; then
  python -c "from liga.banco import conexao; c=conexao(); c.cursor().execute('DROP TABLE IF EXISTS pedidos'); c.close()" 2>/dev/null || true
  python -m gerador.gerar --limpar
else
  python -m gerador.gerar
fi
echo -e "  ${V}✅${F} dados da Liga prontos em dados/"
