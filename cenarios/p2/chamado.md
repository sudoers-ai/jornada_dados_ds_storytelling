# O total do painel não bate com o financeiro

**De:** Rafaela, da Controladoria

> O painel diz que faturamos **muito mais** do que o nosso fechamento. O número
> está inflado. O script `chamados/p2.py` monta a receita total por região, e a
> soma geral dele não fecha com a nossa. Pode achar onde dobrou?

**Está resolvido quando:** `chamados.receita_regiao` tem a receita real de cada região, e a soma geral bate com o faturamento verdadeiro (R$ 1.087.586,19).

## Como resolver

1. Rode: `make rodar f=chamados/p2.py` e some a coluna. Vai dar muito mais que 1,08 milhão.
2. Olhe o `JOIN` da consulta: uma linha de pedido está casando com várias linhas.
3. Corrija, rode de novo e confira: `make conferir c=p2`

Não mexa nos pedidos: o problema é a consulta, que conta cada pedido mais de uma vez.
