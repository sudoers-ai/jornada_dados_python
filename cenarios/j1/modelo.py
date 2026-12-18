# -*- coding: utf-8 -*-
"""
O script do estagiario. Ele le as vendas do parceiro e grava um resumo em
chamados.vendas_resumo. Problema: quebra na primeira linha defeituosa.

Rode com: make rodar f=chamados/j1.py
"""
import csv

from liga.banco import conexao
from pipeline.comum import VENDAS_CSV


def main():
    con = conexao()
    cur = con.cursor()
    cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
    cur.execute("DROP TABLE IF EXISTS chamados.vendas_resumo")
    cur.execute("CREATE TABLE chamados.vendas_resumo (qtd_boas int, qtd_ruins int, faturamento numeric)")

    qtd_boas = 0
    qtd_ruins = 0
    faturamento = 0.0
    with open(VENDAS_CSV, encoding="utf-8", newline="") as f:
        for linha in csv.DictReader(f):
            valor = float(linha["valor"])      # quebra quando 'valor' vem vazio ou nao numerico
            faturamento += valor
            qtd_boas += 1

    cur.execute("INSERT INTO chamados.vendas_resumo VALUES (%s, %s, %s)",
                (qtd_boas, qtd_ruins, round(faturamento, 2)))
    con.close()
    print("boas:", qtd_boas, "| ruins:", qtd_ruins, "| faturamento:", round(faturamento, 2))


if __name__ == "__main__":
    main()
