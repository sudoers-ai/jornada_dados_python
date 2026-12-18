# -*- coding: utf-8 -*-
"""p3: a validacao do colega descarta os pedidos de preco invalido sem quarentena."""
import csv
import os

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa
from pipeline.comum import PEDIDOS_CSV, UFS_VALIDAS, PAGAMENTOS_VALIDOS


def _ids():
    """(validos, invalidos) por id, recomputando as regras sobre os dados gerados."""
    validos, invalidos = set(), set()
    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
        for linha in csv.DictReader(f):
            idp = int(linha["id_pedido"])
            ok = (int(linha["quantidade"]) > 0 and float(linha["preco_unitario"]) > 0
                  and linha["uf"] in UFS_VALIDAS and linha["forma_pagamento"] in PAGAMENTOS_VALIDOS)
            (validos if ok else invalidos).add(idp)
    return validos, invalidos


def abrir():
    if not os.path.isfile(PEDIDOS_CSV):
        raise Recusa("os dados ainda nao foram gerados. Rode: make carregar")
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
        cur.execute("DROP TABLE IF EXISTS chamados.validos")
        cur.execute("DROP TABLE IF EXISTS chamados.quarentena")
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
    if not existe_tabela("chamados.validos") or not existe_tabela("chamados.quarentena"):
        r.append((False, "faltam chamados.validos/quarentena: rode o script (make rodar f=chamados/p3.py)"))
        return r
    validos_esp, invalidos_esp = _ids()
    total = len(validos_esp) + len(invalidos_esp)

    n_val = valor("SELECT count(*) FROM chamados.validos")
    n_qua = valor("SELECT count(*) FROM chamados.quarentena")
    ids_qua = set(x for (x,) in _todas("SELECT id_pedido FROM chamados.quarentena"))
    val_na_qua = len(ids_qua & invalidos_esp)
    sem_motivo = valor("SELECT count(*) FROM chamados.quarentena WHERE motivo IS NULL OR motivo = ''")
    motivos = valor("SELECT count(DISTINCT motivo) FROM chamados.quarentena")

    r.append((n_val == len(validos_esp), "pedidos validos: %s (esperado %d)" % (n_val, len(validos_esp))))
    r.append(((n_val or 0) + (n_qua or 0) == total,
              "validos + quarentena: %s (tem de dar %d, o total do dia)" % ((n_val or 0) + (n_qua or 0), total)))
    r.append((ids_qua == invalidos_esp,
              "a quarentena tem exatamente os %d pedidos invalidos (uf inexistente ou preco zerado)" % len(invalidos_esp)))
    r.append((sem_motivo == 0 and (motivos or 0) >= 2,
              "cada pedido na quarentena tem motivo, e ha ao menos 2 motivos distintos (visto: %s)" % motivos))
    return r


def _todas(consulta):
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta)
        return cur.fetchall()
    finally:
        con.close()
