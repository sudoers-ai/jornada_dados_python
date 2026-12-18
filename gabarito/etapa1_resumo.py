# -*- coding: utf-8 -*-
"""Etapa 1 (gabarito) - o script herdado reescrito em funcoes com tipos."""
import csv

from pipeline.comum import PEDIDOS_CSV, INTEIROS, REAIS


def ler_pedidos(caminho=PEDIDOS_CSV):
    """Le o pedidos.csv e devolve uma lista de pedidos com os tipos certos."""
    pedidos = []
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            pedido = dict(linha)
            for campo in INTEIROS:
                pedido[campo] = int(pedido[campo])
            for campo in REAIS:
                pedido[campo] = float(pedido[campo])
            pedidos.append(pedido)
    return pedidos


def faturamento_total(pedidos):
    """Soma quantidade x preco de todos os pedidos."""
    return round(sum(p["quantidade"] * p["preco_unitario"] for p in pedidos), 2)


def resumo(caminho=PEDIDOS_CSV):
    """O mesmo resultado do script herdado: quantos pedidos e o faturamento."""
    pedidos = ler_pedidos(caminho)
    return {"qtd_pedidos": len(pedidos), "faturamento_total": faturamento_total(pedidos)}


if __name__ == "__main__":
    d = resumo()
    print("pedidos:", d["qtd_pedidos"], "| faturamento: R$", ("%.2f" % d["faturamento_total"]))
