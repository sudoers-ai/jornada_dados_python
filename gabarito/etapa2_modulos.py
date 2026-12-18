# -*- coding: utf-8 -*-
"""Etapa 2 (gabarito) - ler, transformar e gravar, cada parte rodando sozinha."""
import csv
import os

from pipeline.comum import PEDIDOS_CSV, INTEIROS, REAIS, garantir_saida


def ler(caminho=PEDIDOS_CSV):
    """So le: devolve os pedidos como vieram do arquivo (tudo texto)."""
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def transformar(brutos):
    """So transforma: devolve os pedidos com os tipos certos."""
    tratados = []
    for linha in brutos:
        pedido = dict(linha)
        for campo in INTEIROS:
            pedido[campo] = int(pedido[campo])
        for campo in REAIS:
            pedido[campo] = float(pedido[campo])
        tratados.append(pedido)
    return tratados


def gravar_csv(pedidos, destino=None):
    """So grava: escreve os pedidos num CSV e devolve quantos gravou."""
    if destino is None:
        destino = os.path.join(garantir_saida(), "pedidos_tratados.csv")
    campos = list(pedidos[0].keys()) if pedidos else []
    with open(destino, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        for pedido in pedidos:
            escritor.writerow(pedido)
    return len(pedidos)


if __name__ == "__main__":
    brutos = ler()
    tratados = transformar(brutos)
    n = gravar_csv(tratados)
    print("lidos", len(brutos), "-> tratados", len(tratados), "-> gravados", n)
