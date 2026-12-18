#!/usr/bin/env bash
# ==========================================================================
# Carrega os dados de vendas da Liga Sudoers (o arquivo carga/dados/pedidos.csv).
#
#   bash carga/carregar.sh            carrega (se ainda nao estiver carregado)
#   bash carga/carregar.sh --limpar   apaga tudo e carrega de novo
#
# Os dados sao os mesmos em qualquer maquina: o CSV e versionado, e a
# conferencia refaz as contas em cima dele. Roda dentro do container jupyter
# (o `make carregar` cuida disso).
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; C="\033[90m"; F="\033[0m"

export PGHOST="${PGHOST:-postgres}" PGUSER=sudoers PGPASSWORD=password
export PGOPTIONS="--client-min-messages=warning"
DB="psql -v ON_ERROR_STOP=1 -q -d liga_sudoers"

ja=$($DB -tAc "SELECT count(*) FROM information_schema.tables WHERE table_schema='public' AND table_name='pedidos'")
if [ "${1:-}" != "--limpar" ] && [ "$ja" != "0" ] \
   && [ "$($DB -tAc 'SELECT count(*) > 0 FROM public.pedidos')" = "t" ]; then
  echo -e "${V}✅ Os dados já estão carregados.${F} Nada foi alterado."
  echo "   Para apagar tudo e carregar de novo: make carregar args=--limpar"
  exit 0
fi

echo "Carregando os pedidos de vendas da Liga Sudoers..."
$DB -f carga/ddl/01_pedidos.sql
$DB -c "\copy public.pedidos (id_pedido, dt_pedido, regiao, canal, categoria, valor) FROM 'carga/dados/pedidos.csv' WITH (FORMAT csv, HEADER true)"
$DB -f carga/ddl/02_vendas_mensais.sql

# Registra o momento ao qual a disciplina esta presa (ciclo 2027.1).
$DB -c "CREATE SCHEMA IF NOT EXISTS liga;
        DROP TABLE IF EXISTS liga.momento;
        CREATE TABLE liga.momento (momento text NOT NULL);
        INSERT INTO liga.momento (momento) VALUES ('v1-padrao-2026-09');"

echo
$DB -c "SELECT count(*) AS pedidos,
               to_char(sum(valor), 'FM999G999G990D00') AS receita_total,
               min(dt_pedido) AS de, max(dt_pedido) AS ate
        FROM public.pedidos;"
echo -e "${V}✅ Dados carregados.${F}"
