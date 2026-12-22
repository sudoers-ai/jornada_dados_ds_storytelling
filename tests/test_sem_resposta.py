# -*- coding: utf-8 -*-
"""
O que o aluno recebe nao diz quais afirmacoes da etapa 5 foram inventadas (nem o
valor certo delas), o codigo nao guarda essa lista escrita, o exemplo do roteiro 4 nao e a resposta, e a ultima linha de
uma etapa reprovada e o que falta. Roda
sem Docker (a conferencia e testada com vizinhos de mentira).

    python tests/test_sem_resposta.py   (ou pytest)
"""
import ast
import contextlib
import csv
import importlib.util
import io
import math
import os
import re
import statistics
import sys
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ler(*partes):
    with open(os.path.join(RAIZ, *partes), encoding="utf-8") as fh:
        return fh.read()


def test_roteiro_da_etapa_5_nao_nomeia_afirmacao():
    texto = ler("trilha", "05_a_ia_escreveu", "README.md")
    # o roteiro pode dizer que sao seis ("c1 a c6"), e mais nada
    achadas = re.findall(r"\bc[1-6]\b", texto.replace("c1 a c6", ""))
    assert not achadas, "o roteiro da etapa 5 nomeia %d afirmacao(oes)" % len(achadas)


def test_arquivo_de_resposta_da_etapa_5_nao_nomeia_afirmacao():
    achadas = re.findall(r"\bc[1-6]\b", ler("respostas", "etapa5.py"))
    assert not achadas, "respostas/etapa5.py nomeia %d afirmacao(oes)" % len(achadas)


def carregar_trilha():
    """liga/trilha.py com os vizinhos de mentira (sem pandas nem banco)."""
    def modulo(nome, **conteudo):
        m = types.ModuleType(nome)
        m.__dict__.update(conteudo)
        return m

    banco = modulo("liga.banco", A="", C="", F="", N="", R="", V="", RAIZ=RAIZ, valor=None)
    referencia = modulo("liga.referencia")
    dados = modulo("liga.dados", TOTAL_PEDIDOS=0)
    liga = modulo("liga", banco=banco, referencia=referencia, dados=dados)
    falsos = {"liga": liga, "liga.banco": banco, "liga.referencia": referencia, "liga.dados": dados}
    antes = {nome: sys.modules.get(nome) for nome in falsos}
    sys.modules.update(falsos)
    try:
        spec = importlib.util.spec_from_file_location("trilha_de_teste", os.path.join(RAIZ, "liga", "trilha.py"))
        trilha = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(trilha)
    finally:
        for nome, velho in antes.items():
            if velho is None:
                sys.modules.pop(nome, None)
            else:
                sys.modules[nome] = velho
    return trilha


def carregar_referencia():
    """liga/referencia.py sem numpy nem pandas: so o que ele guarda e a lista."""
    falsos = {"numpy": types.ModuleType("numpy"), "liga": types.ModuleType("liga"),
              "liga.dados": types.ModuleType("liga.dados")}
    falsos["liga.dados"].pedidos = None
    antes = {nome: sys.modules.get(nome) for nome in falsos}
    sys.modules.update(falsos)
    try:
        spec = importlib.util.spec_from_file_location("referencia_de_teste",
                                                      os.path.join(RAIZ, "liga", "referencia.py"))
        referencia = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(referencia)
    finally:
        for nome, velho in antes.items():
            if velho is None:
                sys.modules.pop(nome, None)
            else:
                sys.modules[nome] = velho
    return referencia


def arquivos(extensoes, pastas_fora):
    for pasta, subs, nomes in os.walk(RAIZ):
        subs[:] = [s for s in subs if s not in pastas_fora]
        for nome in nomes:
            if nome.endswith(extensoes):
                yield os.path.relpath(os.path.join(pasta, nome), RAIZ)


def test_o_codigo_nao_escreve_uma_lista_de_afirmacoes():
    """Nenhum conjunto, lista ou dicionario com so algumas das seis."""
    achados = []
    for arq in arquivos((".py",), (".git", "__pycache__", "saida", "tests", "respostas", "chamados")):
        for no in ast.walk(ast.parse(ler(arq))):
            itens = no.keys if isinstance(no, ast.Dict) else getattr(no, "elts", [])
            chaves = {i.value for i in itens if isinstance(i, ast.Constant)
                      and isinstance(i.value, str) and re.fullmatch(r"c[1-6]", i.value)}
            if 0 < len(chaves) < 6:
                achados.append("%s:%d" % (arq, no.lineno))
    assert not achados, "lista de afirmacoes escrita em " + ", ".join(achados)


def test_nenhum_texto_junta_as_inventadas():
    referencia = carregar_referencia()
    assert hasattr(referencia, "etapa5_erradas"), "a lista das inventadas tem de vir do resumo"
    certas = referencia.etapa5_erradas()
    assert 0 < len(certas) < 6, "o resumo da etapa 5 nao da uma lista plausivel"
    achados = []
    for arq in arquivos((".md", ".py", ".sh", ".txt", ".yml", ".yaml"),
                        (".git", "__pycache__", "saida", "respostas", "apresentacao", "chamados")):
        for n, linha in enumerate(ler(arq).splitlines(), 1):
            if set(re.findall(r"\bc[1-6]\b", linha)) == certas:
                achados.append("%s:%d" % (arq, n))
    assert not achados, "as inventadas aparecem juntas em " + ", ".join(achados)


def test_a_conferencia_da_etapa_5_conta_e_nao_nomeia():
    trilha = carregar_trilha()
    # afirmacoes de mentira: este arquivo tambem e publico
    trilha.referencia.etapa5_erradas = lambda: {"c2", "c4"}
    ref = {"c2": 10.0, "c4": 20.0}
    casos = [
        ({}, "falta marcar 2"),
        ({"c2": 0}, "falta marcar 1"),
        ({"c2": 0, "c4": 0, "c6": 0}, "marcou de errado 1 (essa está certa no texto)"),
        ({"c1": 0, "c6": 0}, "falta marcar 2; marcou de errado 2 (essas estão certas no texto)"),
    ]
    for erradas, detalhe in casos:
        linhas = trilha._etapa5({"erradas": erradas}, ref)
        assert linhas == [(False, "as afirmações inventadas ainda não estão certas: " + detalhe)], linhas
    assert all(ok for ok, _ in trilha._etapa5({"erradas": dict(ref)}, ref))


def test_exemplo_do_roteiro_4_fica_longe_das_respostas():
    with open(os.path.join(RAIZ, "carga", "dados", "pedidos.csv"), encoding="utf-8") as fh:
        pedidos = list(csv.DictReader(fh))
    respostas = []
    for valores in ([float(p["valor"]) for p in pedidos],
                    [float(p["valor"]) for p in pedidos
                     if p["regiao"] == "Sul" and p["dt_pedido"].startswith("2026")]):
        media = statistics.mean(valores)
        margem = 1.96 * statistics.stdev(valores) / math.sqrt(len(valores))
        respostas += [media, media - margem, media + margem]
    exemplo = [float(n) for n in re.findall(r"R\$ (\d+)", ler("trilha", "04_a_incerteza", "README.md"))]
    assert exemplo, "o exemplo do roteiro 4 sumiu"
    # 10% de folga: a conferencia aceita 3%
    perto = [n for n in exemplo if any(abs(n - r) <= 0.10 * r for r in respostas)]
    assert not perto, "%d numero(s) do exemplo perto da resposta" % len(perto)


def test_a_ultima_linha_da_etapa_reprovada_e_o_que_falta():
    """O app mostra a ultima linha da conferencia: ela tem de ser o que falta."""
    trilha = carregar_trilha()
    trilha.examinar = lambda n, estados=None: ([(False, "item que falta")], ["item que falta"])
    for n, _, _ in trilha.ETAPAS:
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            codigo = trilha.conferir(n)
        linhas = [l.strip() for l in saida.getvalue().splitlines() if l.strip()]
        assert codigo == 1 and "Travou?" in saida.getvalue(), saida.getvalue()
        assert linhas[-1] == "❌ Ainda não: item que falta", "etapa %d termina em: %s" % (n, linhas[-1][:80])


if __name__ == "__main__":
    falhas = 0
    for nome, teste in sorted(globals().items()):
        if not nome.startswith("test_"):
            continue
        try:
            teste()
            print("✅ %s" % nome)
        except AssertionError as e:
            falhas += 1
            print("❌ %s: %s" % (nome, str(e)[:300]))
    print("%d falha(s)" % falhas)
    sys.exit(1 if falhas else 0)
