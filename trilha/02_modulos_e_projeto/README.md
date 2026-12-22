# 2️⃣ Módulos e projeto (extra)

> ⬅️ Anterior: [1. Ler o script herdado](../01_ler_o_script_herdado/README.md) · [README principal](../../README.md) · Etapa 2 de 9 · **extra** (base guiada, não conta na nota)

| | |
|---|---|
| **Você constrói** | as funções `ler`, `transformar` e `gravar_csv`, cada uma com UMA tarefa |
| **O arquivo** | [`pipeline/etapa2_modulos.py`](../../pipeline/etapa2_modulos.py) |
| **A prova** | `make conferir e=2` |

## 🎯 Por que esta etapa existe

Um pipeline confiável separa responsabilidades: **ler** de onde o dado vem, **transformar**
os tipos e o formato, e **gravar** no destino. Cada parte precisa rodar sozinha, para você
testar e trocar uma sem mexer nas outras. É a base de todo o resto da trilha.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Paradigmas de Programação  Imperativo, OO e Funcional](https://www.youtube.com/shorts/rmK3gbu-ymk) — corte rápido
- [Python (1.16) - Funções parte 2](https://www.youtube.com/watch?v=o_pZgKb33O4)
- [Python (1.17) Funções - parte 3](https://www.youtube.com/watch?v=ep43Y_KtHiY)
- [Python (1.25) - Módulos e Pacotes](https://www.youtube.com/watch?v=dd0xaaw7bW0)
- [Python (1.20) - Classes e Objetos](https://www.youtube.com/watch?v=xvpxZWWON4w)
<!-- videos:fim -->

## ✍️ Sua vez

Em `pipeline/etapa2_modulos.py`, escreva `ler` (devolve os pedidos como texto), `transformar`
(converte os tipos) e `gravar_csv` (escreve um CSV e devolve quantos gravou). Rode
`make rodar f=pipeline/etapa2_modulos.py` para ver as três em ação.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=2
```

```text
Conferindo a etapa 2 - Módulos e projeto (trilha/02_modulos_e_projeto/README.md)

  ✅ ler() devolve 1000 pedidos (esperado 1000)
  ✅ transformar() devolve 1000 pedidos com os tipos certos (id inteiro, preco decimal)
  ✅ gravar_csv() gravou 1000 pedidos (o arquivo ficou com 1000 linhas)

✅ Etapa 2 conferida. Roteiro seguinte: trilha/03_csv_json_parquet/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=2` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei separar ler, transformar e gravar em funções diferentes
* [ ] Cada função faz uma coisa só e pode rodar sozinha
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**

---

# ➡️ Continue em [trilha/03_csv_json_parquet/README.md](../03_csv_json_parquet/README.md)
