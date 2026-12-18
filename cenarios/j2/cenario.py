# -*- coding: utf-8 -*-
"""j2: a pizza de categorias perde uma fatia e nao fecha 100%."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.fatias_categoria"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _referencia():
    df = sql("SELECT categoria, sum(valor) AS receita FROM public.pedidos GROUP BY categoria")
    total = df["receita"].sum()
    return {x.categoria: 100.0 * float(x.receita) / float(total) for x in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/j2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"categoria", "participacao_pct"} <= cols:
        r.append((False, "%s precisa das colunas categoria e participacao_pct" % RES))
        return r
    tab = sql("SELECT categoria, participacao_pct FROM %s" % RES)
    ref = _referencia()
    do_aluno = {x.categoria: float(x.participacao_pct) for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        faltam = set(ref) - set(do_aluno)
        r.append((False, "falta(m) a(s) categoria(s): %s" % ", ".join(sorted(faltam)) if faltam
                  else "sobra categoria que não existe nos dados"))
        return r
    soma = sum(do_aluno.values())
    r.append((abs(soma - 100.0) <= 0.5, "as fatias somam %.1f%% (tem que fechar 100%%)" % soma))
    erradas = [c for c in ref if abs(do_aluno[c] - ref[c]) > 0.3]
    r.append((not erradas, "cada fatia é a participação na receita real"
              if not erradas else "a participação de %s não bate (divida pela receita TOTAL)" % ", ".join(erradas)))
    return r
