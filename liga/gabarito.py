# -*- coding: utf-8 -*-
"""
Travou? O gabarito faz as contas por voce e preenche a resposta da etapa:

    make gabarito e=4

Ele nao guarda numero escrito a mao: roda a mesma analise da conferencia
(liga/referencia.py, em cima dos dados) e grava o resultado em respostas/.
A narrativa e a apresentacao continuam sendo trabalho seu.
"""
import os
import sys

from liga import referencia
from liga.banco import C, F, R, RAIZ, V
from liga.dados import pedidos

RESP = os.path.join(RAIZ, "respostas")
APRES = os.path.join(RAIZ, "apresentacao", "apresentacao.md")


def _f(x):
    return round(float(x), 2)


def _escrever(nome, texto):
    os.makedirs(RESP, exist_ok=True)
    with open(os.path.join(RESP, nome), "w", encoding="utf-8") as fh:
        fh.write(texto)


def etapa1(df):
    r = referencia.etapa1(df)
    d = "\n".join('    "%s": "%s",' % (g, r["defeitos"][g]) for g in ("g1", "g2", "g3", "g4", "g5"))
    n = "\n".join('    "%s": %s,' % (g, _f(r["numeros"][g])) for g in ("g1", "g2", "g3", "g4", "g5"))
    _escrever("etapa1.py", "# Etapa 1 - preenchido pelo gabarito\ndefeitos = {\n%s\n}\nnumeros = {\n%s\n}\n" % (d, n))


def etapa2(df):
    r = referencia.etapa2(df)
    _escrever("etapa2.py", "# Etapa 2 - preenchido pelo gabarito\n"
              "queda_sul_pct = %s\nganho_app_pp = %s\nshare_notebooks_pct = %s\n"
              % (_f(r["queda_sul_pct"]), _f(r["ganho_app_pp"]), _f(r["share_notebooks_pct"])))


def etapa3(df):
    r = referencia.etapa3(df)
    _escrever("etapa3.py", "# Etapa 3 - preenchido pelo gabarito\n"
              'regiao_em_alerta = "%s"\ncanal_em_alta = "%s"\ncategoria_lider = "%s"\n'
              "participacao_lider_pct = %s\n"
              % (r["regiao_em_alerta"], r["canal_em_alta"], r["categoria_lider"], _f(r["participacao_lider_pct"])))


def etapa4(df):
    r = referencia.etapa4(df)
    _escrever("etapa4.py", "# Etapa 4 - preenchido pelo gabarito\n"
              "ticket_medio = %s\nticket_ic_inferior = %s\nticket_ic_superior = %s\n"
              "sul2026_ticket_medio = %s\nsul2026_ic_inferior = %s\nsul2026_ic_superior = %s\n"
              % (_f(r["ticket_medio"]), _f(r["ticket_ic_inferior"]), _f(r["ticket_ic_superior"]),
                 _f(r["sul2026_ticket_medio"]), _f(r["sul2026_ic_inferior"]), _f(r["sul2026_ic_superior"])))


def etapa5(df):
    r = referencia.etapa5(df)
    itens = "\n".join('    "%s": %s,' % (k, _f(r[k])) for k in sorted(referencia.ETAPA5_ERRADAS))
    _escrever("etapa5.py", "# Etapa 5 - preenchido pelo gabarito\nerradas = {\n%s\n}\n" % itens)


def etapa6(df):
    r = referencia.etapa6(df)
    queda = _f(r["numero_de_apoio"])
    _escrever("etapa6.py", "# Etapa 6 - preenchido pelo gabarito\n"
              'recomendacao_regiao = "%s"\nnumero_de_apoio = %s\n' % (r["recomendacao_regiao"], queda))
    os.makedirs(os.path.dirname(APRES), exist_ok=True)
    with open(APRES, "w", encoding="utf-8") as fh:
        fh.write(
            "# Onde reforçar o próximo trimestre\n\n"
            "## Contexto\n\n"
            "A Liga vendeu R$ 1,09 milhão em 24 meses. O Sudeste lidera, e o canal app vem crescendo.\n\n"
            "## Conflito\n\n"
            "A região **%s** caiu **%s%%** no último trimestre, enquanto as demais seguiram estáveis ou em alta.\n\n"
            "## Recomendação\n\n"
            "Concentrar o esforço de recuperação na região %s e apoiá-la no canal app, que ganha participação.\n\n"
            "## Incerteza\n\n"
            "A queda vem de poucos meses de dados; o intervalo de confiança do ticket médio do Sul em 2026 é largo. "
            "Acompanhar mais um mês antes de decidir o tamanho do investimento.\n"
            % (r["recomendacao_regiao"], queda, r["recomendacao_regiao"]))


def main(n):
    df = pedidos()
    f = {1: etapa1, 2: etapa2, 3: etapa3, 4: etapa4, 5: etapa5, 6: etapa6}.get(n)
    if not f:
        print("%s❌ etapa inválida: use e=1 a e=6%s" % (R, F))
        return 1
    f(df)
    alvo = "respostas/etapa%d.py%s" % (n, " e apresentacao/apresentacao.md" if n == 6 else "")
    print("%s✅ gabarito da etapa %d gravado em %s%s" % (V, n, alvo, F))
    print("   %sConfira com: make conferir e=%d%s" % (C, n, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 0))
