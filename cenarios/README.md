# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o script do colega, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container `app`), no mesmo desenho do
`jornada_dados_modelagem_ds` e do `jornada_dados_ml`. Um pré-requisito que falta vira
`Recusa("o que fazer")`. O estado fica em `.cenarios.json` e `chamados/`, os dois fora do git.
As tabelas dos chamados ficam no schema `chamados` do banco.

## As regras

* **Nenhum atalho resolve.** O `make gabarito` e o `make carregar` não fecham chamado: o defeito
  está no script do colega, que o aluno edita em `chamados/<c>.py`.
* **Só vale com o chamado aberto:** o `conferir` recusa quando o chamado não foi aberto.
* **A conferência refaz a conta** lendo os dados gerados (semente fixa): confere números exatos.
* **A última linha diz o que falta**, em português: é ela que o app mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são do app.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | O defeito no script do colega | Está resolvido quando |
|---|---|---|---|
| `j1` | O script para no arquivo do parceiro | `float(linha['valor'])` sem `try`: a 1ª linha defeituosa derruba tudo | `chamados.vendas_resumo` tem 320 boas, 30 ruins separadas e o faturamento das boas |
| `j2` | A API devolveu menos pedidos hoje | busca só `pagina=1` (50 pedidos), sem paginar | `chamados.coleta` tem os 1000 pedidos, ids distintos |
| `j3` | O financeiro diz que o faturamento está inflado | soma os 1000 pedidos, inclusive os 40 inválidos | `chamados.faturamento` conta e soma só os 960 válidos |

A conferência reprova também quem resolve estragando (ver as soluções `errada*` no lugar privado).

## Os três do Pleno

O Pleno pede **diagnóstico**: o sintoma é dado, a causa está escondida no script do colega.

| | O chamado | O defeito no script do colega | Está resolvido quando |
|---|---|---|---|
| `p1` | A API bloqueou a gente | puxa as páginas de `/exportar`, mas não trata o `429` (limite de requisições) nem espera o `Retry-After`: para no meio | `chamados.exportacao` tem todos os pedidos do dia, com os ids distintos |
| `p2` | O token da API apareceu no diário | grava o cabeçalho inteiro (com o token) em `chamados.diario` | `chamados.coleta` tem o total; o diário continua, mas sem o token em nenhuma linha |
| `p3` | A conta não fecha: sumiram pedidos | descarta os pedidos de preço inválido com um `continue`, sem mandá-los para a quarentena | válidos + quarentena = total do dia, e a quarentena tem todos os inválidos com o motivo |

## Os três do Sênior

O Sênior pede **decisão e trade-off com número**: escolher e justificar, não só diagnosticar.

| | O chamado | O defeito no script do colega | Está resolvido quando |
|---|---|---|---|
| `s1` | Três arquivos por dia viraram três mil | carrega os 3 mil eventos de uma vez (`fetchall`) e estoura a memória | o consolidado por UF bate, em lotes que cobrem os 3 mil, e nenhum lote passa de 500 linhas |
| `s2` | A carga copia os mil pedidos toda noite | a gravação não é idempotente: a 2ª rodada grava os mil de novo | `chamados.destino` tem os mil sem repetir, e a 2ª rodada grava 0 linhas |
| `s3` | O lote ruim chegou à diretoria | publica os dois lotes sem portão de qualidade; o lote ruim vaza | só os válidos do lote bom são publicados, o lote ruim é barrado e sua taxa fica registrada |

Cada um é uma pasta `cenarios/<c>/` com `chamado.md`, `modelo.py`, `cenario.py` e as 3 dicas,
no mesmo formato do Júnior, e a solução (com as `errada*`) no lugar privado. O `p1` usa a rota
`/exportar` da API da Liga, que devolve `429` com `Retry-After` (um limite de requisições de propósito).

## Testar

```bash
make testar-cenarios            # abre, roda o script do colega, reprova, pede as 3 dicas e desfaz
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

O teste guarda e devolve o estado do aluno, e falha se o `desfazer` deixar algo no schema `chamados`.
