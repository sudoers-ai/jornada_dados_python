# 6️⃣ Validação

> ⬅️ Anterior: [5. Exceções e configuração](../05_excecoes_e_configuracao/README.md) · [README principal](../../README.md) · Etapa 6 de 9

| | |
|---|---|
| **Você constrói** | a validação de esquema, tipo e domínio, com quarentena |
| **O arquivo** | [`pipeline/etapa6_validacao.py`](../../pipeline/etapa6_validacao.py) |
| **A prova** | `make conferir e=6` |

## 🎯 Por que esta etapa existe

Nem todo pedido que chega é válido: UF que não existe, preço zerado, forma de pagamento
desconhecida. Jogar fora o inválido em silêncio esconde problema; deixar entrar suja o dado.
O certo é mandar o inválido para a **quarentena**, com o motivo, e garantir que **nenhum**
pedido some.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Contrato de Dados  Evite Problemas e Colabore Melhor](https://www.youtube.com/shorts/34VocKcma38) — corte rápido
- [Python (1,14) - Listas, tuplas, sets e dicionários](https://www.youtube.com/watch?v=O2inXBvcvrQ)
- [Aula 01 - Qualidade em Dados](https://www.youtube.com/watch?v=FdxxQfWHMeQ)
<!-- videos:fim -->

## ✍️ Sua vez

Em `pipeline/etapa6_validacao.py`, escreva `problemas(pedido)` (a lista de regras que ele
quebra) e `validar(pedidos)` (devolve `validos, quarentena`). As regras estão no docstring e
em `pipeline/comum.py` (`UFS_VALIDAS`, `PAGAMENTOS_VALIDOS`).

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=6
```

```text
Conferindo a etapa 6 - Validação (trilha/06_validacao/README.md)

  ✅ nenhum pedido some: 960 + 40 = 1000 (esperado 1000)
  ✅ 960 pedidos válidos (esperado 960)
  ✅ 40 pedidos em quarentena (esperado 40)

✅ Etapa 6 conferida. Roteiro seguinte: trilha/07_testes/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=6` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei escrever regras de validação de esquema, tipo e domínio
* [ ] Sei separar o inválido sem perder nenhum registro
* [ ] `make conferir e=6` termina com **✅ Etapa 6 conferida**

---

# ➡️ Continue em [trilha/07_testes/README.md](../07_testes/README.md)
