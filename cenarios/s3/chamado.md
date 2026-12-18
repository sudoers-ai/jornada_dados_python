# O lote ruim chegou a diretoria

**De:** Teresa, diretora de Operações

> Dois lotes de pedidos chegam para publicar: `chamados.lote_bom` e `chamados.lote_ruim`.
> Um deles veio cheio de pedido invalido (UF que não existe) e, mesmo assim, foi parar no
> relatorio que a diretoria olha. O script do colega, `chamados/s3.py`, publica os dois
> sem olhar a qualidade. Precisamos de um **portao**: medir a taxa de invalidos de cada
> lote e **barrar o lote inteiro** quando a taxa passar do limite, deixando passar o lote
> bom.

**Esta resolvido quando:** `chamados.publicado` tem so os pedidos validos do lote bom,
**nenhum** pedido do lote ruim foi publicado, e `chamados.barrados` registra o lote ruim
com a sua taxa de invalidos.

## A decisão

O limite e seu, mas tem um trade-off: um limite **baixo demais** barra até o lote bom (que
tem um resto normal de invalidos); **alto demais** deixa o lote ruim passar. Olhe as duas
taxas, escolha um limite no meio e registre a taxa de cada lote barrado em `chamados.barrados`.

## Como resolver

1. Rode: `make rodar f=chamados/s3.py` e veja que o lote ruim foi publicado junto.
2. Calcule a taxa de invalidos de cada lote e barre o lote inteiro acima do limite.
3. Confira: `make conferir c=s3`

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
