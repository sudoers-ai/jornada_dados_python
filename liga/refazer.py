# -*- coding: utf-8 -*-
"""
Devolve o seu arquivo de uma etapa ao ponto de partida:

    make refazer e=4

Os pontos de partida ficam em partida/.
"""
import os
import shutil
import sys

from liga.banco import RAIZ, V, R, F
from liga import etapas

PARTIDA = os.path.join(RAIZ, "partida")


def _valida(e):
    try:
        n = int(e)
        assert etapas.etapa(n) is not None
        return n
    except (ValueError, AssertionError):
        print("uso: make refazer e=<numero da etapa, de 1 a 9>")
        return None


def refazer(n):
    alvo = etapas.arquivo(n)
    origem = os.path.join(PARTIDA, alvo.replace("/", "__"))
    if not os.path.isfile(origem):
        print("%s❌ sem ponto de partida para a etapa %d%s" % (R, n, F))
        return 1
    shutil.copyfile(origem, os.path.join(RAIZ, alvo))
    print("%s✅ etapa %d devolvida ao ponto de partida%s (%s)" % (V, n, F, alvo))
    return 0


def main(argv):
    n = _valida(argv[0] if argv else "")
    return 1 if n is None else refazer(n)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
