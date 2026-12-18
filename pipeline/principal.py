# -*- coding: utf-8 -*-
"""
Etapa 9 - o pipeline entregue: busca, junta sem repetir, valida e grava.
Quase tudo ja esta montado a partir das suas etapas. Falta UMA coisa: a funcao
juntar_sem_repetir() foi escrita com apoio de IA e tem um erro plantado que
apaga pedidos legitimos. Ache e corrija.

    make pipeline                roda o pipeline inteiro
    make pipeline args=--falhar  simula uma queda no meio da carga
    make conferir e=9            confere o resultado (e se o erro da IA foi corrigido)
"""
import logging
import sys

from pipeline.etapa5_config import buscar_todos
from pipeline.etapa6_validacao import validar
from pipeline.etapa8_carga import criar_tabela, gravar_pedidos

log = logging.getLogger("pipeline.principal")


def juntar_sem_repetir(pedidos):
    # Trecho escrito com apoio de IA. REVISE antes de confiar: uma coisa aqui
    # esta de-duplicando pela chave errada e apagando pedidos legitimos.
    por_chave = {}
    for pedido in pedidos:
        por_chave[pedido["id_cliente"]] = pedido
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
