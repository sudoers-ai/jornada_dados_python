# -*- coding: utf-8 -*-
"""p2: o colega grava o token da API no diario de execucao (chamados.diario)."""
import csv
import os
import urllib.request

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa
from pipeline.comum import PEDIDOS_CSV


def _api():
    return os.getenv("LIGA_API_URL", "http://api:8000")


def _token():
    return os.getenv("LIGA_API_TOKEN", "liga-sudoers-2026")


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
        cur.execute("DROP TABLE IF EXISTS chamados.diario")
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
    if not existe_tabela("chamados.coleta") or not existe_tabela("chamados.diario"):
        r.append((False, "faltam as tabelas chamados.coleta/diario: rode o script (make rodar f=chamados/p2.py)"))
        return r
    total = valor("SELECT total FROM chamados.coleta")
    esperado = _total_esperado()
    linhas_diario = valor("SELECT count(*) FROM chamados.diario")
    com_token = valor("SELECT count(*) FROM chamados.diario WHERE linha LIKE %s", ("%" + _token() + "%",))
    r.append((total == esperado, "total de pedidos registrado: %s (esperado %d)" % (total, esperado)))
    r.append((linhas_diario and linhas_diario > 0, "o diario continua registrando a execucao: %s linha(s)" % linhas_diario))
    r.append((com_token == 0, "linhas do diario com o token: %s (tem de ser 0)" % com_token))
    return r
