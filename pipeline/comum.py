# -*- coding: utf-8 -*-
"""
Constantes e caminhos que todas as etapas usam. Voce NAO edita este arquivo:
ele so guarda onde ficam os dados e quais sao as regras do negocio da Liga.
"""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")
SAIDA = os.path.join(RAIZ, "saida")

# os arquivos dos parceiros (etapa 3)
VENDAS_CSV = os.path.join(DADOS, "parceiros", "vendas.csv")
CATALOGO_JSON = os.path.join(DADOS, "parceiros", "catalogo.json")
PRECOS_PARQUET = os.path.join(DADOS, "parceiros", "precos.parquet")
PEDIDOS_CSV = os.path.join(DADOS, "pedidos.csv")

# as colunas de um pedido, na ordem do pedidos.csv
CAMPOS = ["id_pedido", "id_cliente", "id_produto", "quantidade",
          "preco_unitario", "forma_pagamento", "uf", "criado_em"]
INTEIROS = ["id_pedido", "id_cliente", "id_produto", "quantidade"]
REAIS = ["preco_unitario"]

# regras de dominio (etapa 6)
UFS_VALIDAS = {"SP", "RJ", "MG", "RS", "PR", "BA", "SC", "PE", "CE", "GO"}
PAGAMENTOS_VALIDOS = {"pix", "credito", "debito", "boleto"}


def garantir_saida():
    os.makedirs(SAIDA, exist_ok=True)
    return SAIDA
