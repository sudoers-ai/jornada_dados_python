# -*- coding: utf-8 -*-
"""
Etapa 4 - busque os pedidos na API da Liga, paginando, sem perder nem repetir.
A API esta em LIGA_API_URL e exige o token em LIGA_API_TOKEN (ja estao no
ambiente). Ela e instavel: a pagina 7 cai nas primeiras tentativas.

A prova (make conferir e=4) confere que voce traz todos os pedidos, uma vez cada.
"""
import os

import requests

URL = os.getenv("LIGA_API_URL", "http://api:8000")
TOKEN = os.getenv("LIGA_API_TOKEN", "liga-sudoers-2026")


def buscar_pagina(pagina, tamanho=50):
    """Uma pagina de pedidos. Mande o cabecalho Authorization: Bearer <token>
    e trate a pagina instavel repetindo algumas vezes."""
    # ✍️ Sua vez: faca o GET em URL + "/pedidos" com params e cabecalho, e devolva resposta.json().
    raise NotImplementedError("escreva buscar_pagina")


def buscar_todos(tamanho=50):
    """Todas as paginas, juntando os itens. Use total_paginas da primeira resposta."""
    # ✍️ Sua vez: busque a pagina 1, descubra total_paginas e junte o resto.
    raise NotImplementedError("escreva buscar_todos")


if __name__ == "__main__":
    print("pedidos recebidos:", len(buscar_todos()))
