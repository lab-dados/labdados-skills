---
name: juscraper
description: "Usar quando pedirem dados de tribunal brasileiro, mesmo sem citar \"juscraper\": processo por número CNJ, jurisprudência, acórdão, DJe e comunicações processuais. Tribunais: TJSP, TJRS, TJPR, TJDFT, TJBA, TJCE, TJES, TJMT, TJPA, TJPB, TJPE, TJPI, TJRN, TJRO, TJRR, TJSC, TJTO, TJAC, TJAL, TJAM, TJMS, TJGO, TJMG, TJRJ, TRF1, TRF2, TRF3, TRF4, TRF5, TRF6, STF, STM e TSE; agregadores Datajud, JusBR, ComunicaCNJ, PDPJ, Falcao (TST e TRTs) e CNJ (Justiça em Números, resoluções). Não confundir com juscraper-builder (escrever raspador novo)."
---

# JusScraper Skill

juscraper e uma biblioteca Python para raspagem de dados do poder judiciario brasileiro.
A 0.7.0, do PyPI, cobre **23 tribunais estaduais**, **4 tribunais regionais federais** (TRF1, TRF3, TRF5, TRF6),
o **STF**, o **STM**, o **TSE** (so download de inteiro teor, pelo codigo) e **5 agregadores nacionais** (Datajud,
JusBR, ComunicaCNJ, PDPJ e Falcao), permitindo buscar jurisprudencia, consultar processos, baixar documentos e
coletar comunicacoes do DJe. A `main` do repositorio acrescenta, `[unreleased]`, TJGO, TRF2, TRF4, a busca do TSE,
o agregador CNJ e as funcoes que consultam varios tribunais numa chamada.

> **Alinhada ao juscraper 0.7.0 (PyPI, 2026-12-22) e a `main` de 2026-12-30.**
> O texto sem tag vale na 0.7.0. `[v0.x.0+]` diz desde que versao o recurso existe. `[unreleased]` marca o que so
> existe na `main` e exige `pip install "git+https://github.com/jtrecenti/juscraper.git"`: nao use esses nomes com o
> pacote do PyPI. A 0.7.0 quebrou nomes de parametros, extras e colunas das versoes anteriores: confira a versao
> instalada antes de escrever codigo. Ver `references/versao.md` e, para codigo antigo que parou de rodar,
> `references/api.md` §"Codigo escrito para versoes antigas".

- Repositorio: https://github.com/jtrecenti/juscraper
- Documentacao: https://jtrecenti.github.io/juscraper/

## Antes de comecar

Complete este checklist antes de qualquer chamada.

### 1. Instalacao

Verifique se `juscraper` esta instalado:
1. `uv pip show juscraper` (com uv), `pip show juscraper` ou `python -c "import juscraper; print(juscraper.__version__)"`
2. Python >= 3.11 obrigatorio.
3. Escolha o modo de instalacao conforme o que vai usar:

| Necessidade | Comando |
|---|---|
| Tudo que esta no PyPI (default, recomendado) | `pip install -U juscraper` |
| Login gov.br do JusBR e do PDPJ com `auth_govbr()`; STF e TJPE `cpopg` so quando o portal desafia (Playwright) | `pip install 'juscraper[navegador]'` e depois `playwright install chromium` |
| TJMG e TRF6 (captcha automatico via `txtcaptcha`) | `pip install 'juscraper[captcha]'` |
| TRF3 `cpopg`/`cposg` e TRF1 `cposg` (`curl_cffi`) | `pip install 'juscraper[tls]'` |
| Salvar em parquet (`df.to_parquet`) | `pip install pyarrow` (nao vem nas dependencias base) |
| Recursos `[unreleased]` (so na `main`) | `pip install "git+https://github.com/jtrecenti/juscraper.git"` |

Os extras `waf`, `stf`, `govbr`, `tjmg` e `firefox` sairam na 0.7.0, e o pip nao falha com um extra que nao existe: instala sem ele e so avisa. A chamada que precisa de um extra ausente levanta `ExtraAusenteError` (um `ImportError`), com o comando de instalacao na mensagem.

Prefira o [uv](https://docs.astral.sh/uv/): `uv add juscraper` num projeto com `pyproject.toml`, `uv venv` + `uv pip install juscraper` fora dele; vale para todo `pip install` da skill e das references. O pacote fica no `.venv`: rode o Python e o `playwright install chromium` com `uv run`. Sem o uv, sugira instala-lo ou siga com o pip.

### 2. Autenticacao (condicional)

- **Tribunais estaduais e TRFs:** Nenhuma autenticacao necessaria. TJMG e TRF6 tem captcha textual, que o scraper resolve via `txtcaptcha` (extra `captcha`). O `cpopg` do TJPE fica atras de um AWS WAF que desafia de forma intermitente: sem o Playwright (extra `navegador`), funciona enquanto o WAF nao desafia. `[unreleased]`: TJGO e TSE (`cjsg`) e TJMS (`cpopg`) abrem o Chrome da maquina para o captcha, com janela; nao rodam no Colab nem em CI.
- **STF:** sem login. O portal fica atras de um AWS WAF que pode desafiar: tente a busca direto, sem extra. Se ela levantar `ExtraAusenteError`, instale o extra `navegador` (+ `playwright install chromium`) ou passe um cookie `aws-waf-token` ja obtido em `jus.scraper('stf', waf_token=...)`.
- **Datajud:** Tem API key publica embutida. Funciona sem configuracao, ate o CNJ trocar a chave (`CredencialRecusadaError`): atualize o juscraper ou passe `api_key=`.
- **ComunicaCNJ:** API publica, sem autenticacao.
- **JusBR e PDPJ:** autenticacao obrigatoria, com o mesmo token (JWT do SSO do PJe, login
  gov.br). O construtor ja carrega o token da variavel `PDPJ_JWT` ou do cache de
  um `auth_govbr()` anterior. Senao:
  - na maquina do usuario, com navegador: `auth_govbr()` abre o login gov.br e renova o token
    sozinho; nao roda no Colab nem em CI;
  - fora dela, peca o token ao usuario e use `auth(token)`:
    > Para usar o JusBR/PDPJ, voce precisa de um token JWT. Faca login via gov.br no portal
    > de servicos do PDPJ (ou em https://www.jus.br) e copie o token do header
    > `Authorization: Bearer <token>` na aba Network do navegador.

  Token vencido: peca outro. Detalhes, `motivo_falha` e `politica=` em
  `references/agregadores.md` §"JusBR e PDPJ".

## Roteamento de decisao — o que usar?

### Passo 1: O que voce precisa?

| Preciso de... | Metodo | Scrapers disponiveis |
|---|---|---|
| Buscar jurisprudencia por palavra-chave (2o grau) | `cjsg(pesquisa)` | Os 23 tribunais estaduais da 0.7.0, TRF3 e STM; TJGO, TRF2, TRF4 e TSE `[unreleased]` |
| A mesma busca, ou uma lista de processos, em varios tribunais | `jus.cjsg`, `jus.cjpg`, `jus.cpopg`, `jus.cposg` `[unreleased]` | Ver `references/varios-tribunais.md`; na 0.7.0, um scraper por vez e `pd.concat` |
| Buscar jurisprudencia (1o grau) por texto ou CNJ | `cjpg(pesquisa=...)` ou `cjpg(id_processo=cnj)` | TJSP, TJES, TJTO, TJMS; TJMG e TRF4 `[unreleased]` |
| Dados de processo por numero CNJ (1o grau, estadual) | `cpopg(id_cnj)` | TJSP e TJPE; TJAC, TJAL, TJAM e TJCE `[v0.7.0+]`; TJMS `[unreleased]` (diretos); JusBR (qualquer tribunal), PDPJ |
| Buscar jurisprudencia do STF (acordaos ou decisoes monocraticas) | `listar_decisoes(pesquisa)`; `contar_decisoes()` para total e facetas | STF |
| Buscar jurisprudencia do STM (acordaos) | `cjsg(pesquisa)` | STM |
| Baixar o PDF das decisoes encontradas na busca | `baixar_acordaos(tabela, pasta)`, `baixar_sentencas(tabela, pasta)`, `baixar_inteiros_teores(...)` | Ver `references/api.md` §"Baixar o inteiro teor" |
| Decisoes do TSE ou de um TRE | `baixar_inteiros_teores(codigos)`, com os codigos em maos; busca com `cjsg(pesquisa)` `[unreleased]` | TSE |
| Recursos e cumprimentos de sentenca de um processo | `vinculos(processos)` ou `jus.vinculos(processos)` `[unreleased]` | Ver `references/varios-tribunais.md` |
| Dados de processo por numero CNJ (1o grau, federal) | `cpopg(id_cnj)` | TRF1, TRF5, TRF6; TRF3 bloqueado pelo portal desde 15/11/2026 (use JusBR, PDPJ ou Datajud) |
| Dados de processo por numero CNJ (2o grau) | `cposg(id_cnj)` | TJSP; TJMG (aceita CNJ ou o numero TJMG do `cjsg`); TRF3 `[v0.6.0+]`; TRF1 `[v0.7.0+]`; os demais eSAJ `[unreleased]` |
| Listar/contar processos em qualquer tribunal | `listar_processos()` / `contar_processos()` | Datajud (40+ tribunais) |
| Baixar texto de documentos/pecas | `download_documents()`; `cpopg(download_pecas=True, diretorio=...)` | JusBR e PDPJ; TRF1, TRF3, TRF5, TJPE e eSAJ com `cpopg` |
| Coletar comunicacoes/intimacoes publicadas no DJe | `listar_comunicacoes()` | ComunicaCNJ |
| Busca por nome de parte / OAB | `pesquisa()` | PDPJ |
| Jurisprudencia trabalhista (TST e 24 TRTs) | `listar_decisoes(pesquisa)` | Falcao |
| Casos novos, magistrados e outros indicadores por tribunal (denominador) | `listar_justica_em_numeros()` `[unreleased]` | CNJ |
| Resolucoes, recomendacoes e portarias do CNJ | `listar_atos()` / `detalhar_atos()` `[unreleased]` | CNJ |

### Passo 2: Qual tribunal?

- Se o usuario especificou um **tribunal estadual** com scraper (ver a lista abaixo; o **TJMG** requer o extra `captcha`) → use o scraper direto. O **TJGO** so existe na `main` `[unreleased]`.
- Se o usuario especificou um **tribunal federal** → `cpopg` direto em TRF1, TRF5 e TRF6, ou o Datajud para metadados. O `cpopg` do TRF3 existe, mas, segundo a documentacao do juscraper, o portal o bloqueia desde 15/11/2026, e toda linha sai `bloqueio_anti_bot`: para o 1o grau da 3a Regiao, use JusBR ou PDPJ. Jurisprudencia: `cjsg` no TRF3; no TRF2 e no TRF4, `[unreleased]`. Para baixar pecas junto com `cpopg`, isso existe em TRF1/TRF3/TRF5 (`download_pecas=True`, `diretorio=...`), nao em TRF6.
- Se o usuario pediu **jurisprudencia do STF** → use o scraper `stf` (`listar_decisoes`/`contar_decisoes`). O Datajud tem o alias do STF, mas so devolve metadados de processos, sem ementa nem texto da decisao.
- Se o usuario pediu **jurisprudencia do STM** → use o scraper `stm` (`cjsg`). O portal recusa IP de datacenter fora do Brasil (`BotChallengeBlockedError`); ver `references/tribunais.md` §STM.
- Se o usuario pediu **jurisprudencia do TSE ou de um TRE** → na 0.7.0, o juscraper **nao busca** (`cjsg` levanta `NotImplementedError`): o scraper `tse` so baixa o PDF do inteiro teor de decisoes cujo codigo o usuario ja tem. A busca (`cjsg`) existe na `main` `[unreleased]` e abre o Chrome da maquina. Ver `references/tribunais.md` §TSE. Para metadados de processos eleitorais, use o Datajud.
- Se o tribunal estadual nao tem scraper direto (TJAP, TJMA e TJSE) → use **Datajud** para metadados ou **JusBR**/**PDPJ** para consultar por CNJ e baixar documentos.
- Para jurisprudencia sem tribunal especificado → TJSP e o maior e mais completo.
- Para jurisprudencia de 1o grau → apenas TJSP, TJES, TJTO e TJMS suportam `cjpg` (TJMG e TRF4 `[unreleased]`); no TJSP, `cjpg(id_processo=cnj)` busca pelo numero CNJ do processo, nao por ID interno do eSAJ.
- Para buscar por nome de parte ou numero OAB → use **PDPJ** (`pdpj.pesquisa(nome_parte=..., oab_representante=...)`).
- Para acompanhar publicacoes no DJe sobre um tema → use **ComunicaCNJ**.
- Para jurisprudencia da Justica do Trabalho (TST e TRTs) → use **Falcao**.
- Decisoes do **TJSP a partir de 2025** → parte delas esta no eproc, que a busca padrao nao alcanca: leia `references/tjsp.md` §"eSAJ ou eproc".
- Consulte `references/tribunais.md` (tribunais) e `references/agregadores.md` (agregadores) para a matriz completa de capacidades e parametros.

### Quem tem cada metodo

Lista gerada do codigo da `main` do juscraper. Na duvida entre esta lista e alguma frase escrita a mao na skill, vale a lista. A lista e da `main`: o que ainda nao esta na 0.7.0 aparece em `references/tribunais.md` §"O que so existe na `main`" e nas tags das references.

<!-- cobertura-juscraper:metodos:inicio (gerado por scripts/cobertura_juscraper.py; nao editar a mao) -->

- `cjsg`: TSE, STM, TJAC, TJAL, TJAM, TJBA, TJCE, TJDFT, TJES, TJGO, TJMG, TJMS, TJMT, TJPA, TJPB, TJPE, TJPI, TJPR, TJRJ, TJRN, TJRO, TJRR, TJRS, TJSC, TJSP, TJTO, TRF2, TRF3, TRF4
- `cjpg`: TJES, TJMG, TJMS, TJSP, TJTO, TRF4
- `cpopg`: TJAC, TJAL, TJAM, TJCE, TJMS, TJPE, TJSP, TRF1, TRF3, TRF5, TRF6, JusBR, PDPJ
- `cposg`: TJAC, TJAL, TJAM, TJCE, TJMG, TJMS, TJSP, TRF1, TRF3
- `baixar_acordaos`: STF, TJBA, TJCE, TJGO, TJMG, TJMS, TJPB, TJPI, TJPR, TJRJ, TJSC, TJSP, TJTO, TRF2, TRF3, TRF4
- `baixar_acordaos_por_processo`: TJAC, TJAL, TJAM, TJSP
- `baixar_documentos_audiencias`: STF
- `baixar_inteiros_teores`: TSE, STM
- `baixar_modais`: STM
- `baixar_pecas`: STF
- `baixar_sentencas`: TJMG, TJMS, TJSP
- `cjsg_ementa`: TJTO
- `consultar_processos`: STF
- `contar`: PDPJ
- `contar_decisoes`: STF
- `contar_por_tribunal`: Falcao
- `contar_processos`: Datajud
- `detalhar_atos`: CNJ
- `documentos`: PDPJ
- `download_documents`: JusBR, PDPJ
- `existe`: PDPJ
- `listar_atos`: CNJ
- `listar_audiencias`: STF
- `listar_comunicacoes`: ComunicaCNJ
- `listar_decisoes`: STF, Falcao
- `listar_diario`: TJSC
- `listar_estatisticas`: STF
- `listar_facetas`: STF
- `listar_indicadores`: CNJ
- `listar_informativos`: STF
- `listar_justica_em_numeros`: CNJ
- `listar_noticias`: STF
- `listar_pecas`: STF
- `listar_processos`: STM, Datajud
- `listar_sessoes`: STM
- `movimentacoes`: STM
- `movimentos`: PDPJ
- `partes`: PDPJ
- `pautas`: STM
- `pesquisa`: PDPJ
- `vinculos`: TJAC, TJAL, TJAM, TJCE, TJMG, TJMS, TJPE, TJSP, TRF1, TRF3, TRF5, TRF6

<!-- cobertura-juscraper:metodos:fim -->

## Vocabulario academico → endpoint juscraper

Artigos de pesquisa empirica em direito usam termos proprios dos tribunais
que nem sempre sao obvios ao implementar a coleta. Mapeamento:

| Termo no artigo | Endpoint juscraper | Observacao |
|---|---|---|
| "banco de sentencas" / "decisoes de 1o grau" | `cjpg` | Consulta de Julgados de Primeiro Grau — **publico**, nao precisa login institucional. Disponivel apenas em TJSP, TJES, TJTO e TJMS (TJMG e TRF4 `[unreleased]`) |
| "jurisprudencia" / "acordaos" | `cjsg` | Consulta de Jurisprudencia (2a instancia). Disponivel em todos os tribunais estaduais com scraper direto, no TRF3 e no STM (TRF2, TRF4 e TSE `[unreleased]`) |
| "jurisprudencia trabalhista" / "acordaos do TST/TRT" | `listar_decisoes` via Falcao | `colecao=` escolhe acordaos, sentencas, decisoes monocraticas, precedentes ou recursos de revista |
| "jurisprudencia do STF" / "acordaos do Supremo" / "decisoes monocraticas do STF" | `listar_decisoes` via STF | `base='acordaos'` ou `base='decisoes'` (default) |
| "portal eletronico do tribunal" | `cjpg` ou `cjsg` (contexto) | Verifique a serie temporal e instancia descrita |
| "classificacao tematica do tribunal" / "assunto" | filtro de **assunto** (codigo DPJ/CNJ) | Preferir a busca textual para termos genericos — ver proxima secao |
| "autos completos" / "inteiro teor" | Decisao: `baixar_acordaos`/`baixar_sentencas`, ou a coluna de texto da busca. Autos: `cpopg`/`cposg` por CNJ com `download_pecas`, JusBR ou PDPJ | Pergunte se o artigo fala da decisao ou do processo inteiro. Os autos requerem lista previa de numeros de processos |
| "banco de dados do CNJ" / "DataJud" | `listar_processos` / `contar_processos` via Datajud | Metadados cross-tribunal |
| "comunicacoes processuais" / "DJe digital" / "intimacoes publicas" / "publicacoes do tribunal" | `listar_comunicacoes` via ComunicaCNJ | Util para acompanhar publicacoes em um tema sem percorrer Diarios |
| "busca por advogado" / "OAB" / "nome de parte" | `pesquisa` via PDPJ | Substitui parcialmente buscas avancadas que JusBR nao oferece |
| "Justica em Numeros" / "casos novos" / "taxa de litigancia" | `listar_justica_em_numeros` via CNJ `[unreleased]` | Denominador por tribunal e ano; cite a versao da base |

**Importante**: quando o artigo menciona "login institucional" ou "credenciais
do pesquisador", NAO assuma que os dados sao privados. Pesquisadores
acessam via login apenas por agilidade (paginacao rapida, menos CAPTCHA,
sessao persistente). Os **dados em si sao publicos** e replicaveis via
`cjpg`/`cjsg` — que e o que o juscraper usa.

## Recorte temporal — ate onde a base cobre

Bases de jurisprudencia tem datas de inicio de cobertura que variam
por tribunal, endpoint e periodo de digitalizacao. Antes de aceitar um
recorte temporal do usuario, **verifique se o tribunal cobre aquele
periodo**.

**Convencao das references**: cada tribunal pode ter uma reference
dedicada (`references/<tribunal>.md`) quando houver especificidades
validadas — cobertura temporal, parametros exclusivos, gotchas.
Consulte primeiro se existe reference para o tribunal do estudo.

**Tribunais ja documentados**:
- `references/tjsp.md` — cobertura temporal, divisao entre eSAJ e eproc desde
  2025, `cjpg`, retorno de `cpopg`/`cposg`, diferencas da `cjsg`.

**Tribunais ainda nao validados**: a maioria dos demais. Nao assuma
cobertura equivalente a TJSP — cada TJ tem calendario proprio de
migracao SAJ/eSAJ. Quando o usuario pedir recorte antigo em tribunal
sem reference especifica, **rode a primeira pagina do endpoint em
anos candidatos antes** de rodar a raspagem completa e registre o
que voce observou (se for util, proponha criar `references/<tribunal>.md`).

## Busca por assunto vs. busca textual — o default correto

Para temas genericos ("direito a saude", "responsabilidade civil",
"relacao de consumo", "dano moral"), **priorize busca por codigo de
assunto** sobre busca por palavra-chave textual. Justificativa:

1. **Precisao**: busca textual retorna decisoes que **mencionam** o termo,
   incluindo falsos positivos (cita em fundamentacao incidental, rejeita
   a tese, usa em obiter dictum, etc.). Busca por assunto retorna decisoes
   **classificadas** pelo proprio tribunal como tratando daquela materia
   — classificacao feita pelo magistrado/serventuario no momento da
   distribuicao do processo.
2. **Reprodutibilidade**: o mesmo codigo de assunto produz sempre os
   mesmos resultados. Termos textuais sao sensiveis a variacoes
   ortograficas, sinonimos e forma de redacao.
3. **Validade conceitual**: Ovadek et al. (2024) alertam que conceitos
   analiticos devem vir do pesquisador, nao do texto da decisao. Usar
   a classificacao oficial do tribunal como filtro primario aproxima o
   frame amostral do conceito de pesquisa — e um proxy mais robusto.

**Quando usar cada um**:

| Estrategia | Quando usar | Exemplo |
|---|---|---|
| Busca por assunto | Tema generico com codigo especifico disponivel | "direito a saude" → filtrar pelos codigos de assunto do ramo (no TJSP, 6688 = medicamentos na rede publica, 6715 = medicamentos por plano de saude) |
| Busca textual | Conceito sem codigo de assunto; refinamento dentro de frame ja filtrado | termos tecnicos, nomes de leis, citacao de precedente |
| Combinacao (assunto + texto) | Recomendado — filtrar por assunto e refinar por texto | `assunto=<codigo> AND pesquisa="fornecimento medicamento"` |

**Onde encontrar codigos de assunto**: na familia eSAJ, prefira descobrir IDs pelo proprio scraper antes de adivinhar: `listar_classes(grau="2")`, `listar_assuntos(grau="2")` e `listar_orgaos(grau="2")` listam filtros de `cjsg`; no TJSP e no TJMS, `listar_varas(grau="1")` lista varas de `cjpg`. Esses metodos retornam arvore com `id`, `nome`, `id_pai`, `nivel`, `selecionavel` e `caminho`. Relator, juiz prolator e comarca saem de `listar_relatores()`, `listar_juizes_prolatores()` e `listar_comarcas()` `[v0.7.0+]`. TJSP tambem tem lista extraida da pagina de busca avancada em `references/assuntos-tjsp.md` (json: `assuntos-tjsp.json`). Para outros tribunais, a **Tabela Processual Unificada do CNJ** (Resolucao 46/2007) define os codigos nacionais de assunto que a maioria dos tribunais adota. Conforme references especificas de outros tribunais forem validadas, mais arquivos `assuntos-<tribunal>.md` poderao aparecer aqui.

## LGPD e etica — coletar vs. publicar

Decisoes judiciais sao publicas no sentido da publicidade processual
(CF art. 5º LX; CPC art. 189), e coletar decisoes para fins de
pesquisa academica e permitido por LGPD art. 7º X. Mas **republicar o
texto integral** em dataset aberto e outra categoria — raramente
cumpre o principio da minimizacao (LGPD art. 6º III).

Regra operacional para pesquisa:

1. **Coletar e ok**: usar juscraper para baixar decisoes para analise
   local (codificacao, extracao de variaveis, avaliacao) esta coberto
   pela base legal academica.
2. **Nao republicar o texto integral por default**: o material
   publicavel de uma pesquisa deve conter apenas (a) numeros dos
   processos (identificadores unicos publicos — padrao CNJ Res. 65/2008),
   (b) campos codificados, (c) scripts, (d) artefatos de avaliacao. O
   texto bruto fica em parquet interno, nao distribuivel.
3. **Dados sensiveis exigem cuidado adicional**: Res. CNJ 331/2020;
   ECA art. 247 (criancas/adolescentes — dados sensiveis, removal
   total em trechos publicados); crimes contra dignidade sexual
   (vitimas anonimizadas); testemunhas nao identificadas.
4. **Publicacao de trechos e excecao justificada**: se o estudo exige
   citar trechos (ex: analise de retorica judicial), seguir um
   checklist de anonimizacao documentado no protocolo de pesquisa;
   nao liberar sem revisao manual.

Essas regras nao sao bloqueios — sao o default operacional. Pesquisa
cientifica em direito brasileiro segue essa logica: coleta ampla para
analise, publicacao minima para replicacao.

## Fundamentacao (ambito empirico)

As recomendacoes metodologicas desta skill — preferir busca por assunto
sobre textual, documentar string exata de busca, registrar data da
consulta, assumir vies de publicacao de bases publicas — seguem o
consenso da literatura de pesquisa empirica em direito:

- **Validade conceitual**: Ovadek et al. (2024). Conceitos analiticos
  vem do pesquisador, nao do texto — por isso filtrar por assunto
  aproxima o frame amostral do conceito.
- **Accountability e reprodutibilidade**: Verbruggen & Wijntjens
  (2025) audit. Coletas sem string exata + data + filtros nao sao
  replicaveis — 65% dos estudos holandeses omitiram a lista de casos.
- **Vies de publicacao**: Hall & Wright (2008, p. 103-104). Bases
  publicas contem fracao das decisoes proferidas; conclusoes se
  aplicam a decisoes **publicadas**, nao a todas as decisoes.

## Rate limiting

Os tribunais sao sites governamentais com infraestrutura limitada. Requisicoes
agressivas causam bloqueio de IP e prejudicam outros usuarios do sistema.
Por isso:

- Mantenha `sleep_time` >= 0.5 (o padrao). Se zero, o tribunal pode bloquear
  a sessao inteira e o usuario tera que esperar horas ou trocar de IP.
- `paginas=None` baixa todas as paginas — para buscas amplas como "dano moral"
  isso pode significar milhares de paginas. Sempre comece com um range pequeno
  (ex: `range(1, 4)`) e so amplie se o usuario pedir explicitamente.
- Coleta longa: passe `retomada='pasta'` `[v0.7.0+]`. Se cair no meio, repetir a mesma
  chamada pede so o que falta, sem repetir pedidos ao tribunal.
- Antes de uma raspagem ampla, conte com `count_only=True`: na 0.7.0, no `cjsg` e no `cjpg` da familia eSAJ; na `main` `[unreleased]`, em todo `cjsg` e `cjpg`. Ele retorna um `int`, ignora `paginas` com warning e, com `auto_chunk=True`, soma resultados brutos por janela — pode divergir de `len(df)` por deduplicacao. No STF, o equivalente e `contar_decisoes()`.
- O juscraper avisa quando uma busca retorna muitos resultados. Mostre essa
  contagem ao usuario e peca confirmacao antes de prosseguir.

## Conceitos-chave

**Numero CNJ**: Formato NNNNNNN-DD.AAAA.J.TT.OOOO (ex: 1000149-71.2024.8.26.0346).
Aceito com ou sem separadores. Os digitos significam:
- NNNNNNN: numero sequencial
- DD: digito verificador
- AAAA: ano de ajuizamento
- J: segmento de justica (8 = Estadual)
- TT: tribunal (26 = SP, 21 = RS, 16 = PR, 07 = DFT)
- OOOO: origem/foro

Utilitarios para manipulacao: `from juscraper.utils.cnj import clean_cnj, split_cnj, format_cnj`
(detalhes em `references/api.md`).

**Paginacao 1-based**: `range(1, 4)` baixa paginas 1, 2, 3. `paginas=3` equivale a `range(1, 4)`.
`paginas=None` = todas (usar com cautela).

**Tipos de retorno**:
- `cpopg()` do eSAJ (TJSP, TJAC, TJAL, TJAM, TJCE): retorna `dict` com DataFrames (basicos, partes, movimentacoes, peticoes_diversas, audiencias, historico_classes, incidentes, delegacia). Os demais `cpopg` (TRFs, TJPE) e todo `cposg` retornam DataFrame (uma linha por processo ou recurso).
- `cjsg()`/`cjpg()`: retorna um unico `pandas.DataFrame`
- Consulta ou download em lista: uma linha por item pedido, e a coluna `motivo_falha` diz por que o que nao veio falhou (vazia = deu certo). Confira-a antes de analisar
- `listar_processos()`: retorna `pandas.DataFrame`
- `download_documents()`: retorna `pandas.DataFrame` com coluna `texto`

**Padrao download/parse**: as buscas e consultas dos tribunais tem variantes `_download()` e
`_parse()` para controle granular sobre arquivos brutos. O metodo sem sufixo combina ambos.

## Quando usar scrapers diretos vs agregadores

| Criterio | Scrapers diretos | Datajud | JusBR | ComunicaCNJ | PDPJ |
|---|---|---|---|---|---|
| Jurisprudencia (`cjsg`) | Sim — principal uso; STF via `listar_decisoes`; TSE so na `main` `[unreleased]` | Nao | Nao | Nao | Nao |
| Consulta por CNJ | eSAJ, TJPE, TRF1, TRF3, TRF5 e TRF6 (cpopg); TJSP, TJMG, TRF1 e TRF3 (cposg) | Sim (`listar_processos`) | Sim (`cpopg`) | Nao | Sim (`cpopg`) |
| Cross-tribunal | 1 tribunal por vez; varios com `jus.cjsg`/`jus.cpopg` `[unreleased]` | Sim (detecta tribunal pelo CNJ) | Sim | Sim (coluna `siglaTribunal`; filtro `sigla_tribunal` `[unreleased]`) | Sim (filtro `tribunal`) |
| Documentos/pecas | TRF1/TRF3/TRF5, TJPE e eSAJ via `cpopg(download_pecas=True)` | Nao | Sim (texto) | Nao | Sim (texto e/ou binario) |
| Busca por nome de parte / OAB | Nao | Nao | Nao | Nao | Sim (`pesquisa`) |
| Comunicacoes / DJe | Nao | Nao | Nao | Sim (`listar_comunicacoes`) | Nao |
| Contagem rapida | eSAJ (`count_only=True`) e STF (`contar_decisoes`) | Sim (`contar_processos`) | Nao | Nao | Sim (`contar`) |
| Autenticacao | Nenhuma | Nenhuma (key publica) | Obrigatoria (JWT do SSO do PJe) | Nenhuma | Obrigatoria (o mesmo JWT do JusBR) |

Priorize sempre os scrapers diretos quando o tribunal estiver disponivel — eles fornecem
dados mais ricos (ementas completas, filtros especificos) do que os agregadores. Os
agregadores entram quando o tribunal nao tem scraper direto, ou quando o caso de uso e
especifico (busca por parte, comunicacoes, contagem pre-coleta).

Detalhes completos dos agregadores em `references/agregadores.md` (o Falcao, so de jurisprudencia trabalhista, e o CNJ `[unreleased]`, so de indicadores e atos normativos, ficam fora da tabela acima).

## Tratamento de erros

Se o scraper falhar (timeout, bloqueio, erro HTTP):

- Aumente `sleep_time` e tente novamente com menos paginas.
- Tribunais ficam mais lentos em horario comercial — sugira tentar em outro horario.
- Se persistir, o Datajud e uma alternativa mais estavel para metadados de processos.

**Excecoes a conhecer:**

- **`ColetaParcialError`** `[v0.7.0+]`: a coleta parou depois de baixar parte. O que veio esta em `erro.resultado`; o motivo, em `causa_original(erro)`. Nao trate `.resultado` como a busca inteira. Com `retomada='pasta'`, repita a mesma chamada para continuar.
- **`RetryExhaustedError`**: 403/429/5xx persistente esgotou `max_retries` antes de vir qualquer pagina. Nao e subclasse de `requests.HTTPError`: para codigo defensivo, capture as duas.
- **`BotChallengeBlockedError`** e **`CaptchaEsgotadoError`**: o portal bloqueou ou o captcha nao foi resolvido. Insistir piora: espere, ou troque de rede.
- **`BuscaRecusadaError`**: o portal recusou a busca e disse por que, em `.mensagem_do_portal` (termo curto demais, por exemplo).
- **`PaginaInesperadaError`**: a resposta nao e a pagina esperada. Costuma ser mudanca no portal: confira se ha versao nova do juscraper.
- **`ExtraAusenteError`**: falta um extra; a mensagem traz o `pip install`.
- **`CredencialRecusadaError`**: chave do Datajud ou token do JusBR/PDPJ recusado (HTTP 401).
- **`PastaRecusadaError`**: a pasta de `retomada` guarda outra busca. Use uma pasta por busca.
- **`ValidationError`** (do pydantic, subclasse de `ValueError`): valor invalido num filtro, antes de qualquer pedido.
- **`TypeError` por kwarg desconhecido:** todos os endpoints rejeitam kwargs nao reconhecidos com mensagem amigavel e sugestao de typo (`(você quis dizer 'data_julgamento_inicio'?)`). Em codigo antigo, e um nome que saiu na 0.7.0: ver `references/api.md` §"Codigo escrito para versoes antigas".
- **`juscraper.courts.tjsp.exceptions.QueryTooLongError`:** no TJSP `cjsg`/`cjpg`, `pesquisa` com mais de 120 caracteres levanta erro antes do HTTP. Priorize os termos mais discriminativos.
- **Avisos (`UserWarning`) sao informacao sobre a amostra**, nao ruido: contagem truncada, dia acima do teto, decisoes que estao no eproc, falhas do lote. Nao os silencie, e relate-os ao usuario.

As que nao tem modulo escrito estao em `juscraper.core.exceptions`. Tratamento com codigo em `references/api.md` §"Quando parte da coleta falha".

## O que fazer com os dados

Pesquisa empirica em direito tipicamente envolve coleta → armazenamento → analise.
Apos a coleta:

- **Para explorar no chat:** `df.head()`, `df.describe()`, `df['coluna'].value_counts()`
- **Para salvar:** `df.to_csv('resultados.csv', index=False)` ou
  `df.to_parquet('resultados.parquet')` (parquet e melhor para DataFrames grandes). O
  juscraper nao instala `pyarrow`: rode `pip install pyarrow` antes do `to_parquet`.
- **Para combinar tribunais:** colete separadamente e concatene com `pd.concat([df1, df2])`,
  com uma coluna `tribunal`; na `main` `[unreleased]`, `jus.cjsg([...])` ja junta. As contagens de
  tribunais diferentes nao se comparam: cada portal inclui e le coisas diferentes.
- **cpopg do eSAJ retorna dict:** itere com `for tabela, df in resultado.items():`. O resto devolve DataFrame direto.
- **Enriquecer decisoes com dados do processo** (valor da causa, partes, classe, vara): merge
  com o `cpopg` pelo CNJ, onde o tribunal tem `cpopg`, e nao regex ou LLM sobre o texto da
  decisao. Ver `references/decisoes-e-processos.md` (com exemplo no TJSP).

## Workflow tipico do agente

1. Leia este SKILL.md (feito).
2. Execute o checklist "Antes de comecar" (instalacao, autenticacao).
3. Identifique o que o usuario precisa (processo especifico vs busca de jurisprudencia).
4. Aplique o roteamento de decisao (qual scraper, qual metodo).
5. Leia `references/api.md` para assinaturas e parametros exatos.
6. Se incerto sobre qual tribunal usar ou seus parametros, leia `references/tribunais.md`.
7. Use paginacao explicita e respeite rate limiting.
8. Execute.

## Arquivos de referencia

Leia a referencia apropriada antes de gerar codigo:

- **`references/api.md`** — Referencia completa da API: factory function, construtores,
  assinaturas dos metodos principais com parametros, tipos de retorno, download do inteiro teor,
  `retomada`, falhas, nomes que mudaram de versao. Leia antes de qualquer tarefa.

- **`references/tribunais.md`** — Matriz de capacidades dos tribunais,
  parametros especificos de cada tribunal (cada um tem filtros proprios na cjsg),
  plataformas, e gotchas comuns. Leia quando precisar escolher entre tribunais ou entender
  seus parametros especificos. Inclui as secoes TJGO, TJMG, TJRJ, TRFs, STF, STM e TSE.

- **`references/agregadores.md`** — Datajud, JusBR, ComunicaCNJ, PDPJ, Falcao e CNJ: construtores,
  metodos, autenticacao, gotchas. Leia quando o caso de uso for cross-tribunal,
  comunicacoes/DJe, contagem antes da coleta, ou download de pecas.

- **`references/varios-tribunais.md`** `[unreleased]` — `jus.cjsg`, `jus.cjpg`, `jus.cpopg`, `jus.cposg` e
  `jus.vinculos`: varios tribunais numa chamada, o que cada um inclui e por que as contagens nao se
  comparam. Leia quando a pergunta envolver mais de um tribunal ou os recursos de um processo.

- **`references/tjsp.md`** — Especificidades do TJSP: eSAJ ou eproc (`fonte`), `cjpg`,
  retorno de `cpopg`/`cposg`, diferencas da `cjsg`, `pesquisa=""`, `QueryTooLongError`, `auto_chunk`, cobertura temporal validada.

- **`references/decisoes-e-processos.md`** — Juntar `cjpg`/`cjsg` aos metadados do `cpopg` pelo CNJ.

- **`references/versao.md`** — Mapa skill ↔ versao do juscraper. Vocabulario das tags
  `[v0.3.0+]` a `[v0.7.0+]` e `[unreleased]`, alem do procedimento para bumps futuros.

- **`references/assuntos-tjsp.md`** — Arvore oficial de assuntos (classificacao tematica)
  do TJSP, coletada diretamente do portal. Inclui metodologia de extracao, listagem completa
  de **DIREITO DA SAUDE** (util para replicacoes), ramos principais e instrucoes de uso em
  `cjpg`/`cjsg`. Leia **sempre que precisar filtrar por assunto/tema** em vez de por texto
  livre — especialmente em replicacao de pesquisa empirica.

- **`references/assuntos-tjsp.json`** — Dump JSON completo (~2.3 MB, 8886 nós) acompanhando
  o .md. Carregue programaticamente quando precisar buscar codigos de forma exploratoria.

## Integracao com outras skills

Esta skill entrega **dados brutos**. O fluxo tipico de pesquisa empirica
em direito combina:

| Etapa | Skill | Produto |
|---|---|---|
| Coleta de decisoes/processos | **juscraper-skill** (esta) | DataFrame/Parquet com texto de decisoes |
| Codificacao via LLM (campos estruturados) | **dataframeit-skill** | DataFrame com colunas extraidas + `_input_tokens`/`_output_tokens` |
| Revisao de literatura | busca na web; **openalex-skill** so se o usuario pedir o OpenAlex pelo nome | Lista de artigos relevantes |

Se o usuario vai codificar o que foi coletado via LLM, lembre-o da
**dataframeit-skill** e, se ele tem plano Claude Code, do modo
`provider='claude_code'` (consome tokens do plano, nao API).

### Gotcha: nome da coluna de texto ao chamar dataframeit

O `cjpg` do TJSP traz o texto da sentenca na coluna **`decisao`** (`inteiro_teor`
na `main` `[unreleased]`); o `cjsg`
costuma trazer o texto em `ementa`, e o nome varia por tribunal (ver
`references/tribunais.md` §"Onde esta o texto da decisao"). Com
`text_column=None` (default), o `dataframeit` procura, nesta ordem, `texto`,
`text`, `decisao`, `content` e `content_text`; se nenhuma existir e o
DataFrame tiver uma unica coluna, usa essa coluna; senao levanta `ValueError`.
Em DataFrames do juscraper, `decisao` e inferida quando existe, mas um
DataFrame so com `ementa` falha, e uma coluna `texto` teria precedencia.
Prefira passar a coluna explicitamente:

```python
resultado = dataframeit(
    df_cjsg, ModeloPydantic, "Analise: {texto}",
    text_column="ementa",   # ou "decisao" no cjpg; confira df.columns antes
)
```

O total de tokens por linha e `_input_tokens + _output_tokens`; a coluna
`_total_tokens` nao existe desde o dataframeit 0.6.0, e `_reasoning_tokens`
ja esta contido em `_output_tokens` (nao somar de novo).

O mesmo vale para o `cpopg` do eSAJ, que retorna um dict de DataFrames —
extraia o DataFrame relevante (ex: `dados["partes"]`) e confirme
qual coluna contem o texto antes de passar.
