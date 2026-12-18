# Comandos

> ⬅️ [README principal](../README.md)

Todo `make` é um atalho para comandos `docker`. Você só precisa do `make`.

## O dia a dia

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, portas e memória antes de subir |
| `make subir` | sobe o banco, a API e o Python, e gera os dados na primeira vez |
| `make status` | onde eu parei? os serviços e o placar da trilha |
| `make conferir e=N` | confere a etapa `N` (de 0 a 9), item por item |
| `make conferir` | confere todas as etapas de uma vez |
| `make progresso` | o placar da trilha |
| `make gabarito e=N` | aplica a resposta pronta da etapa `N` |
| `make refazer e=N` | devolve o arquivo da etapa `N` ao ponto de partida |
| `make rodar f=ARQ` | roda um arquivo `.py` no container |
| `make pipeline` | roda o pipeline completo da etapa 9 |
| `make derruba` | para os containers (mantém os dados e o seu trabalho) |
| `make limpar` | apaga o banco e os dados gerados (o seu código continua) |
| `make logs s=api` | segue os logs de um serviço (`postgres`, `api` ou `app`) |
| `make diagnostico` | junta tudo que o instrutor precisa para te ajudar |

## Os chamados

| Comando | O que faz |
|---|---|
| `make cenarios` | a lista dos chamados do dia a dia |
| `make cenario c=j1` | abre o chamado `j1` (c=0 desfaz os abertos) |
| `make dica c=j1` | a próxima dica de um chamado |
| `make conferir c=j1` | resolveu o chamado? |
