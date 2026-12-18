# Checklist

> ⬅️ [README principal](../README.md)

Uma lista rápida para não esquecer nada.

## Antes de começar

* [ ] Docker aberto e respondendo (`make verificar` dá tudo ✅)
* [ ] `make subir` terminou e mostrou o endereço do JupyterLab
* [ ] `make conferir e=0` termina com **✅ Etapa 0 conferida**

## Em cada etapa

* [ ] Li o roteiro em `trilha/NN_.../README.md`
* [ ] Completei o `# ✍️ Sua vez` no arquivo de `pipeline/` (ou `tests_aluno/`)
* [ ] `make conferir e=N` termina com **✅ Etapa N conferida**
* [ ] Se travei: usei `make dica`? não — isso é dos chamados; na trilha, `make gabarito e=N`

## Nos chamados

* [ ] Abri com `make cenario c=j1` e li o pedido
* [ ] Editei `chamados/j1.py` e rodei com `make rodar f=chamados/j1.py`
* [ ] `make conferir c=j1` deu **✅ Chamado resolvido**

## No fim do dia

* [ ] `make derruba` (mantém tudo) — ou deixo rodando
* [ ] O meu trabalho está salvo nos arquivos (ele não se perde entre uma aula e outra)
