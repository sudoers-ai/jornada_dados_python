# -*- coding: utf-8 -*-
"""j1: o script do colega quebra na primeira linha defeituosa do arquivo do parceiro."""
import csv

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa
from pipeline.comum import VENDAS_CSV


def _esperado():
    qtd_boas = qtd_ruins = 0
    faturamento = 0.0
    with open(VENDAS_CSV, encoding="utf-8", newline="") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            try:
                if None in linha or any(linha.get(c) in (None, "") for c in leitor.fieldnames):
                    raise ValueError
                faturamento += float(linha["valor"])
                qtd_boas += 1
            except (ValueError, TypeError):
                qtd_ruins += 1
    return qtd_boas, qtd_ruins, round(faturamento, 2)


def abrir():
    import os
    if not os.path.isfile(VENDAS_CSV):
        raise Recusa("os dados ainda nao foram gerados. Rode: make carregar")
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
        cur.execute("DROP TABLE IF EXISTS chamados.vendas_resumo")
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
    if not existe_tabela("chamados.vendas_resumo"):
        r.append((False, "ainda nao existe chamados.vendas_resumo: rode o script (make rodar f=chamados/j1.py)"))
        return r
    boas = valor("SELECT qtd_boas FROM chamados.vendas_resumo")
    ruins = valor("SELECT qtd_ruins FROM chamados.vendas_resumo")
    fat = valor("SELECT faturamento FROM chamados.vendas_resumo")
    eb, er, ef = _esperado()
    r.append((boas == eb, "linhas boas: %s (esperado %d)" % (boas, eb)))
    r.append((ruins == er, "linhas defeituosas separadas: %s (esperado %d)" % (ruins, er)))
    r.append((fat is not None and round(float(fat), 2) == ef,
              "faturamento das linhas boas: %s (esperado %.2f)" % (fat, ef)))
    return r
