# O financeiro diz que o faturamento esta inflado

**De:** Rafaela, da Controladoria

> O relatorio diario de faturamento (`chamados/j3.py`) grava o total do dia em
> `chamados.faturamento`. O financeiro conferiu e diz que o número esta acima do
> real, e que a contagem de pedidos também não bate. O script le o
> `dados/pedidos.csv` e soma tudo. Veja o que esta entrando que não devia.

**Esta resolvido quando:** `chamados.faturamento` tem a contagem e o valor
**so dos pedidos validos** (UF que existe, preço e quantidade positivos, forma de
pagamento conhecida, campos preenchidos).

## Como resolver

1. Rode: `make rodar f=chamados/j3.py` e veja o que ele grava.
2. Corrija o `chamados/j3.py` e rode de novo.
3. Confira: `make conferir c=j3`

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
