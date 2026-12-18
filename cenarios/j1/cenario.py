# -*- coding: utf-8 -*-
"""j1: a comparacao entre regioes esta exagerada (eixo truncado, em numero)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.comparacao_regioes"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _referencia():
    df = sql("SELECT regiao, sum(valor) AS receita FROM public.pedidos GROUP BY regiao")
    menor = df["receita"].min()
    return {r.regiao: (float(r.receita), float(r.receita) / float(menor)) for r in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/j1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"regiao", "receita", "vezes_vs_menor"} <= cols:
        r.append((False, "%s precisa das colunas regiao, receita e vezes_vs_menor" % RES))
        return r
    tab = sql("SELECT regiao, receita, vezes_vs_menor FROM %s" % RES)
    ref = _referencia()
    do_aluno = {x.regiao: (float(x.receita), float(x.vezes_vs_menor)) for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por região (%s)" % ", ".join(sorted(ref))))
        return r
    erradas_rec = [g for g in ref if abs(do_aluno[g][0] - ref[g][0]) > 1.0]
    erradas_vez = [g for g in ref if abs(do_aluno[g][1] - ref[g][1]) > 0.02]
    if erradas_rec:
        r.append((False, "a receita de %s não bate com os dados" % ", ".join(erradas_rec)))
    else:
        r.append((True, "a receita de cada região bate com os dados"))
    if erradas_vez:
        pior = max(do_aluno.values(), key=lambda v: v[1])[1]
        r.append((False, "a comparação ainda exagera (a maior razão deu %.1fx; o honesto é "
                         "receita ÷ menor região, ~4,7x)" % pior))
    else:
        r.append((True, "cada região está como múltiplo honesto da menor (sem piso que infla)"))
    return r
