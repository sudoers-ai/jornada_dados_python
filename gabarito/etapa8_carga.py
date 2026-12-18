# -*- coding: utf-8 -*-
"""
Etapa 8 (gabarito) - a carga que pode rodar de novo. A gravacao e idempotente
(ON CONFLICT pela chave id_pedido): rodar tres vezes da o mesmo total. Logs
estruturados e retentativa quando o banco esta indisponivel.
"""
import logging
import time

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

INSERT = (
    "INSERT INTO pedidos (id_pedido, id_cliente, id_produto, quantidade,"
    " preco_unitario, forma_pagamento, uf, criado_em) VALUES"
    " (%(id_pedido)s, %(id_cliente)s, %(id_produto)s, %(quantidade)s,"
    " %(preco_unitario)s, %(forma_pagamento)s, %(uf)s, %(criado_em)s)"
    " ON CONFLICT (id_pedido) DO UPDATE SET"
    " id_cliente = EXCLUDED.id_cliente, id_produto = EXCLUDED.id_produto,"
    " quantidade = EXCLUDED.quantidade, preco_unitario = EXCLUDED.preco_unitario,"
    " forma_pagamento = EXCLUDED.forma_pagamento, uf = EXCLUDED.uf,"
    " criado_em = EXCLUDED.criado_em"
)


def criar_tabela():
    con = conexao()
    try:
        con.cursor().execute(DDL)
    finally:
        con.close()


def gravar_pedidos(pedidos, tentativas=3):
    """Grava (ou atualiza) os pedidos e devolve quantos foram gravados."""
    criar_tabela()
    for tentativa in range(1, tentativas + 1):
        con = conexao()
        try:
            con.cursor().executemany(INSERT, pedidos)
            break
        except psycopg2.OperationalError:
            log.warning("banco indisponivel, tentativa %d/%d", tentativa, tentativas)
            if tentativa == tentativas:
                raise
            time.sleep(0.2 * tentativa)
        finally:
            con.close()
    log.info("gravados/atualizados %d pedidos", len(pedidos))
    return len(pedidos)
