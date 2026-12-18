# A comparação de canais usa períodos diferentes

**De:** Marina, do Marketing

> O slide diz que o **app explodiu** frente à **loja**. Mas quando fui olhar, o
> número do app é de **2026** e o da loja é de **2025**. Isso é comparar coisas
> diferentes. Quero a participação dos três canais **no mesmo período (2026)**.
> O script é o `chamados/p3.py`.

**Está resolvido quando:** `chamados.share_canais` tem os três canais, cada um com a participação na receita **de 2026**, e as fatias somam ~100%.

## Como resolver

1. Rode: `make rodar f=chamados/p3.py` e veja que cada canal usa um ano.
2. Alinhe tudo ao mesmo período (2026).
3. Corrija, rode de novo e confira: `make conferir c=p3`

Não mexa nos pedidos: o problema é comparar anos diferentes.
