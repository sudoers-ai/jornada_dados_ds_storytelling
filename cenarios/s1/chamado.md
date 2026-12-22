# A diretoria não entendeu a incerteza

**De:** Teresa, diretora de Operações

> Vocês me disseram que o ticket médio do **Sul em 2026** é um valor exato, e a
> partir dele propuseram cortar investimento. Mas são **poucos pedidos**. Qual é
> a **margem**? Sem a faixa, eu não decido. O script é o `chamados/s1.py`.

**Está resolvido quando:** `chamados.estimativa_sul` tem a estimativa pontual do ticket médio do Sul em 2026 **e** o intervalo de confiança de 95% (inferior e superior, pela aproximação normal, com 1,96), com a faixa realmente abrindo em torno do ponto.

## Como resolver

Este é um chamado 🔴 Sênior: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Rode: `make rodar f=chamados/s1.py` e olhe o que ele grava.
2. Decida o que falta para a diretoria saber o quanto confiar no número.
3. Corrija o `chamados/s1.py`, rode de novo e confira: `make conferir c=s1`
