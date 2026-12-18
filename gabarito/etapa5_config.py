# -*- coding: utf-8 -*-
"""
Etapa 5 (gabarito) - a mesma busca da etapa 4, agora:
  * com o token vindo da variavel de ambiente (nunca escrito no codigo);
  * com retentativas e espera crescente nas falhas 503 da API instavel;
  * com logs que NUNCA mostram o token.
"""
import logging
import os
import time

import requests

log = logging.getLogger("pipeline.api")


def obter_token():
    token = os.getenv("LIGA_API_TOKEN")
    if not token:
        raise RuntimeError("falta a variavel de ambiente LIGA_API_TOKEN (veja o docker-compose.yml)")
    return token


def url_base():
    return os.getenv("LIGA_API_URL", "http://api:8000")


def buscar_pagina(pagina, tamanho=50, tentativas=4, espera=0.1):
    cabecalho = {"Authorization": "Bearer " + obter_token()}
    for tentativa in range(1, tentativas + 1):
        try:
            resposta = requests.get(url_base() + "/pedidos",
                                    params={"pagina": pagina, "tamanho": tamanho},
                                    headers=cabecalho, timeout=10)
        except requests.RequestException as erro:
            log.warning("pagina %d: falha de rede (%s), tentativa %d/%d",
                        pagina, erro.__class__.__name__, tentativa, tentativas)
            if tentativa == tentativas:
                raise
            time.sleep(espera * tentativa)
            continue
        if resposta.status_code == 200:
            return resposta.json()
        if resposta.status_code == 401:
            raise RuntimeError("a API recusou o token (401): confira LIGA_API_TOKEN")
        if resposta.status_code >= 500:
            log.warning("pagina %d: HTTP %d, tentativa %d/%d", pagina, resposta.status_code, tentativa, tentativas)
            if tentativa == tentativas:
                raise RuntimeError("a pagina %d falhou apos %d tentativas" % (pagina, tentativas))
            time.sleep(espera * tentativa)
            continue
        resposta.raise_for_status()


def buscar_todos(tamanho=50):
    primeira = buscar_pagina(1, tamanho)
    pedidos = list(primeira["itens"])
    for pagina in range(2, primeira["total_paginas"] + 1):
        pedidos.extend(buscar_pagina(pagina, tamanho)["itens"])
    log.info("busca concluida: %d pedidos em %d paginas", len(pedidos), primeira["total_paginas"])
    return pedidos


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    print("pedidos recebidos:", len(buscar_todos()))
