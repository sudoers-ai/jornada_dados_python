# A conta nao fecha: sumiram pedidos na validacao

**De:** Diego, da Engenharia de Dados

> O script do colega, `chamados/p3.py`, separa os pedidos do dia em validos
> (`chamados.validos`) e invalidos (`chamados.quarentena`, com o motivo). Mas a
> conta nao fecha: validos + quarentena da **menos** que o total do dia. Alguns
> pedidos estao sumindo no meio do caminho, e ninguem sabe quais. Precisamos que
> nenhum pedido se perca: todo invalido tem que ir para a quarentena com o motivo.

**Esta resolvido quando:** `chamados.validos` tem os validos, `chamados.quarentena`
tem **todos** os invalidos com o motivo, e as duas somadas dao o total do dia
(nenhum pedido some).

## Como resolver

1. Rode: `make rodar f=chamados/p3.py` e veja que validos + quarentena nao fecha o total.
2. Ache o caminho em que um invalido e descartado **sem** ir para a quarentena. Corrija o `chamados/p3.py`.
3. Confira: `make conferir c=p3`
