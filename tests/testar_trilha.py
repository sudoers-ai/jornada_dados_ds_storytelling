# -*- coding: utf-8 -*-
"""
Confere a trilha do jeito que o aluno faria. Ferramenta de quem MANTEM o repo:

    make testar-trilha

Para cada etapa (1 a 6): com a resposta em branco (o modelo versionado) a
conferencia tem que REPROVAR. Com --com-solucao (so no make testar-com-solucao,
com a pasta privada), depois de aplicar a solucao ela tem que APROVAR.

O seu trabalho em respostas/ e em apresentacao/ e guardado antes e devolvido
no fim. Falha se alguma etapa passa sem resposta ou nao passa com a solucao.
"""
import os
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import trilha                    # noqa: E402
from liga.banco import C, F, R, V          # noqa: E402

PASTAS = ["respostas", "apresentacao"]


def copiar(origem, destino):
    if os.path.isdir(origem):
        shutil.copytree(origem, destino, dirs_exist_ok=True)


def main():
    gabarito = None
    if "--com-solucao" in sys.argv:
        from liga import gabarito   # vem da pasta privada (trilha_privada.sh)
    guarda = tempfile.mkdtemp()
    for nome in PASTAS:
        copiar(os.path.join(RAIZ, nome), os.path.join(guarda, nome))
    erros = []
    try:
        # cada etapaN.py esta no modelo em branco (versionado) ate a solucao dela
        # ser aplicada, entao a reprovacao "sem resposta" vem do estado real.
        for n, nome, _ in trilha.ETAPAS:
            if trilha.conferiu(n):
                erros.append("etapa %d passou SEM resposta" % n)
                print("  %s❌ etapa %d (%s): passou sem resposta%s" % (R, n, nome, F))
                continue
            if not gabarito:
                print("  %s✅ etapa %d (%s): vermelha sem resposta%s" % (V, n, nome, F))
                continue
            gabarito.main(n)
            if trilha.conferiu(n):
                print("  %s✅ etapa %d (%s): vermelha sem resposta, verde com a solucao%s" % (V, n, nome, F))
            else:
                _, pend = trilha.examinar(n)
                erros.append("etapa %d nao passou com a solucao: %s" % (n, pend[0] if pend else "?"))
                print("  %s❌ etapa %d (%s): a solucao nao passou (%s)%s"
                      % (R, n, nome, pend[0] if pend else "?", F))
    finally:
        for nome in PASTAS:
            shutil.rmtree(os.path.join(RAIZ, nome), ignore_errors=True)
            copiar(os.path.join(guarda, nome), os.path.join(RAIZ, nome))
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) na trilha.%s" % (R, len(erros), F))
        return 1
    print("%s✅ 6 etapas conferidas: vermelha sem resposta%s.%s" % (V, ", verde com a solucao" if gabarito else "", F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
