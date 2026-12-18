# -*- coding: utf-8 -*-
"""s3: numeros oficiais que nao batem entre si. Uma fonte so."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.numeros_oficiais"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _ref():
    total = float(sql("SELECT sum(valor) v FROM public.pedidos")["v"][0])
    pedidos = int(sql("SELECT count(*) n FROM public.pedidos")["n"][0])
    r2026 = float(sql("SELECT sum(valor) v FROM public.pedidos WHERE to_char(dt_pedido,'YYYY')='2026'")["v"][0])
    return {"receita_total": total, "pedidos": float(pedidos), "receita_2026": r2026}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/s3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"metrica", "valor"} <= cols:
        r.append((False, "%s precisa das colunas metrica e valor" % RES))
        return r
    tab = sql("SELECT metrica, valor FROM %s" % RES)
    do_aluno = {str(x.metrica): float(x.valor) for x in tab.itertuples()}
    ref = _ref()
    faltam = [k for k in ref if k not in do_aluno]
    if faltam:
        r.append((False, "faltam métricas: %s" % ", ".join(faltam)))
        return r
    for k in ref:
        tol = 1.0 if k != "pedidos" else 0.5
        ok = abs(do_aluno[k] - ref[k]) <= tol
        r.append((ok, "%s: %.2f (bate com a fonte única)" % (k, do_aluno[k]) if ok
                  else "%s: %.2f não bate (esperado %.2f)" % (k, do_aluno[k], ref[k])))
    return r
