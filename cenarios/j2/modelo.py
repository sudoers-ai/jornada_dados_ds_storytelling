# -*- coding: utf-8 -*-
"""
Chamado j2: as fatias da pizza de categorias.

Grava chamados.fatias_categoria (categoria, participacao_pct). Rode:

    make rodar f=chamados/j2.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: a lista de categorias foi escrita a mao e esqueceu
# uma delas. Alem disso, a conta divide pelo total SO dessas categorias.
CATEGORIAS = ["Perifericos", "Componentes", "Notebooks", "Servicos"]

df = sql("SELECT categoria, sum(valor) AS receita FROM public.pedidos GROUP BY categoria")
df = df[df["categoria"].isin(CATEGORIAS)]
df["participacao_pct"] = 100.0 * df["receita"] / df["receita"].sum()

df[["categoria", "participacao_pct"]].to_sql(
    "fatias_categoria", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d categorias em chamados.fatias_categoria" % len(df))
