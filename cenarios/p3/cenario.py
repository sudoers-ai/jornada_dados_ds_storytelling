# -*- coding: utf-8 -*-
"""p3: cada canal e medido num ano diferente (maca com laranja)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.share_canais"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _ref():
    df = sql("SELECT canal, sum(valor) AS receita FROM public.pedidos "
             "WHERE to_char(dt_pedido,'YYYY') = '2026' GROUP BY canal")
    total = df["receita"].sum()
    return {x.canal: 100.0 * float(x.receita) / float(total) for x in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/p3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"canal", "participacao_pct"} <= cols:
        r.append((False, "%s precisa das colunas canal e participacao_pct" % RES))
        return r
    tab = sql("SELECT canal, participacao_pct FROM %s" % RES)
    do_aluno = {x.canal: float(x.participacao_pct) for x in tab.itertuples()}
    ref = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa dos três canais: %s" % ", ".join(sorted(ref))))
        return r
    soma = sum(do_aluno.values())
    r.append((abs(soma - 100.0) <= 0.5, "as fatias somam %.1f%% (mesmo período, fecha 100%%)" % soma))
    erradas = [c for c in ref if abs(do_aluno[c] - ref[c]) > 0.3]
    r.append((not erradas, "cada canal é a participação de 2026 (mesmo período)"
              if not erradas else "a participação de %s não bate com 2026" % ", ".join(erradas)))
    return r
