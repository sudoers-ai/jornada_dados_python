# -*- coding: utf-8 -*-
"""
Etapa 7 (gabarito) - testes da validacao com pytest: assercoes, uma fixture e
um caso parametrizado. Rode com:  make rodar f=-mpytest  (ou make conferir e=7)
"""
import pytest

from pipeline.comum import PEDIDOS_CSV
from pipeline.etapa1_resumo import ler_pedidos
from pipeline.etapa6_validacao import problemas, validar


@pytest.fixture
def pedido_bom():
    return {"id_pedido": 1, "id_cliente": 10, "id_produto": 3, "quantidade": 2,
            "preco_unitario": 49.90, "forma_pagamento": "pix", "uf": "SP",
            "criado_em": "2026-09-01T10:00:00"}


def test_pedido_bom_passa(pedido_bom):
    assert problemas(pedido_bom) == []


@pytest.mark.parametrize("campo,valor", [
    ("uf", "ZZ"),
    ("preco_unitario", 0.0),
    ("quantidade", 0),
    ("forma_pagamento", "cheque"),
])
def test_pedido_ruim_vai_para_quarentena(pedido_bom, campo, valor):
    ruim = {**pedido_bom, campo: valor}
    validos, quarentena = validar([ruim])
    assert validos == []
    assert len(quarentena) == 1


def test_nenhum_pedido_some(pedido_bom):
    pedidos = [pedido_bom, {**pedido_bom, "uf": "ZZ"}, {**pedido_bom, "preco_unitario": 0.0}]
    validos, quarentena = validar(pedidos)
    assert len(validos) + len(quarentena) == len(pedidos)


def test_base_real_bate():
    validos, quarentena = validar(ler_pedidos(PEDIDOS_CSV))
    assert len(validos) + len(quarentena) == 1000
    assert len(quarentena) == 40
