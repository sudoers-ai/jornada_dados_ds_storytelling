# -*- coding: utf-8 -*-
"""
Chamado p1: o painel da decisao.

Hoje despeja 20 indicadores. Enxugue para os que respondem "onde o alerta,
qual o canal", corrija os números e grave em chamados.painel (indicador, valor).

    make rodar f=chamados/p1.py
"""
import pandas as pd

from liga.banco import motor, sql

df = sql("SELECT regiao, canal, categoria, valor, to_char(dt_pedido,'YYYY') AS ano, "
         "to_char(date_trunc('month',dt_pedido),'YYYY-MM') AS mes FROM public.pedidos")
total = df["valor"].sum()

# ⚠️ vinte indicadores, muitos irrelevantes, e alguns dos importantes errados.
indicadores = {}
for reg in df["regiao"].unique():
    indicadores["receita_%s" % reg] = df[df["regiao"] == reg]["valor"].sum()
for can in df["canal"].unique():
    indicadores["pedidos_%s" % can] = (df["canal"] == can).sum()
for cat in df["categoria"].unique():
    indicadores["ticket_%s" % cat] = df[df["categoria"] == cat]["valor"].mean()
# os "da decisao" entram, mas calculados errado (media simples do ano todo, nao o trimestre)
indicadores["queda_sul_pct"] = 0.0
indicadores["app_share_2026_pct"] = 100.0 * df[df["canal"] == "app"]["valor"].sum() / total
indicadores["notebooks_share_pct"] = 100.0 * df[df["categoria"] == "Notebooks"]["valor"].sum() / total
indicadores["participacao_sudeste_pct"] = 100.0 * df[df["regiao"] == "Sudeste"]["valor"].sum() / total

pd.DataFrame({"indicador": list(indicadores), "valor": [float(v) for v in indicadores.values()]}).to_sql(
    "painel", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d indicadores em chamados.painel" % len(indicadores))
