# -*- coding: utf-8 -*-
"""
Etapa 6 - valide cada pedido (esquema, tipo e dominio). O invalido vai para a
quarentena, com o motivo; nenhum pedido pode sumir.

Regras: todos os CAMPOS preenchidos; quantidade > 0; preco_unitario > 0;
uf em UFS_VALIDAS; forma_pagamento em PAGAMENTOS_VALIDOS.

A prova (make conferir e=6) confere validos + quarentena = total, e as contagens.
"""
from pipeline.comum import CAMPOS, UFS_VALIDAS, PAGAMENTOS_VALIDOS


def problemas(pedido):
    """A lista de problemas de um pedido (vazia quando esta tudo certo)."""
    # ✍️ Sua vez: junte numa lista cada regra que o pedido quebra.
    raise NotImplementedError("escreva problemas")


def validar(pedidos):
    """Devolve (validos, quarentena). Use problemas() em cada pedido."""
    # ✍️ Sua vez: separe os pedidos em validos e quarentena (sem perder nenhum).
    raise NotImplementedError("escreva validar")
