# -*- coding: utf-8 -*-
"""
O que o aluno recebe nao diz quais afirmacoes da etapa 5 foram inventadas (nem o
valor certo delas), o codigo nao guarda essa lista escrita, nem os defeitos da
etapa 1, as palavras da etapa 3 e a regiao da etapa 6, o exemplo do roteiro 4 nao
e a resposta, e a ultima linha de uma etapa reprovada e o que falta. Roda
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
import tokenize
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


def opcoes_dos_dados():
    """REGIOES, CANAIS e CATEGORIAS de liga/dados.py, sem importar (pede pandas)."""
    listas = {}
    for no in ast.parse(ler("liga", "dados.py")).body:
        if isinstance(no, ast.Assign) and getattr(no.targets[0], "id", "") in ("REGIOES", "CANAIS", "CATEGORIAS"):
            listas[no.targets[0].id] = ast.literal_eval(no.value)
    return listas


def carregar_referencia():
    """liga/referencia.py sem numpy nem pandas: so o que ele guarda, sem as contas."""
    falsos = {"numpy": types.ModuleType("numpy"), "liga": types.ModuleType("liga"),
              "liga.dados": types.ModuleType("liga.dados")}
    falsos["liga.dados"].pedidos = None
    falsos["liga.dados"].__dict__.update(opcoes_dos_dados())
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


GRAFICOS = ("g1", "g2", "g3", "g4", "g5")
PALAVRAS = {"regiao_em_alerta": "REGIOES", "canal_em_alta": "CANAIS", "categoria_lider": "CATEGORIAS"}
ESCOLHAS = tuple(PALAVRAS) + ("recomendacao_regiao",)


def test_o_codigo_nao_escreve_as_escolhas():
    """Nenhum defeito junto do seu grafico, nenhuma palavra ou regiao escrita."""
    codigos = set(carregar_referencia().CODIGOS_DEFEITO)
    palavras = {o for lista in opcoes_dos_dados().values() for o in lista}

    def escrita(chave, valor):
        if not (isinstance(valor, ast.Constant) and isinstance(valor.value, str)):
            return False
        return (chave in ESCOLHAS and valor.value in palavras) or (chave in GRAFICOS and valor.value in codigos)

    achados = []
    for arq in arquivos((".py",), (".git", "__pycache__", "saida", "tests", "respostas", "chamados")):
        for no in ast.walk(ast.parse(ler(arq))):
            pares = []
            if isinstance(no, ast.Dict):
                pares = [(k.value, v) for k, v in zip(no.keys, no.values) if isinstance(k, ast.Constant)]
            elif isinstance(no, ast.Assign):
                for alvo in no.targets:
                    if isinstance(alvo, ast.Name):
                        pares.append((alvo.id, no.value))
                    elif isinstance(alvo, ast.Subscript) and isinstance(alvo.slice, ast.Constant):
                        pares.append((alvo.slice.value, no.value))
            elif isinstance(no, ast.keyword):
                pares = [(no.arg, no.value)]
            if any(escrita(chave, valor) for chave, valor in pares):
                achados.append("%s:%d" % (arq, getattr(no, "lineno", 0)))
    assert not achados, "resposta escrita em " + ", ".join(achados)


def test_o_catalogo_de_defeitos_nao_segue_a_ordem_dos_graficos():
    codigos = list(carregar_referencia().CODIGOS_DEFEITO)
    assert codigos == sorted(codigos), "o catalogo de defeitos tem de estar em ordem alfabetica"


def test_o_exemplo_da_etapa_1_so_identifica_cada_grafico():
    with tokenize.open(os.path.join(RAIZ, "exemplos", "graficos_ruins.py")) as fh:
        comentarios = [t.string for t in tokenize.generate_tokens(fh.readline)
                       if t.type == tokenize.COMMENT and "coding" not in t.string]
    # nao mostra o comentario na falha: ele pode ser a resposta
    assert comentarios == ["# " + g for g in GRAFICOS], "comentario do exemplo diz mais que o grafico"


TITULOS = ["g1 - Receita por região", "g2 - Pedidos por categoria", "g3 - Receita do Sul",
           "g4 - Receita por região e canal", "g5 - Receita e pedidos por mês"]


def test_os_titulos_do_exemplo_da_etapa_1_so_dizem_o_assunto():
    titulos = re.findall(r'plt\.title\("([^"]*)"\)', ler("exemplos", "graficos_ruins.py"))
    # nao mostra o titulo na falha: ele pode ser a resposta
    diferentes = [g for g, achado, certo in zip(GRAFICOS, titulos, TITULOS) if achado != certo]
    assert len(titulos) == len(TITULOS) and not diferentes, "titulo alem do assunto em " + ", ".join(diferentes)


def test_os_pedidos_de_numero_da_etapa_1_nao_destacam_palavra():
    pedidos = re.findall(r'(?m)^\s*"(g[1-5])": None,\s*#\s*(.+)$', ler("respostas", "etapa1.py"))
    # nao mostra o comentario na falha: ele pode ser a resposta
    assert tuple(g for g, _ in pedidos) == GRAFICOS, "cada grafico tem um pedido de numero"
    destacados = [g for g, texto in pedidos if re.search(r"\b[^\W\d_a-z]{2,}\b", texto)]
    assert not destacados, "palavra em destaque no pedido de " + ", ".join(destacados)


def listas_de_codigos(*partes):
    """Os codigos de defeito de cada linha que cita mais de um, na ordem escrita."""
    codigo = r"\b(?:%s)\b" % "|".join(carregar_referencia().CODIGOS_DEFEITO)
    achadas = [re.findall(codigo, linha) for linha in ler(*partes).splitlines()]
    return [lista for lista in achadas if len(lista) > 1]


def test_o_roteiro_da_etapa_1_lista_os_codigos_em_ordem_alfabetica():
    codigos = sorted(carregar_referencia().CODIGOS_DEFEITO)
    listas = listas_de_codigos("trilha", "01_o_grafico_certo", "README.md")
    assert listas == [codigos], "o roteiro da etapa 1 tem de listar os codigos em ordem alfabetica"


def test_o_arquivo_de_resposta_da_etapa_1_lista_os_codigos_em_ordem_alfabetica():
    codigos = sorted(carregar_referencia().CODIGOS_DEFEITO)
    listas = listas_de_codigos("respostas", "etapa1.py")
    assert listas == [codigos], "respostas/etapa1.py tem de listar os codigos em ordem alfabetica"


def referencia_sem_contas():
    """liga/referencia.py com as contas de mentira, para chamar etapa1, 3 e 6."""
    referencia = carregar_referencia()
    assert hasattr(referencia, "etapa1_defeitos"), "as escolhas tem de vir do resumo"
    referencia._receita_regiao = lambda df: {"Sudeste": 2.0, "Norte": 1.0}
    referencia._share_categoria = lambda df, categoria: 1.0
    referencia._share_regiao = lambda df, regiao: 1.0
    referencia._queda_sul_pct = lambda df: 1.0
    referencia._crescimento_receita_pct = lambda df: 1.0
    return referencia


def test_as_escolhas_vem_do_resumo():
    referencia = referencia_sem_contas()
    opcoes = opcoes_dos_dados()
    defeitos = referencia.etapa1(None)["defeitos"]
    assert tuple(defeitos) == GRAFICOS and set(defeitos.values()) <= set(referencia.CODIGOS_DEFEITO)
    painel = referencia.etapa3(None)
    for chave, lista in PALAVRAS.items():
        assert painel[chave] in opcoes[lista], "%s fora das opcoes" % chave
    assert referencia.etapa6(None)["recomendacao_regiao"] in opcoes["REGIOES"]
    for chave in GRAFICOS + ESCOLHAS:
        certo, referencia._RESUMOS[chave] = referencia._RESUMOS[chave], "0" * 64
        try:
            for n in (1, 3, 6):
                getattr(referencia, "etapa%d" % n)(None)
        except RuntimeError:
            pass
        else:
            raise AssertionError("o resumo de %s nao e usado" % chave)
        referencia._RESUMOS[chave] = certo


def test_a_conferencia_aceita_uma_opcao_por_escolha():
    """Uma so das opcoes passa, com maiusculas e espacos a mais; as outras nao."""
    referencia, trilha, opcoes = referencia_sem_contas(), carregar_trilha(), opcoes_dos_dados()
    ref = {n: getattr(referencia, "etapa%d" % n)(None) for n in (1, 3, 6)}

    def variacoes(opcao):
        return (opcao, opcao.upper(), opcao.lower(), "  %s\n" % opcao.title())

    def uma_so(nome, lista, passa):
        aceitas = [o for o in lista if passa(o)]
        assert len(aceitas) == 1, "%s: %d opcoes aceitas" % (nome, len(aceitas))
        assert all(passa(v) for v in variacoes(aceitas[0])), "%s: recusou outra grafia" % nome
        assert not passa(aceitas[0] + "x"), "%s: aceitou texto a mais" % nome

    for i, g in enumerate(GRAFICOS):
        uma_so(g, referencia.CODIGOS_DEFEITO,
               lambda o: trilha._etapa1({"defeitos": {g: o}}, ref[1])[2 * i][0])
    for i, (chave, lista) in enumerate(PALAVRAS.items()):
        uma_so(chave, opcoes[lista], lambda o: trilha._etapa3({chave: o}, ref[3])[i][0])
    trilha.APRESENTACAO = os.path.join(RAIZ, "apresentacao", "apresentacao.md")
    uma_so("recomendacao_regiao", opcoes["REGIOES"],
           lambda o: trilha._etapa6({"recomendacao_regiao": o}, ref[6])[1][0])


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
