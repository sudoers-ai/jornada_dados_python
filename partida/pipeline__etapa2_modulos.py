# -*- coding: utf-8 -*-
"""
Etapa 2 - separe o trabalho em tres funcoes, cada uma com UMA tarefa:
ler, transformar e gravar. Cada parte precisa rodar sozinha.

A prova (make conferir e=2) chama as tres, uma por uma.
"""
import csv
import os

from pipeline.comum import PEDIDOS_CSV, INTEIROS, REAIS, garantir_saida


def ler(caminho=PEDIDOS_CSV):
    """So le: devolve os pedidos como vieram do arquivo (tudo texto)."""
    # ✍️ Sua vez: leia o CSV com csv.DictReader e devolva uma lista.
    raise NotImplementedError("escreva ler")


def transformar(brutos):
    """So transforma: devolve os pedidos com os tipos certos."""
    # ✍️ Sua vez: converta INTEIROS para int e REAIS para float.
    raise NotImplementedError("escreva transformar")


def gravar_csv(pedidos, destino=None):
    """So grava: escreve os pedidos num CSV e devolve quantos gravou.
    Quando destino e None, grave em saida/pedidos_tratados.csv (use garantir_saida())."""
    # ✍️ Sua vez: escreva o CSV com csv.DictWriter e devolva len(pedidos).
    raise NotImplementedError("escreva gravar_csv")


if __name__ == "__main__":
    brutos = ler()
    tratados = transformar(brutos)
    print("gravados:", gravar_csv(tratados))
