# -*- coding: utf-8 -*-
"""
A API da Liga: um servico LOCAL que serve os pedidos do dia, paginados e com
autenticacao. Roda so com a biblioteca padrao do Python (nenhum pip, nenhuma
internet). Ela foi feita para doer um pouco, de proposito:

  * exige um token no cabecalho Authorization (senao devolve 401);
  * a pagina 7 falha com 503 nas 2 primeiras tentativas depois de cada
    recarregamento (voce vai precisar de retentativas na etapa 5);
  * se voce esquecer a paginacao, perde ou repete pedidos.

Endpoints:
  GET  /saude                         diz que esta no ar
  GET  /docs                          esta ajuda, em HTML
  GET  /pedidos?pagina=1&tamanho=50   uma pagina de pedidos (precisa do token)
  GET  /exportar?pagina=1&tamanho=50  igual a /pedidos, mas com LIMITE de requisicoes:
                                      a pagina 3 devolve 429 (muitas requisicoes) nas 2
                                      primeiras tentativas, com o cabecalho Retry-After
                                      dizendo quantos segundos esperar (chamado p1)
  POST /recarregar                    zera o contador de falhas (usado pela conferencia)

O token certo esta na variavel de ambiente API_TOKEN (docker-compose.yml).
"""
import csv
import json
import math
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

RAIZ = "/app"
PEDIDOS_CSV = os.path.join(RAIZ, "dados", "pedidos.csv")
TOKEN = os.getenv("API_TOKEN", "liga-sudoers-2026")
PAGINA_INSTAVEL = 7
FALHAS_ATE = 2
PAGINA_LIMITADA = 3       # no /exportar, a pagina que estoura o limite de requisicoes
FALHAS_429 = 2            # ... nas 2 primeiras tentativas de cada busca (depois libera)
ESPERA_429 = 1           # segundos pedidos no cabecalho Retry-After

_tentativas = {}   # pagina -> quantas vezes ja foi pedida desde o ultimo /recarregar


def carregar_pedidos():
    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    for p in linhas:
        p["id_pedido"] = int(p["id_pedido"])
        p["id_cliente"] = int(p["id_cliente"])
        p["id_produto"] = int(p["id_produto"])
        p["quantidade"] = int(p["quantidade"])
        p["preco_unitario"] = float(p["preco_unitario"])
    return linhas


AJUDA = (
    "<h1>API da Liga (local)</h1>"
    "<p>Servico de mentira, deterministico, sem internet.</p>"
    "<ul>"
    "<li><code>GET /saude</code></li>"
    "<li><code>GET /pedidos?pagina=1&amp;tamanho=50</code> (precisa de <code>Authorization: Bearer &lt;token&gt;</code>)</li>"
    "<li><code>POST /recarregar</code></li>"
    "</ul>"
    "<p>A pagina 7 falha com 503 nas 2 primeiras tentativas depois de cada recarregamento.</p>"
)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass   # silencio: os logs de acesso poluiriam a aula

    def _json(self, codigo, corpo):
        dado = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(dado)))
        self.end_headers()
        self.wfile.write(dado)

    def _json_cabecalhos(self, codigo, corpo, cabecalhos):
        dado = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(dado)))
        for nome, valor in cabecalhos.items():
            self.send_header(nome, valor)
        self.end_headers()
        self.wfile.write(dado)

    def _pagina(self, q):
        """Le pagina/tamanho da query; devolve (pagina, tamanho) ou None (ja respondeu erro)."""
        try:
            pagina = int(q.get("pagina", ["1"])[0])
            tamanho = int(q.get("tamanho", ["50"])[0])
        except ValueError:
            self._json(400, {"erro": "pagina e tamanho precisam ser numeros"})
            return None
        if pagina < 1 or tamanho < 1:
            self._json(400, {"erro": "pagina e tamanho comecam em 1"})
            return None
        return pagina, tamanho

    def _corpo_pagina(self, pagina, tamanho):
        pedidos = carregar_pedidos()
        total = len(pedidos)
        total_paginas = max(1, math.ceil(total / tamanho))
        inicio = (pagina - 1) * tamanho
        return {
            "pagina": pagina,
            "tamanho": tamanho,
            "total": total,
            "total_paginas": total_paginas,
            "itens": pedidos[inicio:inicio + tamanho],
        }

    def do_POST(self):
        if urlparse(self.path).path == "/recarregar":
            _tentativas.clear()
            return self._json(200, {"ok": True})
        self._json(404, {"erro": "nao encontrado"})

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/saude":
            return self._json(200, {"ok": True})
        if url.path in ("/", "/docs"):
            corpo = AJUDA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            return self.wfile.write(corpo)
        if url.path not in ("/pedidos", "/exportar"):
            return self._json(404, {"erro": "nao encontrado"})

        # autenticacao
        auth = self.headers.get("Authorization", "")
        if auth != "Bearer " + TOKEN:
            return self._json(401, {"erro": "token ausente ou invalido"})

        q = parse_qs(url.query)
        lido = self._pagina(q)
        if lido is None:
            return
        pagina, tamanho = lido

        # cada busca comeca pela pagina 1: e ai que zeramos os contadores de falha,
        # para a instabilidade ser a mesma em toda busca.
        if pagina == 1:
            _tentativas.clear()

        if url.path == "/exportar":
            # LIMITE de requisicoes: a pagina 3 devolve 429 nas 2 primeiras tentativas
            # de cada busca, com Retry-After. Um cliente educado espera e repete.
            if pagina == PAGINA_LIMITADA:
                chave = ("429", pagina)
                _tentativas[chave] = _tentativas.get(chave, 0) + 1
                if _tentativas[chave] <= FALHAS_429:
                    return self._json_cabecalhos(
                        429, {"erro": "muitas requisicoes, aguarde e tente de novo"},
                        {"Retry-After": str(ESPERA_429)})
            return self._json(200, self._corpo_pagina(pagina, tamanho))

        # /pedidos: a pagina instavel falha nas primeiras tentativas de cada busca
        if pagina == PAGINA_INSTAVEL:
            _tentativas[pagina] = _tentativas.get(pagina, 0) + 1
            if _tentativas[pagina] <= FALHAS_ATE:
                return self._json(503, {"erro": "servico instavel, tente de novo"})

        return self._json(200, self._corpo_pagina(pagina, tamanho))


def main():
    servidor = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
    print("API da Liga no ar em http://0.0.0.0:8000 (token em API_TOKEN)")
    servidor.serve_forever()


if __name__ == "__main__":
    main()
