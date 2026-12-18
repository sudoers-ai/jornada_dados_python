# -*- coding: utf-8 -*-
"""
O relatorio diario de faturamento. Grava em chamados.faturamento o total do
dia. Problema: soma TODOS os pedidos, inclusive os invalidos (UF que nao
existe, preco zerado...).

Rode com: make rodar f=chamados/j3.py
"""
import csv

from liga.banco import conexao
from pipeline.comum import PEDIDOS_CSV


def main():
    qtd = 0
    faturamento = 0.0
    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
        for linha in csv.DictReader(f):
            quantidade = int(linha["quantidade"])
            preco = float(linha["preco_unitario"])
            qtd += 1
            faturamento += quantidade * preco

    con = conexao()
    cur = con.cursor()
    cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
    cur.execute("DROP TABLE IF EXISTS chamados.faturamento")
    cur.execute("CREATE TABLE chamados.faturamento (qtd_validos int, valor numeric)")
    cur.execute("INSERT INTO chamados.faturamento VALUES (%s, %s)", (qtd, round(faturamento, 2)))
    con.close()
    print("pedidos:", qtd, "| faturamento:", round(faturamento, 2))


if __name__ == "__main__":
    main()
