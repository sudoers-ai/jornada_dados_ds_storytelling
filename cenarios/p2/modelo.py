# -*- coding: utf-8 -*-
"""
Chamado p2: a receita por regiao.

Grava chamados.receita_regiao (regiao, receita). Rode:

    make rodar f=chamados/p2.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: o JOIN com a visao vendas_mensais casa cada pedido
# com VARIAS linhas (uma por mes/canal/categoria da regiao), e a soma dobra.
df = sql('''
    SELECT p.regiao, sum(p.valor) AS receita
    FROM public.pedidos p
    JOIN public.vendas_mensais v ON v.regiao = p.regiao
    GROUP BY p.regiao
''')

df[["regiao", "receita"]].to_sql(
    "receita_regiao", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d regiões em chamados.receita_regiao (soma geral: %.2f)" % (len(df), df["receita"].sum()))
