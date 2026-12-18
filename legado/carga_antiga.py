# -*- coding: utf-8 -*-
"""
O SCRIPT HERDADO. Ninguem sabe direito como funciona: e um bloco so, sem
funcoes, com nomes de uma letra. Quando ele falha no meio, o pessoal apaga o
resultado e roda de novo. Na etapa 1 voce vai reescrever este codigo em
funcoes com tipos, SEM mudar o numero que ele entrega.

NAO edite este arquivo: ele e a sua referencia ("o mesmo resultado do script
original"). Rode com:  make rodar f=legado/carga_antiga.py
"""
import csv
import os

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados", "pedidos.csv")


def rodar():
    t = 0.0
    n = 0
    f = open(A, encoding="utf-8")
    r = csv.reader(f)
    next(r)
    for x in r:
        q = int(x[3])
        p = float(x[4])
        t = t + q * p
        n = n + 1
    f.close()
    return {"qtd_pedidos": n, "faturamento_total": round(t, 2)}


if __name__ == "__main__":
    d = rodar()
    print("pedidos:", d["qtd_pedidos"], "| faturamento: R$", ("%.2f" % d["faturamento_total"]))
