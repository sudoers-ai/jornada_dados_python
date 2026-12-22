# -*- coding: utf-8 -*-
"""
(manutencao) Confere a documentacao SEM banco e SEM Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo citado nos .md existe;
  2. todo `make <alvo>` citado existe no Makefile;
  3. todo `e=N` citado em make conferir/refazer e uma etapa (0 a 9),
     e todo `c=<chamado>` e um chamado que existe;
  4. cada etapa da trilha (trilha/NN_*/README.md) cita o seu `make conferir e=N`
     e tem uma secao "Sua vez".
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "dados", "chamados", "__pycache__", ".ipynb_checkpoints", "partida"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def mds():
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(".md"):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


_MK = ler("Makefile") + ("\n" + ler("liga.mk") if os.path.isfile(os.path.join(RAIZ, "liga.mk")) else "")
ALVOS_MAKE = set(re.findall(r"^([a-zA-Z0-9_-]+):", _MK, re.M))
ETAPAS_VALIDAS = {str(n) for n in range(0, 10)} | {"N", "<numero da etapa>"}
CHAMADOS = sorted(d for d in os.listdir(os.path.join(RAIZ, "cenarios"))
                  if os.path.isdir(os.path.join(RAIZ, "cenarios", d)))
CHAMADOS_VALIDOS = set(CHAMADOS) | {"j1", "0", "jN"}

n_links = n_make = 0

# 1. links
for arq in mds():
    texto = ler(arq)
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        if not caminho:
            continue
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. comandos make
for arq in mds():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", ler(arq)):
        if alvo in ("command", "git", "install"):
            continue
        n_make += 1
        if alvo not in ALVOS_MAKE:
            erros.append("%s: `make %s` nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\S+)", resto):
            if e not in ETAPAS_VALIDAS:
                erros.append("%s: `make %s e=%s`: a trilha vai da etapa 0 a 9" % (arq, alvo, e))
        for c in re.findall(r"\bc=([a-z0-9]+)", resto):
            if c not in CHAMADOS_VALIDOS:
                erros.append("%s: `make %s c=%s`: chamado desconhecido" % (arq, alvo, c))

# 4. cada etapa da trilha
n_etapas = 0
for pasta in sorted(os.listdir(os.path.join(RAIZ, "trilha"))):
    m = re.match(r"(\d\d)_", pasta)
    readme = os.path.join("trilha", pasta, "README.md")
    if not m or not os.path.isfile(os.path.join(RAIZ, readme)):
        continue
    n_etapas += 1
    numero = str(int(m.group(1)))
    texto = ler(readme)
    if ("make conferir e=%s" % numero) not in texto:
        erros.append("%s: nao cita 'make conferir e=%s'" % (readme, numero))
    if "Sua vez" not in texto:
        erros.append("%s: nao tem a secao 'Sua vez'" % readme)

# a resposta da trilha nao fica no repositorio publico: nem alvo make, nem
# arquivo, nem a oferta dela nos textos
_ALVO = "gabarito"
if re.search(r"^%s[\w-]*:" % _ALVO, open(os.path.join(RAIZ, "Makefile"), encoding="utf-8").read(), re.M):
    erros.append("Makefile: o alvo %s* nao volta ao repositorio publico" % _ALVO)
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "carga", "tests")]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_pasta, _n), RAIZ).replace(os.sep, "/")
        if _rel.startswith(_ALVO + "/") or _n.startswith(_ALVO):
            erros.append("%s: a resposta da trilha nao fica no repositorio publico" % _rel)
        elif _n.endswith((".md", ".py", ".sh", ".txt", ".ipynb")):
            with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
                if "make " + _ALVO in _fh.read():
                    erros.append("%s: oferece make %s" % (_rel, _ALVO))

# a secao de ajuda que o «Travou?» manda ler tem de existir no curso
_titulos, _citadas = set(), []
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "tests")]
    for _n in _nomes:
        if not _n.endswith((".md", ".py")):
            continue
        with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos |= {re.sub(r"^#{1,6}\s+\W*", "", l).strip()
                         for l in _txt.splitlines() if re.match(r"#{1,6}\s", l)}
        _citadas += [(os.path.relpath(os.path.join(_pasta, _n), RAIZ), c)
                     for c in re.findall(r"Leia o «([^»]+)» d[oa] ", _txt)]
for _arq, _nome in _citadas:
    if _nome not in _titulos:
        erros.append("%s: manda ler «%s», que nao e titulo de secao do curso" % (_arq, _nome))

print("links: %d   comandos make: %d   etapas da trilha: %d" % (n_links, n_make, n_etapas))
if erros:
    print("%s%d problema(s):%s" % (R, len(erros), F))
    for e in erros:
        print("  - " + e)
    sys.exit(1)
print("%s✅ documentacao conferida.%s" % (V, F))
sys.exit(0)
