# ==========================================================================
# Liga Sudoers - Python para Engenharia de Dados - atalhos
#
#   make ajuda      lista tudo
#
# Todo make corresponde a comandos docker (veja docs/comandos.md).
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_APP := $(DC) exec -T app
PY    := $(NO_APP) python

# o container roda com o seu usuario (os arquivos que voce salvar ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
# as portas escolhidas no .env valem tambem para o verificar e para as mensagens
-include .env
export PORTA_POSTGRES PORTA_APP PORTA_API

# --- familia de imagens e momento dos dados (peca comum: nao editar liga.mk) ---
# Este curso le arquivos (a API serve o pedidos.csv): o "banco" do liga.mk e o
# servico de uso unico liga-dados, que regera dados/ no restaurar-momento; e o
# momento instalado vem do arquivo dados/MOMENTO.json.
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := pgdata
LIGA_CMD_MOMENTO    = sed -n 's/.*"momento"[^"]*"\([^"]*\)".*/\1/p' dados/MOMENTO.json 2>/dev/null
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        enderecos psql conferir progresso gabarito refazer rodar pipeline \
        testar-trilha testar-docs testar-sem-solucao testar-com-solucao \
        cenario dica cenarios testar-cenarios

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Python para Engenharia de Dados"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 ler o script herdado,"
	@echo "  2 modulos e projeto, 3 CSV/JSON/Parquet, 4 a API da Liga, 5 excecoes e"
	@echo "  configuracao, 6 validacao, 7 testes, 8 logs, retries e idempotencia,"
	@echo "  9 o pipeline entregue. Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso  ## sobe o banco, a API da Liga e o ambiente Python, e gera os dados na primeira vez
	$(DC) up -d postgres api app
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_APP) bash carga/carregar.sh
	@$(MAKE) --no-print-directory enderecos
	@echo "  Primeira vez? Continue em trilha/01_ler_o_script_herdado/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## (re)gera os dados da Liga (args=--limpar apaga a tabela e os arquivos e refaz)
	@bash scripts/esperar.sh
	@$(NO_APP) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os servicos e o resumo de cada etapa
	@bash scripts/status.sh

enderecos:   ## mostra os enderecos para abrir no navegador
	@echo ""
	@echo "  JupyterLab (editor + terminal)   http://localhost:$${PORTA_APP:-9302}"
	@echo "  API da Liga (so para espiar)     http://localhost:$${PORTA_API:-9301}/docs"
	@echo ""

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o banco e os dados gerados (o seu codigo continua na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=api)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate postgres api app
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
psql:        ## abre o psql no banco da Liga (saia com \q)
	@docker exec -it jornada_dados_python_postgres psql -P pager=off -U sudoers -d liga_sudoers

rodar:       ## roda um arquivo .py no container (make rodar f=pipeline/etapa1_resumo.py)
	@test -n "$(f)" || (echo "uso: make rodar f=caminho/do/arquivo.py" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) $(f)

pipeline:    ## roda o pipeline completo da etapa 9 (make pipeline; args=--falhar simula a queda)
	@bash scripts/esperar.sh
	@$(PY) -m pipeline.principal $(args)

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (make conferir e=3), todas (make conferir) ou um chamado (make conferir c=j1)
	@bash scripts/esperar.sh
	@if [ -n "$(c)" ]; then $(PY) -m liga.cenarios conferir "$(c)"; else $(PY) -m liga.trilha conferir "$(e)"; fi

progresso:   ## o seu placar na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

gabarito:    ## aplica a RESPOSTA de uma etapa (make gabarito e=4)
	@test -n "$(e)" || (echo "uso: make gabarito e=<numero da etapa>" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.gabarito $(e)

refazer:     ## devolve o seu arquivo de uma etapa ao ponto de partida (make refazer e=4)
	@test -n "$(e)" || (echo "uso: make refazer e=<numero da etapa>" && exit 1)
	@$(PY) -m liga.gabarito --refazer $(e)

# -------------------------------------------------------------- manutencao
testar-trilha: ## (manutencao) aplica o gabarito de todas as etapas, em ordem, e confere
	@bash scripts/esperar.sh
	@$(PY) tests/testar_trilha.py $(args)

testar-docs: ## (manutencao) confere links, comandos e a familia de imagens
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos

# Guarda: a prova publica apaga e refaz o seu trabalho (chamados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar subir ## (prova publica) etapas e chamados reprovam sem solucao + docs
	@bash scripts/esperar.sh
	@$(PY) tests/testar_sem_solucao.py
	@$(MAKE) --no-print-directory testar-cenarios
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES=<pasta>: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || { echo "uso: make testar-com-solucao SOLUCOES=<pasta>"; exit 1; }
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory testar-trilha
	@$(MAKE) --no-print-directory testar-cenarios s=$(SOLUCOES)
	@$(MAKE) --no-print-directory testar-docs

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.cenarios abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@$(PY) -m liga.cenarios dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@$(PY) -m liga.cenarios listar

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_APP) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r
