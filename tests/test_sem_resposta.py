# -*- coding: utf-8 -*-
"""
O que o aluno recebe nao diz quais afirmacoes da etapa 5 foram inventadas (nem o
valor certo delas), e a ultima linha de uma etapa reprovada e o que falta. Roda
sem Docker (a conferencia e testada com vizinhos de mentira).

    python tests/test_sem_resposta.py   (ou pytest)
"""
import contextlib
import importlib.util
import io
import os
import re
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
