# -*- coding: utf-8 -*-
"""
Confere se a documentacao diz a MESMA coisa que o repositorio. Roda sem Docker:

    make testar-docs   (ou: python3 tests/conferir_docs.py)

  1. todo link relativo e ancora interna citados nos .md existem;
  2. todo 'make <alvo>' citado existe no Makefile, e todo e=N e uma etapa (0 a 6);
  3. todo arquivo 'pasta/arquivo.ext' citado em codigo no texto existe;
  4. cada chamado em cenarios/ tem os arquivos que o motor espera;
  5. nenhum arquivo nem alvo do Makefile de gabarito (ele fica so no privado).
Links http(s) e mailto nao sao abertos (so citados).
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
BT = chr(96)
FENCE = BT * 3
erros, n_links, n_make = [], 0, 0
IGNORAR = {".git", "saida", "chamados", ".ipynb_checkpoints", "__pycache__"}


def ler(c):
    with open(os.path.join(RAIZ, c), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in sorted(nomes):
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def ancora(titulo):
    t = re.sub(r"[*]", "", titulo.strip().lower()).replace(BT, "")
    return re.sub(r"[^\w\- ]", "", t).replace(" ", "-")


def ancoras(md):
    return {ancora(t) for t in re.findall(r"^#+ (.*)$", ler(md), re.M)}


alvos = set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("Makefile"), re.M))
# alvos que chegam do liga.mk comum (familia de imagens da Liga):
if os.path.exists(os.path.join(RAIZ, "liga.mk")):
    alvos |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("liga.mk"), re.M))
etapas = sorted(d for d in os.listdir(os.path.join(RAIZ, "trilha")) if re.match(r"\d\d_", d))
PREFIXOS = "liga|carga|scripts|docs|trilha|tests|cenarios|respostas|ia|apresentacao|gerador|ferramentas"
RE_MAKE = re.compile(r"\bmake ([a-z][a-z0-9_-]*)([^\n|" + BT + r"]*)")
RE_ARQ = re.compile(BT + r"((?:" + PREFIXOS + r")/[\w./-]+\.\w+)" + BT)

for arq in arquivos(".md"):
    texto = ler(arq)
    sem_codigo = re.sub(FENCE + r".*?" + FENCE, "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo):
            continue
        n_links += 1
        caminho, _, anc = unquote(alvo).partition("#")
        destino = os.path.normpath(os.path.join(os.path.dirname(arq), caminho)) if caminho else arq
        if not os.path.exists(os.path.join(RAIZ, destino)):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))
        elif anc and destino.endswith(".md") and anc not in ancoras(destino):
            erros.append("%s: ancora inexistente -> %s" % (arq, alvo))
    for alvo, resto in RE_MAKE.findall(texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos:
            erros.append("%s: make %s nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e == "N":          # placeholder generico ("make conferir e=N")
                continue
            if not (e.isdigit() and 0 <= int(e) <= len(etapas)):
                erros.append("%s: etapa e=%s nao existe (a trilha vai de 0 a %d)" % (arq, e, len(etapas)))
    for c in RE_ARQ.findall(texto):
        if "etapaN" in c:        # placeholder generico (respostas/etapaN.py)
            continue
        if not os.path.exists(os.path.join(RAIZ, c)):
            erros.append("%s: arquivo citado nao existe -> %s" % (arq, c))

ORDEM = ["j1", "j2", "j3", "p1", "p2", "p3", "s1", "s2", "s3"]
n_cen = 0
for c in ORDEM:
    base = os.path.join(RAIZ, "cenarios", c)
    if not os.path.isdir(base):
        continue
    n_cen += 1
    for arq in ("chamado.md", "dica1.md", "dica2.md", "dica3.md", "cenario.py"):
        if not os.path.isfile(os.path.join(base, arq)):
            erros.append("cenarios/%s: falta %s" % (c, arq))
    t = ler(os.path.join("cenarios", c, "chamado.md"))
    if not t.startswith("# ") or not re.search(r"^\*\*De:\*\*", t, re.M):
        erros.append("cenarios/%s/chamado.md sem titulo ou sem **De:**" % c)

# gabarito: a resposta das etapas fica so no repositorio privado ------------
for raiz, pastas, nomes in os.walk(RAIZ):
    pastas[:] = [p for p in pastas if p not in (".git", "saida", "__pycache__", ".ipynb_checkpoints")]
    for n in pastas + nomes:
        if n.lower().startswith("gabarito"):
            erros.append("%s: gabarito no repositorio publico (ele fica so no privado)"
                         % os.path.relpath(os.path.join(raiz, n), RAIZ))
for mk in ("Makefile", "liga.mk"):
    if os.path.exists(os.path.join(RAIZ, mk)):
        with open(os.path.join(RAIZ, mk), encoding="utf-8") as fh:
            if re.search(r"^gabarito[a-zA-Z0-9_-]*:", fh.read(), re.M):
                erros.append("%s: o alvo make gabarito voltou (o gabarito fica so no privado)" % mk)

# quem travou e mandado a uma secao de ajuda que existe ---------------------
_titulos, _citados = set(), []
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas if p not in {".git", "__pycache__", "saida", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        if not _n.endswith((".md", ".py", ".sh")) or _n == "conferir_docs.py":
            continue
        with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos.update(re.sub(r"^\W+", "", t).strip() for t in re.findall(r"^#+[ \t]+(.+)$", _txt, re.M))
        for _s in re.findall(r"Leia\s+o\s+«([^»]+)»\s+d[ao]\s+(?:etapa|curso),", _txt):
            _citados.append((os.path.relpath(os.path.join(_raiz, _n), RAIZ), _s))
for _arq, _s in _citados:
    if _s not in _titulos:
        erros.append("%s: manda ler o «%s», e nenhuma secao tem esse titulo" % (_arq, _s))

print("links: %d   comandos make: %d   etapas: %d   chamados: %d" % (n_links, n_make, len(etapas), n_cen))
for e in erros:
    print("%s❌%s %s" % (R, F, e))
if erros:
    sys.exit(1)
print("%s✅ Documentação consistente com o repositório.%s" % (V, F))
