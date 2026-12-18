**Dica 3: como resolver.** Calcule `se = v.std(ddof=1) / sqrt(len(v))` e faça
`inferior = ponto - 1.96 * se`, `superior = ponto + 1.96 * se`. Depois:
`make rodar f=chamados/s1.py` e `make conferir c=s1`.
