# -*- coding: utf-8 -*-
"""p1: um painel com 20 indicadores e nenhuma resposta. Enxugar e acertar."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.painel"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _ref():
    df = sql("SELECT regiao, canal, categoria, valor, to_char(dt_pedido,'YYYY') AS ano, "
             "to_char(date_trunc('month',dt_pedido),'YYYY-MM') AS mes FROM public.pedidos")
    total = df["valor"].sum()
    rec_reg = df.groupby("regiao")["valor"].sum()
    meses = sorted(df["mes"].unique())
    sul = df[df["regiao"] == "Sul"]
    ult3 = sul[sul["mes"].isin(meses[-3:])]["valor"].sum()
    ant3 = sul[sul["mes"].isin(meses[-6:-3])]["valor"].sum()
    s26 = df[df["ano"] == "2026"]
    return {
        "queda_sul_pct": 100.0 * (1.0 - ult3 / ant3),
        "app_share_2026_pct": 100.0 * s26[s26["canal"] == "app"]["valor"].sum() / s26["valor"].sum(),
        "notebooks_share_pct": 100.0 * df[df["categoria"] == "Notebooks"]["valor"].sum() / total,
        "participacao_sudeste_pct": 100.0 * rec_reg["Sudeste"] / total,
    }


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/p1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"indicador", "valor"} <= cols:
        r.append((False, "%s precisa das colunas indicador e valor" % RES))
        return r
    tab = sql("SELECT indicador, valor FROM %s" % RES)
    do_aluno = {str(x.indicador): float(x.valor) for x in tab.itertuples()}
    ref = _ref()
    r.append((len(do_aluno) <= 6, "o painel tem %d indicadores (no máximo 6: só os que decidem)" % len(do_aluno)))
    faltam = [k for k in ref if k not in do_aluno]
    if faltam:
        r.append((False, "falta(m) o(s) indicador(es) da decisão: %s" % ", ".join(faltam)))
        return r
    erradas = [k for k in ref if abs(do_aluno[k] - ref[k]) > max(0.3, abs(ref[k]) * 0.02)]
    r.append((not erradas, "os quatro indicadores da decisão batem com os dados"
              if not erradas else "o valor de %s ainda não bate" % ", ".join(erradas)))
    return r
