# Tres arquivos por dia viraram tres mil

**De:** Marina, da Engenharia de Dados

> A Liga cresceu. O que era um punhado de eventos por dia virou **3 mil** (a tabela
> `chamados.eventos`), e o script do colega, `chamados/s1.py`, puxa tudo de uma vez
> para a memoria antes de consolidar o total por estado. Na maquina nova ele estoura
> a memoria e morre. Precisamos do mesmo resultado, mas **processando em lotes**, sem
> carregar os 3 mil eventos de uma vez.

**Esta resolvido quando:** `chamados.consolidado` tem o total de pedidos e de valor por
UF (igual ao que sai dos 3 mil eventos), o trabalho foi feito **em lotes** que cobrem
todos os eventos, e **nenhum lote passou de 500 linhas** (o teto que cabe na memoria).

## A decisão

Lote **menor** gasta menos memoria, mas faz mais idas ao banco; lote **maior** vai mais
rapido, mas volta a pesar na memoria. Escolha um tamanho **até 500** e registre cada lote
em `chamados.lotes` (número do lote, quantas linhas). A soma das linhas dos lotes tem de
dar 3000.

## Como resolver

1. Rode: `make rodar f=chamados/s1.py` (na maquina da aula ele ainda roda, mas carrega tudo de uma vez).
2. Troque a leitura "tudo de uma vez" por lotes de até 500 linhas; acumule o total por UF entre os lotes.
3. Confira: `make conferir c=s1`
