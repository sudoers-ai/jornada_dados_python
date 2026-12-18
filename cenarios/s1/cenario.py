# -*- coding: utf-8 -*-
"""s1: 3 mil eventos; o colega carrega tudo de uma vez e estoura a memoria."""
import random

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa

SEMENTE = 1234
N_EVENTOS = 3000
TETO_LOTE = 500
UFS = ["SP", "RJ", "MG", "RS", "PR", "BA", "SC", "PE", "CE", "GO"]
PRECOS = [19.90, 29.90, 49.90, 79.90, 99.90, 149.90]


def _eventos():
    rnd = random.Random(SEMENTE)
    return [(i, rnd.choice(UFS), rnd.choice(PRECOS)) for i in range(1, N_EVENTOS + 1)]


def abrir():
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
        cur.execute("DROP TABLE IF EXISTS chamados.eventos")
        cur.execute("DROP TABLE IF EXISTS chamados.consolidado")
        cur.execute("DROP TABLE IF EXISTS chamados.lotes")
        cur.execute("CREATE TABLE chamados.eventos (id int PRIMARY KEY, uf text, valor numeric)")
        cur.executemany("INSERT INTO chamados.eventos VALUES (%s, %s, %s)", _eventos())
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
    if not existe_tabela("chamados.eventos"):
        raise Recusa("o chamado nao foi aberto direito. Abra com: make cenario c=s1")
    if not existe_tabela("chamados.consolidado") or not existe_tabela("chamados.lotes"):
        r.append((False, "faltam chamados.consolidado/lotes: rode o script (make rodar f=chamados/s1.py)"))
        return r

    esperado = dict((uf, (ped, round(float(v), 2))) for uf, ped, v in
                    _agregar("SELECT uf, count(*), sum(valor) FROM chamados.eventos GROUP BY uf"))
    obtido = dict((uf, (ped, round(float(v), 2))) for uf, ped, v in
                  _agregar("SELECT uf, pedidos, valor FROM chamados.consolidado"))

    soma_lotes = valor("SELECT COALESCE(sum(linhas), 0) FROM chamados.lotes")
    maior_lote = valor("SELECT COALESCE(max(linhas), 0) FROM chamados.lotes")
    n_lotes = valor("SELECT count(*) FROM chamados.lotes")

    r.append((obtido == esperado, "consolidado por UF bate com os %d eventos (UFs: %d/%d)"
              % (N_EVENTOS, len(obtido), len(esperado))))
    r.append((soma_lotes == N_EVENTOS, "os lotes cobrem todos os eventos: %s de %d linhas" % (soma_lotes, N_EVENTOS)))
    r.append((0 < (maior_lote or 0) <= TETO_LOTE,
              "nenhum lote passou de %d linhas (maior lote: %s, em %s lote(s))" % (TETO_LOTE, maior_lote, n_lotes)))
    return r


def _agregar(consulta):
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta)
        return cur.fetchall()
    finally:
        con.close()
