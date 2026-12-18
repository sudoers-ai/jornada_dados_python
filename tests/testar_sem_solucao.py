# -*- coding: utf-8 -*-
"""
Prova publica (roda nos servidores gratuitos do GitHub): confere que, num
checkout limpo (sem nenhuma resposta escrita nos arquivos de pipeline/), todas
as etapas da trilha REPROVAM. E a garantia de que o repositorio publico nao
traz gabarito vazado.

    make testar-sem-solucao   (etapas reprovam + chamados reprovam + testar-docs)

Nao imprime nenhum numero nem resposta: so o nome da etapa e reprovado/ok.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import V, R, F              # noqa: E402
from liga import etapas                     # noqa: E402
from liga.trilha import conferiu, CURTO     # noqa: E402


def main():
    vazaram = []
    for n, *_ in etapas.ETAPAS:
        if conferiu(n):
            vazaram.append(n)
            print("  %s❌%s etapa %d (%s) passou SEM resposta" % (R, F, n, CURTO.get(n, "")))
        else:
            print("  %s✅%s etapa %d reprova sem resposta" % (V, F, n))
    print()
    if vazaram:
        print("%s❌ %d etapa(s) passaram sem resposta (gabarito vazado?).%s" % (R, len(vazaram), F))
        return 1
    print("%s✅ todas as etapas reprovam sem resposta.%s" % (V, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
