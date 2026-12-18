# -*- coding: utf-8 -*-
"""
(manutencao) Gera liga/referencia.json com os numeros exatos que a conferencia
cobra. Roda dentro do container app, depois que os dados existem:

    docker compose exec -T app python scripts/gerar_referencia.py

Os numeros saem do gerador (semente fixa) e do script herdado, entao sao os
mesmos em qualquer maquina.
"""
import csv
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "gabarito"))

from gerador.gerar import gerar                              # noqa: E402
gerar()

from legado.carga_antiga import rodar                        # noqa: E402
import etapa3_formatos as e3                                 # noqa: E402
from pipeline.comum import (PEDIDOS_CSV, INTEIROS, REAIS,    # noqa: E402
                            UFS_VALIDAS, PAGAMENTOS_VALIDOS, CAMPOS)

r1 = rodar()
cb, cr = e3.ler_csv_parceiro()
jb, jr = e3.ler_json_catalogo()
pb, pr = e3.ler_parquet_precos()

pedidos = []
with open(PEDIDOS_CSV, encoding="utf-8", newline="") as f:
    for linha in csv.DictReader(f):
        p = dict(linha)
        for c in INTEIROS:
            p[c] = int(p[c])
        for c in REAIS:
            p[c] = float(p[c])
        pedidos.append(p)

validos = [p for p in pedidos
           if p["quantidade"] > 0 and p["preco_unitario"] > 0
           and p["uf"] in UFS_VALIDAS and p["forma_pagamento"] in PAGAMENTOS_VALIDOS
           and all(p.get(c) not in (None, "") for c in CAMPOS)]
quar = len(pedidos) - len(validos)

ref = {
    "etapa1": {"qtd_pedidos": r1["qtd_pedidos"], "faturamento_total": r1["faturamento_total"]},
    "etapa3": {"csv": [len(cb), len(cr)], "json": [len(jb), len(jr)], "parquet": [len(pb), len(pr)]},
    "etapa4": {"total": len(pedidos)},
    "etapa6": {"validos": len(validos), "quarentena": quar, "total": len(pedidos)},
    "etapa8": {"validos": len(validos)},
    "etapa9": {"validos": len(validos), "quarentena": quar},
}
with open(os.path.join(RAIZ, "liga", "referencia.json"), "w", encoding="utf-8") as f:
    json.dump(ref, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("referencia.json gerado:")
print(json.dumps(ref, ensure_ascii=False, indent=2))
