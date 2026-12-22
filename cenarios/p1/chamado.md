# O painel tem 20 números e nenhuma resposta

**De:** Teresa, diretora de Operações

> O painel que recebo tem **vinte indicadores** e, sinceramente, não decido nada
> com ele. A decisão desta semana é uma só: **em que região acender o alerta e
> qual canal reforçar**. Me entregue um painel enxuto — só os indicadores que
> respondem a isso — e com os números certos. O script é o `chamados/p1.py`.

**Está resolvido quando:** `chamados.painel` tem **no máximo 6 indicadores**, inclui os quatro que respondem à decisão e todos batem com os dados.

## Como resolver

Este é um chamado 🟡 Pleno: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Rode: `make rodar f=chamados/p1.py` e veja os indicadores que saem.
2. Separe o que responde à decisão do que é só contexto, e confira os números do que ficar.
3. Corrija o `chamados/p1.py`, rode de novo e confira: `make conferir c=p1`
