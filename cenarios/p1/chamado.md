# A API bloqueou a gente

**De:** Marina, da Engenharia de Dados

> Precisamos exportar todos os pedidos do dia pela rota `/exportar` da API da
> Liga. O script do colega, `chamados/p1.py`, puxa as paginas num laco, mas no
> meio da exportacao a API "bloqueia" a gente: vem um erro e o script para.
> A tabela `chamados.exportacao` fica vazia ou pela metade. Precisamos de todos
> os pedidos, sem repetir nenhum.

**Esta resolvido quando:** `chamados.exportacao` tem o total de pedidos do dia e a
mesma quantidade de ids distintos (nenhum perdido nem repetido).

## Como resolver

1. Rode e leia o erro: `make rodar f=chamados/p1.py`. Que codigo a API devolveu?
2. Corrija o `chamados/p1.py` (no JupyterLab ou no seu editor) e rode de novo.
3. Confira: `make conferir c=p1`
