# -*- coding: utf-8 -*-
"""
O script do colega. Ele exporta os pedidos do dia pela rota /exportar da API,
pagina por pagina, e grava o total em chamados.exportacao. Problema: no meio da
exportacao a API "bloqueia" e o script para.

Rode com: make rodar f=chamados/p1.py
"""
import os

import requests

from liga.banco import conexao

URL = os.getenv("LIGA_API_URL", "http://api:8000")
TOKEN = os.getenv("LIGA_API_TOKEN", "liga-sudoers-2026")
TAMANHO = 50


def main():
    cabecalho = {"Authorization": "Bearer " + TOKEN}
    pedidos = []
    pagina = 1
    while True:
        resposta = requests.get(URL + "/exportar", params={"pagina": pagina, "tamanho": TAMANHO},
                                headers=cabecalho, timeout=10)
        corpo = resposta.json()
        itens = corpo["itens"]          # quebra quando a API devolve 429 (sem 'itens')
        if not itens:
            break
        pedidos.extend(itens)
        if pagina >= corpo["total_paginas"]:
            break
        pagina += 1

    ids = {p["id_pedido"] for p in pedidos}
    con = conexao()
    cur = con.cursor()
    cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
    cur.execute("DROP TABLE IF EXISTS chamados.exportacao")
    cur.execute("CREATE TABLE chamados.exportacao (total int, distintos int)")
    cur.execute("INSERT INTO chamados.exportacao VALUES (%s, %s)", (len(pedidos), len(ids)))
    con.close()
    print("exportados:", len(pedidos))


if __name__ == "__main__":
    main()
