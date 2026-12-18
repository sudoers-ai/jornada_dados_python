# O token da API apareceu no diario

**De:** Rafael, da Seguranca da Informação

> Varrendo os registros do banco, achamos o **token da API da Liga em texto puro**
> dentro de `chamados.diario`, o diario de execucao que o colega grava. Isso e um
> vazamento: qualquer um com acesso ao banco le o segredo. O script e o
> `chamados/p2.py`: ele consulta a API o total de pedidos do dia e vai anotando o
> que faz no diario. Precisamos do diario, mas **sem o token dentro dele**.

**Esta resolvido quando:** `chamados.coleta` tem o total de pedidos que a API informou,
o `chamados.diario` continua registrando a execucao (não pode ficar vazio) e **nenhuma
linha do diario contem o token**.

## Como resolver

1. Rode e leia o diario: `make rodar f=chamados/p2.py` e depois `make psql` (`SELECT * FROM chamados.diario;`).
2. Ache onde o token entra no diario e corrija o `chamados/p2.py`.
3. Confira: `make conferir c=p2`
