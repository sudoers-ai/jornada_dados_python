# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status          -> make status
    python -m liga.trilha conferir N      -> make conferir e=N  (N de 0 a 9)

A conferencia olha o ESTADO: ela importa os seus modulos de pipeline/, roda as
suas funcoes e compara com os numeros de referencia (liga/referencia.json).
"""
import os
import sys

from liga.banco import V, A, R, C, N, F, existe_tabela, valor
from liga import etapas
from liga.provas import PROVAS, REF, Recusa

ORDEM = [0] + [n for n, *_ in etapas.ETAPAS]
CURTO = {0: "ambiente"}
CURTO.update({n: nome for n, nome, *_ in etapas.ETAPAS})
EXTRA = {n for n in ORDEM if n != 0 and not etapas.conta(n)}


def roteiro(n):
    return "README.md" if n == 0 else etapas.roteiro(n)


def _seguinte(n):
    posteriores = [x for x in ORDEM if x > n]
    if not posteriores:
        return "Trilha completa! Siga para os chamados do dia a dia: make cenarios"
    return "Roteiro seguinte: %s" % roteiro(posteriores[0])


def conferir(e):
    e = (e or "").strip()
    if e == "":
        return conferir_todas()
    try:
        n = int(e)
        assert n in PROVAS
    except (ValueError, AssertionError):
        print("uso: make conferir e=N   (N e a etapa, de 0 a 9)")
        return 1
    print()
    print("Conferindo a etapa %d - %s (%s)" % (n, CURTO.get(n, ""), roteiro(n)))
    print()
    try:
        linhas = PROVAS[n]()
    except Recusa as rec:
        print("  %s❌%s %s" % (R, F, rec))
        print()
        return 1
    falhas = 0
    for ok, texto in linhas:
        if ok:
            print("  %s✅%s %s" % (V, F, texto))
        else:
            print("  %s❌%s %s" % (R, F, texto))
            falhas += 1
    print()
    if falhas:
        print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo." % (R, falhas, n, F))
        print()
        return 1
    print("%s✅ Etapa %d conferida.%s %s" % (V, n, F, _seguinte(n)))
    print()
    return 0


def conferiu(n):
    """Leve e sem efeitos destrutivos: usado pelo placar e pelo status."""
    try:
        if n in (0, 1, 2, 3, 4, 5, 6):
            linhas = PROVAS[n]()
            return bool(linhas) and all(ok for ok, _ in linhas)
        if n == 7:
            txt = open(os.path.join(_RAIZ(), "tests_aluno", "test_validacao.py"), encoding="utf-8").read()
            return "assert False" not in txt and txt.count("def test_") >= 2
        if n == 8:
            fonte = open(os.path.join(_RAIZ(), "pipeline", "etapa8_carga.py"), encoding="utf-8").read()
            tem = existe_tabela("pedidos") and (valor("SELECT count(*) FROM pedidos") or 0) == REF["etapa8"]["validos"]
            return tem and "NotImplementedError" not in fonte and "ON CONFLICT" in fonte.upper()
        if n == 9:
            fonte = open(os.path.join(_RAIZ(), "pipeline", "principal.py"), encoding="utf-8").read()
            dedup_ok = 'por_chave[pedido["id_cliente"]]' not in fonte
            return dedup_ok and (valor("SELECT count(*) FROM pedidos") or 0) == REF["etapa9"]["validos"]
    except Exception:                       # noqa: BLE001
        return False
    return False


def _RAIZ():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def conferir_todas():
    falhas = 0
    for n in ORDEM:
        try:
            linhas = PROVAS[n]()
            ok = bool(linhas) and all(x for x, _ in linhas)
        except Exception as ex:             # noqa: BLE001
            ok, linhas = False, [(False, str(ex))]
        marca = (V + "✅" + F) if ok else (R + "❌" + F)
        print("  %s etapa %d - %s" % (marca, n, CURTO.get(n, "")))
        if not ok:
            falhas += 1
            for xok, texto in linhas:
                if not xok:
                    print("       %s" % texto)
    print()
    if falhas:
        print("%s❌ %d etapa(s) com pendencia.%s" % (R, falhas, F))
        return 1
    print("%s✅ Todas as etapas conferidas.%s" % (V, F))
    return 0


def status():
    feitas = 0
    print()
    print("%sO seu placar na trilha%s" % (N, F))
    print()
    for n in ORDEM:
        if n == 0:
            continue
        ok = conferiu(n)
        feitas += 1 if ok else 0
        marca = (V + "✅ concluida" + F) if ok else (C + "⬜ a fazer" + F)
        etiqueta = (A + " (extra)" + F) if n in EXTRA else ""
        print("  etapa %d  %-30s %s%s" % (n, CURTO.get(n, ""), marca, etiqueta))
    total = len(ORDEM) - 1
    contam = len([n for n in ORDEM if n != 0 and n not in EXTRA])
    print()
    print("  %d de %d etapas concluidas (%d contam na nota; 2 sao extra, de base)" % (feitas, total, contam))
    proxima = next((n for n in ORDEM if n != 0 and not conferiu(n)), None)
    if proxima is None:
        print("  %s🏁 Trilha completa.%s Agora os chamados: make cenarios" % (V, F))
    else:
        print("  ➡️  Continue na etapa %d - %s   roteiro: %s" % (proxima, CURTO.get(proxima, ""), roteiro(proxima)))
    print()


def main(argv):
    if not argv or argv[0] == "status":
        status()
        return 0
    if argv[0] == "conferir":
        return conferir(argv[1] if len(argv) > 1 else "")
    print("uso: python -m liga.trilha [status | conferir N]")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
