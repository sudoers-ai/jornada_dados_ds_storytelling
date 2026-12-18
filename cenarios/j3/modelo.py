# -*- coding: utf-8 -*-
"""
Chamado j3: a serie de receita mensal do Sul.

Grava chamados.serie_sul (mes, receita). Rode:

    make rodar f=chamados/j3.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: o HAVING corta os meses de receita baixa, e esses
# meses somem da linha — viram buracos no eixo do tempo.
df = sql('''
    SELECT to_char(date_trunc('month', dt_pedido), 'YYYY-MM') AS mes,
           sum(valor) AS receita
    FROM public.pedidos
    WHERE regiao = 'Sul'
    GROUP BY 1
    HAVING sum(valor) >= 5000
    ORDER BY 1
''')

df[["mes", "receita"]].to_sql(
    "serie_sul", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d meses em chamados.serie_sul" % len(df))
