**Dica 3: como resolver.** Você não precisa do `JOIN`: a receita por região sai
direto de `public.pedidos` — `SELECT regiao, sum(valor) FROM public.pedidos
GROUP BY regiao`. Depois: `make rodar f=chamados/p2.py` e `make conferir c=p2`.
