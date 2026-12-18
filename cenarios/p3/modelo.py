# -*- coding: utf-8 -*-
"""
Chamado p3: a participacao dos canais.

Grava chamados.share_canais (canal, participacao_pct). Rode:

    make rodar f=chamados/p3.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: cada canal pega um ano diferente. O app usa 2026, a
# loja usa 2025 e o site usa o periodo inteiro. Sao bases diferentes.
app = sql("SELECT sum(valor) v FROM public.pedidos WHERE canal='app'  AND to_char(dt_pedido,'YYYY')='2026'")["v"][0]
loja = sql("SELECT sum(valor) v FROM public.pedidos WHERE canal='loja' AND to_char(dt_pedido,'YYYY')='2025'")["v"][0]
site = sql("SELECT sum(valor) v FROM public.pedidos WHERE canal='site'")["v"][0]
total = app + loja + site

df = pd.DataFrame({"canal": ["app", "loja", "site"],
                   "participacao_pct": [100.0 * app / total, 100.0 * loja / total, 100.0 * site / total]})
df.to_sql("share_canais", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ 3 canais em chamados.share_canais")
