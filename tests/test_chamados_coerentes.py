# -*- coding: utf-8 -*-
"""
A historia de um chamado tem de bater com os dados do curso, e o enunciado tem
de dizer tudo o que a conferencia cobra (a dica e paga). Roda sem banco: o
liga.banco e trocado por um que le o CSV versionado. Precisa de pandas, entao o
make testar-docs o roda na imagem do curso. Nao imprime numero nenhum: so o nome
do teste e o que nao bateu.
"""
import contextlib
import importlib.util
import io
import os
import re
import runpy
import sys
import types

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

TABELAS = {}


def _pedidos():
    df = pd.read_csv(os.path.join(RAIZ, "carga", "dados", "pedidos.csv"), dtype={"dt_pedido": str})
    df["mes"], df["ano"] = df["dt_pedido"].str[:7], df["dt_pedido"].str[:4]
    return df


def _sql(consulta, **_):
    alvo = re.search(r"FROM (\S+)", consulta).group(1)
    return _pedidos() if alvo == "public.pedidos" else TABELAS[alvo]


def _valor(consulta):
    m = re.search(r"to_regclass\('(.+?)'\)", consulta)
    return m.group(1) not in TABELAS if m else len(_pedidos())


def _gravar(self, nome, _motor, schema=None, **_):
    TABELAS["%s.%s" % (schema, nome)] = self.copy()


falso = types.ModuleType("liga.banco")
falso.RAIZ, falso.sql, falso.valor = RAIZ, _sql, _valor
falso.motor, falso.executar = lambda: None, lambda *a, **k: None
falso.V = falso.A = falso.R = falso.C = falso.N = falso.F = ""
sys.modules["liga.banco"] = falso
pd.DataFrame.to_sql = _gravar


def cenario(c):
    spec = importlib.util.spec_from_file_location("cenario_" + c, os.path.join(RAIZ, "cenarios", c, "cenario.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def chamado(c):
    with open(os.path.join(RAIZ, "cenarios", c, "chamado.md"), encoding="utf-8") as fh:
        return fh.read()


def conferir(c, tabela, linhas, colunas):
    TABELAS.clear()
    TABELAS[tabela] = pd.DataFrame(linhas, columns=colunas)
    return cenario(c).conferir(None)


def test_s2_a_historia_do_chamado_existe_nos_dados():
    """O modelo mostra o total estavel; por regiao, so o Sul despenca."""
    TABELAS.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        runpy.run_path(os.path.join(RAIZ, "cenarios", "s2", "modelo.py"), run_name="__main__")
    do_modelo = TABELAS["chamados.tendencia_regiao"]["variacao_pct"].iloc[0]
    por_regiao, geral = cenario("s2")._ref()
    assert abs(do_modelo - geral) < 0.1, "o modelo e a conferencia medem coisas diferentes"
    assert abs(geral) < 5, "o chamado diz que o total esta estavel, e nos dados nao esta"
    assert por_regiao.pop("Sul") < -30, "o Sul deveria despencar"
    assert min(por_regiao.values()) >= 0, "as outras regioes deveriam segurar o total"


def test_etapas_3_e_6_a_regiao_em_alerta_e_a_que_perdeu_pedidos():
    """O criterio do roteiro leva a uma regiao so, e e a que a conferencia aceita."""
    from liga import referencia, trilha
    perderam = [r for r, v in cenario("s2")._ref()[0].items() if v < 0]
    assert len(perderam) == 1, "o criterio do roteiro nao aponta uma regiao so"
    ref = referencia.etapa3(_pedidos())
    for regiao in _pedidos()["regiao"].unique():
        aceita = trilha._etapa3(dict(ref, regiao_em_alerta=regiao), ref)[0][0]
        assert aceita == (regiao == perderam[0]), "a conferencia da etapa 3 nao segue o criterio do roteiro"
    assert referencia.etapa6(_pedidos())["recomendacao_regiao"] == perderam[0], "a etapa 6 nao segue o criterio"


def test_s2_a_conferencia_mede_o_que_o_chamado_pede():
    assert "número de pedidos" in chamado("s2").split("resolvido quando")[1], "o criterio nao diz a medida"
    linhas = conferir("s2", "chamados.tendencia_regiao", list(cenario("s2")._ref()[0].items()),
                      ["regiao", "variacao_pct"])
    assert all(ok for ok, _ in linhas), "a conferencia reprova a propria referencia"


def test_a_lista_de_chamados_diz_quem_pediu():
    """A tabela do cenarios/README.md repete o titulo e o **De:** de cada chamado."""
    with open(os.path.join(RAIZ, "cenarios", "README.md"), encoding="utf-8") as fh:
        lista = fh.read()
    for c in sorted(os.listdir(os.path.join(RAIZ, "cenarios"))):
        if not os.path.isfile(os.path.join(RAIZ, "cenarios", c, "chamado.md")):
            continue
        texto = chamado(c)
        titulo = re.search(r"^# (.+)$", texto, re.M).group(1).strip()
        quem = re.search(r"^\*\*De:\*\* (.+)$", texto, re.M).group(1).strip()
        assert '| `%s` | "%s" | %s |' % (c, titulo, quem) in lista, "cenarios/README.md: %s nao bate com o chamado" % c


def test_p1_o_enunciado_diz_tudo_o_que_a_conferencia_cobra():
    texto = chamado("p1")
    ref = cenario("p1")._ref()
    faltam = [k for k in ref if "`%s`" % k not in texto]
    assert not faltam, "a conferencia cobra e o chamado nao diz: %s" % ", ".join(faltam)
    assert "3 últimos meses" in texto and "3 anteriores" in texto, "falta o periodo da queda"
    assert ref["queda_sul_pct"] > 0 and "positivo" in texto, "falta o sinal esperado da queda"
    assert "mais pesa" in texto, "falta dizer por que a fatia de Notebooks e pedida"
    df = _pedidos()
    assert df.groupby("categoria")["valor"].sum().idxmax() == "Notebooks"


if __name__ == "__main__":
    erros = 0
    for nome, teste in sorted((n, f) for n, f in globals().items() if n.startswith("test_")):
        try:
            teste()
            print("[OK] %s" % nome)
        except AssertionError as e:
            erros += 1
            print("[X] %s: %s" % (nome, e))
        except Exception as e:                      # noqa: BLE001
            erros += 1
            print("[X] %s: %s" % (nome, type(e).__name__))
    sys.exit(1 if erros else 0)
