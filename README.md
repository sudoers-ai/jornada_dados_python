# 🐍 Liga Sudoers — Python para Engenharia de Dados

> 🗺️ **Na Jornada, este curso é «O carregamento que recomeça do zero».** Você escreve o pipeline de dados que não quebra: lê o formato defeituoso, trata a falha e roda de novo sem estragar nada.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_python) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. Um script herdado carrega os pedidos da Liga. Quando falha no
> meio, alguém apaga tudo e roda de novo. Nesta disciplina você transforma esse script num
> **pipeline confiável**: lido, testado, validado e seguro para rodar de novo.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só precisa de Docker e
> `make`. **Nada acessa a internet durante a trilha** — até a API da Liga é um serviço local.

---

## 🎯 O que você vai aprender

Não é "a sintaxe do Python" (embora as duas primeiras etapas sejam uma base guiada para quem
nunca programou). É **como se escreve um pipeline de dados que não quebra**: separar
responsabilidades, ler formatos defeituosos, consumir uma API paginada e instável, tirar a senha
do código, validar o dado, testar de verdade e gravar de um jeito que rodar de novo não estrague
nada.

| Conceito | A pergunta que ele responde |
|---|---|
| **Funções e módulos** | "Como quebro um bloco só em partes que rodam sozinhas?" |
| **Formatos com defeito** | "O que faço com as linhas tortas do arquivo?" |
| **Paginação e autenticação** | "Como trago tudo da API sem perder nem repetir?" |
| **Configuração e segredos** | "Onde fica a senha, se não no código?" |
| **Validação e quarentena** | "Onde param os registros inválidos?" |
| **Testes** | "Como sei que o meu código pega o defeito?" |
| **Idempotência** | "Posso rodar de novo sem medo?" |

---

## 🧭 Como a disciplina funciona

```
  VOCÊ CONSTRÓI            O REPOSITÓRIO CONFERE              VOCÊ SEGUE
┌─────────────────┐     ┌───────────────────────────┐     ┌──────────────────────┐
│ código Python   │     │ make conferir e=N         │     │ make status          │
│ em pipeline/    │ ──► │                           │ ──► │  onde parei?         │
│ (uma etapa      │     │ ✅ bate com a referência  │     │                      │
│  por vez)       │     │ ❌ diz o número que falta │     │                      │
└─────────────────┘     └───────────────────────────┘     └──────────────────────┘
```

1. **Cada etapa tem um roteiro** (um README em `trilha/`) e um arquivo em `pipeline/` com um
   `# ✍️ Sua vez` para você completar.
2. **Toda etapa termina com uma prova.** O `make conferir e=N` **roda o seu código** e compara o
   resultado com os números de referência. Como os dados são gerados com **semente fixa**, o número
   é o mesmo em qualquer máquina.
3. **Dois comandos dizem onde você está.** `make status` mostra o placar; `make conferir e=N`
   confere a etapa `N`, item por item.
4. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Deu errado?» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

   `make refazer e=N` devolve o arquivo ao ponto de partida.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`** — todos os comandos da trilha começam com ele
* [ ] ~3 GB de RAM livres e ~4 GB de disco
* [ ] Um navegador (o JupyterLab abre nele, para editar os arquivos e abrir um terminal)

> **Você não precisa instalar Python, pandas nem PostgreSQL.** Tudo roda dentro de containers.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)**. Ele instala o WSL2, o Docker
Desktop e o `make`, uma vez só. No Windows, **todos os comandos da trilha são digitados no terminal
do Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`: `sudo apt install make` (Ubuntu/Debian), `sudo dnf install make`
(Fedora) ou `xcode-select --install` (Mac).

---

## 📦 Instalar

Você vai precisar do Docker aberto. Só isso.

1. `make instalar` — baixa as ferramentas prontas da Jornada (só na primeira vez; depois
   ficam guardadas no seu computador).
2. `make subir` — liga tudo e deixa o ambiente pronto com os dados da Liga.

Pronto. Comece pela primeira pasta da trilha.

> Dica: se um dia aparecer "há versão nova", é porque a Jornada melhorou as ferramentas.
> Enquanto você estiver no meio de um desafio, nada muda. Quando quiser atualizar, feche os
> desafios abertos e rode `make atualizar`.

---

## ▶️ Começando em 5 minutos

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_python.git
cd jornada_dados_python
make verificar   # confere Docker, portas e memória
make instalar    # baixa as imagens da Jornada (só na primeira vez)
make subir       # sobe o banco, a API da Liga e o Python, e gera os dados
make status      # onde eu parei?
make conferir e=0  # o ambiente está pronto?
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

O `make instalar` baixa as imagens da família da Jornada na primeira vez (alguns minutos;
depois ficam guardadas no seu computador). O `make subir` liga tudo e **gera os dados da Liga**. No fim, ele mostra o endereço do JupyterLab (por padrão http://localhost:9302), onde você
edita os arquivos e abre um terminal. Nas próximas vezes `make subir` é rápido e **não apaga o seu
trabalho**.

---

## 🗺️ A trilha

Nove etapas. Leia o roteiro, complete o arquivo em `pipeline/`, confira. As duas primeiras são uma
**base guiada** (extra, não contam na nota); as outras sete **contam**.

| # | Etapa | Você constrói | A prova |
|---|---|---|---|
| 1 | [Ler o script herdado](./trilha/01_ler_o_script_herdado/README.md) _(extra)_ | funções com tipos | `make conferir e=1` |
| 2 | [Módulos e projeto](./trilha/02_modulos_e_projeto/README.md) _(extra)_ | ler, transformar, gravar | `make conferir e=2` |
| 3 | [CSV, JSON e Parquet](./trilha/03_csv_json_parquet/README.md) | leitura de formatos com defeito | `make conferir e=3` |
| 4 | [A API da Liga](./trilha/04_a_api_da_liga/README.md) | busca paginada e autenticada | `make conferir e=4` |
| 5 | [Exceções e configuração](./trilha/05_excecoes_e_configuracao/README.md) | erros tratados, token fora do código | `make conferir e=5` |
| 6 | [Validação](./trilha/06_validacao/README.md) | esquema, tipo e domínio, com quarentena | `make conferir e=6` |
| 7 | [Testes](./trilha/07_testes/README.md) | pytest que pega o defeito | `make conferir e=7` |
| 8 | [Logs, retries e idempotência](./trilha/08_logs_retries_idempotencia/README.md) | carga que roda de novo | `make conferir e=8` |
| 9 | [O pipeline entregue](./trilha/09_o_pipeline_entregue/README.md) | o pipeline completo | `make conferir e=9` |

---

## 🚨 Os chamados do dia a dia

Terminou a trilha? Comece os chamados: alguém relata um problema, sem dizer a causa, e você resolve.

```bash
make cenarios        # a lista dos chamados
make cenario c=j1    # abre o chamado j1
make conferir c=j1   # resolveu?
```

São 9 chamados: 3 do Júnior (`j1` a `j3`), 3 do Pleno (`p1` a `p3`) e 3 do Sênior (`s1` a `s3`).
O Júnior pede diagnóstico simples; o Pleno, diagnóstico; o Sênior, uma decisão com trade-off. Detalhes em
[`cenarios/README.md`](./cenarios/README.md).

---

<!-- videos:inicio apoio -->
## 📚 Material de apoio

Cortes rápidos sobre linguagens e tipos de dados.

**Linguagens e paradigmas de programação**

- [Evolução das Linguagens de Programação  De Binário a Python](https://www.youtube.com/shorts/KqLuSJtyWAw)
- [Python vs Scala  Qual Linguagem Aprender em 2026](https://www.youtube.com/shorts/3NsRk4yxjJo)

**Tipos de dados**

- [Desvendando os Tipos de Dados  Guia Completo para Iniciantes](https://www.youtube.com/shorts/fAVSGd-krfk)
- [Transformação de Dados  Como Converter Small Int em Int e Vice Versa](https://www.youtube.com/shorts/VahaSybxQcs)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [*Curso Python para Engenheiro de Dados*](https://www.youtube.com/playlist?list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP) que não ficaram em nenhuma etapa da trilha.

**Ambiente e comandos do Python**

- [Python (1.09) - IDE Jupyter](https://www.youtube.com/watch?v=IXY5UTl9W5s)
- [Python (1.10) - Comandos e funções importantes](https://www.youtube.com/watch?v=M9a9kLTjtw4)
- [Python (1.11) - Comandos e funções importantes (parte 2)](https://www.youtube.com/watch?v=ejx9GIEYm7Y)

**Manipulação de strings**

- [Python (1.18) - Manipulação de Strings](https://www.youtube.com/watch?v=mtrfnjeBCoU)
- [Python (1.19) - Manipulação de Strings](https://www.youtube.com/watch?v=aEy_AahvQD0)

**Pandas, partes 3 e 4**

- [Python (1.28) - Introdução, manipulação e visualização de Dados no Pandas - Parte 3](https://www.youtube.com/watch?v=2H38IZA3jd8)
- [Python (1.29) - Introdução, manipulação e visualização de Dados no Pandas - Parte 4](https://www.youtube.com/watch?v=9YFCfzlEEHc)

**Dos dados à informação**

- [Transformando dados em informação](https://medium.com/@aquino.vale/transformando-dados-em-informa%C3%A7%C3%A3o-393c8cb8298d) — artigo

**Comparar textos com Python**

- [Similaridade entre String](https://medium.com/@aquino.vale/similaridade-entre-string-70f8dc2975c6) — artigo
<!-- videos:fim aprofundar -->

---

## 🆘 Ajuda

* **Comandos:** [docs/comandos.md](./docs/comandos.md) — o que cada `make` faz.
* **Deu errado:** [docs/faq.md](./docs/faq.md).
* **Checklist:** [docs/checklist.md](./docs/checklist.md).
* **Juntar tudo para o instrutor:** `make diagnostico`.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_python ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_python` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.
