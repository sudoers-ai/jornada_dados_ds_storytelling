# 🆘 Perguntas frequentes

> ⬅️ [README principal](../README.md)

**`make subir` reclama de porta ocupada.** Abra o arquivo `.env` e troque `PORTA_JUPYTER=9821` (ou `PORTA_POSTGRES=9820`) por outra entre 9822 e 9839. Rode `make subir` de novo.

**O JupyterLab não abre em http://localhost:9821.** Rode `make status`. Espere aparecer **2 de 2 prontos**. Se o Docker foi fechado, abra-o.

**`make conferir` diz que os dados não estão carregados.** Rode `make carregar`.

**Quero recomeçar os dados do zero.** `make carregar args=--limpar`.

**A conferência não aceita a minha resposta.** Ela confere os **números** (os cálculos, os totais, as faixas). A narrativa e a escolha do gráfico **não** são julgadas aqui: isso vai para o Cogno, que pede ao professor a validação manual.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Perguntas frequentes» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

**No Windows.** Veja [docs/windows.md](./windows.md). Trabalhe sempre no terminal do Ubuntu (WSL).

Não resolveu? Rode `make diagnostico`, copie a saída e mande ao instrutor.
