# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks:

    from liga import sql, pedidos

    sql("SELECT ...")   -> um DataFrame com o resultado da consulta
    pedidos()           -> todos os pedidos de vendas, num DataFrame
"""
from liga.banco import executar, sql, valor      # noqa: F401
from liga.dados import pedidos                    # noqa: F401
