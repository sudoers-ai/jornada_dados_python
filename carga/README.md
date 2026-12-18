# carga — os dados da Liga

> ⬅️ [README principal](../README.md)

Os dados **não** entram no git: eles são **gerados** com semente fixa, a partir do
**momento** da Liga (universo `v1-padrao-2026-09`), então saem iguais em qualquer máquina.
O `make subir` chama o `carregar.sh`, que roda o gerador dentro do container `app`.

```bash
make carregar              # gera o que falta em dados/
make carregar args=--limpar  # apaga a tabela pedidos e os arquivos e refaz tudo
```

O gerador é `gerador/gerar.py`. Ele usa o **gerador canônico** da Liga
(`gerador/liga_sudoers_gen.py`, o mesmo de todas as disciplinas) e a **extensão desta
disciplina** (`gerador/extensao_python.py`), e cria, em `dados/`:

- `pedidos.csv` — um recorte de 1000 pedidos do momento, achatados (um produto por pedido);
  é a fonte canônica, e 40 são inválidos de negócio;
- `parceiros/vendas.csv` — 350 vendas de um parceiro, 30 com linhas defeituosas (a extensão "sujeira");
- `parceiros/catalogo.json` — 60 produtos, 6 sem preço;
- `parceiros/precos.parquet` — a tabela de preços (60 produtos, limpa).

A API da Liga (`servico_api/`) lê o `pedidos.csv` e serve os mesmos pedidos paginados.
