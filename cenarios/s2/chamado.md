# A média esconde a piora de um grupo

**De:** Carla, do Atendimento

> No painel geral, o **número de pedidos** está estável, mas a minha equipe jura
> que o **Sul** piorou muito no fim do ano. O número do total não deixa isso
> aparecer. Preciso da variação dos pedidos no último trimestre **por região**,
> para ver quem caiu de verdade. O script é o `chamados/s2.py`.

**Está resolvido quando:** `chamados.tendencia_regiao` tem uma linha **por região**, com a variação (%) do **número de pedidos** do último trimestre ante os três meses anteriores.

## Como resolver

Este é um chamado 🔴 Sênior: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Rode: `make rodar f=chamados/s2.py` e olhe o que ele grava.
2. Decida que conta mostra quem caiu de verdade.
3. Corrija o `chamados/s2.py`, rode de novo e confira: `make conferir c=s2`
