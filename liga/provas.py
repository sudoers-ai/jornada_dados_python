# -*- coding: utf-8 -*-
"""
A prova de cada etapa. Cada funcao eN() devolve uma lista de (ok, texto): o
que precisa estar certo. A conferencia roda o SEU codigo (importa os seus
modulos de pipeline/) e compara o resultado com os numeros de referencia, que
sao fixos porque os dados sao gerados com semente fixa (liga/referencia.json).

Nenhuma etapa da trilha (1 a 9) passa so por subir o ambiente: cada prova
chama uma funcao que voce escreveu.
"""
import csv
import importlib
import io
import json
import logging
import os
import subprocess
import sys
import urllib.request

from liga.banco import RAIZ, conexao, existe_tabela, valor
from pipeline.comum import PEDIDOS_CSV, INTEIROS, REAIS, UFS_VALIDAS, PAGAMENTOS_VALIDOS, CAMPOS

with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as _f:
    REF = json.load(_f)


class Recusa(Exception):
    """Falta um pre-requisito: a mensagem diz o que fazer."""


# ---------------------------------------------------------------- utilidades
def _importar(nome):
    if nome in sys.modules:
        return importlib.reload(sys.modules[nome])
    return importlib.import_module(nome)


def _pedidos_tipados():
    """Le o pedidos.csv com os tipos certos, sem depender do codigo do aluno."""
    if not os.path.isfile(PEDIDOS_CSV):
        raise Recusa("os dados ainda nao foram gerados. Rode: make carregar")
    pedidos = []
    with open(PEDIDOS_CSV, encoding="utf-8", newline="") as arq:
        for linha in csv.DictReader(arq):
            p = dict(linha)
            for c in INTEIROS:
                p[c] = int(p[c])
            for c in REAIS:
                p[c] = float(p[c])
            pedidos.append(p)
    return pedidos


def _validos_canonicos():
    """Os pedidos validos pela regra oficial (independe da etapa 6 do aluno)."""
    validos = []
    for p in _pedidos_tipados():
        if (p["quantidade"] > 0 and p["preco_unitario"] > 0
                and p["uf"] in UFS_VALIDAS and p["forma_pagamento"] in PAGAMENTOS_VALIDOS
                and all(p.get(c) not in (None, "") for c in CAMPOS)):
            validos.append(p)
    return validos


def _api_url():
    return os.getenv("LIGA_API_URL", "http://api:8000")


def _recarregar_api():
    try:
        req = urllib.request.Request(_api_url() + "/recarregar", method="POST")
        urllib.request.urlopen(req, timeout=5).read()
    except Exception:                       # noqa: BLE001
        raise Recusa("a API da Liga nao respondeu. O ambiente esta no ar? (make status; make subir)")


def _reset_pedidos():
    con = conexao()
    try:
        con.cursor().execute("DROP TABLE IF EXISTS pedidos")
    finally:
        con.close()


def _pytest(pasta):
    env = dict(os.environ, PYTHONPATH=RAIZ)
    r = subprocess.run([sys.executable, "-m", "pytest", pasta, "-q", "-p", "no:cacheprovider"],
                       cwd=RAIZ, env=env, capture_output=True, text=True)
    return r.returncode == 0, (r.stdout + r.stderr)


def _resumo_pytest(saida):
    linhas = [l for l in saida.strip().splitlines() if l.strip()]
    return linhas[-1] if linhas else "sem saida"


# -------------------------------------------------------------------- etapas
def e0(estados=None):
    r = []
    try:
        ok_db = valor("SELECT 1") == 1
    except Exception:                       # noqa: BLE001
        ok_db = False
    r.append((ok_db, "o banco da Liga responde"))
    ok_api = False
    try:
        with urllib.request.urlopen(_api_url() + "/saude", timeout=5) as resp:
            ok_api = resp.status == 200
    except Exception:                       # noqa: BLE001
        ok_api = False
    r.append((ok_api, "a API da Liga responde"))
    arquivos = [PEDIDOS_CSV,
                os.path.join(RAIZ, "dados", "parceiros", "vendas.csv"),
                os.path.join(RAIZ, "dados", "parceiros", "catalogo.json"),
                os.path.join(RAIZ, "dados", "parceiros", "precos.parquet")]
    ok_dados = all(os.path.isfile(a) for a in arquivos)
    r.append((ok_dados, "os dados da Liga foram gerados (dados/)"))
    r.append((os.path.isdir(os.path.join(RAIZ, "trilha")), "os roteiros da trilha estao na pasta trilha/"))
    return r


def e1():
    m = _importar("pipeline.etapa1_resumo")
    try:
        obtido = m.resumo()
    except NotImplementedError:
        return [(False, "resumo() ainda nao foi escrito (veja a Sua vez em pipeline/etapa1_resumo.py)")]
    from legado.carga_antiga import rodar
    esp = rodar()
    return [
        (obtido.get("qtd_pedidos") == esp["qtd_pedidos"],
         "pedidos: %s (o script herdado da %s)" % (obtido.get("qtd_pedidos"), esp["qtd_pedidos"])),
        (obtido.get("faturamento_total") == esp["faturamento_total"],
         "faturamento: %s (o script herdado da %s)" % (obtido.get("faturamento_total"), esp["faturamento_total"])),
    ]


def e2():
    m = _importar("pipeline.etapa2_modulos")
    r = []
    try:
        brutos = m.ler()
    except NotImplementedError:
        return [(False, "ler() ainda nao foi escrito")]
    r.append((len(brutos) == 1000, "ler() devolve %d pedidos (esperado 1000)" % len(brutos)))
    try:
        trat = m.transformar(brutos)
    except NotImplementedError:
        return r + [(False, "transformar() ainda nao foi escrito")]
    ok = len(trat) == 1000 and isinstance(trat[0]["id_pedido"], int) and isinstance(trat[0]["preco_unitario"], float)
    r.append((ok, "transformar() devolve 1000 pedidos com os tipos certos (id inteiro, preco decimal)"))
    destino = os.path.join(RAIZ, "saida", "conferir_etapa2.csv")
    os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
    try:
        n = m.gravar_csv(trat, destino)
    except NotImplementedError:
        return r + [(False, "gravar_csv() ainda nao foi escrito")]
    linhas = (sum(1 for _ in open(destino, encoding="utf-8")) - 1) if os.path.isfile(destino) else -1
    r.append((n == 1000 and linhas == 1000, "gravar_csv() gravou %s pedidos (o arquivo ficou com %s linhas)" % (n, linhas)))
    return r


def e3():
    m = _importar("pipeline.etapa3_formatos")
    r = []
    for nome, fn, chave in [("CSV", "ler_csv_parceiro", "csv"),
                            ("JSON", "ler_json_catalogo", "json"),
                            ("Parquet", "ler_parquet_precos", "parquet")]:
        try:
            bons, ruins = getattr(m, fn)()
        except NotImplementedError:
            r.append((False, "%s: %s() ainda nao foi escrito" % (nome, fn)))
            continue
        eb, er = REF["etapa3"][chave]
        r.append((len(bons) == eb and len(ruins) == er,
                  "%s: %d bons e %d defeituosos (esperado %d e %d)" % (nome, len(bons), len(ruins), eb, er)))
    return r


def e4():
    _recarregar_api()
    m = _importar("pipeline.etapa4_api")
    try:
        pedidos = m.buscar_todos()
    except NotImplementedError:
        return [(False, "buscar_todos() ainda nao foi escrito")]
    except Exception as ex:                 # noqa: BLE001
        return [(False, "a busca quebrou: %s (a pagina 7 cai nas primeiras vezes: trate repetindo)" % ex)]
    total = REF["etapa4"]["total"]
    ids = [p.get("id_pedido") for p in pedidos]
    return [
        (len(pedidos) == total, "recebeu %d pedidos (esperado %d)" % (len(pedidos), total)),
        (len(set(ids)) == total, "sao %d ids distintos: nenhum perdido nem repetido" % len(set(ids))),
    ]


def e5():
    _recarregar_api()
    caminho = os.path.join(RAIZ, "pipeline", "etapa5_config.py")
    fonte = open(caminho, encoding="utf-8").read()
    token = os.getenv("LIGA_API_TOKEN", "liga-sudoers-2026")
    r = [(token not in fonte, "o token nao esta escrito no codigo (ele vem de LIGA_API_TOKEN)")]
    m = _importar("pipeline.etapa5_config")
    salvo = os.environ.pop("LIGA_API_TOKEN", None)
    reclamou = False
    try:
        try:
            m.obter_token()
        except NotImplementedError:
            if salvo is not None:
                os.environ["LIGA_API_TOKEN"] = salvo
            return r + [(False, "obter_token() ainda nao foi escrito")]
        except Exception:                   # noqa: BLE001
            reclamou = True
    finally:
        if salvo is not None:
            os.environ["LIGA_API_TOKEN"] = salvo
    r.append((reclamou, "obter_token() reclama quando a variavel de ambiente falta"))
    buf = io.StringIO()
    h = logging.StreamHandler(buf)
    log = logging.getLogger("pipeline.api")
    log.addHandler(h)
    log.setLevel(logging.DEBUG)
    try:
        pedidos = m.buscar_todos()
    except NotImplementedError:
        return r + [(False, "buscar_todos() ainda nao foi escrito")]
    except Exception as ex:                 # noqa: BLE001
        return r + [(False, "a busca quebrou: %s" % ex)]
    finally:
        log.removeHandler(h)
    logs = buf.getvalue()
    r.append((len(pedidos) == 1000, "a busca com tratamento traz %d pedidos (esperado 1000)" % len(pedidos)))
    r.append((token not in logs, "o token nao aparece nos logs"))
    return r


def e6():
    m = _importar("pipeline.etapa6_validacao")
    try:
        validos, quar = m.validar(_pedidos_tipados())
    except NotImplementedError:
        return [(False, "validar() ainda nao foi escrito")]
    ref = REF["etapa6"]
    return [
        (len(validos) + len(quar) == ref["total"],
         "nenhum pedido some: %d + %d = %d (esperado %d)" % (len(validos), len(quar), len(validos) + len(quar), ref["total"])),
        (len(validos) == ref["validos"], "%d pedidos validos (esperado %d)" % (len(validos), ref["validos"])),
        (len(quar) == ref["quarentena"], "%d pedidos em quarentena (esperado %d)" % (len(quar), ref["quarentena"])),
    ]


MUTANTE = (
    "# -*- coding: utf-8 -*-\n"
    "from pipeline.comum import CAMPOS, UFS_VALIDAS, PAGAMENTOS_VALIDOS\n\n"
    "def problemas(pedido):\n"
    "    return []  # defeito plantado pela conferencia: aceita qualquer pedido\n\n"
    "def validar(pedidos):\n"
    "    return list(pedidos), []\n"
)


def e7():
    pasta = os.path.join(RAIZ, "tests_aluno")
    ok1, saida1 = _pytest(pasta)
    r = [(ok1, "os seus testes passam na validacao correta" + ("" if ok1 else " (%s)" % _resumo_pytest(saida1)))]
    if not ok1:
        return r
    alvo = os.path.join(RAIZ, "pipeline", "etapa6_validacao.py")
    original = open(alvo, encoding="utf-8").read()
    try:
        open(alvo, "w", encoding="utf-8").write(MUTANTE)
        ok2, _ = _pytest(pasta)
    finally:
        open(alvo, "w", encoding="utf-8").write(original)
    r.append((not ok2, "os seus testes PEGAM um defeito plantado na validacao (UF e preco)"))
    return r


def e8():
    m = _importar("pipeline.etapa8_carga")
    validos = _validos_canonicos()
    _reset_pedidos()
    try:
        for _ in range(3):
            m.gravar_pedidos(validos)
    except NotImplementedError:
        return [(False, "gravar_pedidos() ainda nao foi escrito")]
    total = valor("SELECT count(*) FROM pedidos") if existe_tabela("pedidos") else -1
    ref = REF["etapa8"]["validos"]
    return [(total == ref,
             "depois de rodar 3 vezes, a tabela pedidos tem %s linhas (esperado %d): a carga e idempotente" % (total, ref))]


def e9():
    _recarregar_api()
    _reset_pedidos()
    m = _importar("pipeline.principal")
    ref = REF["etapa9"]
    try:
        res = m.executar(falhar=False)
    except NotImplementedError:
        return [(False, "uma etapa anterior ainda nao foi escrita (o pipeline usa as etapas 5, 6 e 8)")]
    except Exception as ex:                 # noqa: BLE001
        return [(False, "o pipeline quebrou: %s" % ex)]
    ok = res["validos"] == ref["validos"]
    r = [(ok, "%d pedidos validos (esperado %d)%s" % (res["validos"], ref["validos"],
          "" if ok else " - o trecho da IA (juntar_sem_repetir) ainda apaga pedidos: a chave e o id_pedido"))]
    total = valor("SELECT count(*) FROM pedidos")
    r.append((total == ref["validos"], "a tabela pedidos tem %s linhas (esperado %d)" % (total, ref["validos"])))
    _reset_pedidos()
    try:
        m.executar(falhar=True)
    except Exception:                       # noqa: BLE001
        pass
    m.executar(falhar=False)
    total2 = valor("SELECT count(*) FROM pedidos")
    r.append((total2 == ref["validos"],
              "caiu no meio (--falhar) e, rodando de novo, terminou com %s linhas (esperado %d)" % (total2, ref["validos"])))
    return r


PROVAS = {0: e0, 1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7, 8: e8, 9: e9}
