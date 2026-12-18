# -*- coding: utf-8 -*-
"""
Os pedidos de vendas, prontos para analisar, e os totais fixos do dataset.

A foto dos dados e fixa (o CSV versionado), entao os totais nunca mudam: sao
eles que a conferencia usa para saber que ninguem mexeu nos dados.
"""
from liga.banco import sql

# os totais do dataset (carga/dados/pedidos.csv). Se mudarem, os dados foram alterados.
TOTAL_PEDIDOS = 2091
RECEITA_TOTAL = 1087586.19

REGIOES = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]
CANAIS = ["loja", "site", "app"]
CATEGORIAS = ["Perifericos", "Componentes", "Notebooks", "Servicos", "Brindes"]


def pedidos():
    """Todos os pedidos, num DataFrame (id_pedido, dt_pedido, regiao, canal, categoria, valor)."""
    df = sql("SELECT id_pedido, dt_pedido, regiao, canal, categoria, valor FROM public.pedidos ORDER BY id_pedido")
    df["dt_pedido"] = df["dt_pedido"].astype("datetime64[ns]")
    df["valor"] = df["valor"].astype(float)
    df["mes"] = df["dt_pedido"].dt.strftime("%Y-%m")
    df["ano"] = df["dt_pedido"].dt.strftime("%Y")
    return df
