**Dica 2: o que está errado.** A consulta tem um `HAVING sum(valor) >= 5000`,
que **joga fora os meses de receita baixa** (como novembro). Num gráfico de
evolução no tempo, isso abre buracos na linha e faz a queda parecer maior.
