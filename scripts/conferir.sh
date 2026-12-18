#!/usr/bin/env bash
# ==========================================================================
# make conferir e=N - "fiz certo?"  (N de 0 a 6)
#
# Confere UMA etapa da trilha, item por item, olhando o ESTADO do ambiente
# (os dados no banco, as suas respostas em respostas/), e nao o que voce
# digitou no terminal. Nao mexe no seu trabalho.
#
# A conferencia confere os NUMEROS (os calculos, os totais, as faixas). A
# apresentacao - a narrativa, a escolha do grafico - nao e julgada aqui: ela
# vai para o Cogno, que pede ao professor a validacao manual.
#
#   0 ambiente | 1 o grafico certo | 2 a mensagem | 3 o dashboard que decide
#   4 a incerteza | 5 a IA escreveu | 6 a apresentacao
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

e="${1:-}"
case "$e" in
  [0-6]) ;;
  *)
    echo "uso: make conferir e=N   (N é a etapa, de 0 a 6)"
    echo "     0 ambiente | 1 o gráfico certo | 2 a mensagem | 3 o dashboard que decide"
    echo "     4 a incerteza | 5 a IA escreveu | 6 a apresentação"
    echo "     Para conferir um chamado:  make conferir c=j1"
    exit 1 ;;
esac

exigir_no_ar || exit 1

estados=""
for s in $SERVICOS; do estados="$estados${estados:+,}$s=$(saude "$s")"; done

no_jupyter python -m liga.trilha conferir "$e" "$estados"
