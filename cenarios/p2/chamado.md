# O total do painel não bate com o financeiro

**De:** Rafaela, da Controladoria

> O painel diz que faturamos **muito mais** do que o nosso fechamento. O número
> está inflado. O script `chamados/p2.py` monta a receita total por região, e a
> soma geral dele não fecha com a nossa. Pode achar onde dobrou?

**Está resolvido quando:** `chamados.receita_regiao` tem a receita real de cada região, e a soma geral bate com o faturamento verdadeiro (R$ 1.087.586,19).

## Como resolver

Este é um chamado 🟡 Pleno: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Rode: `make rodar f=chamados/p2.py` e compare a soma geral com o faturamento verdadeiro.
2. Descubra de onde vem a diferença.
3. Corrija o `chamados/p2.py`, rode de novo e confira: `make conferir c=p2`

Não mexa nos pedidos: o problema está no script.
