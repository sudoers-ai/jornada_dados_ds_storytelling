# 4️⃣ A incerteza

> ⬅️ Anterior: [O dashboard que decide](../03_o_dashboard_que_decide/README.md) · Etapa 4 de 6

| | |
|---|---|
| **Você constrói** | o que se sabe e o que não se sabe: toda estimativa com a sua faixa |
| **A prova** | `make conferir e=4` (os números) + a apresentação, que o Cogno leva ao professor |
| **A resposta** | `respostas/etapa4.py` |

## 🎯 Por que esta etapa existe

Um número sozinho esconde o risco. "Ticket médio R$ 900" soa certo; "R$ 900, entre R$ 850 e R$ 950" conta a verdade. E com menos dados a faixa é mais larga.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Análise Estatística  Reduzindo Ignorância, Revelando o Futuro](https://www.youtube.com/shorts/HFWOvWpJG7I) — corte rápido
- [Aula 05 - Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw)
- [Aula 04 - Amostragem e população](https://www.youtube.com/watch?v=j1DBGjyPVZ4)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Calcule o ticket médio **global** (média dos valores) e o intervalo de confiança de 95%: média ± 1,96 × erro padrão, onde o erro padrão é o desvio padrão amostral dividido pela raiz do número de pedidos.
2. Faça o mesmo para o Sul em 2026. Repare: são menos pedidos, então a faixa fica mais larga.
3. Registre ponto, inferior e superior de cada um.

> A conferência confere os **números**. A narrativa e a escolha do gráfico vão para o Cogno, que pede ao professor a validação manual.

## ✍️ Sua vez

Preencha as seis estimativas em `respostas/etapa4.py`.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Perguntas frequentes» do curso, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ A prova

```bash
make conferir e=4
```

```text
  ✅ o ticket médio global: a estimativa pontual bate
  ✅ o ticket médio global: a faixa (IC 95%) bate e contém a estimativa
  ✅ o ticket médio do Sul em 2026: a estimativa pontual bate
  ✅ o ticket médio do Sul em 2026: a faixa (IC 95%) bate e contém a estimativa

✅ Etapa 4 conferida.
```

---

# ➡️ Continue em [trilha/05_a_ia_escreveu/README.md](../05_a_ia_escreveu/README.md)
