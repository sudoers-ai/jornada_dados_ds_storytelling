# O painel tem 20 números e nenhuma resposta

**De:** Teresa, diretora de Operações

> O painel que recebo tem **vinte indicadores** e, sinceramente, não decido nada
> com ele. A decisão desta semana é uma só: **em que região acender o alerta e
> qual canal reforçar**. Me entregue um painel enxuto — só os indicadores que
> respondem a isso — e com os números certos. Mantenha também a fatia de
> **Notebooks**: é a categoria que mais pesa na nossa receita, e preciso dela à
> vista para escolher o que o canal vai oferecer. O script é o `chamados/p1.py`.

**Está resolvido quando:** `chamados.painel` tem **no máximo 6 indicadores** e, entre eles, estes quatro, com estes nomes e batendo com os dados (todos em %):

- `queda_sul_pct`: quanto a receita do Sul caiu nos 3 últimos meses, ante os 3 anteriores. Queda é número positivo: se caiu 10%, o valor é 10.
- `app_share_2026_pct`: a fatia do app na receita de 2026.
- `participacao_sudeste_pct`: a fatia do Sudeste na receita do período todo.
- `notebooks_share_pct`: a fatia de Notebooks na receita do período todo.

## Como resolver

Este é um chamado 🟡 Pleno: o pedido traz só o sintoma, e a causa é sua para descobrir.

1. Rode: `make rodar f=chamados/p1.py` e veja os indicadores que saem.
2. Separe o que responde à decisão do que é só contexto, e confira os números do que ficar.
3. Corrija o `chamados/p1.py`, rode de novo e confira: `make conferir c=p1`
