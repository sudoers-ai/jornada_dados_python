# -*- coding: utf-8 -*-
"""
O script do colega. Separa os pedidos em validos e quarentena (com o motivo).
Problema: quando o preco e invalido, ele descarta o pedido com um 'continue' e
esquece de mandar para a quarentena -- esses pedidos somem.

Rode com: make rodar f=chamados/p3.py
"""
import csv

from liga.banco import conexao
from pipeline.comum import PEDIDOS_CSV, UFS_VALIDAS, PAGAMENTOS_VALIDOS


def main():
    con = conexao()
    cur = con.cursor()
    cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
    cur.execute("DROP TABLE IF EXISTS chamados.validos")
    cur.execute("DROP TABLE IF EXISTS chamados.quarentena")
    cur.execute("CREATE TABLE chamados.validos (id_pedido int)")
    cur.execute("CREATE TABLE chamados.quarentena (id_pedido int, motivo text)")

    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
        for linha in csv.DictReader(f):
            idp = int(linha["id_pedido"])
            preco = float(linha["preco_unitario"])
            quantidade = int(linha["quantidade"])

            if linha["uf"] not in UFS_VALIDAS:
                cur.execute("INSERT INTO chamados.quarentena VALUES (%s, %s)", (idp, "uf invalida"))
                continue
            if preco <= 0:
                continue        # BUG: preco invalido descartado SEM ir para a quarentena
            if quantidade <= 0 or linha["forma_pagamento"] not in PAGAMENTOS_VALIDOS:
                cur.execute("INSERT INTO chamados.quarentena VALUES (%s, %s)", (idp, "regra de negocio"))
                continue
            cur.execute("INSERT INTO chamados.validos VALUES (%s)", (idp,))

    con.close()
    print("validacao concluida")


if __name__ == "__main__":
    main()
