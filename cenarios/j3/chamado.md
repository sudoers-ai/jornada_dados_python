# O financeiro diz que o faturamento esta inflado

**De:** Carla, do Financeiro

> O relatorio diario de faturamento (`chamados/j3.py`) grava o total do dia em
> `chamados.faturamento`. O financeiro conferiu e diz que o numero esta acima do
> real, e que a contagem de pedidos tambem nao bate. O script le o
> `dados/pedidos.csv` e soma tudo. Veja o que esta entrando que nao devia.

**Esta resolvido quando:** `chamados.faturamento` tem a contagem e o valor
**so dos pedidos validos** (UF que existe, preco e quantidade positivos, forma de
pagamento conhecida, campos preenchidos).

## Como resolver

1. Rode: `make rodar f=chamados/j3.py` e veja o que ele grava.
2. Corrija o `chamados/j3.py` e rode de novo.
3. Confira: `make conferir c=j3`
