# -*- coding: utf-8 -*-
"""
A coleta diaria dos pedidos da Liga. Grava em chamados.coleta quantos pedidos
vieram. Problema: so pega a primeira pagina da API.

Rode com: make rodar f=chamados/j2.py
"""
import os

import requests

from liga.banco import conexao

URL = os.getenv("LIGA_API_URL", "http://api:8000")
TOKEN = os.getenv("LIGA_API_TOKEN", "liga-sudoers-2026")


def main():
    cabecalho = {"Authorization": "Bearer " + TOKEN}
    resposta = requests.get(URL + "/pedidos", params={"pagina": 1, "tamanho": 50},
                            headers=cabecalho, timeout=10)
    pedidos = resposta.json()["itens"]
    ids = {p["id_pedido"] for p in pedidos}

    con = conexao()
    cur = con.cursor()
    cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
    cur.execute("DROP TABLE IF EXISTS chamados.coleta")
    cur.execute("CREATE TABLE chamados.coleta (total int, distintos int)")
    cur.execute("INSERT INTO chamados.coleta VALUES (%s, %s)", (len(pedidos), len(ids)))
    con.close()
    print("pedidos coletados:", len(pedidos))


if __name__ == "__main__":
    main()
