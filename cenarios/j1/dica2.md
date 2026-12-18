**Dica 2: o que está errado.** O gráfico começava o eixo em R$ 400 mil. Em
número, o script faz o mesmo: subtrai um **piso de 400 mil** de cada região
antes de calcular a razão. Isso infla a diferença (e deixaria Norte e
Centro-Oeste com valor negativo). É o "eixo truncado" clássico.
