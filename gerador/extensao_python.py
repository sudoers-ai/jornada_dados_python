# -*- coding: utf-8 -*-
"""
Extensao do universo Liga Sudoers para a disciplina de Python para Engenharia
de Dados (python).

A partir da familia 2027.1, os dados NAO sao mais inventados aqui: eles vem do
MOMENTO da Liga Sudoers (universo v1, semente 42), o MESMO universo de todas as
disciplinas. Assim, cliente 1 e o MESMO cliente aqui, no curso de Modelagem e
no de Machine Learning.

Esta disciplina trabalha com uma VISAO ACHATADA de pedidos (um produto e um
preco por pedido) e com um recorte pequeno dos 5.000 pedidos do momento: os
RECORTE primeiros (por id). O recorte mantem a aula leve (paginacao da API,
carga, validacao) sem mudar o universo.

Alem do recorte, a extensao "sujeira" acrescenta os arquivos de um parceiro que
chegam com defeito (o material das etapas 3 e 6 e dos chamados). Nada disso
altera nenhuma linha do momento: e tudo derivado dele, de forma deterministica,
com semente propria (derivada de 42 e do nome da disciplina).

Entrega:
    pedidos        id_pedido, id_cliente, id_produto, quantidade,
                   preco_unitario, forma_pagamento, uf, criado_em
                   (os RECORTE pedidos; 40 invalidos de negocio plantados:
                   20 com UF inexistente, 20 com preco zerado)
    vendas         o CSV do parceiro: 350 vendas, 30 linhas defeituosas
    catalogo       o JSON do parceiro: 60 produtos, 6 sem o campo preco
    precos         a tabela de precos de referencia, limpa (60 produtos)
"""
from __future__ import annotations

import random

# semente propria: derivada da semente do universo (42) e do nome da disciplina
SEMENTE_EXTENSAO = 42 * 1000 + 207

RECORTE = 1000                 # recorte pequeno do momento (os 1000 primeiros ids)
N_CLIENTES = 500               # pessoas do momento
N_PRODUTOS = 200               # produtos do momento
PAGAMENTOS = ["pix", "credito", "debito", "boleto"]


def _dominante(itens):
    """O item de maior valor no pedido (empate: menor id_produto)."""
    return max(itens, key=lambda it: (it["valor_total"], -it["id_produto"]))


def _pedidos(u, rng):
    """Achata cada pedido do recorte em uma linha (um produto, um preco) e
    planta 40 invalidos de negocio: 20 com UF inexistente ('ZZ') e 20 com
    preco zerado. A UF vem da pessoa (sempre SP/MG/RJ), nao da auditoria."""
    uf_por_pessoa = {p["id"]: p["uf"] for p in u.pessoas}
    linhas = []
    for ped in sorted(u.pedidos, key=lambda x: x["id"]):
        i = ped["id"]
        if i > RECORTE:
            continue
        item = _dominante(ped["itens"])
        uf = uf_por_pessoa[ped["id_pessoa"]]
        preco = float(item["valor_unit"])
        forma = rng.choice(PAGAMENTOS)
        if i % 50 == 0:
            uf = "ZZ"              # UF que nao existe
        elif i % 50 == 25:
            preco = 0.0           # preco zerado
        linhas.append({
            "id_pedido": i,
            "id_cliente": ped["id_pessoa"],
            "id_produto": item["id_produto"],
            "quantidade": item["qtde"],
            "preco_unitario": preco,
            "forma_pagamento": forma,
            "uf": uf,
            "criado_em": ped["dt_venda"],
        })
    linhas.sort(key=lambda p: p["id_pedido"])
    return linhas


def _vendas(u, rng):
    """Um parceiro manda 350 vendas por CSV; 30 linhas chegam defeituosas:
    10 com valor nao numerico, 10 com um campo a menos, 10 sem o id_pedido.
    Os produtos e os precos sao os do momento."""
    produtos = {p["id"]: p for p in u.produtos}
    cabecalho = ["id_pedido", "id_cliente", "id_produto", "quantidade", "valor"]
    linhas = [",".join(cabecalho)]
    defeito_valor = set(range(10, 110, 10))     # 10 linhas: valor nao numerico
    defeito_campo = set(range(110, 210, 10))    # 10 linhas: um campo a menos
    defeito_id = set(range(210, 310, 10))       # 10 linhas: id_pedido vazio
    for i in range(1, 351):
        idc = rng.randint(1, N_CLIENTES)
        idp = rng.randint(1, N_PRODUTOS)
        q = rng.randint(1, 5)
        valor = "%.2f" % (q * produtos[idp]["valor_unit"])
        if i in defeito_valor:
            linhas.append("%d,%d,%d,%d,%s" % (i, idc, idp, q, "indisponivel"))
        elif i in defeito_campo:
            linhas.append("%d,%d,%d,%d" % (i, idc, idp, q))
        elif i in defeito_id:
            linhas.append(",%d,%d,%d,%s" % (idc, idp, q, valor))
        else:
            linhas.append("%d,%d,%d,%d,%s" % (i, idc, idp, q, valor))
    return "\n".join(linhas) + "\n"


def _catalogo(u):
    """O catalogo dos 60 primeiros produtos do momento, em JSON; 6 registros
    chegam sem o campo preco."""
    sem_preco = set(range(10, 70, 10))          # 6 registros (10,20,...,60)
    registros = []
    for p in u.produtos[:60]:
        r = {
            "id_produto": p["id"],
            "nome": p["descricao"],
            "categoria": p["categoria"],
            "preco": p["valor_unit"],
        }
        if p["id"] in sem_preco:
            del r["preco"]
        registros.append(r)
    return registros


def _precos(u):
    """A tabela de precos de referencia, limpa, dos 60 primeiros produtos."""
    return [{"id_produto": p["id"], "preco_tabela": p["valor_unit"]} for p in u.produtos[:60]]


def estender(u):
    """Recebe o Universo canonico e devolve (pedidos, vendas_csv, catalogo, precos)."""
    rng = random.Random(SEMENTE_EXTENSAO)
    pedidos = _pedidos(u, rng)
    vendas = _vendas(u, rng)
    catalogo = _catalogo(u)
    precos = _precos(u)
    return pedidos, vendas, catalogo, precos
