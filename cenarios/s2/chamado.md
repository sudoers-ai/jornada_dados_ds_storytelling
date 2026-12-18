# A média esconde a piora de um grupo

**De:** Henrique, do Atendimento

> No painel geral está tudo estável, mas a minha equipe jura que o **Sul** piorou
> muito no fim do ano. O número do total não deixa isso aparecer. Preciso da
> variação do último trimestre **por região**, para ver quem caiu de verdade. O
> script é o `chamados/s2.py`.

**Está resolvido quando:** `chamados.tendencia_regiao` tem uma linha **por região**, com a variação (%) da receita do último trimestre ante os três meses anteriores.

## Como resolver

1. Rode: `make rodar f=chamados/s2.py`. Hoje ele devolve uma linha só, "geral", e some a piora do Sul.
2. Quebre a conta por região.
3. Corrija, rode de novo e confira: `make conferir c=s2`

A média geral pode ficar estável enquanto uma região despenca. É isso que a quebra revela.
