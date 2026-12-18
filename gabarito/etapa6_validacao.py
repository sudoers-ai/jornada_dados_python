# -*- coding: utf-8 -*-
"""
Etapa 6 (gabarito) - validacao de esquema, tipo e dominio. O pedido invalido
vai para a quarentena, com o motivo; nenhum pedido some.
"""
from pipeline.comum import CAMPOS, UFS_VALIDAS, PAGAMENTOS_VALIDOS


def problemas(pedido):
    """A lista de problemas de um pedido (vazia quando esta tudo certo)."""
    erros = []
    for campo in CAMPOS:
        if pedido.get(campo) in (None, ""):
            erros.append("campo %s vazio" % campo)
    try:
        if int(pedido["quantidade"]) <= 0:
            erros.append("quantidade nao positiva")
    except (KeyError, TypeError, ValueError):
        erros.append("quantidade invalida")
    try:
        if float(pedido["preco_unitario"]) <= 0:
            erros.append("preco nao positivo")
    except (KeyError, TypeError, ValueError):
        erros.append("preco invalido")
    if pedido.get("uf") not in UFS_VALIDAS:
        erros.append("uf fora do dominio")
    if pedido.get("forma_pagamento") not in PAGAMENTOS_VALIDOS:
        erros.append("forma de pagamento invalida")
    return erros


def validar(pedidos):
    """Devolve (validos, quarentena). A quarentena guarda o pedido e os motivos."""
    validos, quarentena = [], []
    for pedido in pedidos:
        erros = problemas(pedido)
        if erros:
            quarentena.append({**pedido, "motivos": erros})
        else:
            validos.append(pedido)
    return validos, quarentena
