# A carga da madrugada copia os mil pedidos toda noite

**De:** Mariana, da Plataforma de Dados

> A carga que leva os pedidos para `chamados.destino` roda toda madrugada e **grava
> os mil pedidos de novo**, mesmo os que ja estavam la. Quando ela roda duas vezes no
> mesmo dia (um susto, um reinicio), o destino fica com pedido repetido. O script e o
> `chamados/s2.py`, que ja roda a carga duas vezes de proposito para a gente ver o
> problema, anotando em `chamados.carga_log` quantas linhas cada rodada gravou.
> Precisamos de uma carga **idempotente**: rodar de novo não pode copiar tudo outra vez.

**Esta resolvido quando:** `chamados.destino` tem os mil pedidos, **sem repetir nenhum**,
e a **segunda rodada grava 0 linhas** (o que ja existe não e gravado de novo).

## A decisão

Ha mais de um jeito de "rodar de novo sem estragar": apagar tudo e recarregar (simples,
mas reescreve os mil toda vez) ou gravar so o que falta (a chave e o `id_pedido`). O
chamado pede o segundo: a segunda rodada tem de gravar **0** linhas, não mil.

## Como resolver

1. Rode: `make rodar f=chamados/s2.py` e veja `chamados.carga_log`: as duas rodadas gravaram mil.
2. Torne a gravacao idempotente pela chave `id_pedido` e rode de novo.
3. Confira: `make conferir c=s2`
