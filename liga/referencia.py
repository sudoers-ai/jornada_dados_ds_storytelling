# -*- coding: utf-8 -*-
"""
A fonte unica dos numeros certos: tudo e calculado a partir dos dados, nunca
escrito a mao. A conferencia (liga/trilha.py)
usa estas contas. Troque o dado, e os numeros certos mudam junto.

A conferencia confere os NUMEROS. A apresentacao - a narrativa, a escolha do
grafico - nao sai daqui: ela vai para o Cogno, que pede a validacao do professor.
"""
import hashlib
import itertools
import math

import numpy as np

from liga.dados import CANAIS, CATEGORIAS, REGIOES, pedidos

# ---- o catalogo de defeitos de grafico (etapa 1) -------------------------
# Cada grafico ruim tem UM defeito principal. Os codigos sao estes:
# em ordem alfabetica, para a ordem nao dizer nada sobre os graficos
CODIGOS_DEFEITO = {
    "eixo_truncado":  "o eixo não começa no zero e exagera a diferença",
    "escala_dupla":   "duas grandezas no mesmo eixo, com cores que confundem",
    "grandeza_errada": "mostra contagem onde o que decide é o valor (ou o contrário)",
    "muitas_fatias":  "fatias demais: ninguém compara 15 pedaços de pizza",
    "tipo_errado":    "o tipo de gráfico não serve para a pergunta (ex.: pizza para evolução no tempo)",
}

# ---- as respostas que sao uma escolha entre poucas opcoes ----------------
# o defeito de cada grafico (etapa 1), as palavras da etapa 3 e a regiao da
# etapa 6 nao ficam escritos: so um resumo com sal de cada uma
_SAL_ESCOLHA = "ds_storytelling/escolha"
_RESUMOS = {
    "g1": "97d2cce722090f2d5a64f2356bb7cbeebf15f9d1dba51b2cec23b4555fd45cec",
    "g2": "4a24d0b3e02258ed08421c7d11a689353a3bd92cb659248e12ff2915b2e8898c",
    "g3": "dacb18ebdc4a88562de155dfd062a61c60a860dba658c8f4d5370f40df0210fe",
    "g4": "3b5105d34a2cb70aa28f34fc0c1becda7adad3543a820841b4f5053777d17700",
    "g5": "bba35455695e5f1e28fac91bf3c8a0b36f16373c5ef2a0a329347285d26083f1",
    "regiao_em_alerta": "971f0aa81ada8abbe1e79099b4871598f87d38ea98af536d6dbe3887a08b4640",
    "canal_em_alta": "299f64bc742c84f41ef5c2192dc625484497550bedff3afab4445407c20a6d7d",
    "categoria_lider": "32c86852d14c6052d130e0d871dc59f2fb085867fc5c858313e2fabdc312a84b",
    "recomendacao_regiao": "02ff12ee1f7054919ebdd7e09a61a3311e4601da8b88246bb9307a31a4dd3cca",
}


def _resumo_escolha(chave, opcao):
    return hashlib.sha256(("%s/%s:%s" % (_SAL_ESCOLHA, chave, opcao)).encode("utf-8")).hexdigest()


def _escolha(chave, opcoes):
    for opcao in opcoes:
        if _resumo_escolha(chave, opcao) == _RESUMOS[chave]:
            return opcao
    raise RuntimeError("o resumo de %s não corresponde a nenhuma opção" % chave)


def etapa1_defeitos():
    return {g: _escolha(g, CODIGOS_DEFEITO) for g in ("g1", "g2", "g3", "g4", "g5")}


def etapa3_palavras():
    return {
        "regiao_em_alerta": _escolha("regiao_em_alerta", REGIOES),
        "canal_em_alta": _escolha("canal_em_alta", CANAIS),
        "categoria_lider": _escolha("categoria_lider", CATEGORIAS),
    }


def etapa6_regiao():
    return _escolha("recomendacao_regiao", REGIOES)


def _meses(df):
    return sorted(df["mes"].unique())


def _receita_regiao(df):
    return df.groupby("regiao")["valor"].sum()


def _receita_ano(df, ano):
    return df[df["ano"] == ano]["valor"].sum()


def _queda_sul_pct(df):
    """Quanto a receita do Sul caiu no ultimo trimestre (3 meses) ante os 3 anteriores, em %."""
    m = _meses(df)
    sul = df[df["regiao"] == "Sul"]
    ult3 = sul[sul["mes"].isin(m[-3:])]["valor"].sum()
    ant3 = sul[sul["mes"].isin(m[-6:-3])]["valor"].sum()
    return 100.0 * (1.0 - ult3 / ant3)


def _variacao_sul_pct(df):
    """A variacao do Sul no ultimo trimestre (negativa, porque caiu)."""
    return -_queda_sul_pct(df)


def _share_canal_ano(df, canal, ano):
    sub = df[df["ano"] == ano]
    return 100.0 * sub[sub["canal"] == canal]["valor"].sum() / sub["valor"].sum()


def _ganho_app_pp(df):
    return _share_canal_ano(df, "app", "2026") - _share_canal_ano(df, "app", "2025")


def _share_categoria(df, cat):
    return 100.0 * df[df["categoria"] == cat]["valor"].sum() / df["valor"].sum()


def _share_regiao(df, reg):
    return 100.0 * df[df["regiao"] == reg]["valor"].sum() / df["valor"].sum()


def _crescimento_receita_pct(df):
    return 100.0 * (_receita_ano(df, "2026") / _receita_ano(df, "2025") - 1.0)


def _ic95(valores):
    """Estimativa pontual (media) e o intervalo de confianca de 95%: media +- 1,96 * erro padrao."""
    v = np.asarray(valores, dtype=float)
    media = v.mean()
    se = v.std(ddof=1) / math.sqrt(len(v))
    return media, media - 1.96 * se, media + 1.96 * se


# ---- as respostas certas de cada etapa -----------------------------------
def etapa1(df):
    return {
        "defeitos": etapa1_defeitos(),
        "numeros": {
            "g1": _receita_regiao(df)["Sudeste"] / _receita_regiao(df)["Norte"],
            "g2": _share_categoria(df, "Brindes"),
            "g3": _queda_sul_pct(df),
            "g4": _share_regiao(df, "Sudeste"),
            "g5": _crescimento_receita_pct(df),
        },
    }


def etapa2(df):
    return {
        "queda_sul_pct": _queda_sul_pct(df),
        "ganho_app_pp": _ganho_app_pp(df),
        "share_notebooks_pct": _share_categoria(df, "Notebooks"),
    }


def etapa3(df):
    return {
        **etapa3_palavras(),
        "participacao_lider_pct": _share_regiao(df, "Sudeste"),
    }


def etapa4(df):
    g_ponto, g_inf, g_sup = _ic95(df["valor"])
    sul = df[(df["regiao"] == "Sul") & (df["ano"] == "2026")]["valor"]
    s_ponto, s_inf, s_sup = _ic95(sul)
    return {
        "ticket_medio": g_ponto, "ticket_ic_inferior": g_inf, "ticket_ic_superior": g_sup,
        "sul2026_ticket_medio": s_ponto, "sul2026_ic_inferior": s_inf, "sul2026_ic_superior": s_sup,
    }


def etapa5(df):
    # o valor CERTO de cada afirmacao do rascunho (o texto esta em ia/rascunho_executivo.md)
    return {
        "c1": _receita_ano(df, "2026") / 1000.0,            # receita 2026, em milhares de R$
        "c2": _receita_regiao(df)["Sudeste"] / 1000.0,      # receita do Sudeste, em milhares
        "c3": _share_canal_ano(df, "app", "2026"),          # participacao do app em 2026 (%)
        "c4": _share_categoria(df, "Notebooks"),            # participacao de Notebooks (%)
        "c5": _variacao_sul_pct(df),                        # variacao do Sul no trimestre (%)
        "c6": float(len(df)),                               # numero de pedidos
    }


# quais o rascunho da IA errou nao fica escrito: so um resumo com sal da lista
AFIRMACOES = ("c1", "c2", "c3", "c4", "c5", "c6")
_SAL = "ds_storytelling/etapa5"
_RESUMO_ERRADAS = "e374d33b8a0a20b76a2a9b4888749538c14b1ab1bb2fa049253dbba7d2928381"


def _resumo(chaves):
    return hashlib.sha256((_SAL + ",".join(sorted(chaves))).encode("utf-8")).hexdigest()


def etapa5_erradas():
    for quantas in range(len(AFIRMACOES) + 1):
        for chaves in itertools.combinations(AFIRMACOES, quantas):
            if _resumo(chaves) == _RESUMO_ERRADAS:
                return set(chaves)
    raise RuntimeError("o resumo das afirmações da etapa 5 não corresponde a nenhuma lista")


def etapa6(df):
    return {
        "recomendacao_regiao": etapa6_regiao(),
        "numero_de_apoio": _queda_sul_pct(df),
    }


def tudo():
    df = pedidos()
    return {1: etapa1(df), 2: etapa2(df), 3: etapa3(df),
            4: etapa4(df), 5: etapa5(df), 6: etapa6(df)}
