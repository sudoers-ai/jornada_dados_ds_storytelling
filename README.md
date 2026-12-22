# Liga Sudoers — Storytelling com Dados & Analytics Executivo
> 🗺️ **Na Jornada, este curso é «A análise certa que não convenceu».** Você transforma a análise certa em decisão: o gráfico que não engana, a mensagem clara e a incerteza dita em voz alta.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_storytelling) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**.
> Ambiente 100% Docker. Você não instala Python, pandas nem nada na sua máquina.

**A análise estava certa, a reunião durou dez minutos e a diretoria decidiu o contrário.**

Nesta disciplina você aprende a transformar uma análise correta em uma decisão:
o gráfico que não engana, a mensagem que aponta para um número, o painel de uma
decisão só, a incerteza dita em voz alta, a revisão do que a IA escreveu e, no
fim, cinco minutos para a diretoria.

Você trabalha com os **dados de vendas da Liga Sudoers** (os mesmos que
alimentam os painéis), já carregados no banco.

## A regra do storytelling, desde o começo

Parte do trabalho é julgamento. Então dividimos a prova em duas:

- **Os números** — os cálculos, os totais, os eixos, as faixas — são conferidos
  aqui, no `make conferir`.
- **A apresentação** — a narrativa e a escolha do gráfico — vai para o **Cogno**,
  que pede ao **professor** a validação manual. O `make conferir` **não** julga a
  narrativa, e não promete julgar.

## Como começar

1. **Windows?** Prepare o WSL2 primeiro: [docs/windows.md](docs/windows.md). No Linux e no Mac, siga direto.
2. Confira o terreno:
   ```bash
   make verificar
   ```
3. Baixe as ferramentas prontas da Jornada (só na primeira vez) e suba o ambiente:
   ```bash
   make instalar   # baixa a imagem da família (uma vez; ~3 GB de disco)
   make subir      # liga tudo e carrega os dados da Liga
   ```
   > As ferramentas vêm fixadas em [`liga.versao`](liga.versao) (família `2027.1`):
   > todo aluno usa exatamente as mesmas imagens. Para trocar de versão depois,
   > feche os desafios abertos e rode `make atualizar`.
4. Abra o JupyterLab em **http://localhost:9821** (o notebook `00_comece_aqui` mostra como consultar os dados).
5. Siga a trilha, etapa por etapa. A qualquer momento:
   ```bash
   make status          # onde eu parei?
   make conferir e=1    # fiz certo? (os números da etapa 1)
   ```

## A trilha (6 etapas)

| Etapa | O que você constrói | Confere |
|---|---|---|
| [1 — O gráfico certo](trilha/01_o_grafico_certo/README.md) | cinco gráficos ruins apontados e refeitos | `make conferir e=1` |
| [2 — A mensagem](trilha/02_a_mensagem/README.md) | a conclusão no título, com a evidência | `make conferir e=2` |
| [3 — O dashboard que decide](trilha/03_o_dashboard_que_decide/README.md) | o painel de uma decisão só | `make conferir e=3` |
| [4 — A incerteza](trilha/04_a_incerteza/README.md) | toda estimativa com a sua faixa | `make conferir e=4` |
| [5 — A IA escreveu](trilha/05_a_ia_escreveu/README.md) | a revisão de um texto feito com IA | `make conferir e=5` |
| [6 — A apresentação](trilha/06_a_apresentacao/README.md) | cinco minutos para a diretoria | `make conferir e=6` + Cogno → professor |

Cada etapa tem uma seção **Sua vez**: você grava a sua resposta em
`respostas/etapaN.py`, e só você a preenche.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Perguntas frequentes» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Use o [checklist do aluno](docs/checklist.md) para não se perder.

## Os chamados do dia a dia

Terminada a trilha, você vira analista da Liga e recebe chamados: alguém relata
um problema, sem dizer a causa.

```bash
make cenarios          # a lista dos chamados
make cenario c=j1      # abre um chamado
make dica c=j1         # travou? uma dica
make conferir c=j1     # resolvi?
```

São 3 Júnior, 3 Pleno e 3 Sênior. Também aqui a conferência confere os números;
o que é apresentação vai para o Cogno e o professor.

> Os tokens de conhecimento da Liga, os prazos e as dicas que custam ficam no app da Jornada.
> O repositório não sabe de tokens: ele só confere o trabalho. Os tokens são do
> jogo, não valem dinheiro e não mudam a nota.

## Autocontido e igual em qualquer máquina

Este repositório **não depende de nenhum outro no ar**. As ferramentas vêm de
uma **imagem pronta da Jornada** (a família `2027.1`, a mesma de todos os cursos),
fixada em `liga.versao`: você não instala Python, pandas nem nada na máquina.
Os dados vêm de um arquivo versionado (`carga/dados/pedidos.csv`), com semente
fixa: as contas dão o mesmo resultado em qualquer computador. As portas
(9820 e 9821) só ficam visíveis na sua máquina.

Precisa de cerca de **3 GB de disco** para a imagem e **~2 GB de memória**
livres para o Docker.

## 📺 Recursos complementares

Vídeos e aulas do canal **@TalkSudoers** que apoiam esta trilha. São opcionais:
cada etapa aponta os que casam com ela; abaixo ficam os cortes de apoio e o
material para aprofundar.

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

O canal ainda não tem um curso dedicado a storytelling. Estes cortes sobre relatórios, dashboards, visualização e ética são o apoio mais próximo.

**Relatórios, dashboards e decisão**

- [Relatórios ou Dashboards  A Verdade Sobre Dados!](https://www.youtube.com/shorts/Ps6pYTzwkXc)
- [A VERDADE sobre Visualizações e Modelos de Dados!](https://www.youtube.com/shorts/ewjuzvpufPY)
- [A Verdade sobre Ciência de Dados e Relatórios!](https://www.youtube.com/shorts/KFOzX4FDQ5M)
- [Como usar dados para tomar decisões eficazes   Guia Completo de Análise de Dados](https://www.youtube.com/shorts/APn3exscQRI)
- [Dados na Tomada de Decisões  Como obter insights e direcionar sua empresa](https://www.youtube.com/shorts/eTZ0a0qvSmQ)

**Ética e IA**

- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg) que ajudam a ler os números antes de contá-los.

**Estatística para ler os números**

- [Aula 01 - Por que Estatística é essencial na Ciência de Dados](https://www.youtube.com/watch?v=RhfRHeSh-7Q)
- [Aula 06 - Correlação: Relação entre variáveis](https://www.youtube.com/watch?v=gAdAnDHBcaA)
- [Aula 02 - Tipos de Dados](https://www.youtube.com/watch?v=vr0Ku2Bzgqg)

**Do dado à informação**

- [Transformando dados em informação](https://medium.com/@aquino.vale/transformando-dados-em-informa%C3%A7%C3%A3o-393c8cb8298d) — artigo
- [Capítulo 06 — A Era da Análise: Quando os Dados se Tornaram Território](https://medium.com/@aquino.vale/cap%C3%ADtulo-06-a-era-da-an%C3%A1lise-quando-os-dados-se-tornaram-territ%C3%B3rio-30b7c5f8585e) — artigo
<!-- videos:fim aprofundar -->

## Mais

- [Os comandos (`make`)](docs/comandos.md)
- [Perguntas frequentes](docs/faq.md)
- [Preparando o Windows](docs/windows.md)
