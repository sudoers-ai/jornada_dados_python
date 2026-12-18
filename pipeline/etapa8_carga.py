# -*- coding: utf-8 -*-
"""
Etapa 8 - a carga que pode rodar de novo. Grave os pedidos no banco de forma
IDEMPOTENTE (a chave e id_pedido): rodar tres vezes tem que dar o mesmo total.
Use logs (logging) e uma retentativa quando o banco estiver indisponivel.

A prova (make conferir e=8) roda a sua gravacao tres vezes e confere o total.
"""
import logging

import psycopg2

from liga.banco import conexao

log = logging.getLogger("pipeline.carga")

DDL = (
    "CREATE TABLE IF NOT EXISTS pedidos ("
    "  id_pedido integer PRIMARY KEY,"
    "  id_cliente integer, id_produto integer, quantidade integer,"
    "  preco_unitario numeric(10,2), forma_pagamento text, uf text,"
    "  criado_em timestamp)"
)


def criar_tabela():
    con = conexao()
    try:
        con.cursor().execute(DDL)
    finally:
        con.close()


def gravar_pedidos(pedidos, tentativas=3):
    """Grava (ou atualiza) os pedidos e devolve quantos. Use INSERT ... ON CONFLICT
    (id_pedido) DO UPDATE para que rodar de novo nao duplique nada."""
    # ✍️ Sua vez: crie a tabela, monte o INSERT ... ON CONFLICT e grave com executemany.
    raise NotImplementedError("escreva gravar_pedidos")
