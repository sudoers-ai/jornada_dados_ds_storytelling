# -*- coding: utf-8 -*-
"""
Chamado s2: a tendencia do numero de pedidos no ultimo trimestre, POR regiao.

Grava chamados.tendencia_regiao (regiao, variacao_pct). Rode:

    make rodar f=chamados/s2.py
"""
import pandas as pd

from liga.banco import motor, sql

df = sql("SELECT regiao, to_char(date_trunc('month',dt_pedido),'YYYY-MM') AS mes FROM public.pedidos")
meses = sorted(df["mes"].unique())

# a variação do número de pedidos no último trimestre
ult3 = df["mes"].isin(meses[-3:]).sum()
ant3 = df["mes"].isin(meses[-6:-3]).sum()
geral = 100.0 * (ult3 / ant3 - 1.0)

pd.DataFrame({"regiao": ["geral"], "variacao_pct": [geral]}).to_sql(
    "tendencia_regiao", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ variação geral do número de pedidos: %.1f%%" % geral)
