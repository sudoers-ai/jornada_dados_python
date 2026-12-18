# -*- coding: utf-8 -*-
"""j3: o faturamento do colega soma todos os pedidos, inclusive os invalidos."""
import csv
import os

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa
from pipeline.comum import PEDIDOS_CSV, INTEIROS, REAIS, UFS_VALIDAS, PAGAMENTOS_VALIDOS, CAMPOS


def _esperado():
    qtd = 0
    faturamento = 0.0
    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
        for linha in csv.DictReader(f):
            p = dict(linha)
            for c in INTEIROS:
                p[c] = int(p[c])
            for c in REAIS:
                p[c] = float(p[c])
            if (p["quantidade"] > 0 and p["preco_unitario"] > 0
                    and p["uf"] in UFS_VALIDAS and p["forma_pagamento"] in PAGAMENTOS_VALIDOS
                    and all(p.get(c) not in (None, "") for c in CAMPOS)):
                qtd += 1
                faturamento += p["quantidade"] * p["preco_unitario"]
    return qtd, round(faturamento, 2)


def abrir():
    if not os.path.isfile(PEDIDOS_CSV):
        raise Recusa("os dados ainda nao foram gerados. Rode: make carregar")
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
        cur.execute("DROP TABLE IF EXISTS chamados.faturamento")
    finally:
        con.close()


def desfazer():
    con = conexao()
    try:
        con.cursor().execute("DROP SCHEMA IF EXISTS chamados CASCADE")
    finally:
        con.close()


def conferir(aberto_em):
    r = []
    if not existe_tabela("chamados.faturamento"):
        r.append((False, "ainda nao existe chamados.faturamento: rode o script (make rodar f=chamados/j3.py)"))
        return r
    qtd = valor("SELECT qtd_validos FROM chamados.faturamento")
    val = valor("SELECT valor FROM chamados.faturamento")
    eq, ev = _esperado()
    r.append((qtd == eq, "pedidos validos contados: %s (esperado %d)" % (qtd, eq)))
    r.append((val is not None and round(float(val), 2) == ev,
              "faturamento so dos validos: %s (esperado %.2f)" % (val, ev)))
    return r
