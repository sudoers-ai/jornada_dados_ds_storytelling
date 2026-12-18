# -*- coding: utf-8 -*-
"""
Gera os dados da Liga Sudoers para a disciplina de Storytelling.

Determinístico: mesma semente, mesmas versões -> os mesmos bytes em qualquer
máquina. Usa só a biblioteca padrão (random), então não depende de numpy.

    python3 gerador/gerar_dados.py            escreve carga/dados/pedidos.csv

O CSV é versionado no repositório: é o contrato dos números. A conferência
refaz as contas em cima dele, então ninguém precisa rodar este gerador.
"""
import csv
import os
import random
from datetime import date, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, "carga", "dados", "pedidos.csv")
SEMENTE = 20260101

REGIOES = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]
CANAIS = ["loja", "site", "app"]
CATEGORIAS = ["Perifericos", "Componentes", "Notebooks", "Servicos", "Brindes"]

# 24 meses: 2025-01 a 2026-12
MESES = []
y, m = 2025, 1
for _ in range(24):
    MESES.append(date(y, m, 1))
    m += 1
    if m == 13:
        m, y = 1, y + 1

# pedidos-base por regiao, por mes (o tamanho de cada regiao)
BASE = {"Norte": 6, "Nordeste": 14, "Centro-Oeste": 10, "Sudeste": 34, "Sul": 18}

# ticket-medio por categoria (R$) e peso na escolha da categoria
TICKET = {"Perifericos": 180.0, "Componentes": 520.0, "Notebooks": 3200.0,
          "Servicos": 90.0, "Brindes": 25.0}
PESO_CAT = {"Perifericos": 32, "Componentes": 24, "Notebooks": 10, "Servicos": 18, "Brindes": 16}


def fator_tendencia(regiao, i):
    """Multiplicador do volume no mes i (0..23)."""
    f = 1.0
    if regiao == "Nordeste":
        f *= 1.0 + 0.020 * i            # cresce devagar e sempre
    if regiao == "Sudeste":
        f *= 1.0 + 0.008 * i
    if regiao == "Sul":
        # vinha estável e DESPENCA nos tres ultimos meses (o conflito do caso)
        if i >= 21:
            f *= 0.55
    if regiao == "Norte":
        f *= 1.0 + 0.004 * i
    return f


def peso_canal(i):
    """O app ganha participacao com o tempo; a loja perde."""
    app = 20 + i * 1.6
    loja = 50 - i * 1.0
    site = 100 - app - loja
    return {"loja": max(loja, 5.0), "site": max(site, 5.0), "app": app}


def main():
    rnd = random.Random(SEMENTE)
    linhas = []
    id_pedido = 100000
    for i, mes in enumerate(MESES):
        dias = (date(mes.year + (mes.month // 12), (mes.month % 12) + 1, 1) - mes).days
        pcanal = peso_canal(i)
        for regiao in REGIOES:
            n = BASE[regiao] * fator_tendencia(regiao, i)
            # ruido determinístico pequeno
            n = int(round(n * (0.9 + 0.2 * rnd.random())))
            for _ in range(n):
                id_pedido += 1
                dia = rnd.randint(1, dias)
                dt = mes + timedelta(days=dia - 1)
                canal = rnd.choices(CANAIS, weights=[pcanal[c] for c in CANAIS])[0]
                cat = rnd.choices(CATEGORIAS, weights=[PESO_CAT[c] for c in CATEGORIAS])[0]
                base = TICKET[cat]
                valor = round(base * (0.6 + 0.8 * rnd.random()), 2)
                linhas.append((id_pedido, dt.isoformat(), regiao, canal, cat, valor))
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    with open(SAIDA, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id_pedido", "dt_pedido", "regiao", "canal", "categoria", "valor"])
        w.writerows(linhas)
    print("%d pedidos -> %s" % (len(linhas), os.path.relpath(SAIDA, RAIZ)))


if __name__ == "__main__":
    main()
