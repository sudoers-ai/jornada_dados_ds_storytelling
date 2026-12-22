# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status          -> make status
    python -m liga.trilha conferir N est   -> make conferir e=N

A conferencia confere os NUMEROS (os calculos, os totais, as faixas), lendo o
ESTADO do ambiente: os dados no banco e as suas respostas em respostas/. Ela
NAO julga a narrativa nem a escolha do grafico - isso vai para o Cogno, que
pede ao professor a validacao manual. Nada aqui mexe no seu trabalho.
"""
import importlib.util
import os
import sys

from liga import referencia
from liga.banco import A, C, F, N, R, RAIZ, V, valor
from liga.dados import TOTAL_PEDIDOS

RESPOSTAS = os.path.join(RAIZ, "respostas")
APRESENTACAO = os.path.join(RAIZ, "apresentacao", "apresentacao.md")
PORTA_JUPYTER = os.getenv("PORTA_JUPYTER") or "9821"

ETAPAS = [
    (1, "O gráfico certo",        "trilha/01_o_grafico_certo"),
    (2, "A mensagem",             "trilha/02_a_mensagem"),
    (3, "O dashboard que decide", "trilha/03_o_dashboard_que_decide"),
    (4, "A incerteza",            "trilha/04_a_incerteza"),
    (5, "A IA escreveu",          "trilha/05_a_ia_escreveu"),
    (6, "A apresentação",         "trilha/06_a_apresentacao"),
]
NOME = {n: nome for n, nome, _ in ETAPAS}
PASTA = {n: pasta for n, _, pasta in ETAPAS}


# ------------------------------------------------------------- respostas
def respostas(n):
    """Carrega respostas/etapaN.py e devolve o seu espaco de nomes (ou {})."""
    caminho = os.path.join(RESPOSTAS, "etapa%d.py" % n)
    if not os.path.isfile(caminho):
        return {}
    spec = importlib.util.spec_from_file_location("resp_%d" % n, caminho)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except Exception:                               # noqa: BLE001
        return {}
    return {k: v for k, v in vars(m).items() if not k.startswith("_")}


def _tol(ref, rel=0.02, chao=0.3):
    return max(chao, abs(ref) * rel)


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _perto(x, ref, rel=0.02, chao=0.3):
    v = _num(x)
    return v is not None and abs(v - ref) <= _tol(ref, rel, chao)


def _igual_texto(x, ref):
    return isinstance(x, str) and x.strip().lower() == ref.strip().lower()


# ------------------------------------------------------------- cada etapa
def _etapa0(estados):
    linhas = []
    estado = dict(p.split("=") for p in estados.split(",")) if estados else {}
    for s in ("postgres", "jupyter"):
        ok = estado.get(s) == "healthy"
        linhas.append((ok, "o serviço %s está no ar" % s if ok else "o serviço %s não está pronto (make subir)" % s))
    n = valor("SELECT count(*) FROM public.pedidos") if estado.get("postgres") == "healthy" else 0
    linhas.append((n == TOTAL_PEDIDOS,
                   "os %d pedidos de vendas estão carregados" % TOTAL_PEDIDOS if n == TOTAL_PEDIDOS
                   else "os dados não estão carregados (%s de %d). Rode: make carregar" % (n, TOTAL_PEDIDOS)))
    return linhas


def _etapa1(r, ref):
    linhas = []
    defs, nums = r.get("defeitos") or {}, r.get("numeros") or {}
    for g in ("g1", "g2", "g3", "g4", "g5"):
        d_ok = _igual_texto(defs.get(g), ref["defeitos"][g])
        linhas.append((d_ok, "%s: o defeito apontado está certo" % g if d_ok
                       else "%s: o defeito ainda não está certo (respostas/etapa1.py)" % g))
        n_ok = _perto(nums.get(g), ref["numeros"][g])
        linhas.append((n_ok, "%s: o número honesto bate com os dados" % g if n_ok
                       else "%s: o número honesto ainda não bate" % g))
    return linhas


def _etapa2(r, ref):
    checks = [
        ("queda_sul_pct", "a queda do Sul no trimestre (%)"),
        ("ganho_app_pp", "os pontos percentuais que o app ganhou"),
        ("share_notebooks_pct", "a fatia de Notebooks na receita (%)"),
    ]
    linhas = []
    for chave, desc in checks:
        ok = _perto(r.get(chave), ref[chave])
        linhas.append((ok, "%s: bate com os dados" % desc if ok else "%s: ainda não bate (respostas/etapa2.py)" % desc))
    return linhas


def _etapa3(r, ref):
    linhas = []
    for chave, desc in [("regiao_em_alerta", "a região em alerta"), ("canal_em_alta", "o canal em alta"),
                        ("categoria_lider", "a categoria líder")]:
        ok = _igual_texto(r.get(chave), ref[chave])
        linhas.append((ok, "%s: resposta certa" % desc if ok else "%s: ainda não (respostas/etapa3.py)" % desc))
    ok = _perto(r.get("participacao_lider_pct"), ref["participacao_lider_pct"])
    linhas.append((ok, "a participação da região líder (%) bate" if ok else "a participação da região líder ainda não bate"))
    return linhas


def _etapa4(r, ref):
    linhas = []
    for prefixo, titulo in [("ticket", "o ticket médio global"), ("sul2026", "o ticket médio do Sul em 2026")]:
        ponto = "%s_medio" % prefixo if prefixo == "ticket" else "sul2026_ticket_medio"
        inf, sup = "%s_ic_inferior" % prefixo, "%s_ic_superior" % prefixo
        rp, ri, rs = ref[ponto], ref[inf], ref[sup]
        p_ok = _perto(r.get(ponto), rp, rel=0.03, chao=1.0)
        linhas.append((p_ok, "%s: a estimativa pontual bate" % titulo if p_ok
                       else "%s: a estimativa pontual ainda não bate (respostas/etapa4.py)" % titulo))
        faixa_ok = _perto(r.get(inf), ri, rel=0.03, chao=1.0) and _perto(r.get(sup), rs, rel=0.03, chao=1.0)
        vi, vs, vp = _num(r.get(inf)), _num(r.get(sup)), _num(r.get(ponto))
        bracket = None not in (vi, vs, vp) and vi < vp < vs
        linhas.append((faixa_ok and bracket,
                       "%s: a faixa (IC 95%%) bate e contém a estimativa" % titulo if faixa_ok and bracket
                       else "%s: a faixa (IC 95%%) ainda não está certa" % titulo))
    return linhas


def _etapa5(r, ref):
    linhas = []
    erradas = r.get("erradas")
    if not isinstance(erradas, dict):
        return [(False, "preencha o dicionário 'erradas' em respostas/etapa5.py")]
    marcadas = {k for k in erradas}
    certas = referencia.etapa5_erradas()
    if marcadas != certas:
        faltam = certas - marcadas
        sobram = marcadas - certas
        detalhe = []
        if faltam:
            detalhe.append("falta marcar %d" % len(faltam))
        if sobram:
            detalhe.append("marcou de errado %d (%s no texto)"
                           % (len(sobram), "essa está certa" if len(sobram) == 1 else "essas estão certas"))
        linhas.append((False, "as afirmações inventadas ainda não estão certas: %s" % "; ".join(detalhe)))
        return linhas
    linhas.append((True, "você marcou exatamente as afirmações inventadas (%s)" % ", ".join(sorted(certas))))
    for k in sorted(certas):
        ok = _perto(erradas.get(k), ref[k])
        linhas.append((ok, "%s: o valor certo bate com os dados" % k if ok
                       else "%s: o valor certo ainda não bate" % k))
    return linhas


def _etapa6(r, ref):
    linhas = []
    try:
        with open(APRESENTACAO, encoding="utf-8") as fh:
            texto = fh.read()
    except OSError:
        return [(False, "crie o arquivo apresentacao/apresentacao.md")]
    secoes = ["## Contexto", "## Conflito", "## Recomendação", "## Incerteza"]
    faltando = [s for s in secoes if s not in texto]
    linhas.append((not faltando, "a apresentação tem as quatro seções (contexto, conflito, recomendação, incerteza)"
                   if not faltando else "faltam seções na apresentação: %s" % ", ".join(faltando)))
    ok = _igual_texto(r.get("recomendacao_regiao"), ref["recomendacao_regiao"])
    linhas.append((ok, "a região da recomendação é a certa" if ok else "a região da recomendação ainda não está certa (respostas/etapa6.py)"))
    ok = _perto(r.get("numero_de_apoio"), ref["numero_de_apoio"])
    linhas.append((ok, "o número que sustenta a recomendação bate com os dados" if ok
                   else "o número que sustenta a recomendação ainda não bate"))
    return linhas


_CONF = {1: _etapa1, 2: _etapa2, 3: _etapa3, 4: _etapa4, 5: _etapa5, 6: _etapa6}


def examinar(n, estados=None):
    if n == 0:
        linhas = _etapa0(estados)
        return linhas, [t for ok, t in linhas if not ok]
    ref = referencia.tudo()[n]
    linhas = _CONF[n](respostas(n), ref)
    return linhas, [t for ok, t in linhas if not ok]


def conferiu(n, estados=None):
    _, pend = examinar(n, estados)
    return not pend


def conferir(n, estados=None):
    linhas, pend = examinar(n, estados)
    print()
    titulo = "ambiente" if n == 0 else NOME[n]
    print("%sConferindo a etapa %d — %s%s" % (N, n, titulo, F))
    print()
    for ok, texto in linhas:
        print("  %s %s" % (V + "✅" + F if ok else R + "❌" + F, texto))
    print()
    if pend:
        if n:
            print("   %s🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «Perguntas frequentes» do curso, rode make conferir e=%d para ver o que falta e peça "
                  "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
                  "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
                  "com uma dica enigmática, nunca com a resposta pronta.%s" % (C, n, F))
        print("%s❌ Ainda não: %s%s" % (R, pend[0], F))
        return 1
    print("%s✅ Etapa %d conferida.%s" % (V, n, F))
    if n == 6:
        print("   %sA narrativa e a escolha dos gráficos não são julgadas aqui: elas vão para o" % C)
        print("   Cogno, que pede ao professor a validação manual da apresentação.%s" % F)
    return 0


def status():
    print()
    print("%sO seu placar na trilha%s" % (N, F))
    print("%sAs %d etapas contam; não há etapas extras. Os chamados: make cenarios%s" % (C, len(ETAPAS), F))
    print()
    feitas = 0
    for n, nome, pasta in ETAPAS:
        try:
            ok = conferiu(n)
        except Exception:                           # noqa: BLE001
            ok = False
        feitas += 1 if ok else 0
        marca = "%s✅ conferida%s" % (V, F) if ok else "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-26s %s" % (n, nome, marca))
    barra = "█" * feitas + "░" * (len(ETAPAS) - feitas)
    print()
    print("  %s  %d de %d etapas conferidas" % (barra, feitas, len(ETAPAS)))
    if feitas == len(ETAPAS):
        print("  %s🏁 Trilha completa. Siga para os chamados do dia a dia: make cenarios%s" % (V, F))
    else:
        prox = next(n for n, _, _ in ETAPAS if not conferiu(n))
        print("  Próxima: etapa %d — %s (%s/README.md)" % (prox, NOME[prox], PASTA[prox]))
    print()


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "status":
        status()
        return 0
    if len(sys.argv) >= 3 and sys.argv[1] == "conferir":
        n = int(sys.argv[2])
        estados = sys.argv[3] if len(sys.argv) > 3 else None
        return conferir(n, estados)
    print("uso: python -m liga.trilha status | conferir N [estados]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
