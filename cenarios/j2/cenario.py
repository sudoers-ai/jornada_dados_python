# -*- coding: utf-8 -*-
"""j2: o script do colega busca so a primeira pagina da API e esquece o resto."""
import csv
import os
import urllib.request

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa
from pipeline.comum import PEDIDOS_CSV


def _api():
    return os.getenv("LIGA_API_URL", "http://api:8000")


def _total_esperado():
    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
        return sum(1 for _ in csv.DictReader(f))


def abrir():
    try:
        req = urllib.request.Request(_api() + "/recarregar", method="POST")
        urllib.request.urlopen(req, timeout=5).read()
    except Exception:                       # noqa: BLE001
        raise Recusa("a API da Liga nao respondeu. O ambiente esta no ar? (make subir)")
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
        cur.execute("DROP TABLE IF EXISTS chamados.coleta")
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
    if not existe_tabela("chamados.coleta"):
        r.append((False, "ainda nao existe chamados.coleta: rode o script (make rodar f=chamados/j2.py)"))
        return r
    total = valor("SELECT total FROM chamados.coleta")
    distintos = valor("SELECT distintos FROM chamados.coleta")
    esperado = _total_esperado()
    r.append((total == esperado, "pedidos coletados: %s (esperado %d)" % (total, esperado)))
    r.append((distintos == esperado, "ids distintos: %s (nenhum perdido nem repetido)" % distintos))
    return r
