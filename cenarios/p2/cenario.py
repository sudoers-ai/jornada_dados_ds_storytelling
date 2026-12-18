# -*- coding: utf-8 -*-
"""p2: um JOIN duplica linhas e infla a receita total."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.receita_regiao"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _ref():
    df = sql("SELECT regiao, sum(valor) AS receita FROM public.pedidos GROUP BY regiao")
    return {x.regiao: float(x.receita) for x in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/p2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"regiao", "receita"} <= cols:
        r.append((False, "%s precisa das colunas regiao e receita" % RES))
        return r
    tab = sql("SELECT regiao, receita FROM %s" % RES)
    do_aluno = {x.regiao: float(x.receita) for x in tab.itertuples()}
    ref = _ref()
    total_aluno = sum(do_aluno.values())
    total_ref = sum(ref.values())
    r.append((abs(total_aluno - total_ref) <= 1.0,
              "a soma geral é R$ %.2f (o faturamento real é R$ %.2f)" % (total_aluno, total_ref)))
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por região"))
        return r
    erradas = [g for g in ref if abs(do_aluno[g] - ref[g]) > 1.0]
    r.append((not erradas, "a receita de cada região bate (sem duplicar pedidos)"
              if not erradas else "a receita de %s está inflada (um JOIN duplicou linhas)" % ", ".join(erradas)))
    return r
