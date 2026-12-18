**Dica 2: o que está errado.** O `JOIN` com `public.vendas_mensais` casa cada
pedido com **todas** as linhas da mesma região naquela visão (uma por
mês × canal × categoria). Cada pedido passa a ser contado dezenas de vezes.
