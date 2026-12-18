# -*- coding: utf-8 -*-
"""Etapa 4 (gabarito) - buscar os pedidos na API da Liga, paginando."""
import os
import time

import requests

from pipeline.comum import CAMPOS   # noqa: F401  (serve de referencia das colunas)

URL = os.getenv("LIGA_API_URL", "http://api:8000")
TOKEN = os.getenv("LIGA_API_TOKEN", "liga-sudoers-2026")


def buscar_pagina(pagina, tamanho=50, tentativas=4):
    """Uma pagina de pedidos. Repete algumas vezes quando a API instavel cai (503)."""
    cabecalho = {"Authorization": "Bearer " + TOKEN}
    for tentativa in range(1, tentativas + 1):
        resposta = requests.get(URL + "/pedidos",
                                params={"pagina": pagina, "tamanho": tamanho},
                                headers=cabecalho, timeout=10)
        if resposta.status_code == 200:
            return resposta.json()
        if resposta.status_code >= 500 and tentativa < tentativas:
            time.sleep(0.1 * tentativa)
            continue
        resposta.raise_for_status()
    raise RuntimeError("a pagina %d nao respondeu em %d tentativas" % (pagina, tentativas))


def buscar_todos(tamanho=50):
    """Todas as paginas, sem perder nem repetir pedido."""
    primeira = buscar_pagina(1, tamanho)
    pedidos = list(primeira["itens"])
    for pagina in range(2, primeira["total_paginas"] + 1):
        pedidos.extend(buscar_pagina(pagina, tamanho)["itens"])
    return pedidos


if __name__ == "__main__":
    pedidos = buscar_todos()
    print("pedidos recebidos:", len(pedidos))
