# -*- coding: utf-8 -*-
"""Conexao com o banco da Liga e cores do terminal."""
import os
import time

import psycopg2

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

_CFG = dict(host=os.getenv("PGHOST", "postgres"), dbname=os.getenv("PGDATABASE", "liga_sudoers"),
            user=os.getenv("PGUSER", "sudoers"), password=os.getenv("PGPASSWORD", "password"))


def conexao():
    con = psycopg2.connect(**_CFG)
    con.autocommit = True
    return con


def valor(consulta, parametros=None):
    """Roda um SELECT que devolve UM valor (ou None)."""
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta, parametros)
        linha = cur.fetchone()
        return linha[0] if linha else None
    finally:
        con.close()


def existe_tabela(nome):
    return bool(valor("SELECT to_regclass(%s) IS NOT NULL", (nome,)))


class ErroNoBanco(Exception):
    """O banco recusou o comando."""


def executar(comandos, parametros=None, mostrar=False):
    inicio = time.time()
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("SET client_min_messages = warning")
        cur.execute(comandos, parametros)
    except psycopg2.Error as e:
        msg = str(e).strip().splitlines()[0]
        print("%s❌ O banco recusou o comando:%s %s" % (R, F, msg))
        raise ErroNoBanco(msg) from None
    finally:
        con.close()
    if mostrar:
        print("%s✅ Pronto%s %s(%.1fs)%s" % (V, F, C, time.time() - inicio, F))
