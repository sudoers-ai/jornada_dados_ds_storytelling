# Este gráfico engana

**De:** Marina, do Marketing

> Fiz um gráfico de barras comparando a receita das regiões para a reunião, mas
> o pessoal de Vendas disse que **o Sudeste parece faturar 10 vezes o Nordeste**,
> e isso não bate com o que eles veem. O script que gera a comparação é o
> `chamados/j1.py`. Pode arrumar para a comparação ficar **honesta**?

**Está resolvido quando:** a tabela `chamados.comparacao_regioes` tem, para cada região, a receita de verdade e quantas vezes ela é a **menor** região — sem exagero.

## Como resolver

1. Rode e veja o que sai: `make rodar f=chamados/j1.py`
2. Compare com os números crus (`make psql`): Sudeste ~432 mil, Nordeste ~227 mil. Não é 10x.
3. Corrija o `chamados/j1.py`, rode de novo e confira: `make conferir c=j1`

Não mexa nos pedidos: eles estão certos. O que engana é o jeito de comparar.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [A VERDADE sobre Visualizações e Modelos de Dados!](https://www.youtube.com/shorts/ewjuzvpufPY) — corte rápido
<!-- videos:fim -->
