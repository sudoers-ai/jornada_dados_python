# -*- coding: utf-8 -*-
"""s3: dois lotes; o colega publica os dois sem portao, e o lote ruim vaza."""
import random

from liga.banco import conexao, existe_tabela, valor
from liga.cenarios import Recusa
from pipeline.comum import UFS_VALIDAS

SEMENTE = 7
UFS = ["SP", "RJ", "MG", "RS", "PR", "BA", "SC", "PE", "CE", "GO"]


def _lote_bom():
    """ids 1..500; 10 invalidos (uf ZZ): taxa 2%."""
    rnd = random.Random(SEMENTE)
    linhas = []
    for i in range(1, 501):
        uf = "ZZ" if i % 50 == 0 else rnd.choice(UFS)
        linhas.append((i, uf))
    return linhas


def _lote_ruim():
    """ids 501..1000; 150 invalidos (uf ZZ): taxa 30%."""
    rnd = random.Random(SEMENTE + 1)
    linhas = []
    for i in range(501, 1001):
        uf = "ZZ" if (i - 500) % 10 in (1, 2, 3) else rnd.choice(UFS)
        linhas.append((i, uf))
    return linhas


def abrir():
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
        for t in ("lote_bom", "lote_ruim", "publicado", "barrados"):
            cur.execute("DROP TABLE IF EXISTS chamados.%s" % t)
        cur.execute("CREATE TABLE chamados.lote_bom (id_pedido int, uf text)")
        cur.execute("CREATE TABLE chamados.lote_ruim (id_pedido int, uf text)")
        cur.executemany("INSERT INTO chamados.lote_bom VALUES (%s, %s)", _lote_bom())
        cur.executemany("INSERT INTO chamados.lote_ruim VALUES (%s, %s)", _lote_ruim())
    finally:
        con.close()


def desfazer():
    con = conexao()
    try:
        con.cursor().execute("DROP SCHEMA IF EXISTS chamados CASCADE")
    finally:
        con.close()


def _taxa(linhas):
    invalidos = sum(1 for _, uf in linhas if uf not in UFS_VALIDAS)
    return round(invalidos / len(linhas), 2)


def conferir(aberto_em):
    r = []
    if not existe_tabela("chamados.lote_bom"):
        raise Recusa("o chamado nao foi aberto direito. Abra com: make cenario c=s3")
    if not existe_tabela("chamados.publicado") or not existe_tabela("chamados.barrados"):
        r.append((False, "faltam chamados.publicado/barrados: rode o script (make rodar f=chamados/s3.py)"))
        return r

    validos_bom = set(idp for idp, uf in _lote_bom() if uf in UFS_VALIDAS)
    taxa_ruim = _taxa(_lote_ruim())
    pub = set(x for (x,) in _consultar("SELECT id_pedido FROM chamados.publicado"))
    do_ruim_publicados = valor("SELECT count(*) FROM chamados.publicado WHERE id_pedido > 500")
    barrou_ruim = valor("SELECT count(*) FROM chamados.barrados WHERE round(taxa, 2) = %s", (taxa_ruim,))

    r.append((pub == validos_bom,
              "publicado tem so os %d validos do lote bom (visto: %d)" % (len(validos_bom), len(pub))))
    r.append((do_ruim_publicados == 0,
              "nenhum pedido do lote ruim foi publicado (vazaram: %s)" % do_ruim_publicados))
    r.append(((barrou_ruim or 0) >= 1,
              "o lote ruim foi barrado, com a taxa de invalidos registrada (%.2f)" % taxa_ruim))
    return r


def _consultar(consulta):
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta)
        return cur.fetchall()
    finally:
        con.close()
