# -*- coding: utf-8 -*-
"""
Chamado s3: os numeros oficiais, de uma fonte so.

Grava chamados.numeros_oficiais (metrica, valor). Rode:

    make rodar f=chamados/s3.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: cada numero sai de uma conta diferente.
#   receita_total exclui Brindes (um slide tinha filtrado);
#   pedidos conta regioes distintas (copiado de outra consulta);
#   receita_2026 esta certo.
receita_total = float(sql("SELECT sum(valor) v FROM public.pedidos WHERE categoria <> 'Brindes'")["v"][0])
pedidos = int(sql("SELECT count(DISTINCT regiao) n FROM public.pedidos")["n"][0])
receita_2026 = float(sql("SELECT sum(valor) v FROM public.pedidos WHERE to_char(dt_pedido,'YYYY')='2026'")["v"][0])

pd.DataFrame({"metrica": ["receita_total", "pedidos", "receita_2026"],
              "valor": [receita_total, float(pedidos), receita_2026]}).to_sql(
    "numeros_oficiais", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ números gravados")
