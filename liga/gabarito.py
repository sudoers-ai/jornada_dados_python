# -*- coding: utf-8 -*-
"""
Aplica a RESPOSTA de uma etapa (o gabarito), ou devolve o seu arquivo ao ponto
de partida:

    make gabarito e=4      copia a resposta pronta para o seu arquivo e confere
    make refazer e=4       devolve o seu arquivo da etapa 4 ao ponto de partida

Os gabaritos da trilha ficam em gabarito/; os pontos de partida, em partida/.
"""
import os
import shutil
import sys

from liga.banco import RAIZ, V, R, C, F
from liga import etapas

GAB = os.path.join(RAIZ, "gabarito")
PARTIDA = os.path.join(RAIZ, "partida")


def _valida(e):
    try:
        n = int(e)
        assert etapas.etapa(n) is not None
        return n
    except (ValueError, AssertionError):
        print("uso: make gabarito e=<numero da etapa, de 1 a 9>")
        return None


def aplicar(n):
    alvo = etapas.arquivo(n)
    origem = os.path.join(GAB, os.path.basename(alvo))
    if not os.path.isfile(origem):
        print("%s❌ sem gabarito para a etapa %d (%s)%s" % (R, n, origem, F))
        return 1
    shutil.copyfile(origem, os.path.join(RAIZ, alvo))
    print("%s✅ gabarito da etapa %d aplicado%s em %s" % (V, n, F, alvo))
    from liga.trilha import conferir
    return conferir(str(n))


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
    if argv and argv[0] == "--refazer":
        n = _valida(argv[1] if len(argv) > 1 else "")
        return 1 if n is None else refazer(n)
    n = _valida(argv[0] if argv else "")
    return 1 if n is None else aplicar(n)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
