# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo do aluno, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container do Jupyter), o mesmo desenho do
`jornada_dados_ml`. Um pré-requisito que falta vira `Recusa("o que fazer")`. O estado fica
em `.cenarios.json` e `chamados/`, os dois fora do git. As tabelas dos chamados ficam no
schema `chamados` do banco.

Storytelling tem uma particularidade: a conferência confere os **números** (os cálculos,
os totais, as faixas). A **narrativa** e a **escolha do gráfico** não são julgadas aqui —
vão para o Cogno, que pede ao professor a validação manual. Por isso cada chamado se
resolve produzindo o número honesto, e não "um gráfico bonito".

## As regras

* **Nenhum atalho resolve.** O `make gabarito` (da trilha) e o `make carregar` não fecham chamado.
* **Só vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu.
* **A conferência refaz a conta** a partir de `public.pedidos`, e o `dados_intactos()` recusa se
  alguém mexeu nos pedidos (o chamado se resolve na análise, não nos dados).
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | O defeito | Resolvido quando |
|---|---|---|---|
| `j1` | "Este gráfico engana" | um piso de 400 mil (eixo truncado, em número) infla a razão entre regiões | a receita e a razão vs a menor região batem |
| `j2` | "A pizza não fecha 100%" | lista de categorias escrita à mão perde Brindes e divide pelo total errado | as 5 fatias somam 100% e batem com a receita |
| `j3` | "O eixo do tempo pulou meses" | um `HAVING` corta os meses de receita baixa | os 24 meses do Sul aparecem, com a receita real |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema `chamados` mudar.
