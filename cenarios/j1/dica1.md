**Dica 1: onde olhar.** Compare o resultado do script com os números crus:
`SELECT regiao, sum(valor) FROM public.pedidos GROUP BY regiao ORDER BY 2 DESC;`.
O Sudeste fatura ~432 mil e o Nordeste ~227 mil — isso é menos de 2x, não 10x.
Olhe o que o `chamados/j1.py` faz com a receita **antes** de dividir.
