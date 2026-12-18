# -*- coding: utf-8 -*-
"""
O script do colega. Consolida o total de pedidos e de valor por UF a partir de
chamados.eventos. Problema: le os 3 mil eventos de uma vez (fetchall) e guarda
tudo na memoria antes de somar. Na maquina nova, isso estoura.

Rode com: make rodar f=chamados/s1.py
"""
from collections import defaultdict

from liga.banco import conexao


def main():
    con = conexao()
    cur = con.cursor()
    cur.execute("DROP TABLE IF EXISTS chamados.consolidado")
    cur.execute("DROP TABLE IF EXISTS chamados.lotes")
    cur.execute("CREATE TABLE chamados.consolidado (uf text, pedidos int, valor numeric)")
    cur.execute("CREATE TABLE chamados.lotes (lote int, linhas int)")

    cur.execute("SELECT uf, valor FROM chamados.eventos ORDER BY id")
    linhas = cur.fetchall()             # BUG: carrega os 3 mil eventos de uma vez

    pedidos = defaultdict(int)
    valor = defaultdict(float)
    for uf, v in linhas:
        pedidos[uf] += 1
        valor[uf] += float(v)
    cur.execute("INSERT INTO chamados.lotes VALUES (%s, %s)", (1, len(linhas)))

    for uf in pedidos:
        cur.execute("INSERT INTO chamados.consolidado VALUES (%s, %s, %s)",
                    (uf, pedidos[uf], round(valor[uf], 2)))
    con.close()
    print("consolidado por UF:", dict(pedidos))


if __name__ == "__main__":
    main()
