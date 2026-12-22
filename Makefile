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

# ---- familia de imagens e momento dos dados (peca comum: liga.mk) ----
# O curso roda nas imagens da familia 2027.1 (liga-jupyter) e no Postgres da
# familia, fixados em liga.versao. Os dados sao o dataset versionado da
# disciplina (carga/dados/pedidos.csv): restaurar-momento recarrega essa
# carga e conferir-momento confere as contagens-ancora do dataset.
LIGA_SERVICO_BANCO := postgres
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_USER       := sudoers
LIGA_DB_NAME       := liga_sudoers
LIGA_CMD_CONFERIR  := $(DC) exec -T postgres psql -v ON_ERROR_STOP=1 -tAqX -U sudoers -d liga_sudoers -c "SELECT 1/(CASE WHEN (SELECT count(*) FROM public.pedidos)=2091 AND round((SELECT sum(valor) FROM public.pedidos),2)=1087586.19 THEN 1 ELSE 0 END)" >/dev/null
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter psql conferir progresso gabarito testar-trilha testar-docs \
        cenario dica cenarios rodar testar-cenarios \
        testar-sem-solucao testar-com-solucao restaurar-momento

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

subir: .liga.lock liga-aviso ## sobe o banco e o JupyterLab, e carrega os dados na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9821}"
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
	@echo "  http://localhost:$${PORTA_JUPYTER:-9821}"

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

testar-docs: ## (prova) coerencia dos .md e dos chamados, e sentinela da familia de imagens
	@python3 tests/conferir_docs.py
	@$(DC) run --rm --no-deps -T jupyter python tests/test_chamados_coerentes.py
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos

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


# ------------------------------------------------- provas publicas (sem solucao)
# Guarda: a prova publica apaga e refaz o seu trabalho (respostas/, apresentacao/ e chamados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz respostas/, apresentacao/ e chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar subir ## (prova) etapas e chamados reprovam sem nada feito + docs
	@bash scripts/esperar.sh
	@$(PY) tests/testar_trilha.py
	@$(NO_JUPYTER) python tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova, repo privado) aplica SOLUCOES=pasta: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=caminho/da/pasta" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes && mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r

# ---- restaurar-momento do storytelling: recarrega a carga versionada ----
# Sobrescreve o alvo generico do liga.mk: aqui o banco nao vem de uma imagem
# de dados, e sim do CSV versionado da disciplina (carga/dados/pedidos.csv).
restaurar-momento:
	@if [ "$(SIM)" != "1" ]; then \
	  echo "  Isto APAGA o banco e recarrega os dados do curso."; \
	  printf "  Para confirmar, digite SIM: "; read r; \
	  [ "$$r" = "SIM" ] || { echo "  Cancelado."; exit 1; }; \
	fi
	@$(DC) up -d
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh --limpar
	@echo "  Dados do curso recarregados."
