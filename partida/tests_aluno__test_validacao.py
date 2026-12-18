# -*- coding: utf-8 -*-
"""
Etapa 7 - escreva os testes da validacao (pipeline/etapa6_validacao.py) com
pytest: use assercoes, uma fixture e pelo menos um caso parametrizado.

A prova (make conferir e=7) roda os seus testes (tem que passar) e depois
estraga a validacao de proposito (os seus testes tem que PEGAR o defeito).
Dica: cubra pelo menos uma UF invalida e um preco zerado.
"""
import pytest

from pipeline.etapa6_validacao import problemas, validar


@pytest.fixture
def pedido_bom():
    return {"id_pedido": 1, "id_cliente": 10, "id_produto": 3, "quantidade": 2,
            "preco_unitario": 49.90, "forma_pagamento": "pix", "uf": "SP",
            "criado_em": "2026-09-01T10:00:00"}


def test_escreva_seus_testes(pedido_bom):
    # ✍️ Sua vez: troque este teste pelos seus (veja a dica acima).
    assert False, "escreva os testes da etapa 7"
