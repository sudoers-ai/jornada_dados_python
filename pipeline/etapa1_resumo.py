# -*- coding: utf-8 -*-
"""
Etapa 1 - reescreva o script herdado (legado/carga_antiga.py) em funcoes com
tipos, SEM mudar o numero que ele entrega.

A prova (make conferir e=1) compara o seu resumo() com o do script original.
"""
import csv

from pipeline.comum import PEDIDOS_CSV, INTEIROS, REAIS


def ler_pedidos(caminho=PEDIDOS_CSV):
    """Le o pedidos.csv e devolve uma lista de pedidos com os tipos certos
    (id e quantidade como int, preco_unitario como float)."""
    # ✍️ Sua vez: abra o arquivo, leia com csv.DictReader e converta os tipos.
    raise NotImplementedError("escreva ler_pedidos")


def faturamento_total(pedidos):
    """Soma quantidade x preco_unitario de todos os pedidos (arredonde a 2 casas)."""
    # ✍️ Sua vez: some quantidade * preco_unitario de cada pedido.
    raise NotImplementedError("escreva faturamento_total")


def resumo(caminho=PEDIDOS_CSV):
    """Devolve {"qtd_pedidos": ..., "faturamento_total": ...}, igual ao script herdado."""
    # ✍️ Sua vez: use ler_pedidos e faturamento_total.
    raise NotImplementedError("escreva resumo")


if __name__ == "__main__":
    print(resumo())
