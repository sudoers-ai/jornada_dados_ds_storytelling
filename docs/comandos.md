# 🔧 Os comandos (`make`) e o que eles fazem

> ⬅️ [README principal](../README.md)

Cada `make` é um atalho para comandos `docker`. Você não precisa decorar nada: a lista abaixo é referência.

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, portas e memória antes de subir |
| `make subir` | sobe o banco e o JupyterLab e carrega os dados na primeira vez |
| `make status` | onde eu parei? os serviços e o resumo de cada etapa |
| `make conferir e=N` | confere a etapa N (0 a 6), item por item |
| `make gabarito e=N` | faz as contas e preenche a resposta da etapa (quando você travar) |
| `make progresso` | o seu placar na trilha |
| `make carregar` | recarrega os dados (`args=--limpar` apaga e recarrega) |
| `make psql` | abre o banco no terminal (saia com `\q`) |
| `make rodar f=ARQ` | roda um arquivo `.py` dentro do container |
| `make derruba` | para os containers e mantém os dados e o seu trabalho |
| `make limpar` | apaga os dados (as suas respostas continuam) |
| `make diagnostico` | junta tudo que o instrutor precisa para te ajudar |
| `make cenarios` | lista os chamados do dia a dia |
| `make cenario c=j1` | abre um chamado (`c=0` desfaz os abertos) |
| `make dica c=j1` | a próxima dica de um chamado |
| `make conferir c=j1` | confere um chamado |

Comandos de manutenção (quem mantém o repositório): `make testar-trilha`, `make testar-cenarios`, `make testar-docs`.
