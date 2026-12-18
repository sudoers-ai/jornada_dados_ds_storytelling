# -*- coding: utf-8 -*-
"""j3: a serie mensal do Sul perde meses de receita baixa (buracos no eixo do tempo)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.serie_sul"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _referencia():
    df = sql("SELECT to_char(date_trunc('month', dt_pedido), 'YYYY-MM') AS mes, sum(valor) AS receita "
             "FROM public.pedidos WHERE regiao = 'Sul' GROUP BY 1")
    return {x.mes: float(x.receita) for x in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/j3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"mes", "receita"} <= cols:
        r.append((False, "%s precisa das colunas mes e receita" % RES))
        return r
    tab = sql("SELECT mes::text AS mes, receita FROM %s" % RES)
    do_aluno = {str(x.mes)[:7]: float(x.receita) for x in tab.itertuples()}
    ref = _referencia()
    r.append((len(do_aluno) == len(ref), "a série tem %d meses (deveriam ser %d, sem buracos)"
              % (len(do_aluno), len(ref))))
    faltam = sorted(set(ref) - set(do_aluno))
    if faltam:
        r.append((False, "faltam meses na linha: %s" % ", ".join(faltam[:4])))
        return r
    erradas = [m for m in ref if abs(do_aluno.get(m, -1) - ref[m]) > 1.0]
    r.append((not erradas, "a receita de cada mês do Sul bate com os dados"
              if not erradas else "a receita de %s não bate" % ", ".join(erradas[:4])))
    return r
