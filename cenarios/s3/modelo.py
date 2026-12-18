# -*- coding: utf-8 -*-
"""
O script do colega. Publica os pedidos validos dos lotes que chegam. Problema:
publica TODO lote, sem medir a qualidade -- o lote ruim entra junto.

Rode com: make rodar f=chamados/s3.py
"""
from liga.banco import conexao
from pipeline.comum import UFS_VALIDAS


def main():
    con = conexao()
    cur = con.cursor()
    cur.execute("DROP TABLE IF EXISTS chamados.publicado")
    cur.execute("DROP TABLE IF EXISTS chamados.barrados")
    cur.execute("CREATE TABLE chamados.publicado (id_pedido int, uf text)")
    cur.execute("CREATE TABLE chamados.barrados (lote text, taxa numeric)")

    for lote in ("lote_bom", "lote_ruim"):
        cur.execute("SELECT id_pedido, uf FROM chamados.%s ORDER BY id_pedido" % lote)
        for idp, uf in cur.fetchall():
            if uf in UFS_VALIDAS:                 # BUG: so filtra linha a linha, sem portao de lote
                cur.execute("INSERT INTO chamados.publicado VALUES (%s, %s)", (idp, uf))
    con.close()
    print("publicado (sem portao de qualidade)")


if __name__ == "__main__":
    main()
