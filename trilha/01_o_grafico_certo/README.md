# 1️⃣ O gráfico certo

> ⬅️ Anterior: [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Você constrói** | os cinco gráficos ruins apontados e o número honesto de cada um |
| **A prova** | `make conferir e=1` (os números) + a apresentação, que o Cogno leva ao professor |
| **A resposta** | `respostas/etapa1.py` |

## 🎯 Por que esta etapa existe

Um gráfico pode estar tecnicamente correto e ainda assim enganar: eixo cortado, tipo errado, fatias demais. Antes de contar uma história, é preciso saber reconhecer (e consertar) o gráfico que distorce.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A VERDADE sobre Visualizações e Modelos de Dados!](https://www.youtube.com/shorts/ewjuzvpufPY) — corte rápido
- [Data Modeling 10 - Fazendo Dashboards Analíticos](https://www.youtube.com/watch?v=pW93kToeiUE)
- [Aula 10-  Dashboard](https://www.youtube.com/watch?v=abdkaZMI46U)
- [Python (1.26) - Introdução, manipulação e visualização de dados no Pandas](https://www.youtube.com/watch?v=DMOymoucCLc)
- [Aula 07 - O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Rode `make rodar f=exemplos/graficos_ruins.py`. Ele salva cinco gráficos (`g1.png` a `g5.png`) em `saida/`, feitos a partir dos dados de vendas.
2. Abra cada um e pergunte: o que ele faz você pensar? E o que os dados **de verdade** dizem? (Use `make psql` ou o notebook `00_comece_aqui`.)
3. Para cada gráfico, escolha o **defeito principal** entre: `eixo_truncado`, `grandeza_errada`, `tipo_errado`, `muitas_fatias`, `escala_dupla`.
4. Para cada gráfico, calcule o **número honesto** pedido no comentário de `respostas/etapa1.py`.

> A conferência confere os **números**. A narrativa e a escolha do gráfico vão para o Cogno, que pede ao professor a validação manual.

## ✍️ Sua vez

Preencha `defeitos` e `numeros` em `respostas/etapa1.py`.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Perguntas frequentes» do curso, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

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
