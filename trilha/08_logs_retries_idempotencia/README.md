# 8️⃣ Logs, retries e idempotência

> ⬅️ Anterior: [7. Testes](../07_testes/README.md) · [README principal](../../README.md) · Etapa 8 de 9

| | |
|---|---|
| **Você constrói** | a carga idempotente no banco, com logs e retentativa |
| **O arquivo** | [`pipeline/etapa8_carga.py`](../../pipeline/etapa8_carga.py) |
| **A prova** | `make conferir e=8` |

## 🎯 Por que esta etapa existe

"Cai no meio, alguém apaga tudo e roda de novo." O antídoto é a **idempotência**: rodar a
carga três vezes dá o mesmo total, nunca o triplo. Com `INSERT ... ON CONFLICT`, logs
estruturados e uma retentativa quando o banco pisca, reprocessar deixa de dar medo.

## ✍️ Sua vez

Em `pipeline/etapa8_carga.py`, escreva `gravar_pedidos`: `INSERT ... ON CONFLICT (id_pedido)
DO UPDATE`, gravando com `executemany`. A prova roda a sua gravação **três vezes** e confere
que a tabela `pedidos` fica com o mesmo total.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=8
```

```text
Conferindo a etapa 8 - Logs, retries e idempotência (trilha/08_logs_retries_idempotencia/README.md)

  ✅ depois de rodar 3 vezes, a tabela pedidos tem 960 linhas (esperado 960): a carga é idempotente

✅ Etapa 8 conferida. Roteiro seguinte: trilha/09_o_pipeline_entregue/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=8` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei gravar de forma idempotente com `ON CONFLICT`
* [ ] Sei por que rodar de novo tem de dar o mesmo total
* [ ] `make conferir e=8` termina com **✅ Etapa 8 conferida**

---

# ➡️ Continue em [trilha/09_o_pipeline_entregue/README.md](../09_o_pipeline_entregue/README.md)
