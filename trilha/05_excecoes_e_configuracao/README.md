# 5️⃣ Exceções e configuração

> ⬅️ Anterior: [4. A API da Liga](../04_a_api_da_liga/README.md) · [README principal](../../README.md) · Etapa 5 de 9

| | |
|---|---|
| **Você constrói** | a busca com erros tratados, retentativas e o token fora do código |
| **O arquivo** | [`pipeline/etapa5_config.py`](../../pipeline/etapa5_config.py) |
| **A prova** | `make conferir e=5` |

## 🎯 Por que esta etapa existe

A senha **nunca** pode estar escrita no código nem aparecer no log — qualquer um que leia o
repositório a veria. E a página instável da etapa 4 precisa de **retentativas com espera**,
não de um `print` de erro. Aqui a busca vira robusta: token do ambiente, erros tratados,
logs limpos.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Python (1.24) - Exceções](https://www.youtube.com/watch?v=oDRxmSYw0Zo)
<!-- videos:fim -->

## ✍️ Sua vez

Em `pipeline/etapa5_config.py`, escreva `obter_token` (lê `LIGA_API_TOKEN` do ambiente e
reclama se faltar) e `buscar_pagina`/`buscar_todos` com retentativas e `logging`. O token não
pode estar escrito no arquivo nem sair em nenhum `log`.

## ✅ A prova

No terminal, na pasta do repositório:

```bash
make conferir e=5
```

```text
Conferindo a etapa 5 - Exceções e configuração (trilha/05_excecoes_e_configuracao/README.md)

  ✅ o token não está escrito no código (ele vem de LIGA_API_TOKEN)
  ✅ obter_token() reclama quando a variável de ambiente falta
  ✅ a busca com tratamento traz 1000 pedidos (esperado 1000)
  ✅ o token não aparece nos logs

✅ Etapa 5 conferida. Roteiro seguinte: trilha/06_validacao/README.md
```

A conferência olha o **estado**: ela importa o seu código, roda as suas funções e compara com
os números de referência (fixos, porque os dados têm semente fixa). Saiu `❌`? A linha dele diz o
que está diferente.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

`make refazer e=5` devolve o arquivo ao ponto de partida.

## ✔️ Antes de seguir

* [ ] Sei ler credenciais de variáveis de ambiente, não do código
* [ ] Sei tratar erros e repetir com espera crescente
* [ ] Sei registrar logs sem vazar segredos
* [ ] `make conferir e=5` termina com **✅ Etapa 5 conferida**

---

# ➡️ Continue em [trilha/06_validacao/README.md](../06_validacao/README.md)
