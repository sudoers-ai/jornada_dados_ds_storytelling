# -*- coding: utf-8 -*-
"""
Chamado j1: a comparacao de receita entre regioes.

Grava chamados.comparacao_regioes com a receita e quantas vezes cada regiao
e a MENOR regiao. Rode:

    make rodar f=chamados/j1.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: o grafico comecava o eixo em R$ 400 mil. Em numero,
# isso vira "subtrair um piso" antes de dividir — e e isso que infla a razao.
PISO = 400000.0

df = sql("SELECT regiao, sum(valor) AS receita FROM public.pedidos GROUP BY regiao")
ajustada = df["receita"] - PISO
menor = ajustada.min()
df["vezes_vs_menor"] = ajustada / menor

df[["regiao", "receita", "vezes_vs_menor"]].to_sql(
    "comparacao_regioes", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d regiões em chamados.comparacao_regioes" % len(df))
