# 3️⃣ O dashboard que decide

> ⬅️ Anterior: [A mensagem](../02_a_mensagem/README.md) · Etapa 3 de 6

| | |
|---|---|
| **Você constrói** | o painel de uma decisão só, que responde às perguntas do caso |
| **A prova** | `make conferir e=3` (os números) + a apresentação, que o Cogno leva ao professor |
| **A resposta** | `respostas/etapa3.py` |

## 🎯 Por que esta etapa existe

Um painel com 20 números não ajuda ninguém a decidir. Um bom painel começa por **uma decisão** e mostra só o que ela exige.

## 📺 Antes de começar (apoio, opcional)

O canal @TalkSudoers ainda não tem um curso dedicado a storytelling. Estes vídeos de BI, visualização, estatística e ética são o apoio mais próximo:

- [Dashboards Operacionais (Data Modeling)](https://www.youtube.com/watch?v=ZLtfLNKB3l4)
- [Brincando com as ferramentas de BI](https://www.youtube.com/watch?v=BgMohyMNDxo)
- [Fazendo Dashboards Analíticos](https://www.youtube.com/watch?v=pW93kToeiUE)

## ▶️ Passo a passo

1. O caso: a diretoria vai **reforçar um canal** e **vigiar a região em risco**. O painel precisa responder: qual região está em alerta? qual canal está em alta? qual categoria lidera? e quanto a maior região pesa na receita?
2. Descubra cada resposta nos dados.
3. Monte o painel no JupyterLab (a escolha dos gráficos é sua) e registre as respostas numéricas/categóricas em `respostas/etapa3.py`.

> A conferência confere os **números**. A narrativa e a escolha do gráfico vão para o Cogno, que pede ao professor a validação manual.

## ✍️ Sua vez

Preencha `respostas/etapa3.py` com a região em alerta, o canal em alta, a categoria líder e a participação da líder.

Travou num número? `make gabarito e=3` faz a conta e preenche a resposta (a narrativa continua sua).

## ✅ A prova

```bash
make conferir e=3
```

```text
  ✅ a região em alerta: resposta certa
  ✅ o canal em alta: resposta certa
  ✅ a categoria líder: resposta certa
  ✅ a participação da região líder (%) bate

✅ Etapa 3 conferida.
```

---

# ➡️ Continue em [trilha/04_a_incerteza/README.md](../04_a_incerteza/README.md)
