# A API da Liga (servico local)

> ⬅️ [README principal](../README.md)

Um servico de mentira, deterministico e **sem internet**, que serve os pedidos
do dia paginados e com autenticacao. Ele roda no container `api` (so biblioteca
padrao do Python) e so existe para a trilha: a etapa 4 consome a paginacao e a
etapa 5 trata as falhas que ele provoca de proposito.

Veja os endpoints em http://localhost:9301/docs (ou a porta do seu `.env`).

- `GET /saude` — diz que esta no ar.
- `GET /pedidos?pagina=1&tamanho=50` — uma pagina de pedidos. Exige o cabecalho
  `Authorization: Bearer <token>`; sem ele, responde **401**.
- `POST /recarregar` — zera o contador de falhas (a conferencia usa antes de medir).

A **pagina 7** falha com **503** nas duas primeiras tentativas depois de cada
recarregamento: e por isso que a etapa 5 pede retentativas com espera.

O token não fica no código do pipeline: ele chega pela variavel de ambiente
`LIGA_API_TOKEN` (veja o `docker-compose.yml`). Essa e a licao da etapa 5.
