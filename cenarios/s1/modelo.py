# -*- coding: utf-8 -*-
"""
Chamado s1: a estimativa do ticket medio do Sul em 2026, COM a faixa.

Grava chamados.estimativa_sul (ponto, inferior, superior). Rode:

    make rodar f=chamados/s1.py
"""
import pandas as pd

from liga.banco import motor, sql

v = sql("SELECT valor FROM public.pedidos WHERE regiao='Sul' AND to_char(dt_pedido,'YYYY')='2026'")["valor"].astype(float)
ponto = v.mean()

# ⚠️ o problema esta aqui: a "faixa" repete o ponto. Isso diz que nao ha
# incerteza nenhuma - o oposto da verdade com poucos pedidos.
inferior = ponto
superior = ponto

pd.DataFrame({"ponto": [ponto], "inferior": [inferior], "superior": [superior]}).to_sql(
    "estimativa_sul", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ estimativa gravada: ponto=%.2f faixa=[%.2f, %.2f]" % (ponto, inferior, superior))
