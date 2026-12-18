# A API devolveu menos pedidos hoje

**De:** Marina, do time de Dados

> A coleta diaria dos pedidos da Liga (`chamados/j2.py`) grava quantos pedidos
> vieram em `chamados.coleta`. Hoje o numero veio muito abaixo do normal, mas a
> API esta no ar e nao deu erro nenhum. O painel do dia ficou com um buraco.
> Descubra por que a coleta esta trazendo tao poucos pedidos.

**Esta resolvido quando:** `chamados.coleta` tem o total de pedidos do dia, com
os ids distintos (nenhum perdido, nenhum repetido).

## Como resolver

1. Rode: `make rodar f=chamados/j2.py` e veja o numero que ele grava.
2. Corrija o `chamados/j2.py` e rode de novo.
3. Confira: `make conferir c=j2`
