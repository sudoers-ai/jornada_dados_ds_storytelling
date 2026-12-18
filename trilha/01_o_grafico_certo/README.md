# 1️⃣ O gráfico certo

> ⬅️ Anterior: [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Você constrói** | os cinco gráficos ruins apontados e o número honesto de cada um |
| **A prova** | `make conferir e=1` (os números) + a apresentação, que o Cogno leva ao professor |
| **A resposta** | `respostas/etapa1.py` |

## 🎯 Por que esta etapa existe

Um gráfico pode estar tecnicamente correto e ainda assim enganar: eixo cortado, tipo errado, fatias demais. Antes de contar uma história, é preciso saber reconhecer (e consertar) o gráfico que distorce.

## 📺 Antes de começar (apoio, opcional)

O canal @TalkSudoers ainda não tem um curso dedicado a storytelling. Estes vídeos de BI, visualização, estatística e ética são o apoio mais próximo:

- [Fazendo Dashboards Analíticos (Data Modeling)](https://www.youtube.com/watch?v=pW93kToeiUE)
- [Dashboard (Engenharia de Dados)](https://www.youtube.com/watch?v=abdkaZMI46U)
- [Visualização de dados no Pandas](https://www.youtube.com/watch?v=DMOymoucCLc)
- [O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4)

## ▶️ Passo a passo

1. Rode `make rodar f=exemplos/graficos_ruins.py`. Ele salva cinco gráficos (`g1.png` a `g5.png`) em `saida/`, feitos a partir dos dados de vendas.
2. Abra cada um e pergunte: o que ele faz você pensar? E o que os dados **de verdade** dizem? (Use `make psql` ou o notebook `00_comece_aqui`.)
3. Para cada gráfico, escolha o **defeito principal** entre: `eixo_truncado`, `grandeza_errada`, `tipo_errado`, `muitas_fatias`, `escala_dupla`.
4. Para cada gráfico, calcule o **número honesto** pedido no comentário de `respostas/etapa1.py`.

> A conferência confere os **números**. A narrativa e a escolha do gráfico vão para o Cogno, que pede ao professor a validação manual.

## ✍️ Sua vez

Preencha `defeitos` e `numeros` em `respostas/etapa1.py`.

Travou num número? `make gabarito e=1` faz a conta e preenche a resposta (a narrativa continua sua).

## ✅ A prova

```bash
make conferir e=1
```

```text
  ✅ g1: o defeito apontado está certo
  ✅ g1: o número honesto bate com os dados
  ... (g2 a g5) ...

✅ Etapa 1 conferida.
```

---

# ➡️ Continue em [trilha/02_a_mensagem/README.md](../02_a_mensagem/README.md)
