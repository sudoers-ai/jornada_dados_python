# 3️⃣ CSV, JSON e Parquet

> ⬅️ Anterior: [2. Módulos e projeto](../02_modulos_e_projeto/README.md) · [README principal](../../README.md) · Etapa 3 de 9

| | |
|---|---|
| **Você constrói** | os leitores de CSV, JSON e Parquet, separando e contando as linhas defeituosas |
| **O arquivo** | [`pipeline/etapa3_formatos.py`](../../pipeline/etapa3_formatos.py) |
| **A prova** | `make conferir e=3` |

## 🎯 Por que esta etapa existe

Os parceiros mandam dados em formatos diferentes, e sempre com algumas linhas tortas.
Um pipeline que confia cegamente no arquivo quebra no primeiro defeito. O certo é **separar**
as linhas boas das defeituosas e **contar** quantas caíram, para ninguém sumir sem aviso.

## 🎬 Aulas

Do *Curso Python para Engenheiro de Dados* no canal [@TalkSudoers](https://www.youtube.com/@TalkSudoers):

- [Manipulação de arquivos](https://www.youtube.com/watch?v=gC1aINXOHoo&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP)
- [Pandas: introdução](https://www.youtube.com/watch?v=DMOymoucCLc&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP)
- [Pandas (parte 2)](https://www.youtube.com/watch?v=K6NO40vcl_k&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP)

## ✍️ Sua vez

Em `pipeline/etapa3_formatos.py`, escreva `ler_csv_parceiro`, `ler_json_catalogo` e
`ler_parquet_precos`. Cada uma devolve `(bons, ruins)`. No CSV, defeito é campo vazio,
faltando ou não numérico; no JSON, é o produto sem preço; no Parquet, é preço nulo.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=3
```

```text
Conferindo a etapa 3 - CSV, JSON e Parquet (trilha/03_csv_json_parquet/README.md)

  ✅ CSV: 320 bons e 30 defeituosos (esperado 320 e 30)
  ✅ JSON: 54 bons e 6 defeituosos (esperado 54 e 6)
  ✅ Parquet: 60 bons e 0 defeituosos (esperado 60 e 0)

✅ Etapa 3 conferida. Roteiro seguinte: trilha/04_a_api_da_liga/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente. Travou? `make gabarito e=3` aplica a resposta pronta; `make refazer e=3`
devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei ler CSV, JSON e Parquet em Python
* [ ] Sei separar as linhas boas das defeituosas sem deixar o programa cair
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**

---

# ➡️ Continue em [trilha/04_a_api_da_liga/README.md](../04_a_api_da_liga/README.md)
