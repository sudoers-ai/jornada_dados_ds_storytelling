# A diretoria não entendeu a incerteza

**De:** Teresa, diretora de Operações

> Vocês me disseram que o ticket médio do **Sul em 2026** é um valor exato, e a
> partir dele propuseram cortar investimento. Mas são **poucos pedidos**. Qual é
> a **margem**? Sem a faixa, eu não decido. O script é o `chamados/s1.py`.

**Está resolvido quando:** `chamados.estimativa_sul` tem a estimativa pontual do ticket médio do Sul em 2026 **e** o intervalo de confiança de 95% (inferior e superior), com a faixa realmente abrindo em torno do ponto.

## Como resolver

1. Rode: `make rodar f=chamados/s1.py`. Hoje o inferior e o superior são iguais ao ponto: faixa zero.
2. Calcule o IC 95%: média ± 1,96 × erro padrão (desvio padrão amostral ÷ raiz de n).
3. Corrija, rode de novo e confira: `make conferir c=s1`

Com menos pedidos, a faixa é mais larga — e é isso que a diretoria precisa ver.
