# ==========================================================================
# Liga Sudoers - Storytelling com Dados & Analytics Executivo - atalhos
#
#   make ajuda      lista tudo
#
# Todo "make" corresponde a comandos "docker" (veja docs/comandos.md).
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
#
# A conferencia confere os NUMEROS. A apresentacao (a narrativa, o grafico) vai
# ao Cogno, que pede ao professor a validacao manual.
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PY    := $(NO_JUPYTER) python

# o container do Jupyter roda com o seu usuario (os arquivos salvos ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_POSTGRES PORTA_JUPYTER

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter psql conferir progresso gabarito testar-trilha testar-docs \
        cenario dica cenarios rodar testar-cenarios

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Storytelling com Dados & Analytics Executivo"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 o gráfico certo, 2 a mensagem,"
	@echo "  3 o dashboard que decide, 4 a incerteza, 5 a IA escreveu, 6 a apresentação"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe o banco e o JupyterLab, e carrega os dados na primeira vez
	$(DC) up -d --build
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:${PORTA_JUPYTER:-9821}"
	@echo "  Primeira vez? Continue em trilha/01_o_grafico_certo/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## carrega os dados (args=--limpar apaga tudo e carrega de novo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os servicos e o resumo de cada etapa
	@bash scripts/status.sh

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA os dados (as suas respostas continuam na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:${PORTA_JUPYTER:-9821}"

psql:        ## abre o psql nos dados de vendas (saia com \q)
	@docker exec -it jornada_dados_ds_storytelling_postgres psql -U sudoers -d liga_sudoers

rodar:       ## roda um arquivo .py no container (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -c "import runpy, sys; sys.argv = ['$(f)']; runpy.run_path('$(f)', run_name='__main__')"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@if [ -n "$(c)" ]; then 	   bash scripts/cenario.sh conferir "$(c)"; 	 else 	   bash scripts/conferir.sh "$(e)"; 	 fi

progresso:   ## o seu placar: o que ja esta conferido na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

gabarito:    ## travou? faz as contas e preenche a resposta da etapa (make gabarito e=4)
	@test -n "$(e)" || (echo "uso: make gabarito e=<numero da etapa>" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.gabarito $(e)

# -------------------------------------------------------------- manutencao
testar-trilha: ## (manutencao) confere a trilha: vermelha sem resposta, verde com o gabarito
	@bash scripts/esperar.sh
	@$(PY) tests/testar_trilha.py $(args)

testar-docs: ## (manutencao) confere links, comandos e arquivos citados na documentacao
	@python3 tests/conferir_docs.py

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r
