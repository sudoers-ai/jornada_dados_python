# 🪟 Preparando o Windows

> ⬅️ [README principal](../README.md)

Este repositório roda em Linux. No Windows, isso se resolve com o **WSL2**: um Linux de verdade
rodando dentro do Windows, mantido pela Microsoft. Você prepara uma vez e usa na disciplina inteira.

São quatro passos, cerca de 20 minutos (a maior parte é download).

| Passo | O que instala | Onde |
|---|---|---|
| 1 | WSL2 com Ubuntu | PowerShell |
| 2 | Docker Desktop, ligado ao WSL | Windows |
| 3 | `make` e `git` | terminal do Ubuntu |
| 4 | O repositório | terminal do Ubuntu |

> ⚠️ **A regra que evita quase todos os problemas:** depois do passo 1, **todos os comandos da
> trilha são digitados no terminal do Ubuntu**, nunca no PowerShell. O PowerShell não tem `make`.

---

## Passo 1 — Instalar o WSL2 com Ubuntu

Abra o **PowerShell como administrador** (botão direito no menu Iniciar → *Terminal (Admin)*) e rode:

```powershell
wsl --install
```

**Reinicie o computador.** Depois, o Ubuntu abre sozinho e pede para criar um **usuário e uma senha**
do Linux (anote a senha; ao digitá-la nada aparece na tela, é normal).

Confira, no PowerShell, que aparece o Ubuntu com **VERSION 2**:

```powershell
wsl -l -v
```

> Se aparecer `VERSION 1`, rode `wsl --set-version Ubuntu 2`. Se não houver distribuição, rode
> `wsl --install -d Ubuntu`.

Daqui em diante, **abra o terminal do Ubuntu**: menu Iniciar → digite **Ubuntu** → Enter.

---

## Passo 2 — Instalar o Docker Desktop

1. Baixe e instale o **Docker Desktop para Windows**: https://www.docker.com/products/docker-desktop
2. Abra o Docker Desktop e espere o ícone da baleia parar de se mexer.
3. Em **Settings → General**, confirme **Use the WSL 2 based engine**.
4. Em **Settings → Resources → WSL Integration**, ligue a chave do **Ubuntu** e clique **Apply & restart**.

Confira, **no terminal do Ubuntu**:

```bash
docker --version
docker compose version
```

> O Docker Desktop precisa estar **aberto** sempre que você for trabalhar. Se aparecer
> `Cannot connect to the Docker daemon`, é porque ele está fechado.

---

## Passo 3 — Instalar o `make` e o `git`

No terminal do Ubuntu:

```bash
sudo apt update && sudo apt install -y make git
make --version
```

---

## Passo 4 — Baixar o repositório

No terminal do Ubuntu (não na pasta do Windows: use a pasta do próprio Linux, `~/jornada`), uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_python.git
cd jornada_dados_python
make verificar
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Deu tudo ✅? Volte ao [README principal](../README.md) e rode `make subir`. O JupyterLab você abre
no navegador do **próprio Windows**, no endereço que o `make subir` mostrar.
