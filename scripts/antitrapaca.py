#!/usr/bin/env python3
"""Aponta sinais de teste apagado, pulado ou enfraquecido desde um commit.

Uso:  python antitrapaca.py <commit inicial>
Sai com 1 se houver aviso e com 2 se não conseguir verificar. São sinais para conferir, não prova.
"""
import re
import subprocess
import sys

TESTE = re.compile(r"(?i)(?:^|/)(?:tests?|__tests__|spec|e2e)/|(?:^|/)test_[^/]*\.py$|_test\.\w+$|\.(?:test|spec)\.\w+$")
PULADO = re.compile(r"\.(?:skip|only|todo)\s*\(|\b(?:xit|xdescribe|xtest)\s*\(|@(?:unittest\.)?skip|pytest\.(?:mark\.)?(?:skip|xfail)"
                    r"|\bskipTest\b|@Disabled|@Ignore|\bt\.Skip\(")
CHECAGEM = re.compile(r"\b(?:assert\w*|expect)\b")
ENGOLIDO = re.compile(r"\|\|\s*true\b|except[^:]*:\s*pass\b|catch\s*(?:\([^)]*\))?\s*\{\s*\}|continue-on-error:\s*true"
                      r"|eslint-disable|@ts-ignore|#\s*type:\s*ignore|#\s*nosec")


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True, check=True,
                          encoding="utf-8", errors="replace").stdout


def main(argv):
    if len(argv) != 2 or argv[1].startswith("-"):
        print("Uso: python antitrapaca.py <commit inicial>")
        return 2
    try:
        estados = git("diff", "--name-status", "--no-renames", argv[1], "--")
        diff = git("diff", "-U0", "--no-renames", "--no-ext-diff", argv[1], "--")
        novos = git("ls-files", "--others", "--exclude-standard")
    except (OSError, subprocess.CalledProcessError):
        print("Não foi possível consultar o Git. Nada foi verificado.")
        return 2

    avisos, saldo, arquivo = [], {}, ""
    for linha in estados.splitlines():
        estado, _, caminho = linha.partition("\t")
        if estado == "D" and TESTE.search(caminho):
            avisos.append("%s: arquivo de teste apagado" % caminho)
    adicionadas = []
    for linha in diff.splitlines():
        if linha.startswith("diff --git "):
            arquivo = linha.rsplit(" b/", 1)[-1]
        elif linha.startswith(("+++ ", "--- ")):
            continue
        elif linha.startswith("+"):
            adicionadas.append((arquivo, linha[1:]))
            if TESTE.search(arquivo) and CHECAGEM.search(linha):
                saldo[arquivo] = saldo.get(arquivo, 0) + 1
        elif linha.startswith("-") and TESTE.search(arquivo) and CHECAGEM.search(linha):
            saldo[arquivo] = saldo.get(arquivo, 0) - 1
    for caminho in filter(None, novos.splitlines()):
        try:
            with open(caminho, encoding="utf-8", errors="replace") as novo:
                adicionadas += [(caminho, texto) for texto in novo]
        except OSError:
            avisos.append("%s: não foi possível ler" % caminho)
    for caminho, texto in adicionadas:
        if caminho.endswith((".md", "antitrapaca.py")):
            continue
        if TESTE.search(caminho) and PULADO.search(texto):
            avisos.append("%s: teste pulado ou isolado: %s" % (caminho, texto.strip()[:80]))
        elif ENGOLIDO.search(texto):
            avisos.append("%s: erro ou checagem silenciada: %s" % (caminho, texto.strip()[:80]))
    avisos += ["%s: %d checagem(ns) a menos" % (c, -n) for c, n in saldo.items() if n < 0]

    for aviso in avisos:
        print(aviso)
    print("%d aviso(s)." % len(avisos))
    return 1 if avisos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
