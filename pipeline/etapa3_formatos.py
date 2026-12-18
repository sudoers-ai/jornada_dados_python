# -*- coding: utf-8 -*-
"""
Etapa 3 - leia os tres formatos dos parceiros, separando e contando as linhas
defeituosas. Cada funcao devolve (bons, ruins).

A prova (make conferir e=3) confere as contagens de cada formato.
"""
import csv
import json

from pipeline.comum import VENDAS_CSV, CATALOGO_JSON, PRECOS_PARQUET


def ler_csv_parceiro(caminho=VENDAS_CSV):
    """CSV do parceiro. Ruins = linhas com campo vazio, faltando ou nao numerico."""
    # ✍️ Sua vez: leia com csv.DictReader; separe o que nao converte para (bons, ruins).
    raise NotImplementedError("escreva ler_csv_parceiro")


def ler_json_catalogo(caminho=CATALOGO_JSON):
    """Catalogo em JSON. Ruins = registros sem o campo preco."""
    # ✍️ Sua vez: carregue o JSON e separe os registros sem preco.
    raise NotImplementedError("escreva ler_json_catalogo")


def ler_parquet_precos(caminho=PRECOS_PARQUET):
    """Tabela de precos em Parquet. Ruins = precos nulos. Use pandas.read_parquet."""
    # ✍️ Sua vez: leia o Parquet com pandas e separe os precos nulos.
    raise NotImplementedError("escreva ler_parquet_precos")
