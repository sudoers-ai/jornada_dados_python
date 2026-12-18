# -*- coding: utf-8 -*-
"""
Gera os dados da Liga, iguais em qualquer maquina.

    python -m gerador.gerar            gera o que falta
    python -m gerador.gerar --limpar   apaga tudo e gera de novo

A semente e fixa (uma das duas regras do repositorio): os arquivos saem
identicos byte a byte em qualquer maquina, entao a conferencia pode cobrar
numeros exatos. Nada aqui acessa a internet.

O que sai em dados/:
    pedidos.csv                os pedidos do dia (a fonte canonica, limpa)
    parceiros/vendas.csv       um parceiro que manda CSV com linhas defeituosas
    parceiros/catalogo.json    um parceiro que manda JSON com registros defeituosos
    parceiros/precos.parquet   a tabela de precos de referencia (limpa)

A API da Liga (servico_api/) le o pedidos.csv e serve os mesmos pedidos
paginados.
"""
import csv
import json
import os
import random

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")
PARCEIROS = os.path.join(DADOS, "parceiros")

SEMENTE = 42
DIA = "2026-09-01"
N_PEDIDOS = 1000
UFS = ["SP", "RJ", "MG", "RS", "PR", "BA", "SC", "PE", "CE", "GO"]
PAGAMENTOS = ["pix", "credito", "debito", "boleto"]
PRECOS = [19.90, 29.90, 49.90, 79.90, 99.90, 149.90]
CATEGORIAS = ["camiseta", "caneca", "adesivo", "livro", "curso"]
N_PRODUTOS = 60
N_CLIENTES = 200


def _hora(seg):
    h, resto = divmod(seg, 3600)
    m, s = divmod(resto, 60)
    return "%sT%02d:%02d:%02d" % (DIA, h, m, s)


def pedidos():
    """Os N_PEDIDOS pedidos canonicos. 40 sao invalidos de negocio (mas leem bem):
    20 com UF 'ZZ' (que nao existe) e 20 com preco 0. Os outros 960 sao validos."""
    rnd = random.Random(SEMENTE)
    linhas = []
    for i in range(1, N_PEDIDOS + 1):
        p = {
            "id_pedido": i,
            "id_cliente": rnd.randint(1, N_CLIENTES),
            "id_produto": rnd.randint(1, N_PRODUTOS),
            "quantidade": rnd.randint(1, 5),
            "preco_unitario": rnd.choice(PRECOS),
            "forma_pagamento": rnd.choice(PAGAMENTOS),
            "uf": rnd.choice(UFS),
            "criado_em": _hora(rnd.randint(0, 86399)),
        }
        if i % 50 == 0:
            p["uf"] = "ZZ"            # UF que nao existe
        elif i % 50 == 25:
            p["preco_unitario"] = 0.0  # preco zerado
        linhas.append(p)
    return linhas


CAMPOS = ["id_pedido", "id_cliente", "id_produto", "quantidade",
          "preco_unitario", "forma_pagamento", "uf", "criado_em"]


def gravar_pedidos_csv():
    with open(os.path.join(DADOS, "pedidos.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        for p in pedidos():
            w.writerow({**p, "preco_unitario": ("%.2f" % p["preco_unitario"])})


def gravar_vendas_parceiro():
    """Um parceiro manda 350 vendas por CSV; 30 linhas chegam defeituosas:
    10 com valor nao numerico, 10 com um campo a menos, 10 sem o id_pedido."""
    rnd = random.Random(SEMENTE + 1)
    cabecalho = ["id_pedido", "id_cliente", "id_produto", "quantidade", "valor"]
    linhas = [",".join(cabecalho)]
    defeito_valor = set(range(10, 110, 10))           # 10 linhas (10,20,...,100): valor nao numerico
    defeito_campo = set(range(110, 210, 10))          # 10 linhas (110,...,200): um campo a menos
    defeito_id = set(range(210, 310, 10))             # 10 linhas (210,...,300): id_pedido vazio
    for i in range(1, 351):
        idc = rnd.randint(1, N_CLIENTES)
        idp = rnd.randint(1, N_PRODUTOS)
        q = rnd.randint(1, 5)
        valor = "%.2f" % (q * rnd.choice(PRECOS))
        if i in defeito_valor:
            linhas.append("%d,%d,%d,%d,%s" % (i, idc, idp, q, "indisponivel"))
        elif i in defeito_campo:
            linhas.append("%d,%d,%d,%d" % (i, idc, idp, q))     # falta o valor (4 campos)
        elif i in defeito_id:
            linhas.append(",%d,%d,%d,%s" % (idc, idp, q, valor))  # id_pedido vazio
        else:
            linhas.append("%d,%d,%d,%d,%s" % (i, idc, idp, q, valor))
    with open(os.path.join(PARCEIROS, "vendas.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(linhas) + "\n")


def gravar_catalogo_json():
    """O catalogo de produtos em JSON; 6 registros chegam sem o campo preco."""
    from faker import Faker
    fake = Faker("pt_BR")
    Faker.seed(SEMENTE)
    rnd = random.Random(SEMENTE + 2)
    sem_preco = set(range(10, 70, 10))                # 6 registros (10,20,...,60) sem preco
    registros = []
    for i in range(1, N_PRODUTOS + 1):
        r = {
            "id_produto": i,
            "nome": fake.word().capitalize() + " Sudoers",
            "categoria": rnd.choice(CATEGORIAS),
            "preco": rnd.choice(PRECOS),
        }
        if i in sem_preco:
            del r["preco"]
        registros.append(r)
    with open(os.path.join(PARCEIROS, "catalogo.json"), "w", encoding="utf-8") as f:
        json.dump(registros, f, ensure_ascii=False, indent=2)
        f.write("\n")


def gravar_precos_parquet():
    """A tabela de precos de referencia, limpa, em Parquet (60 produtos)."""
    import pandas as pd
    rnd = random.Random(SEMENTE + 3)
    df = pd.DataFrame({
        "id_produto": list(range(1, N_PRODUTOS + 1)),
        "preco_tabela": [rnd.choice(PRECOS) for _ in range(N_PRODUTOS)],
    })
    df.to_parquet(os.path.join(PARCEIROS, "precos.parquet"), index=False)


def existe_tudo():
    return all(os.path.isfile(os.path.join(DADOS, nome)) for nome in (
        "pedidos.csv",
        os.path.join("parceiros", "vendas.csv"),
        os.path.join("parceiros", "catalogo.json"),
        os.path.join("parceiros", "precos.parquet"),
    ))


def gerar(limpar=False):
    if limpar:
        import shutil
        shutil.rmtree(DADOS, ignore_errors=True)
    os.makedirs(PARCEIROS, exist_ok=True)
    if existe_tudo() and not limpar:
        print("  dados ja gerados (use --limpar para refazer)")
        return
    gravar_pedidos_csv()
    gravar_vendas_parceiro()
    gravar_catalogo_json()
    gravar_precos_parquet()
    print("  dados gerados em dados/ (semente %d): %d pedidos, vendas de parceiro, catalogo e precos"
          % (SEMENTE, N_PEDIDOS))


if __name__ == "__main__":
    import sys
    gerar(limpar="--limpar" in sys.argv)
