# 4️⃣ A API da Liga

> ⬅️ Anterior: [3. CSV, JSON e Parquet](../03_csv_json_parquet/README.md) · [README principal](../../README.md) · Etapa 4 de 9

| | |
|---|---|
| **Você constrói** | a busca paginada e autenticada na API da Liga |
| **O arquivo** | [`pipeline/etapa4_api.py`](../../pipeline/etapa4_api.py) |
| **A prova** | `make conferir e=4` |

## 🎯 Por que esta etapa existe

Boa parte dos dados chega por API, nunca de uma vez: vem paginada. Pular uma página perde
pedidos; repetir uma página conta pedidos duas vezes. E a API da Liga é **instável de
propósito** — a página 7 cai nas primeiras tentativas — para você sentir por que uma busca
ingênua não basta.

## ✍️ Sua vez

Em `pipeline/etapa4_api.py`, escreva `buscar_pagina` (um GET com o cabeçalho
`Authorization: Bearer <token>`) e `buscar_todos` (percorre da página 1 até `total_paginas`).
A primeira resposta traz `total_paginas`. Repita a chamada quando vier erro 503.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=4
```

```text
Conferindo a etapa 4 - A API da Liga (trilha/04_a_api_da_liga/README.md)

  ✅ recebeu 1000 pedidos (esperado 1000)
  ✅ são 1000 ids distintos: nenhum perdido nem repetido

✅ Etapa 4 conferida. Roteiro seguinte: trilha/05_excecoes_e_configuracao/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=4` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei consumir uma API REST com `requests` e um token no cabeçalho
* [ ] Sei paginar sem perder nem repetir
* [ ] `make conferir e=4` termina com **✅ Etapa 4 conferida**

---

# ➡️ Continue em [trilha/05_excecoes_e_configuracao/README.md](../05_excecoes_e_configuracao/README.md)
