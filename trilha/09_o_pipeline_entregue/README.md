# 9️⃣ O pipeline entregue

> ⬅️ Anterior: [8. Logs, retries e idempotência](../08_logs_retries_idempotencia/README.md) · [README principal](../../README.md) · Etapa 9 de 9

| | |
|---|---|
| **Você constrói** | o pipeline completo e a correção do trecho escrito com IA |
| **O arquivo** | [`pipeline/principal.py`](../../pipeline/principal.py) |
| **A prova** | `make conferir e=9` |

## 🎯 Por que esta etapa existe

Agora as peças viram um pipeline: busca, junta sem repetir, valida e grava. Ele cai no meio
(`make pipeline args=--falhar`) e, como a carga é idempotente, basta rodar de novo que termina
certo. Falta um detalhe: a função `juntar_sem_repetir` foi **escrita com apoio de IA** e tem
um erro plantado que apaga pedidos legítimos. Revisar código de IA é parte do trabalho.

## ✍️ Sua vez

Abra `pipeline/principal.py` e ache o erro em `juntar_sem_repetir`: ela de-duplica pela chave
errada. Qual é a chave de um pedido? Corrija, rode `make pipeline` e confira. Se as etapas 5,
6 e 8 estiverem prontas, o pipeline inteiro roda.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=9
```

```text
Conferindo a etapa 9 - O pipeline entregue (trilha/09_o_pipeline_entregue/README.md)

  ✅ 960 pedidos válidos (esperado 960)
  ✅ a tabela pedidos tem 960 linhas (esperado 960)
  ✅ caiu no meio (--falhar) e, rodando de novo, terminou com 960 linhas (esperado 960)

✅ Etapa 9 conferida. Trilha completa! Siga para os chamados do dia a dia: make cenarios
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=9` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=9` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] O pipeline inteiro roda ponta a ponta
* [ ] Sei que uma carga idempotente retoma sem estragar nada
* [ ] Achei e corrigi o erro do trecho escrito com IA
* [ ] `make conferir e=9` termina com **✅ Etapa 9 conferida**

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [ETL ou ELT? A escolha certa faz diferença!](https://www.youtube.com/shorts/mx1U1QcI9pk) — corte rápido
<!-- videos:fim -->

---

# ➡️ Trilha completa! Siga para os [chamados do dia a dia](../../cenarios/README.md): `make cenarios`
