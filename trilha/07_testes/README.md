# 7️⃣ Testes

> ⬅️ Anterior: [6. Validação](../06_validacao/README.md) · [README principal](../../README.md) · Etapa 7 de 9

| | |
|---|---|
| **Você constrói** | os testes da validação com pytest (asserções, fixture e parametrização) |
| **O arquivo** | [`tests_aluno/test_validacao.py`](../../tests_aluno/test_validacao.py) |
| **A prova** | `make conferir e=7` |

## 🎯 Por que esta etapa existe

Um teste que passa em tudo não testa nada. O valor de um teste é **pegar o defeito** quando
ele aparece. Aqui você escreve os testes da validação da etapa 6; a prova roda os seus testes
na versão certa (têm de passar) e depois **estraga a validação de propósito** — os seus
testes têm de falhar.

## ✍️ Sua vez

Em `tests_aluno/test_validacao.py`, troque o teste de exemplo pelos seus: use a fixture
`pedido_bom`, asserções e pelo menos um `@pytest.mark.parametrize`. Cubra pelo menos uma UF
inválida e um preço zerado, senão o defeito plantado passa batido.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=7
```

```text
Conferindo a etapa 7 - Testes (trilha/07_testes/README.md)

  ✅ os seus testes passam na validação correta
  ✅ os seus testes PEGAM um defeito plantado na validação (UF e preço)

✅ Etapa 7 conferida. Roteiro seguinte: trilha/08_logs_retries_idempotencia/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=7` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei escrever testes com pytest: asserções, fixture e parametrização
* [ ] Sei por que um teste que nunca falha não serve
* [ ] `make conferir e=7` termina com **✅ Etapa 7 conferida**

---

# ➡️ Continue em [trilha/08_logs_retries_idempotencia/README.md](../08_logs_retries_idempotencia/README.md)
