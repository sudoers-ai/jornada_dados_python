# -*- coding: utf-8 -*-
"""
(manutencao) Aplica o gabarito de cada etapa, em ordem, e confere que passa.

    make testar-trilha

Guarda os arquivos do aluno antes e os devolve no fim, entao o repositorio
continua com os pontos de partida depois do teste. Falha se alguma etapa nao
conferir com o gabarito aplicado.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import etapas, gabarito          # noqa: E402
from liga.trilha import conferir           # noqa: E402

backup = {}
for n, *_ in etapas.ETAPAS:
    alvo = etapas.arquivo(n)
    with open(os.path.join(RAIZ, alvo), encoding="utf-8") as f:
        backup[alvo] = f.read()

erros = 0
try:
    print("== etapa 0 (ambiente) ==")
    if conferir("0") != 0:
        erros += 1
    for n, *_ in etapas.ETAPAS:
        print("== etapa %d: aplicando o gabarito ==" % n)
        if gabarito.aplicar(n) != 0:
            erros += 1
finally:
    for alvo, conteudo in backup.items():
        with open(os.path.join(RAIZ, alvo), "w", encoding="utf-8") as f:
            f.write(conteudo)
    print("(arquivos do aluno devolvidos ao ponto de partida)")

print()
if erros:
    print("\033[91m❌ %d etapa(s) nao passaram com o gabarito.\033[0m" % erros)
    sys.exit(1)
print("\033[92m✅ Trilha inteira conferida com o gabarito.\033[0m")
sys.exit(0)
