# -*- coding: utf-8 -*-
"""
A trilha de Python para Engenharia de Dados.

Cada etapa:  (numero, nome, pasta do roteiro, arquivo que o aluno edita, conta?)

As que CONTAM entram no placar da nota (o passo a passo, que vale ate 5) e no
catalogo do app. As EXTRA (1 e 2) sao a base guiada para quem entra sem Python:
tem conferencia e gabarito, mas nao entram na nota.
"""

ETAPAS = [
    (1, "Ler o script herdado",          "01_ler_o_script_herdado",   "pipeline/etapa1_resumo.py",    False),
    (2, "Modulos e projeto",             "02_modulos_e_projeto",      "pipeline/etapa2_modulos.py",   False),
    (3, "CSV, JSON e Parquet",           "03_csv_json_parquet",       "pipeline/etapa3_formatos.py",  True),
    (4, "A API da Liga",                 "04_a_api_da_liga",          "pipeline/etapa4_api.py",       True),
    (5, "Excecoes e configuracao",       "05_excecoes_e_configuracao","pipeline/etapa5_config.py",    True),
    (6, "Validacao",                     "06_validacao",              "pipeline/etapa6_validacao.py", True),
    (7, "Testes",                        "07_testes",                 "tests_aluno/test_validacao.py",True),
    (8, "Logs, retries e idempotencia",  "08_logs_retries_idempotencia","pipeline/etapa8_carga.py",   True),
    (9, "O pipeline entregue",           "09_o_pipeline_entregue",    "pipeline/principal.py",        True),
]

CONTAM = [n for n, *_ , conta in ETAPAS if conta]
TOTAL = len(ETAPAS)


def etapa(n):
    for linha in ETAPAS:
        if linha[0] == n:
            return linha
    return None


def pasta(n):
    return "trilha/%s" % etapa(n)[2]


def roteiro(n):
    return "trilha/%s/README.md" % etapa(n)[2]


def arquivo(n):
    return etapa(n)[3]


def conta(n):
    return etapa(n)[4]
