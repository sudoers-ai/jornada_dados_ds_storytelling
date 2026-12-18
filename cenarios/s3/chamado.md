# O número mudou entre dois slides

**De:** Teresa, diretora de Operações

> No slide 3 a receita total é um valor, e no slide 7 é outro. E o número de
> pedidos também não bate com o do relatório. Isso tira a confiança na
> apresentação inteira. Preciso de **uma fonte só**, com os números oficiais
> certos. O script é o `chamados/s3.py`.

**Está resolvido quando:** `chamados.numeros_oficiais` traz, da mesma fonte (`public.pedidos`), a receita total, o número de pedidos e a receita de 2026, todos corretos.

## Como resolver

1. Rode: `make rodar f=chamados/s3.py` e compare com a verdade (receita total R$ 1.087.586,19; 2.091 pedidos; receita 2026 R$ 555.494,42).
2. Cada métrica foi calculada de um jeito diferente; duas estão erradas.
3. Corrija, rode de novo e confira: `make conferir c=s3`

Não mexa nos pedidos: o problema é cada número sair de uma conta diferente.
