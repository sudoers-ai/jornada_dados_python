# -*- coding: utf-8 -*-
"""
Etapa 9 (gabarito) - o pipeline entregue: busca, junta sem repetir, valida e
grava. A carga e idempotente, entao se cair no meio (--falhar) basta rodar de
novo que ele termina certo.

    make pipeline              roda o pipeline inteiro
    make pipeline args=--falhar  simula uma queda no meio da carga
"""
import logging
import sys

from pipeline.etapa5_config import buscar_todos
from pipeline.etapa6_validacao import validar
from pipeline.etapa8_carga import criar_tabela, gravar_pedidos

log = logging.getLogger("pipeline.principal")


def juntar_sem_repetir(pedidos):
    # Trecho escrito com apoio de IA e REVISADO: a chave de um pedido e o
    # id_pedido (um cliente faz varios pedidos; de-duplicar por cliente
    # apagaria pedidos legitimos).
    por_chave = {}
    for pedido in pedidos:
        por_chave[pedido["id_pedido"]] = pedido
    return list(por_chave.values())


def executar(falhar=False):
    pedidos = buscar_todos()
    pedidos = juntar_sem_repetir(pedidos)
    validos, quarentena = validar(pedidos)
    criar_tabela()
    if falhar:
        gravar_pedidos(validos[:len(validos) // 2])
        raise RuntimeError("queda simulada no meio da carga (--falhar). Rode de novo.")
    gravar_pedidos(validos)
    log.info("pipeline concluido: %d validos, %d em quarentena", len(validos), len(quarentena))
    return {"validos": len(validos), "quarentena": len(quarentena)}


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    resultado = executar(falhar="--falhar" in sys.argv)
    print("validos:", resultado["validos"], "| quarentena:", resultado["quarentena"])
