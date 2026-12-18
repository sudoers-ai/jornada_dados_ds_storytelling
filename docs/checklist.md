# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

Marque cada item **só depois de ver a evidência**. Dois comandos ajudam:
`make status` mostra onde você parou, e `make conferir e=N` confere a etapa `N`.

A conferência confere os **números**. A **apresentação** (a narrativa, a
escolha do gráfico) vai para o Cogno, que pede ao professor a validação manual.

### 0) Preparação do ambiente

* [ ] **Windows:** segui o guia [Preparando o Windows](./windows.md) e estou no terminal do Ubuntu (WSL)
* [ ] Docker e Docker Compose v2 instalados
* [ ] `make verificar` terminou com **Tudo certo**
* [ ] `make subir` terminou com **Tudo no ar**
* [ ] `make status` mostra **2 de 2 prontos**
* [ ] `make conferir e=0`: **Etapa 0 conferida**
* [ ] http://localhost:9821 abre o JupyterLab

### 1) O gráfico certo

* [ ] Rodei `make rodar f=exemplos/graficos_ruins.py` e vi os cinco gráficos em `saida/`
* [ ] Apontei o defeito de cada um (g1 a g5) em `respostas/etapa1.py`
* [ ] Pus, para cada um, o número honesto que os dados mostram
* [ ] `make conferir e=1`: **Etapa 1 conferida**

### 2) A mensagem

* [ ] Para cada achado, escrevi a conclusão no título e o número que a sustenta
* [ ] `make conferir e=2`: **Etapa 2 conferida**

### 3) O dashboard que decide

* [ ] Defini o público e a decisão, e escolhi os poucos indicadores que respondem ao caso
* [ ] Preenchi `respostas/etapa3.py` com as respostas do caso
* [ ] `make conferir e=3`: **Etapa 3 conferida**

### 4) A incerteza

* [ ] Calculei o ticket médio com a faixa (IC 95%)
* [ ] Vi que a faixa do Sul em 2026 é mais larga (menos pedidos)
* [ ] `make conferir e=4`: **Etapa 4 conferida**

### 5) A IA escreveu

* [ ] Li o rascunho em `ia/rascunho_executivo.md` e conferi cada número
* [ ] Marquei só as afirmações inventadas, com o valor certo
* [ ] `make conferir e=5`: **Etapa 5 conferida**

### 6) A apresentação

* [ ] Escrevi `apresentacao/apresentacao.md` com contexto, conflito, recomendação e incerteza
* [ ] Preenchi os números de apoio em `respostas/etapa6.py`
* [ ] `make conferir e=6`: **Etapa 6 conferida**
* [ ] Entreguei a apresentação ao Cogno para a validação da narrativa pelo professor

### 7) Chamados do dia a dia

* [ ] `make cenarios` lista os chamados do Júnior
* [ ] `make cenario c=j1` e `make conferir c=j1`: resolvido
* [ ] `make conferir c=j2` e `make conferir c=j3`: resolvidos

### Ao fim de cada aula

* [ ] Salvei o meu trabalho (notebooks e `respostas/`)
* [ ] `make derruba` (para os containers e **mantém** o seu progresso)
