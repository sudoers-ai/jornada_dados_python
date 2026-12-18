# -*- coding: utf-8 -*-
"""Etapa 3 (gabarito) - ler CSV, JSON e Parquet, separando as linhas defeituosas."""
import csv
import json

from pipeline.comum import VENDAS_CSV, CATALOGO_JSON, PRECOS_PARQUET


def ler_csv_parceiro(caminho=VENDAS_CSV):
    """Le o CSV do parceiro. Devolve (bons, ruins): os ruins sao as linhas que
    nao dao para converter (campo vazio, faltando ou nao numerico)."""
    bons, ruins = [], []
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            if None in linha or any(linha.get(c) in (None, "") for c in leitor.fieldnames):
                ruins.append(linha)
                continue
            try:
                bons.append({
                    "id_pedido": int(linha["id_pedido"]),
                    "id_cliente": int(linha["id_cliente"]),
                    "id_produto": int(linha["id_produto"]),
                    "quantidade": int(linha["quantidade"]),
                    "valor": float(linha["valor"]),
                })
            except (ValueError, TypeError):
                ruins.append(linha)
    return bons, ruins


def ler_json_catalogo(caminho=CATALOGO_JSON):
    """Le o catalogo em JSON. Os ruins sao os registros sem o campo preco."""
    with open(caminho, encoding="utf-8") as arquivo:
        registros = json.load(arquivo)
    bons = [r for r in registros if r.get("preco") is not None]
    ruins = [r for r in registros if r.get("preco") is None]
    return bons, ruins


def ler_parquet_precos(caminho=PRECOS_PARQUET):
    """Le a tabela de precos em Parquet. Os ruins sao os precos nulos."""
    import pandas as pd
    df = pd.read_parquet(caminho)
    registros = df.to_dict("records")
    bons = [r for r in registros if r.get("preco_tabela") is not None]
    ruins = [r for r in registros if r.get("preco_tabela") is None]
    return bons, ruins


if __name__ == "__main__":
    for nome, (bons, ruins) in [("CSV", ler_csv_parceiro()),
                                ("JSON", ler_json_catalogo()),
                                ("Parquet", ler_parquet_precos())]:
        print("%-8s %d bons, %d defeituosos" % (nome, len(bons), len(ruins)))
