# 1️⃣ Ler o script herdado (extra)

> ⬅️ Anterior: [README principal](../../README.md) · [README principal](../../README.md) · Etapa 1 de 9 · **extra** (base guiada, não conta na nota)

| | |
|---|---|
| **Você constrói** | as funções `ler_pedidos`, `faturamento_total` e `resumo` em `pipeline/etapa1_resumo.py` |
| **O arquivo** | [`pipeline/etapa1_resumo.py`](../../pipeline/etapa1_resumo.py) |
| **A prova** | `make conferir e=1` |

## 🎯 Por que esta etapa existe

Você herdou `legado/carga_antiga.py`: um bloco só, sem funções, com nomes de uma letra.
Quando ele falha no meio, alguém apaga o resultado e roda de novo. O primeiro passo para
arrumar isso é **entender** o que ele faz e reescrevê-lo em funções com tipos, **sem mudar o
número que ele entrega**. A prova compara o seu `resumo()` com o do script original.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Python  Programar Virou Quase uma Conversa](https://www.youtube.com/shorts/fLYaOSMTjXg) — corte rápido
- [Python (1.12) - Tipos de dados](https://www.youtube.com/watch?v=AXJEvDkK6EY)
- [Python (1.13) - Operadores](https://www.youtube.com/watch?v=LVdG3_aZvIk)
- [Python (1.21) - Instruções e condicionais](https://www.youtube.com/watch?v=1tKtRBDBU04)
- [Python (1.22) - Laços e repetições](https://www.youtube.com/watch?v=ef5vDFjsFkI)
- [Python (1.15) - Funções](https://www.youtube.com/watch?v=n_qDriajd1M)
<!-- videos:fim -->

## ✍️ Sua vez

Abra `pipeline/etapa1_resumo.py` e escreva as três funções (os `# ✍️ Sua vez` mostram onde):
`ler_pedidos` lê o CSV e converte os tipos; `faturamento_total` soma `quantidade × preço`;
`resumo` junta as duas. Rode `make rodar f=legado/carga_antiga.py` para ver o número que você
precisa reproduzir.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=1
```

```text
Conferindo a etapa 1 - Ler o script herdado (trilha/01_ler_o_script_herdado/README.md)

  ✅ pedidos: 1000 (o script herdado da 1000)
  ✅ faturamento: 9853248.22 (o script herdado da 9853248.22)

✅ Etapa 1 conferida. Roteiro seguinte: trilha/02_modulos_e_projeto/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=1` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei abrir um CSV e converter texto para `int` e `float`
* [ ] Sei escrever uma função que recebe e devolve valores
* [ ] `make conferir e=1` termina com **✅ Etapa 1 conferida**

---

# ➡️ Continue em [trilha/02_modulos_e_projeto/README.md](../02_modulos_e_projeto/README.md)
