# -*- coding: utf-8 -*-
"""s1: a estimativa veio sem faixa. Comunicar a incerteza (IC 95%)."""
import math
import numpy as np

from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.estimativa_sul"


def abrir():
    if not valor("SELECT count(*) FROM public.pedidos"):
        raise Recusa("os dados de vendas não estão carregados. Rode: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES, mostrar=False)


def _ref():
    v = sql("SELECT valor FROM public.pedidos WHERE regiao='Sul' AND to_char(dt_pedido,'YYYY')='2026'")["valor"].astype(float).to_numpy()
    ponto = v.mean()
    se = v.std(ddof=1) / math.sqrt(len(v))
    return ponto, ponto - 1.96 * se, ponto + 1.96 * se


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/s1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"ponto", "inferior", "superior"} <= cols:
        r.append((False, "%s precisa das colunas ponto, inferior e superior" % RES))
        return r
    linha = sql("SELECT ponto, inferior, superior FROM %s LIMIT 1" % RES)
    if linha.empty:
        r.append((False, "a tabela está vazia"))
        return r
    p, inf, sup = float(linha["ponto"][0]), float(linha["inferior"][0]), float(linha["superior"][0])
    rp, ri, rs = _ref()
    r.append((abs(p - rp) <= 1.0, "a estimativa pontual bate (R$ %.2f)" % p))
    r.append((inf < p < sup, "a faixa abre em torno do ponto (inferior < ponto < superior)"
              if inf < p < sup else "a faixa não abre: inferior e superior precisam cercar o ponto"))
    r.append((abs(inf - ri) <= 2.0 and abs(sup - rs) <= 2.0,
              "o IC 95%% bate com os dados (R$ %.2f a R$ %.2f)" % (inf, sup)
              if abs(inf - ri) <= 2.0 and abs(sup - rs) <= 2.0
              else "o IC 95%% ainda não bate (esperado ~R$ %.0f a ~R$ %.0f)" % (ri, rs)))
    return r
