# O painel tem 20 números e nenhuma resposta

**De:** Teresa, diretora de Operações

> O painel que recebo tem **vinte indicadores** e, sinceramente, não decido nada
> com ele. A decisão desta semana é uma só: **em que região acender o alerta e
> qual canal reforçar**. Me entregue um painel enxuto — só os indicadores que
> respondem a isso — e com os números certos. O script é o `chamados/p1.py`.

**Está resolvido quando:** `chamados.painel` tem **no máximo 6 indicadores**, inclui os quatro que respondem à decisão e todos batem com os dados.

## Como resolver

1. Rode: `make rodar f=chamados/p1.py` e veja o monte de indicadores.
2. Pergunte: quais destes respondem "onde o alerta, qual o canal"? Os outros são ruído.
3. Deixe só os que respondem (e confira os números). Rode de novo e: `make conferir c=p1`

Os quatro que a conferência espera: a queda do Sul no trimestre (`queda_sul_pct`),
a participação do app em 2026 (`app_share_2026_pct`), a fatia de Notebooks
(`notebooks_share_pct`) e a participação da maior região (`participacao_sudeste_pct`).
