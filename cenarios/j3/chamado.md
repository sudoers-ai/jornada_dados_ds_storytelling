# O eixo do tempo pulou meses

**De:** Camila, de Operações

> O gráfico de receita por mês do **Sul** está com buracos: alguns meses
> simplesmente não aparecem na linha, e aí a queda parece mais brusca do que
> foi. O script é o `chamados/j3.py`. Quero **todos os meses** na série,
> inclusive os de receita baixa.

**Está resolvido quando:** a tabela `chamados.serie_sul` tem os 24 meses do período, um por linha, com a receita real de cada mês do Sul.

## Como resolver

1. Rode: `make rodar f=chamados/j3.py`
2. Conte os meses: deveriam ser 24 (de 2025-01 a 2026-12).
3. Corrija o `chamados/j3.py`, rode de novo e confira: `make conferir c=j3`

Não mexa nos pedidos: o que some são meses no gráfico, não vendas.
