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
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | De |
|---|---|---|
| `j1` | O script para no arquivo do parceiro | Diego, da Engenharia de Dados |
| `j2` | A API devolveu menos pedidos hoje | Marina, do time de Dados |
| `j3` | O financeiro diz que o faturamento está inflado | Carla, do Financeiro |

A conferência reprova também quem resolve estragando (ver as soluções `errada*` no lugar privado).

## Os três do Pleno

O Pleno pede **diagnóstico**: o sintoma é dado, a causa está escondida no script do colega.

| | O chamado | De |
|---|---|---|
| `p1` | A API bloqueou a gente | Marina, da Engenharia de Dados |
| `p2` | O token da API apareceu no diário | Rafael, da Segurança da Informação |
| `p3` | A conta não fecha: sumiram pedidos na validação | Diego, da Engenharia de Dados |

## Os três do Sênior

O Sênior pede **decisão e trade-off com número**: escolher e justificar, não só diagnosticar.

| | O chamado | De |
|---|---|---|
| `s1` | Três arquivos por dia viraram três mil | Marina, da Engenharia de Dados |
| `s2` | A carga da madrugada copia os mil pedidos toda noite | Carla, do time de Plataforma |
| `s3` | O lote ruim chegou à diretoria | Paulo, da Diretoria de Dados |

Cada um é uma pasta `cenarios/<c>/` com `chamado.md`, `modelo.py`, `cenario.py` e as 3 dicas,
no mesmo formato do Júnior, e a solução (com as `errada*`) no lugar privado.

## Testar

```bash
make testar-cenarios            # abre, roda o script do colega, reprova, pede as 3 dicas e desfaz
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

O teste guarda e devolve o estado do aluno, e falha se o `desfazer` deixar algo no schema `chamados`.
