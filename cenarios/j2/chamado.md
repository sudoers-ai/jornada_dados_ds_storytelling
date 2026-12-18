# A pizza de categorias não fecha 100%

**De:** Bruno, de Produto

> Montei uma pizza de participação por categoria, mas quando somei as fatias
> **deu menos de 100%** e sumiu uma categoria. O script é o `chamados/j2.py`.
> Preciso das fatias certas: **todas as categorias**, somando 100%, e com a
> participação **na receita** de cada uma.

**Está resolvido quando:** a tabela `chamados.fatias_categoria` tem uma linha por categoria, as fatias somam ~100% e cada participação bate com a receita real.

## Como resolver

1. Rode: `make rodar f=chamados/j2.py`
2. Veja quais categorias existem: `make psql` → `SELECT DISTINCT categoria FROM public.pedidos;`
3. Corrija o `chamados/j2.py`, rode de novo e confira: `make conferir c=j2`

Não mexa nos pedidos: o problema é a conta das fatias.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [A VERDADE sobre Visualizações e Modelos de Dados!](https://www.youtube.com/shorts/ewjuzvpufPY) — corte rápido
<!-- videos:fim -->
