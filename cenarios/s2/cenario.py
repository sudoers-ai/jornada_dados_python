# -*- coding: utf-8 -*-
"""s2: a carga do colega nao e idempotente e copia os mil pedidos a cada rodada."""
import csv

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa
from pipeline.comum import PEDIDOS_CSV


def _origem():
    linhas = []
    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
        for p in csv.DictReader(f):
            linhas.append((int(p["id_pedido"]), p["uf"]))
    return linhas


def abrir():
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
        cur.execute("DROP TABLE IF EXISTS chamados.origem")
        cur.execute("DROP TABLE IF EXISTS chamados.destino")
        cur.execute("DROP TABLE IF EXISTS chamados.carga_log")
        cur.execute("CREATE TABLE chamados.origem (id_pedido int PRIMARY KEY, uf text)")
        cur.executemany("INSERT INTO chamados.origem VALUES (%s, %s)", _origem())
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
    if not existe_tabela("chamados.origem"):
        raise Recusa("o chamado nao foi aberto direito. Abra com: make cenario c=s2")
    if not existe_tabela("chamados.destino") or not existe_tabela("chamados.carga_log"):
        r.append((False, "faltam chamados.destino/carga_log: rode o script (make rodar f=chamados/s2.py)"))
        return r
    esperado = valor("SELECT count(*) FROM chamados.origem")
    n_dest = valor("SELECT count(*) FROM chamados.destino")
    distintos = valor("SELECT count(DISTINCT id_pedido) FROM chamados.destino")
    rodadas = valor("SELECT count(DISTINCT rodada) FROM chamados.carga_log")
    rodada2 = valor("SELECT linhas_gravadas FROM chamados.carga_log WHERE rodada = 2")

    r.append((n_dest == esperado and distintos == esperado,
              "destino tem os %d pedidos, sem repetir (linhas: %s, distintos: %s)" % (esperado, n_dest, distintos)))
    r.append(((rodadas or 0) >= 2, "a carga foi registrada nas duas rodadas (rodadas: %s)" % rodadas))
    r.append((rodada2 == 0, "a 2a rodada gravou 0 linhas (idempotente): gravou %s" % rodada2))
    return r
