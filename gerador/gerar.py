# -*- coding: utf-8 -*-
"""
Gera os dados da Liga para o curso, iguais em qualquer maquina.

    python -m gerador.gerar            gera o que falta
    python -m gerador.gerar --limpar   apaga tudo e gera de novo

A partir da familia 2027.1 os dados vem do MOMENTO da Liga (universo v1,
semente 42), o MESMO universo de todas as disciplinas. O gerador canonico
(liga_sudoers_gen.py, md5 c3dfeabc...) e copia fiel e NAO deve ser editado; o
que e especifico deste curso fica em extensao_python.py.

O que sai em dados/:
    pedidos.csv                os pedidos do recorte (a fonte canonica)
    parceiros/vendas.csv       um parceiro que manda CSV com linhas defeituosas
    parceiros/catalogo.json    um parceiro que manda JSON com registros defeituosos
    parceiros/precos.parquet   a tabela de precos de referencia (limpa)
    MOMENTO.json               o momento instalado (nome)

A API da Liga (servico_api/) le o pedidos.csv e serve os mesmos pedidos
paginados. Nada aqui acessa a internet.
"""
import csv
import json
import os
import sys

_AQUI = os.path.dirname(os.path.abspath(__file__))
if _AQUI not in sys.path:
    sys.path.insert(0, _AQUI)

from liga_sudoers_gen import gerar_universo          # noqa: E402
from extensao_python import estender                 # noqa: E402

RAIZ = os.path.dirname(_AQUI)
DADOS = os.path.join(RAIZ, "dados")
PARCEIROS = os.path.join(DADOS, "parceiros")

MOMENTO = "v1-padrao-2026-09"

CAMPOS = ["id_pedido", "id_cliente", "id_produto", "quantidade",
          "preco_unitario", "forma_pagamento", "uf", "criado_em"]


def gravar_pedidos_csv(pedidos):
    with open(os.path.join(DADOS, "pedidos.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        for p in pedidos:
            w.writerow({**p, "preco_unitario": ("%.2f" % p["preco_unitario"])})


def gravar_vendas(texto):
    with open(os.path.join(PARCEIROS, "vendas.csv"), "w", encoding="utf-8", newline="") as f:
        f.write(texto)


def gravar_catalogo(registros):
    with open(os.path.join(PARCEIROS, "catalogo.json"), "w", encoding="utf-8") as f:
        json.dump(registros, f, ensure_ascii=False, indent=2)
        f.write("\n")


def gravar_precos(registros):
    import pandas as pd
    pd.DataFrame(registros).to_parquet(os.path.join(PARCEIROS, "precos.parquet"), index=False)


def gravar_momento():
    with open(os.path.join(DADOS, "MOMENTO.json"), "w", encoding="utf-8") as f:
        json.dump({"momento": MOMENTO}, f, indent=2)
        f.write("\n")


def existe_tudo():
    return all(os.path.isfile(os.path.join(DADOS, nome)) for nome in (
        "pedidos.csv",
        os.path.join("parceiros", "vendas.csv"),
        os.path.join("parceiros", "catalogo.json"),
        os.path.join("parceiros", "precos.parquet"),
        "MOMENTO.json",
    ))


def gerar(limpar=False):
    if limpar:
        import shutil
        shutil.rmtree(DADOS, ignore_errors=True)
    os.makedirs(PARCEIROS, exist_ok=True)
    if existe_tudo() and not limpar:
        print("  dados ja gerados (use --limpar para refazer)")
        return
    universo = gerar_universo()                      # semente 42: 500 / 200 / 5000
    pedidos, vendas, catalogo, precos = estender(universo)
    gravar_pedidos_csv(pedidos)
    gravar_vendas(vendas)
    gravar_catalogo(catalogo)
    gravar_precos(precos)
    gravar_momento()
    print("  dados gerados em dados/ (momento %s): %d pedidos, vendas de parceiro, catalogo e precos"
          % (MOMENTO, len(pedidos)))


if __name__ == "__main__":
    gerar(limpar="--limpar" in sys.argv)
