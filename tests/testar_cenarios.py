# -*- coding: utf-8 -*-
"""
(manutencao) Testa os chamados do jeito que o aluno faria.

    make testar-cenarios            abre, roda o script do colega, reprova, pede dicas e desfaz
    make testar-cenarios s=PASTA    e tambem aplica PASTA/<c>.py (passa) e PASTA/<c>.errada*.py (reprovam)

As solucoes NAO ficam neste repositorio. O estado do aluno (.cenarios.json e a
pasta chamados/) e guardado antes e devolvido no fim.
"""
import contextlib
import glob
import io
import os
import re
import runpy
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                          # noqa: E402
from liga.banco import R, V, F, C, conexao         # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [ANSI.sub("", l).strip() for l in buf.getvalue().splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def rodar_script(c):
    destino = os.path.join(RAIZ, "chamados", c + ".py")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            runpy.run_path(destino, run_name="__main__")
    except Exception:                       # noqa: BLE001
        pass   # um script do colega pode quebrar de proposito: o conferir julga o estado


def aplicar(caminho, c):
    shutil.copyfile(caminho, os.path.join(RAIZ, "chamados", c + ".py"))
    rodar_script(c)


def schema_chamados_tem_tabela():
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("SELECT count(*) FROM information_schema.tables WHERE table_schema = 'chamados'")
        return cur.fetchone()[0] > 0
    finally:
        con.close()


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    tem = []
    try:
        rodar("abrir", "0")
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "modelo.py", "cenario.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            cod, _ = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            if rodar("abrir", c)[0] != 0:
                falhou(c, "nao abriu")
                continue
            rodar_script(c)                       # roda o script do colega (com o defeito)
            cod, ultima = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  %s✅%s %s reprova o problema" % (V, F, c))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                for errada in sorted(glob.glob(os.path.join(RAIZ, solucoes, c + ".errada*.py"))):
                    aplicar(errada, c)
                    if rodar("conferir", c)[0] == 0:
                        falhou(c, "a solucao errada %s passou" % os.path.basename(errada))
                    else:
                        print("  %s✅%s %s: %s reprova" % (V, F, c, os.path.basename(errada)))
                sol = os.path.join(RAIZ, solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                    continue
                aplicar(sol, c)
                cod, ultima = rodar("conferir", c)
                if cod != 0:
                    falhou(c, "a solucao nao passou: " + ultima)
                else:
                    print("  %s✅%s %s aprova a solucao" % (V, F, c))
        rodar("abrir", "0")
        if schema_chamados_tem_tabela():
            falhou("c=0", "o desfazer deixou tabelas no schema chamados")
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
