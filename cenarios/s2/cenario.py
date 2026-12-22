# -*- coding: utf-8 -*-
"""s2: a media geral esconde a queda de uma regiao. Quebrar por regiao.

A medida e o NUMERO DE PEDIDOS: nele o total fica estavel e so o Sul despenca. Na
receita, puxada por poucos notebooks caros, quase todas as regioes caem juntas e a
historia do chamado nao existe (tests/test_chamados_coerentes.py guarda isso).
"""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.tendencia_regiao"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _ref():
    """(a variacao do numero de pedidos por regiao, a variacao geral), em %."""
    df = sql("SELECT regiao, to_char(date_trunc('month',dt_pedido),'YYYY-MM') AS mes FROM public.pedidos")
    meses = sorted(df["mes"].unique())

    def variacao(sub):
        return 100.0 * (sub["mes"].isin(meses[-3:]).sum() / sub["mes"].isin(meses[-6:-3]).sum() - 1.0)

    return {reg: variacao(df[df["regiao"] == reg]) for reg in df["regiao"].unique()}, variacao(df)


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/s2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"regiao", "variacao_pct"} <= cols:
        r.append((False, "%s precisa das colunas regiao e variacao_pct" % RES))
        return r
    tab = sql("SELECT regiao, variacao_pct FROM %s" % RES)
    do_aluno = {x.regiao: float(x.variacao_pct) for x in tab.itertuples()}
    ref, geral = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por região (não um 'geral' só): %s" % ", ".join(sorted(ref))))
        return r
    erradas = [g for g in ref if abs(do_aluno[g] - ref[g]) > 0.5]
    r.append((not erradas, "a variação do número de pedidos de cada região bate com os dados"
              if not erradas else "a variação de %s não bate com o número de pedidos" % ", ".join(erradas)))
    if not erradas:
        sul = do_aluno.get("Sul", 0.0)
        r.append((sul < -10.0, "a quebra revela a queda de pedidos do Sul (%.1f%%), que o total (%.1f%%) escondia" % (sul, geral)))
    return r
