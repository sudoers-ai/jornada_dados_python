# O script para no arquivo do parceiro

**De:** Diego, da Engenharia de Dados

> O parceiro manda as vendas do dia num CSV (`dados/parceiros/vendas.csv`), e
> esse arquivo sempre vem com algumas linhas tortas. O script do estagiario,
> `chamados/j1.py`, quebra no meio com um erro de conversao e não grava nada: a
> tabela `chamados.vendas_resumo` fica vazia. Precisamos do resumo do dia.

**Esta resolvido quando:** `chamados.vendas_resumo` tem as linhas boas contadas,
as defeituosas separadas (contadas a parte) e o faturamento das boas. Uma linha só
é boa quando todos os campos obrigatórios (`id_pedido`, `id_cliente`, `id_produto`,
`quantidade`, `valor`) vêm preenchidos e o `valor` converte para número: linha com
qualquer campo obrigatório vazio ou faltando também é defeituosa. Nenhuma linha ruim
pode derrubar o script nem entrar na conta.

## Como resolver

1. Rode e leia o erro: `make rodar f=chamados/j1.py`
2. Corrija o `chamados/j1.py` (no JupyterLab ou no seu editor) e rode de novo.
3. Confira: `make conferir c=j1`

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Engenheiro de Dados  Tudo sobre Tipagem de Dados](https://www.youtube.com/shorts/pyyE-6BX-rw) — corte rápido
<!-- videos:fim -->
