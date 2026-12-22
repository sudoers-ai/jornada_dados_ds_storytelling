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
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os chamados, por nível

A causa e a solução de cada chamado **não** ficam aqui nem em nenhum texto público: estão
no lugar privado. Aqui vai só a lista — o pedido inteiro está em cada `cenarios/<c>/chamado.md`.

### 🟢 Júnior

| | O chamado | Quem pediu |
|---|---|---|
| `j1` | "Este gráfico engana" | Marina, do Marketing |
| `j2` | "A pizza de categorias não fecha 100%" | Bruno, de Produto |
| `j3` | "O eixo do tempo pulou meses" | Paulo, da Logística |

### 🟡 Pleno

| | O chamado | Quem pediu |
|---|---|---|
| `p1` | "O painel tem 20 números e nenhuma resposta" | Teresa, diretora de Operações |
| `p2` | "O total do painel não bate com o financeiro" | Rafaela, da Controladoria |
| `p3` | "A comparação de canais usa períodos diferentes" | Marina, do Marketing |

### 🔴 Sênior

| | O chamado | Quem pediu |
|---|---|---|
| `s1` | "A diretoria não entendeu a incerteza" | Teresa, diretora de Operações |
| `s2` | "A média esconde a piora de um grupo" | Carla, do Atendimento |
| `s3` | "O número mudou entre dois slides" | Teresa, diretora de Operações |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema `chamados` mudar.
