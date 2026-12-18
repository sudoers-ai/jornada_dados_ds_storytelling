# -*- coding: utf-8 -*-
"""
Desenha os cinco graficos RUINS da etapa 1, a partir dos dados de vendas.
Salva os PNG em saida/. Rode:

    make rodar f=exemplos/graficos_ruins.py

Depois abra os arquivos em saida/ e aponte o defeito de cada um (g1 a g5) em
respostas/etapa1.py. A versao honesta de cada gráfico é trabalho seu, no
JupyterLab.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from liga.dados import pedidos

SAIDA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "saida")
os.makedirs(SAIDA, exist_ok=True)
df = pedidos()


def salvar(nome):
    caminho = os.path.join(SAIDA, nome)
    plt.tight_layout()
    plt.savefig(caminho)
    plt.close()
    print("  salvo: saida/%s" % nome)


# g1: barras de receita por regiao com o eixo comecando em 400 mil (eixo truncado)
rec = df.groupby("regiao")["valor"].sum().sort_values(ascending=False)
plt.figure()
plt.bar(rec.index, rec.values)
plt.ylim(400000, rec.max() * 1.02)
plt.title("g1 - Receita por região")
salvar("g1.png")

# g2: pizza de categorias por NUMERO de pedidos (grandeza errada: devia ser receita)
qtd = df.groupby("categoria")["id_pedido"].count()
plt.figure()
plt.pie(qtd.values, labels=qtd.index, autopct="%1.0f%%")
plt.title("g2 - Categorias por número de pedidos")
salvar("g2.png")

# g3: a evolucao mensal do Sul desenhada como PIZZA (tipo errado)
sul = df[df["regiao"] == "Sul"].groupby("mes")["valor"].sum()
plt.figure()
plt.pie(sul.values, labels=sul.index)
plt.title("g3 - Receita do Sul mês a mês")
salvar("g3.png")

# g4: pizza com as 15 fatias regiao x canal (muitas fatias)
rc = df.groupby(["regiao", "canal"])["valor"].sum()
plt.figure()
plt.pie(rc.values, labels=["%s/%s" % (a, b) for a, b in rc.index])
plt.title("g4 - Receita por região e canal")
salvar("g4.png")

# g5: receita e numero de pedidos no MESMO eixo, cores que confundem (escala dupla)
por_mes = df.groupby("mes").agg(receita=("valor", "sum"), pedidos=("id_pedido", "count"))
plt.figure()
plt.plot(range(len(por_mes)), por_mes["receita"].values, color="orange", label="receita")
plt.plot(range(len(por_mes)), por_mes["pedidos"].values, color="red", label="pedidos")
plt.legend()
plt.title("g5 - Receita e pedidos por mês (mesmo eixo)")
salvar("g5.png")

print("Pronto. Abra os cinco PNG em saida/ e aponte o defeito de cada um em respostas/etapa1.py")
