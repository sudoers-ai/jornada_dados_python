# -*- coding: utf-8 -*-
"""
O script do colega. Ele pergunta a API da Liga quantos pedidos tem o dia e vai
anotando no diario (chamados.diario) o que faz. Problema: ao registrar a chamada,
ele joga o cabecalho inteiro no diario -- e o token vai junto.

Rode com: make rodar f=chamados/p2.py
"""
import os

import requests

from liga.banco import conexao

URL = os.getenv("LIGA_API_URL", "http://api:8000")
TOKEN = os.getenv("LIGA_API_TOKEN", "liga-sudoers-2026")


def anotar(cur, linha):
    cur.execute("INSERT INTO chamados.diario (linha) VALUES (%s)", (linha,))


def main():
    con = conexao()
    cur = con.cursor()
    cur.execute("CREATE SCHEMA IF NOT EXISTS chamados")
    cur.execute("DROP TABLE IF EXISTS chamados.coleta")
    cur.execute("DROP TABLE IF EXISTS chamados.diario")
    cur.execute("CREATE TABLE chamados.coleta (total int)")
    cur.execute("CREATE TABLE chamados.diario (linha text)")

    cabecalho = {"Authorization": "Bearer " + TOKEN}
    anotar(cur, "chamando a API com o cabecalho %s" % cabecalho)   # BUG: o token vai pro diario
    resposta = requests.get(URL + "/pedidos", params={"pagina": 1, "tamanho": 1},
                            headers=cabecalho, timeout=10)
    total = resposta.json()["total"]
    anotar(cur, "a API informou %d pedidos no dia" % total)

    cur.execute("INSERT INTO chamados.coleta VALUES (%s)", (total,))
    con.close()
    print("total informado pela API:", total)


if __name__ == "__main__":
    main()
