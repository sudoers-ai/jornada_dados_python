# -*- coding: utf-8 -*-
"""
O script do colega. Carrega os pedidos de chamados.origem para chamados.destino
e, para mostrar o problema, roda a carga DUAS vezes, anotando em chamados.carga_log
quantas linhas cada rodada gravou. Problema: a carga nao e idempotente -- a segunda
rodada grava os mil pedidos de novo.

Rode com: make rodar f=chamados/s2.py
"""
from liga.banco import conexao


def carregar(cur):
    """Grava os pedidos da origem no destino. Devolve quantas linhas gravou."""
    cur.execute("SELECT id_pedido, uf FROM chamados.origem ORDER BY id_pedido")
    escritas = 0
    for idp, uf in cur.fetchall():
        cur.execute("INSERT INTO chamados.destino (id_pedido, uf) VALUES (%s, %s)", (idp, uf))
        escritas += cur.rowcount        # BUG: sempre grava tudo (sem chave, sem ON CONFLICT)
    return escritas


def main():
    con = conexao()
    cur = con.cursor()
    cur.execute("DROP TABLE IF EXISTS chamados.destino")
    cur.execute("DROP TABLE IF EXISTS chamados.carga_log")
    cur.execute("CREATE TABLE chamados.destino (id_pedido int, uf text)")
    cur.execute("CREATE TABLE chamados.carga_log (rodada int, linhas_gravadas int)")

    for rodada in (1, 2):
        n = carregar(cur)
        cur.execute("INSERT INTO chamados.carga_log VALUES (%s, %s)", (rodada, n))
        print("rodada %d gravou %d linhas" % (rodada, n))
    con.close()


if __name__ == "__main__":
    main()
