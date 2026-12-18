# -*- coding: utf-8 -*-
"""
Etapa 5 - a mesma busca da etapa 4, agora feita direito:
  * o token vem da variavel de ambiente LIGA_API_TOKEN (NUNCA escrito no codigo);
  * retentativas com espera crescente nas falhas 503;
  * logs (logging) que nunca mostram o token.

A prova (make conferir e=5) confere que o token nao esta no codigo nem no log,
que obter_token() reclama quando a variavel falta, e que a busca traz tudo.
"""
import logging
import os

import requests

log = logging.getLogger("pipeline.api")


def obter_token():
    """Le LIGA_API_TOKEN do ambiente. Levante um erro claro se ela faltar."""
    # ✍️ Sua vez: leia os.getenv("LIGA_API_TOKEN") e trate a ausencia.
    raise NotImplementedError("escreva obter_token")


def url_base():
    return os.getenv("LIGA_API_URL", "http://api:8000")


def buscar_pagina(pagina, tamanho=50, tentativas=4, espera=0.1):
    """Uma pagina, com retentativas na falha 503. Use log.warning (sem o token)."""
    # ✍️ Sua vez: repita ate 'tentativas' vezes, com time.sleep crescente nas falhas 5xx.
    raise NotImplementedError("escreva buscar_pagina")


def buscar_todos(tamanho=50):
    # ✍️ Sua vez: pagine como na etapa 4, usando buscar_pagina daqui.
    raise NotImplementedError("escreva buscar_todos")
