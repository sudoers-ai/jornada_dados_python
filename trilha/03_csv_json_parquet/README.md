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

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Dado não estruturado também tem valor](https://www.youtube.com/shorts/xqwtyWzLCPk) — corte rápido
- [Python (1.23) - Manipulação de Arquivos](https://www.youtube.com/watch?v=gC1aINXOHoo)
- [Python (1.26) - Introdução, manipulação e visualização de dados no Pandas](https://www.youtube.com/watch?v=DMOymoucCLc)
- [Python (1.27) - Introdução, manipulação e visualização de Dados no Pandas - Parte 2](https://www.youtube.com/watch?v=K6NO40vcl_k)
- [Aula 12 - Formatos de Arquivos (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA)
<!-- videos:fim -->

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
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=3` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei ler CSV, JSON e Parquet em Python
* [ ] Sei separar as linhas boas das defeituosas sem deixar o programa cair
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**

---

# ➡️ Continue em [trilha/04_a_api_da_liga/README.md](../04_a_api_da_liga/README.md)
