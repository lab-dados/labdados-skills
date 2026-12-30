# Changelog

Todas as mudanças notaveis deste marketplace serao documentadas aqui.
Formato baseado em [Keep a Changelog](https://keepachangelog.com/); versionamento
segue [Semantic Versioning](https://semver.org/).

## [1.21.0] - 2026-12-30

Adicionado:

- `juscraper` (plugin 1.6.0): `references/varios-tribunais.md`, com as funcoes que consultam varios tribunais numa chamada (`jus.cjsg`, `jus.cjpg`, `jus.cpopg`, `jus.cposg` e `jus.vinculos`), so na `main` do juscraper: o que cada tribunal inclui e por que as contagens nao se comparam.
- `juscraper`: coleta que continua de onde parou (`retomada`), PDF das decisoes em lote (`baixar_acordaos`, `baixar_sentencas`, `baixar_inteiros_teores`), divisao do TJSP entre eSAJ e eproc desde 2025 (`fonte`), `cpopg` de TJAC, TJAL, TJAM e TJCE e `cposg` de TRF1 e TRF3. Marcados `[unreleased]`: TJGO, TRF2, TRF4, a busca do TSE e o agregador CNJ (Justica em Numeros e atos normativos).

Modificado:

- `juscraper` (plugin 1.6.0): a skill inteira passa a descrever a 0.7.0 do PyPI (22/12/2026) e a `main` de 30/12/2026 (`10b83fe`); antes, descrevia a 0.5.0. Quem tem uma versao anterior do pacote precisa atualiza-lo: a 0.7.0 tirou os nomes antigos de parametros e de extras.
  - Extras: `navegador`, `captcha` e `tls`, no lugar de `waf`, `stf`, `govbr` e `tjmg`. O `auth_firefox()` e o extra `firefox` sairam.
  - Falhas: a coleta que para no meio levanta `ColetaParcialError`, com o que veio em `.resultado`, tambem no Datajud, que antes avisava e devolvia menos. `references/api.md` tem uma secao para codigo escrito para versoes antigas e outra para o que muda na `main`.
  - Downloads: so os metodos de lote sao ensinados; os no singular ainda existem na 0.7.0 e sairam na `main` (jtrecenti/juscraper#1615).
- `juscraper`: a `description` tira o TJAP e cita TRF2, TRF4 e CNJ.

Removido:

- `juscraper`: o TJAP, que saiu do juscraper na 0.7.0. Continua na lista de tribunais do Datajud.

Corrigido:

- `juscraper`: os limites do `cpopg` e do `cposg` do TJSP na 0.5.0 (movimentacoes vazias, um processo por vez) nao existem mais, e o exemplo de juncao com o `cjpg` passa a consultar a lista inteira.
- `juscraper`: os exemplos de `references/assuntos-tjsp.md` usavam `assuntos=`, que a 0.7.0 recusa, um caminho de arquivo com erro de sintaxe e um codigo agrupador, que nao traz resultado. A arvore do ramo da saude misturava os codigos da rede publica e dos planos de saude: 6688 e medicamento na rede publica, e nao na suplementar (6715). O codigo 10070, citado como "Saude" do TJSP, nao existe na arvore.

## [1.20.0] - 2026-12-30

Adicionado:

- `raspe` (plugin 2.2.0): taxas de juros por instituicao financeira do Banco Central (bdcdo/raspe#211), em `references/bcb.md`.
- `raspe`: autos de infracao do IBAMA (bdcdo/raspe#236), em `references/ibama.md`, e a busca de proposicoes da Camara no inteiro teor, `camara.proposicoes_busca()` (bdcdo/raspe#220), com o download dele, `camara.proposicoes_inteiro_teor()` (bdcdo/raspe#222), em `references/camara_proposicoes.md`.

Modificado:

- `raspe` (plugin 2.2.0): o limite de paginas de `ans`, `anvisa` e `saudelegis` passa a ser a opcao `max_paginas`, como em `raspe.scraper("anvisa", max_paginas=3)`, conforme bdcdo/raspe#235, no lugar do atributo interno `_max_pages`. Quem tem o raspe instalado de antes dela precisa atualiza-lo.
- `raspe-builder` (plugin 1.2.1): a chamada real de uma pagina em fonte com navegador usa `max_paginas=1`, e o construtor do raspador novo precisa aceitar a opcao.

Corrigido:

- `raspe`: repetir `uv add` com o mesmo endereco nao atualizava o pacote num projeto com `uv.lock`; a `SKILL.md` passa a indicar `--upgrade-package raspe`.
- `raspe`: `references/playwright.md` atribuia o limite de 100 paginas da ANS e da ANVISA a paginacao do Datalegis; o limite e do raspe.

## [1.19.1] - 2026-12-30

Adicionado:

- `raspe` (plugin 2.1.0): casos da Corte Interamericana de Direitos Humanos em supervisao de cumprimento de sentenca e arquivados, conforme bdcdo/raspe#204. `references/corteidh.md` cobre `corteidh.casos()`: o que fica fora das listas, o cache local (`cache_path`) e o download dos PDFs.

Modificado:

- `openalex` (plugin 1.1.4): a `description` passa a disparar a skill so quando o usuario cita o OpenAlex pelo nome. A versao anterior disparava em qualquer pedido de levantamento de literatura: num pedido de literatura sobre pre-registro, sem mencao ao OpenAlex, o agente carregou a skill, parou na checagem da chave de API e so seguiu com busca na web depois de o usuario mandar.
- `raspe` (plugin 2.1.0), `juscraper` (plugin 1.5.8) e `dataframeit` (plugin 1.3.7): o encaminhamento de revisao de literatura passa a ser a busca na web, e o `openalex` so quando o usuario pede o OpenAlex pelo nome. A `description` do `raspe` diz tambem que revisao de literatura ou bibliometria sem citar a CAPES nao e raspe. O cruzamento por ID do OpenAlex em `raspe/references/capes.md` nao mudou.

## [1.19.0] - 2026-12-30

Modificado:

- **Incompativel**, `raspe` (plugin 2.0.0): a skill passa a ensinar a API nova do raspe (bdcdo/raspe#232), com um objeto por orgao ou fonte e um metodo por coleta: `camara = raspe.scraper("camara")` e `camara.votos(...)`, no lugar da funcao por fonte seguida de `.raspar(...)`, que saiu da biblioteca. Quem tem o raspe instalado de antes de 30/12/2026 precisa atualiza-lo.
  - `references/api.md` ganha "Opcoes do objeto" (`debug`, `download_path`, `timeout`, `sleep_time`, `max_retries`, `headless` e `api_key`, que vao em `raspe.scraper()`) e "Codigo da API antiga", com os nomes que mudaram alem da troca do primeiro `_` por ponto.
  - O teto das fontes com navegador (`_max_pages`) e do raspador da coleta, e nao do objeto: posto no objeto, nao tem efeito nem da erro.
  - Parametros e colunas saem de `help(camara.votos)` e de `camara.votos.raspador`, e a lista de coletas, de `senado.coletas()`.
- `raspe-builder` (plugin 1.2.0): a coleta nova e um metodo com `@coleta` em `src/raspe/orgaos/<orgao>.py`, o `Registro` fica em `tests/<pasta>/registro.py`, e nao se edita `src/raspe/__init__.py`. No sync com a skill `raspe`, a tabela de colunas segue o titulo da reference (`# ipea.publicacoes()`), e nao o nome do arquivo.

Corrigido:

- `raspe`: `receita.decisoes_drj()` para com `CaptchaError`, e nao `RateLimitError`, se o portal pedir captcha (bdcdo/raspe#210); com 20 ids ou mais, os votos, as orientacoes e os autores e temas de proposicoes da Camara saem dos arquivos anuais, e nao de uma consulta por id (bdcdo/raspe#196 e bdcdo/raspe#212).
- `juscraper-builder` (plugin 1.3.1): caminho do inteiro teor do eproc, que virou pasta no juscraper.

## [1.18.28] - 2026-12-27

Adicionado:

- `raspe` (plugin 1.3.0): contencioso administrativo fiscal, conforme bdcdo/raspe#193 e bdcdo/raspe#194. `references/carf.md` cobre `raspe.carf()` (acordaos do CARF e dos antigos Conselhos de Contribuintes) e `raspe.carf_inteiro_teor()` (PDFs), e `references/drj.md`, `raspe.drj()` (ementas das Delegacias de Julgamento): operadores da busca, acordaos que o filtro de data perde, busca normal ou exportacao, e a diferenca para `raspe.receita()`. A `description` ganha o gatilho, e o encaminhamento de acordaos para a `juscraper` passa a valer so para os judiciais.

## [1.18.27] - 2026-12-27

Corrigido:

- `raspe` (plugin 1.2.1): `expand` e `extract` em `references/api.md`, conforme bdcdo/raspe#195: termo de varias palavras fica inteiro, expressao malformada levanta `ValueError`, e o link que falha entra num `UserWarning`.

## [1.18.26] - 2026-12-27

Modificado:

- `raspe` (plugin 1.2.0): alinhada a `main` do raspe (`6824140`), que passou de 13 para 178 fontes com as tabelas de Dados Abertos da Camara e do Senado e a Receita Federal.
  - Onze references novas: `dados-abertos.md` (regras comuns e como ler parametros e colunas no pacote instalado), nove de area (deputados, votacoes e eventos, arquivos anuais, senadores, plenario, comissoes, normas e orcamento, servidores, contratacoes) e `receita.md`. As tabelas de detalhe de proposicoes e processos ficam em `camara_proposicoes.md` e `senado_processos.md`, que ganham tambem os filtros novos.
  - `SKILL.md`: roteamento e vocabulario por area, `description` com os gatilhos novos, aviso sobre dado pessoal e sobre contar as consultas antes.
  - Sai a matriz de colunas da `fontes.md`, que repetia as tabelas das references.
- `raspe-builder` (plugin 1.1.1): `raspe-skill-sync.md` segue o desenho novo, e a regra de cache das fontes em arquivos aponta para "Que fontes entram", do `CONTRIBUTING.md` do raspe.

Corrigido:

- `raspe`: colunas de `camara` e `senado` (nao ha `descricao` nem `trecho_descricao`) e o Exemplo 1, que as renomeava; `tipo_materia` invalido na Camara levanta erro; `revogada` do CFM e `S`, `N` ou `U`; `sleep_time` padrao de 1 s; o que `expand`, `remove_duplicates`, `extract` e `check` fazem.

## [1.18.25] - 2026-12-27

Modificado:

- Destino das fontes novas nas tres skills: tribunal, inclusive de contas, vai para o juscraper; as demais fontes vao para o raspe, tambem quando sao lista ou arquivos para baixar; `raspador-builder` fica para o que nao cabe nos dois ou para quem quer um programa avulso. Fonte que publica os dados em arquivos: baixar tudo uma vez, guardar em cache local e depois baixar so o que e novo ou mudou.
- `juscraper-builder` (plugin 1.3.0): alinhada a `main` do juscraper (`260fe62`), que trocou o Quarto pelo Sphinx, reorganizou o `CONTRIBUTING.md` e ganhou as bases do `cjsg`, os catalogos, a `retomada` e o token de captcha num Chrome comum.
  - A skill aponta para o repositorio e para o raspador do TJDFT como modelo. Captcha de widget que um Chrome comum recebe sem desafio deixa de ser caso de parar, e o TJGO deixa de ser exemplo de captcha nao conferido.
- `raspe-builder` (plugin 1.1.0): alinhada a `main` do raspe (`ed3e0af`): fabrica por `scrapers.ScraperX`, registro em `_REGISTROS`, ty no lugar do mypy, `sleep_time` da base, tabelas das APIs da Camara e do Senado pelo roteiro do `CONTRIBUTING.md` e raspador de arquivos.
- `raspador-builder` (plugin 1.0.2): `description` e Etapa 0 dizem quando a fonte cabe numa das bibliotecas.

Removido:

- `juscraper-builder`: `validate_scraper.py`, que reprovava raspadores corretos da `main` (TJRO, TJPA, TSE, STM) e cujo papel e dos testes do proprio juscraper; `analyze_requests.py`, que nao achava a paginacao em corpo JSON; o template e as references, que copiavam regras e codigo do repositorio.
- `raspe-builder`: as references de arquitetura, fabrica, testes e checklist, que copiavam as docstrings e o `CLAUDE.md` do raspe.

## [1.18.24] - 2026-12-26

Adicionado:

- `dataframeit` (plugin 1.3.6): `references/modelos-parametros.md` diz qual `prompt_cache_options` passar na OpenAI e no Azure, com e sem busca web, por modelo e por versao do dataframeit, e manda perguntar o modelo em vez de deduzi-lo do nome do deployment. O `SKILL.md` e o `references/runs-longos.md` apontam para a secao.

## [1.18.22] - 2026-11-16

Corrigido:

- `juscraper` (plugin 1.5.7): trechos escritos a mao que ainda contavam 30 tribunais, sem o STM e o TSE da cobertura da 1.5.6; conferido no `_SCRAPERS` da `main` do juscraper (`38ccf44`).
  - `SKILL.md`: o cabecalho da tabela "scrapers diretos vs agregadores" cita STM e TSE, e a linha de jurisprudencia diz que o STM tem `cjsg` e que o TSE nao busca; as duas linhas de `cjsg` (roteamento e vocabulario) citam o STM.
  - `references/api.md`: a lista de siglas da factory vai de 30 a 32 tribunais, com `stm` e `tse`; construtores dos dois; o `cjsg` tambem esta disponivel no STM.
  - `references/agregadores.md`: o alias `STM` do Datajud aponta para o scraper proprio, como o do STF.
  - `references/versao.md`: o `grep` de siglas da verificacao inclui `stm`, `tse` e `falcao`, que a factory tem e ele nao procurava.
- `raspe` (plugin 1.1.8): em `references/exemplos.md`, o objetivo do Exemplo 1 dizia "leis e proposicoes" para `presidencia` + `camara` + `senado`, que leem a legislacao ja publicada; o texto diz isso e aponta as proposicoes para `raspe.camara_proposicoes()` e `raspe.senado_processos()`. O codigo do exemplo nao mudou; o classificador sugerido no fim extrai `tipo_norma` no lugar de `fase_processo`. `references/camara.md` e `references/senado.md` tambem diziam que essas fontes retornam proposicoes, no escopo e na descricao das colunas.

## [1.18.21] - 2026-11-16

Corrigido:

- `raspe` (plugin 1.1.7): alinhada a `main` do raspe (`0be1fb4`), que ganhou as fontes `raspe.camara_proposicoes()` e `raspe.senado_processos()` (APIs oficiais de Dados Abertos da Camara e do Senado); o `colunas-raspe` agendado reprovava.
  - `references/camara_proposicoes.md` e `references/senado_processos.md`, novas: assinatura (`pesquisa`, `ano`, `sigla_tipo`, `data_inicio`, `data_fim`, `paginas`), colunas geradas do `docs/colunas.md` e as regras de cada API conferidas ao vivo. Na Camara, a busca sem `pesquisa` exige filtro de tempo, o periodo de mais de 3 meses sai em varias consultas e ai `paginas` levanta `ValidationError`. No Senado, a busca exige `ano` ou `data_inicio`, a API nao pagina e, sem `ano`, o periodo sai em consultas de ate um ano.
  - `references/fontes.md`: matriz de colunas regenerada, e as duas fontes na matriz geral, nos limites, na cobertura, na tabela de `text_column` (`ementa`) e na combinacao de fontes. A cobertura dizia que `camara` e `senado` trazem proposicoes; elas leem a busca de legislacao ja publicada, e as proposicoes saem das fontes novas.
  - `SKILL.md`: as duas fontes no roteamento, no vocabulario ("projetos de lei" passa a apontar para elas), na instalacao, nos filtros de data e de ano, na tabela de references e na `description`.
  - `references/api.md`: as duas factories na tabela; o `scraper_manager` cobre todas as fontes, nao so cinco.

## [1.18.20] - 2026-11-16

Corrigido:

- `juscraper` (plugin 1.5.6): cobertura regenerada contra a `main` do juscraper (`2fcfaf2`), que ganhou os scrapers do STM e do TSE e o `cjpg` do TJMS; o `juscraper-cobertura` agendado reprovava.
  - STM `[unreleased]`: `cjsg` de acordaos, com secao nova em `references/tribunais.md` (filtros, colunas, WAF que recusa IP de datacenter fora do Brasil com `BotChallengeBlockedError`, e a busca por expressao exata quando ha filtro de data).
  - TSE `[unreleased]`: so `baixar_inteiro_teor`/`baixar_inteiros_teores` pelo codigo da decisao (tambem de TRE) e os catalogos `listar_*`; a busca nao existe (o portal exige captcha, e `cjsg` levanta `NotImplementedError`), e a skill diz isso na `description`, na arvore de decisao e na secao nova.
  - TJMS `[unreleased]`: `cjpg` e `baixar_sentenca`/`baixar_sentencas`, como no TJSP.
  - `description` da skill e a do marketplace citam STM e TSE; a contagem de tribunais com scraper direto vai de 30 a 32.

## [1.18.19] - 2026-11-16

Corrigido:

- `raspe-builder` (plugin 1.0.13): alinhada a `main` do raspe (#87, #88, #89).
  - `references/raspe-architecture.md`: o `_raspar` e concreto e comum na `AbstractScraper` (le, limpa a pasta, poe `termo_busca`), e o contrato abstrato e o `_download_data`; o do `PlaywrightScraper` roda o `_baixar_async` (tambem no Jupyter) e avisa do teto fora do loop, sem o antigo `_rodar_async`. O `_paginar_por_numero` deixou de ter padrao (levanta `NotImplementedError`) e e obrigatorio em `NUMBERED_LINKS` e `SELECT_DROPDOWN`, com espera por algo que so a pagina nova tem; os modelos sao o SaudeLegis (rodape AJAX) e o Datalegis (contagem do combobox), com `_paginas_pela_contagem` e `_inicio_da_pagina`. Novo: `_conferir_itens`.
  - `SKILL.md`: o template 4.A so registrava no log o item que falhava; agora chama `_conferir_itens` (`UserWarning` com parte dos itens, `ScraperError` com a causa com todos). O template 4.C usava `NUMBERED_LINKS` sem `_paginar_por_numero`, o que quebrava na pagina 2; agora o traz, com placeholders.
  - `references/test-patterns.md` e `checklist.md`: a lista `RASPADORES` do `tests/test_parse_page_erros.py` sai das fabricas publicas, e a fonte que pula itens entra em `ITENS`. O `capturar_paginas_lidas` recebe a `espera` de cada cenario e nao grava quando a busca da outra coisa; sem resultados, o sample e a pagina que a contagem leu.
- `raspe` (plugin 1.1.6): alinhada ao raspe #88 e #90.
  - `references/camara.md`, `senado.md` e `api.md`: `pesquisa` opcional (`termo_busca` sai sempre), `tipo_materia` texto, `ano` de quatro digitos. Os valores de `tipo_materia` documentados (`"LEI"`, `"MPV"`, `"PLS"`) davam zero resultados sem erro (conferido ao vivo com "saude" em 2023): a Camara aceita o nome por extenso (`"Lei Ordinaria"`) e o Senado, `"SIGLA - Nome"` (`"LEI - Lei"`).
  - `SKILL.md` e `api.md`: toda fonte tem schema de entrada, e parametro desconhecido levanta `ValidationError` (nao e mais ignorado, e o `ValueError` de duas listas saiu). Item ilegivel chega a quem chamou (`UserWarning` ou erro da pagina), e nao fica so no log. O filtro por `ano` vale tambem no CFM.

## [1.18.18] - 2026-11-16

Corrigido:

- `raspe-builder` (plugin 1.0.12): o passo 1 da Etapa 7 da `SKILL.md` mandava rodar a fonte isolada (`pytest tests/{fonte}/ tests/schemas/ tests/test_parse_page_erros.py --no-cov`) antes de regerar o `docs/colunas.md`. Como `tests/schemas/` inclui o `test_documentacao.py`, que compara o `docs/colunas.md` versionado com o gerado pelos schemas, a fonte nova com schema reprovava ali ate a regeracao. Agora o `python -m raspe.schemas.documentacao` vem antes do comando. A secao "Rodar" da `references/test-patterns.md` repetia esse comando sem a regeracao (e mandava rodar a suite completa, que reprova pelo mesmo teste) e passa a apontar para a Etapa 7. A tabela de paginacao da `references/playwright-mcp-recon.md` repetia multiplier e increment da tabela da `references/raspe-architecture.md`; a recon passa a pedir o nome do parametro e o valor dele nas paginas 1 e 2, e aponta para a tabela da architecture, que passa a dizer tambem que o multiplier e a diferenca entre esses valores; a tabela foi conferida na `main` do raspe (Folha `sr=1, 26, 51`, Presidencia `posicao=0, 10, 20`, NYT `page=0, 1, 2`, Camara `pagina=1, 2, 3`). O aviso sobre paginacao por token ou cursor continua na recon.

## [1.18.17] - 2026-11-16

Corrigido:

- `raspe-builder` (plugin 1.0.11): a `SKILL.md`, a `references/raspe-architecture.md` e a `references/playwright-mcp-recon.md` davam a paginacao da Folha como `rg=0, 25, 50` (multiplier 25, increment -25). Na `main` do raspe, a Folha pagina por `sr=1, 26, 51` (multiplier 25, increment -24), e o contrato da Folha confere `sr=1` e `sr=26` no matcher. As tres passam a dizer `sr`, a tabela de configuracoes separa o offset que comeca em 0 (`posicao=0, 10, 20`, Presidencia) do que comeca em 1 (`sr=1, 26, 51`, Folha), e a skill da a regra geral: o increment e o valor do parametro na pagina 1 menos o multiplier. O mapeamento da Etapa 3 pede esse valor no lugar de "1-based ou 0-based?". Da mesma conferencia: o `tests/test_parse_page_erros.py` do raspe, que confere que o erro de leitura do `_parse_page` chega ao `ScraperError`, so cobre as classes da lista `RASPADORES`, e a skill nao mandava por a fonte nova nela. A Etapa 6 da `SKILL.md`, a `references/test-patterns.md` e a `checklist.md` passam a mandar, para fonte HTTP e Playwright, e o comando de rodar a fonte isolada inclui esse teste. A secao "Encoding" da `SKILL.md` mandava, como alternativa, abrir a pagina com `encoding='latin-1'` no `_parse_page`, mas a base grava toda pagina em UTF-8: em latin-1 os acentos quebram e esse teste reprova. Ela tambem sugeria `r0.encoding` no `_find_n_pags`, que so alcanca a pagina 1. Agora diz que o `_parse_page` le em UTF-8 e que o charset se corrige num `_set_r` sobrescrito, por onde passam todas as paginas (detalhe na `raspe-architecture.md`). O template JSON abre o arquivo com `encoding='utf-8'`, como o `ScraperNYT`.

## [1.18.16] - 2026-11-16

Corrigido:

- `raspe-builder` (plugin 1.0.10): a `references/raspe-architecture.md` dizia que o `_download_data` do `BaseScraper` chama `_get_n_pags` e que a contagem sai de uma requisicao inicial sem o parametro de pagina. Na `main` do raspe (#86), o `_get_n_pags` nao existe: a contagem vem da propria pagina 1 (`_set_query_atual(query_base, 1)`, que no NYT envia `page=0`), e essa resposta e gravada como pagina 1 sem ser pedida de novo. A reference passa a descrever esse fluxo, e o template de `test_raspar_contract.py` da `references/test-patterns.md` deixa de ter um `responses.add` a mais para a pagina 1: com ele, a pagina 2 recebia o sample da pagina 1 e o teste duplicava linhas. O matcher da paginacao tipica confere tambem o parametro de pagina. O `_find_n_pags` do template HTTP da `SKILL.md` calcula as paginas com `self._paginas_para` (raspe #85), como os raspadores HTTP do raspe que leem o total de resultados, e a reference documenta esse helper e o `_avisar_teto`. Da mesma conferencia: o template do `_parse_page` e a `checklist.md` mandavam capturar o erro de leitura da pagina e devolver DataFrame vazio, o que o raspe deixou de fazer (#84); agora o erro sobe e o `_parse_data` o leva ao `UserWarning` ou ao `ScraperError`.

## [1.18.15] - 2026-11-16

Corrigido:

- `raspe` (plugin 1.1.5): a secao "Tratamento de erros" da `SKILL.md` e a "Retry automatico" da `references/api.md` descreviam o raspe antigo, em que 429 e 5xx na requisicao inicial viravam DataFrame vazio e paginas seguintes com erro eram puladas. Na `main` do raspe, toda pagina passa pelas tentativas, e `RateLimitError`, `APIError` e os erros do `requests` sobem para quem chamou `raspar()`, interrompendo a coleta. Pagina que nao rende linhas sai no `UserWarning` com o erro dela, e nenhuma pagina lida vira `ScraperError` com a causa em `__cause__`. Na busca com lista, o valor que falha fica de fora com `UserWarning`. O teto da fonte tambem avisa com `UserWarning`. A skill agora ensina esse comportamento e da a dica de dividir coletas longas em blocos de `paginas`. Correcoes da mesma conferencia: a Camara tem teto de 10.000 resultados (500 paginas de 20, e nao 10 por pagina sem teto), a CAPES le o tamanho da pagina dos itens da pagina 1 (30, e nao o `data-per-page` de 20), o Python minimo e 3.11 e, no passo 7 do workflow, `paginas` levanta `ValidationError` nas fontes Playwright em vez de "nao ter efeito". Os fatos que se repetiam nas references (fontes Playwright recusam `paginas` e lista, nomes antigos do parametro de busca) ficam so na `api.md`; as outras apontam para ela. A prosa deixa de nomear `camara` e `senado` como fontes sem schema, fato que nao era conferido, e aponta para a matriz de colunas da `fontes.md`, gerada do raspe. A lista de excecoes, com quando cada uma sobe, fica so na `api.md`; a `SKILL.md` diz o que fazer com cada uma. O `scripts/colunas_raspe.py` passa a conferir, contra o `docs/colunas.md` do raspe, as colunas citadas na tabela de `text_column` da `fontes.md`.

## [1.18.14] - 2026-11-15

Corrigido:

- `raspe` (plugin 1.1.4): as tabelas de colunas das references eram digitadas e estavam desatualizadas em relacao a `main` do raspe. O CFM devolve `tipo`, `uf`, `numero_ano`, `situacao`, `ementa` e `link` (a `fontes.md` listava `Tipo`, `UF`, `Nº/Ano`...), a Presidencia ganhou `rotulo`, e toda fonte com schema de saida termina em `termo_busca`, inclusive na busca sem resultado, que devolve DataFrame vazio com as colunas do schema (a skill dizia que a coluna faltava em `cfm` e `nyt` e que a busca vazia das fontes Playwright nao tinha coluna nenhuma). Agora a tabela de cada reference e a matriz da `fontes.md` sao geradas do `docs/colunas.md` do raspe pelo `scripts/colunas_raspe.py`, entre marcadores `colunas-raspe`, e o workflow `colunas-raspe` confere os blocos contra a `main` do raspe em todo PR que toca a skill e uma vez por semana. A skill tambem passa a ensinar `pesquisa` como parametro de busca de toda fonte (`texto`, `assunto` e `termo` ficam como nomes antigos, com `DeprecationWarning`), que `paginas` e lista em `saudelegis`, `ans` e `anvisa` levantam `ValidationError` em vez de serem ignorados, que o teto `_max_pages` emite `UserWarning` e que a `situacao` de ANS e ANVISA traz o rotulo do portal (`Vigente`, `Vigente com Alteracoes`, `Revogado`...) e nao `None` para ato vigente; os exemplos separam os revogados pelo prefixo `Revogado` em vez de filtrar por `isna()`.
- `raspe-builder` (plugin 1.0.9): no sync com a skill `raspe`, a reference da fonte nova leva os marcadores vazios do bloco de colunas, e a tabela e a matriz da `fontes.md` saem do `scripts/colunas_raspe.py`, em vez de copiadas a mao. O teste de integracao rapido (Etapa 7 e `checklist.md`) passava `paginas` tambem a fonte Playwright, cujo schema o recusa com `ValidationError`; agora a fonte Playwright limita a coleta com `_max_pages = 1`.

## [1.18.13] - 2026-11-15

Corrigido:

- `raspe-builder` (plugin 1.0.8): a skill dizia que fonte Playwright nao tem `test_raspar_contract.py` nem `samples/raspar/`, mas o raspe hoje testa o `raspar()` das fontes Playwright sem abrir o navegador, com a pagina falsa de `navegador_falso` (`tests/saudelegis/test_raspar_contract.py`, raspe #82). A secao "Testes para Playwright" da `test-patterns.md` passa a ensinar esse contrato, com template, a ordem das leituras que a pagina falsa devolve (contagem primeiro, depois uma por pagina salva) e o script de captura com `capturar_paginas_lidas`; o `test_config.py` continua ao lado. A Etapa 6 da `SKILL.md` repetia o template HTTP e as regras de matcher da `test-patterns.md` e agora so aponta para ela. No sync com a skill `raspe`, a tabela "Colunas retornadas" da reference da fonte deixa de ser digitada: vem copiada do `docs/colunas.md` gerado a partir do schema de saida, e a matriz de colunas da `fontes.md` segue a mesma ordem.

## [1.18.12] - 2026-11-15

Corrigido:

- `juscraper` (plugin 1.5.5): a skill dizia estar alinhada a 0.4.0, com so partes da 0.5.0 revistas, e faltavam a politica HTTP, o `motivo_falha` e o `auth_govbr()`. Agora segue a 0.5.0. A `references/agregadores.md` ganha a secao "JusBR e PDPJ", com o token compartilhado (carregado de `PDPJ_JWT` ou do cache do `auth_govbr()`, extra `govbr`), o vocabulario do `motivo_falha` e os perfis do `politica=`. O Datajud e o TRF3 tambem aceitam `politica=`, o ComunicaCNJ aceita `numero_processo`, e no PDPJ `with_text`/`with_binary` passam a ser keyword-only. A `SKILL.md` deixa de dizer que JusBR e PDPJ usam tokens distintos e que o PDPJ aceita token vencido. A cobertura foi regenerada contra a `main` do juscraper (`30eb73c`): o `cposg` do TRF3 e o `baixar_acordao`/`baixar_acordaos` de TJCE e TJMS entram como `[unreleased]`.

## [1.18.11] - 2026-11-15

Corrigido:

- `raspe-builder` (plugin 1.0.7): a skill nao ensinava `schema_entrada`, `schema_saida` nem `colunas`, que o `CLAUDE.md` do raspe exige de toda fonte nova, e os templates geravam fonte sem validacao de entrada. Agora a `SKILL.md` traz o template dos schemas (etapa 4.0), os templates HTTP e Playwright declaram os dois schemas, usam `self.colunas` e leem `pesquisa`, e a fonte e registrada em `ESPERADOS` de `tests/schemas/test_schema_coverage.py`. Os testes de contrato conferem as colunas por igualdade (`list(df.columns) == Output<Fonte>.colunas()`, tambem no no_results), como no `CLAUDE.md` do raspe, e nao mais por subconjunto. A `raspe-architecture.md` ganha a secao "Schemas" e descreve o pipeline atual do `PlaywrightScraper` (o `_raspar_async` nao existe mais), com as esperas de `page_load_wait`, o DataFrame vazio com `colunas` quando ha zero paginas e a limpeza da pasta de download com `debug=False`. A Etapa 5 dizia que o `mapping` de `scraper()` era convencao so das fontes HTTP; hoje o raspe reprova fonte, HTTP ou Playwright, que falte no `_MAPPING` ou no `raspe/scrapers/__init__.py`, e a skill passa a pedir os dois.

## [1.18.10] - 2026-11-15

Corrigido:

- `explainer-video` (plugin 1.0.4): sem as bibliotecas do Google, o `scripts/upload_youtube.py` mandava rodar `pip install --break-system-packages`, fora da convencao do uv (#59), e, quando faltava tambem o `google-api-python-client`, nem chegava a dica: parava num `ModuleNotFoundError`. Agora o script confere as dependencias logo no inicio, diz qual import falhou e imprime `uv pip install --python <python do script>` e, sem o uv, `<python do script> -m pip install`, os dois no Python que roda o script, sem `--break-system-packages`; se esse Python for o do sistema e recusar a instalacao, manda criar um venv. O `tests/test_upload_youtube.py` roda o script sem as dependencias e confere a dica.

## [1.18.9] - 2026-11-15

Alterado (#8):

- `dataframeit` (plugin 1.3.4), `juscraper` (plugin 1.5.4), `raspe` (plugin 1.1.3) e `explainer-video` (plugin 1.0.3): a instalacao mandava usar o pip (so a `juscraper` citava `uv add`, e so para o pacote base). Agora cada `SKILL.md` diz para preferir o uv: `uv add` num projeto com `pyproject.toml`, `uv venv` e depois `uv pip install` fora de projeto, e, depois de instalar pelo uv, `uv run python` (e `uv pip show` para conferir), porque o pacote fica no `.venv`; a `explainer-video` cria o ambiente com `uv venv` numa pasta do `mktemp`, fora do repo do app, e roda os scripts com o Python dele. Os `pip install` das references valem trocando o comando, e a checagem de instalacao aceita `uv pip show`. A tabela de extras da `dataframeit` passa a por aspas nos extras (`'dataframeit[openai]'`), que sem aspas viram glob no zsh. Se o usuario nao tem o uv, a skill sugere instala-lo e segue com o pip se ele preferir. O README diz o mesmo nos pre-requisitos, e o `tests/test_instalacao.py` reprova `SKILL.md` que mande usar o pip sem sugerir o uv. Comandos rodados com o uv 0.13.5 (dataframeit 0.11.1, raspe 0.1.0 com `[browser]`, juscraper com `[tjmg]`).

## [1.18.8] - 2026-11-15

Corrigido:

- `raspe-builder` (plugin 1.0.6): o HTML de referencia da Etapa 2 ia para `/tmp/raspe-recon/<fonte>/` e a captura de conferencia dos samples, para `/tmp/captura-{fonte}`, caminhos fixos. Agora vao para pastas do `mktemp -d`, e o comando imprime o caminho criado. O nome da fonte no caminho deixa achar a pasta de novo. A Etapa 7 tambem nao dizia como achar o clone do `labdados-skills` (`<MARKETPLACE_ROOT>`): os pre-requisitos agora o procuram, antes de qualquer `cd`, no diretorio atual e no irmao `labdados-skills` do clone do raspe, com um comando pronto, e confirmam o caminho com o usuario (ou perguntam, se nao acharem). O README diz o mesmo.

## [1.18.7] - 2026-11-15

Corrigido:

- `juscraper` (plugin 1.5.3): a `description` terminava em "usar a juscraper-builder", e nao no aviso "Nao confundir com" das outras skills, e o `tests/test_descricoes.py` aceitava "usar a" so por isso. Agora comeca por "Usar quando" e termina em "Nao confundir com juscraper-builder (escrever raspador novo)", e o teste deixa de aceitar "usar a". Cobertura conferida de novo contra a `main` do juscraper (`3bf8205`), sem mudanca.

## [1.18.6] - 2026-11-15

Corrigido:

- `raspe-builder` (plugin 1.0.5): para achar o clone do raspe, a `SKILL.md` tentava `~/dev/raspe`, `~/Desktop/dev/raspe`, `~/repos/raspe` e `~/code/raspe`, pastas de uma maquina so. Agora procura no diretorio atual e no clone irmao `../raspe`, com um comando pronto, e confirma o caminho com o usuario (ou pergunta, se nao achar). O README diz o mesmo.
- `explainer-video` (plugin 1.0.2): o clone do repositorio, o screenshot de conferencia e o log do servidor iam para caminhos fixos em `/tmp`. Agora vao para pastas do `mktemp`, fora do repo do app, e o comando imprime o caminho criado.

## [1.18.5] - 2026-11-15

Corrigido (#24):

- `dataframeit` (plugin 1.3.3): a lista de modelos que recusam `temperature` (erro 400 com valor diferente do padrao) parava no Claude Sonnet 5 e nos Opus; inclui agora o Haiku 5.5, o Sonnet 5.5 e o Fable, na `SKILL.md` e na tabela da `modelos-parametros.md`, que ganha tambem os IDs `claude-haiku-5-5`, `claude-sonnet-5-5` e `claude-fable-5-2`. A `api.md` e a regra 4 da `modelos-parametros.md`, que repetiam a lista desatualizada, passam a apontar para a tabela. A data "aposentadoria do Haiku 4.5 nao antes de 15/10/2026" ja tinha passado: em 03/11/2026 ele seguia ativo, sem data. O Haiku 4.5 continua o recomendado; a reference diz o preco do Haiku 5.5 e que a troca nao foi medida com o dataframeit. Fonte: Claude API Docs (Models overview, Migrating to Claude Haiku 5.5); `DEFAULT_MODELS` conferido no dataframeit 0.11.1.
- `openalex` (plugin 1.1.3) e `raspe` (plugin 1.1.2): as duas descriptions disputavam artigo academico sem se citar, como o CLAUDE.md exige de skills irmas. Agora a da openalex manda ao raspe so a busca no Portal de Periodicos da CAPES, quando citada, e a do raspe manda a openalex a revisao de literatura e a bibliometria. A tabela de gatilhos do raspe mandava "revisao de literatura", "artigo academico" e "paper" para `capes`, contra a propria secao de skills complementares; a `capes` fica com os pedidos que citam a CAPES, e o resto vai para a openalex. `tests/test_descricoes.py` confere os pares de irmas.

## [1.18.4] - 2026-11-15

Corrigido:

- `raspe-builder` (plugin 1.0.4): a `test-patterns.md` mandava seguir o `tests/fixtures/capture/ipea.py` "que usa `attach_capture_hook`", helper que saiu do raspe no bdcdo/raspe#71 (o `ipea.py` usava `capturar_cenarios` desde o #49), e mandava copiar o `outerHTML` do navegador para `samples/raspar/`. Agora a secao "Captura dos samples" manda copiar o `presidencia.py` (que usa `capturar_cenarios` e `pasta_saida`) e ler o README da pasta, e traz so o que a skill acrescenta: o comando `python -m tests.fixtures.capture.<fonte> --saida`, a conferencia do `_find_n_pags` impresso (1 no `single_page`, 0 no `no_results`) e o `enxugar=enxugar_html` para pagina acima de 500 KB. A `SKILL.md`, a `playwright-mcp-recon.md` e a `checklist.md` passam a dizer que, nos scrapers HTTP, os samples saem desse script (resposta crua) e nao do HTML salvo na engenharia reversa, que segue virando sample so nos Playwright. Fluxo rodado ao vivo contra a Folha com a `main` do raspe (`22ce57f`).

## [1.18.3] - 2026-11-15

Corrigido:

- `raspe-builder` (plugin 1.0.3): alinhada ao bdcdo/raspe#66, em que o `raspar()` passou a ser unico na `AbstractScraper` (valida os kwargs, chama `_raspar()` e confere a saida com o `schema_saida`), o metodo abstrato passou a ser `_raspar()` e o `asyncio.run` foi para o `_raspar()` do `PlaywrightScraper`. A `raspe-architecture.md` passa a descrever esse fluxo, diz que um `_validar_parametros` sobrescrito tem de devolver o dict (e ele que chega ao `_raspar()`) e que, no modo lista, a coluna `termo_busca` vem do item, qualquer que seja o kwarg. `SKILL.md` e `test-patterns.md` trocam `BaseScraper.raspar`, que nao existe mais, por `BaseScraper._raspar`, e deixam de atribuir ao `BaseScraper` a coluna `termo_busca` dos raspadores Playwright; o checklist ganha "nao sobrescreve `raspar()`". Conferido contra a `main` do raspe (`41f1691`).

## [1.18.2] - 2026-11-15

Corrigido:

- `juscraper` (plugin 1.5.2): a tabela de alinhamento da `versao.md` parava na skill 1.4.0 e no snapshot `5ebde28` da biblioteca. Ganha as linhas 1.4.1 a 1.5.2 e diz contra que snapshot a cobertura foi conferida por ultimo (`a2a3421`). O `5ebde28` ja esta na 0.5.0 do PyPI, entao a tag `[unreleased]` passa a significar "so na `main`, posterior a ultima release do PyPI", na `versao.md` e na `SKILL.md`, e a coleta integral e o checkpoint do STF (jtrecenti/juscraper#347, #348, #349), que a `tribunais.md` ainda dava como `[unreleased]`, passam a `[v0.5.0+]`, conferido no wheel 0.5.0 do PyPI.

## [1.18.1] - 2026-11-15

Corrigido:

- `juscraper` (plugin 1.5.1): a `SKILL.md`, a `api.md` e a `tribunais.md` diziam que o `cposg` do TJSP devolve `dict`; devolve `DataFrame` com uma linha por processo, e no juscraper 0.5.0 volta vazio, sem aviso, para todo processo (o eSAJ passou a carregar as movimentacoes por AJAX; corrigido na `main` da biblioteca pelo jtrecenti/juscraper#528). A `tjsp.md` ganha a secao "Retorno e limites de `cpopg`/`cposg` no juscraper 0.5.0", que passa a ser o lugar unico dos limites do `cpopg` antes descritos so na `decisoes-e-processos.md` (movimentacoes vazias, sem situacao do processo, lista de CNJs que perde processos); a `decisoes-e-processos.md` e a `api.md` apontam para ela, e a `api.md` deixa de anunciar `id_cnj` do `cpopg` como lista sem ressalva. `method='api'` sai como opcao nas duas: a API do TJSP deixou de devolver processos. Tudo conferido ao vivo com o 0.5.0 e com a `main`.

## [1.18.0] - 2026-11-15

Adicionado:

- `juscraper` (plugin 1.5.0): nova reference `decisoes-e-processos.md` ensina a juntar a base do `cjpg`/`cjsg` aos metadados do `cpopg` pelo CNJ reduzido aos 20 digitos. Diz quando preferir o merge a extrair do texto (dado que esta nos metadados do processo sai do `cpopg`), o custo (uma chamada por processo, 0,6 a 0,7 s no TJSP mais a pausa), traz um exemplo executavel com `validate=` e conferencia de que todos os processos casaram, e cobre quatro armadilhas: decisoes repetidas do mesmo processo, cumprimento de sentenca com CNJ proprio, grafias diferentes da mesma empresa e LGPD na tabela de partes. A `SKILL.md` e a `tjsp.md` apontam para ela (#40).

Corrigido:

- `juscraper`: a `SKILL.md` dizia que o dict do `cpopg` do TJSP tinha a chave `dados`; a chave e `basicos` (ao lado de `partes`, `movimentacoes` e `peticoes_diversas`).

## [1.17.3] - 2026-11-04

Corrigido:

- `juscraper` (plugin 1.4.2): cobertura regenerada contra o snapshot `1b657e7` da biblioteca. Entram `baixar_acordao` e `baixar_acordaos` em TJAC/TJSP e `baixar_sentenca` e `baixar_sentencas` em TJSP, ainda `[unreleased]`. A descricao ja cita os dois tribunais e permanece igual. Corrige a divergencia do check `juscraper-cobertura` sem alterar o workflow.

## [1.17.2] - 2026-11-03

Alterado:

- `dataframeit` (plugin 1.3.2): a `description` passa a exigir as três condições juntas, entrada em base de centenas de linhas ou mais, saída em base e um LLM por linha, e manda relatório ou documento longo para subagentes. A versão anterior disparava a skill para qualquer extração de texto, e um agente montou pipeline do `dataframeit` para julgar trechos de relatório contra um catálogo de 142 variáveis, revisão única em que subagentes bastavam. Parte da revisão das descrições pedida em #24.

## [1.17.1] - 2026-10-30

Alterado:

- Todas as skills (patch em cada plugin): a `description` passa a dizer so quando usar a skill, com os gatilhos e o "nao confundir com" das vizinhas, sem resumir o que a skill faz, que fica no corpo. As nove descricoes somadas caem de 8.390 para 2.674 caracteres, que entram em toda sessao de quem tem os plugins instalados. A do `juscraper` continua citando todo tribunal e agregador, porque o `juscraper-cobertura` exige.

## [1.17.0] - 2026-10-30

Alterado:

- `juscraper` (plugin 1.4.0): a cobertura da skill (quais metodos cada tribunal e agregador tem) passa
  a ser gerada do codigo do juscraper. `scripts/cobertura_juscraper.py` le a saida de
  `scripts/tabela_cobertura.py --json` do juscraper e reescreve tres blocos: a matriz de
  `references/tribunais.md`, os metodos de `references/agregadores.md` e a lista "Quem tem cada
  metodo" da `SKILL.md`. O workflow `juscraper-cobertura` confere os blocos e a `description` contra
  a `main` do juscraper em todo PR que toca a skill e toda segunda-feira; no agendamento, a
  divergencia abre ou comenta uma issue.
- Entram na skill os recursos de cobertura da 0.5.0 do juscraper, que a matriz escrita a mao nao
  tinha: `cposg` do TJMG, `cpopg` do TJPE (com `download_pecas`), `cjsg` do TRF3 e o agregador
  Falcao (jurisprudencia trabalhista do TST e dos TRTs). A `description` passa a citar o Falcao.
- PDPJ: o gotcha de token vencido passa a dizer que, desde a 0.5.0, `auth()` o recusa com
  `ValueError`.

## [1.16.0] - 2026-10-15

Adicionado:

- `raspador-builder` (plugin 1.0.0): skill que constroi do zero um programa Python autonomo para
  coletar os dados de qualquer site e salvar em CSV, sem depender de biblioteca de raspagem nem de
  repositorio clonado. Antes de coletar, confere robots.txt, termos de uso, login, captcha, bloqueio
  anti-robo e dado pessoal sensivel (com segredo de justica em tribunal), e para quando a coleta nao
  e permitida. Procura a API por baixo da pagina (Playwright MCP opcional; sem ele, le o HTML e os
  scripts com requests) antes de raspar o HTML. O programa usa so requests, pagina ate a ultima
  pagina, espera um segundo entre pedidos, trata 404, 403 e 429 (com Retry-After) e e testado contra
  o total que o site informa antes da entrega. Acompanha `scripts/reconhecer_site.py` (reconhecimento
  do site) e `assets/modelo_raspador.py` (esqueleto do programa).

## [1.15.0] - 2026-10-14

Alterado:

- `juscraper-builder` (plugin 1.2.0): a skill `juscraper-builder` passa a ser so o fluxo de trabalho e
  aponta para as secoes do `CLAUDE.md`, do `CONTRIBUTING.md` e do `docs/api-conventions.qmd` do
  juscraper, que sao a fonte unica das convencoes; saem as copias da checklist de tribunal novo, da
  tabela de parametros e da lista de hooks do pre-commit. `references/juscraper-conventions.md` vira
  o mapa de onde cada regra mora, que raspadores ler e que fatos so aparecem no codigo.
- A engenharia reversa deixa de exigir o Playwright MCP: serve o navegador automatizado que a sessao
  tiver ou `curl`/`requests` lendo o HTML e o JavaScript do formulario.
- `juscraper-builder-captcha` vira so o desvio de captcha (classificar, testar sem resolver,
  `txtcaptcha` para imagem validada, parar e registrar em `docs/captcha/` para captcha interativo) e
  devolve o fluxo a `juscraper-builder`, cujas referencias, scripts e template passa a usar. Saem as
  copias que ela mantinha, identicas a versao antiga da `juscraper-builder` e ja divergentes. O
  esqueleto do `txtcaptcha` usa `importlib.import_module`, que passa no lint sem a dispensa de
  PLC0415 que so os raspadores antigos tem.
- O mapeamento de todos os campos do formulario (inclusive ocultos e o que o JavaScript faz antes do
  envio) e a confirmacao do usuario antes de escrever codigo viram etapa obrigatoria; a checagem de
  captcha continua no inicio.
- Template: builder e manager recebem o `Input*` validado, todos os filtros vao em `**kwargs` como
  bullets da docstring, sem alias especifico de tribunal, exemplo na secao `Examples: Exemplo` que o
  juscraper passou a exigir; passa no ruff estrito sem dispensa, no mypy, em `tests/schemas` e em
  `tests/test_docstring_examples.py` do juscraper.

Corrigido:

- `data_inicio`/`data_fim` descritos como alias comum; sao aliases deprecados com `DeprecationWarning`.
- User-Agent: a regra passa a ser a do repositorio (UA `juscraper/<versao>` por padrao; cabecalhos de
  navegador em `_configure_session` so com medicao documentada, como nos TRFs atras do Akamai).
- `docs/` em ingles por convencao do projeto, nao por problema de encoding; extra do WAF e
  `juscraper[waf]`, nao `[stf]`; sai a orientacao de usar `httpx`, incompativel com o `HTTPScraper`.
- Contrato de filtros conferia o corpo montado pelo proprio payload builder e nao pegava filtro que o
  builder deixava de mapear; o esqueleto passa a afirmar um corpo literal e a exigir que a lista de
  filtros testados seja igual aos campos do `Input*`.
- Esqueleto de contrato passa a testar o default `paginas=None`, derivar as colunas do `Output*` e
  conferir valores da primeira linha; o parser do template passa `date_format`, sem o qual o pandas
  trocava dia e mes; o builder deixa de descartar filtro com valor `0`/`False`; o download usa o perfil
  `perfis_http["cjsg"]` em vez de `timeout=` literal, que anulava o perfil e o `politica=` do usuario.
- Esqueleto de alias de data reprovava com `filterwarnings = ["error"]` porque o `match` cobria so um
  dos dois avisos.
- `validate_scraper.py` aceita modulos divididos por endpoint (`cjsg_download.py`) e avisa quando o
  tribunal falta em `tests/schemas/test_docstring_parity.py`.

## [1.14.0] - 2026-09-25

Adicionado:

- `dataframeit` (plugin 1.3.0): `max_search_calls` (padrao 10, com override por grupo e por
  campo), as excecoes `Provider*Error` de `dataframeit.errors` e o custo do `claude_code` no
  resumo da execucao.

Alterado:

- `dataframeit` (plugin 1.3.0): a skill e as references passam a ter acentuacao completa; a lista
  de modelos padrao sai da skill e fica apontada para `DEFAULT_MODELS` e para a pagina de
  provedores da documentacao.

Corrigido:

- `dataframeit` (plugin 1.3.0) sincronizada com o dataframeit 0.10.0 e com a documentacao revisada:
  - `rate_limit_delay` e a pausa de cada worker depois de cada linha bem-sucedida; a taxa maxima e
    `parallel_requests * 60 / rate_limit_delay`, e a formula antiga ignorava os workers;
  - busca web: cada linha (ou campo, ou grupo) e um agente com ate `max_search_calls` buscas, e nao
    uma busca fixa; `search_per_field` cria um agente por campo do modelo; Exa ignora
    `search_depth`; erro do Tavily ou do Exa entra no retry;
  - exemplos filtravam `_dataframeit_status` com `df.get(...)`, que quebra quando a coluna foi
    removida; passam a conferir `'_dataframeit_status' in df.columns`;
  - rodar de novo sobre uma saida sem erros reprocessa todas as linhas; `resume=False` devolve os
    dados sem processar quando as colunas do modelo ja existem; retomada de checkpoint por
    `read_df(caminho, Modelo)`; `batch_size` e `checkpoint_path` sem o outro levantam `ValueError`;
  - dependencia circular ou campo inexistente em `condition` levanta `ValueError` antes da
    primeira linha, e `condition` callable com `depends_on` funciona; `condition` em modelo
    aninhado levanta `ValueError`;
  - `_error_details` antigo deixa de ficar na linha que passa a `'processed'`; texto ausente vira
    `'error'` com "Texto ausente"; indice repetido e campo com o nome da coluna de texto levantam
    `ValueError`;
  - `claude_code`: autenticacao por login local ou `ANTHROPIC_API_KEY`, `max_budget_usd` por
    tentativa, estouro de orcamento ou turnos e erro definitivo, execucao sem settings nem MCP do
    usuario;
  - backoff com a formula da documentacao, `save_trace="minimal"` guarda consultas e contagens,
    e sai a referencia a uma skill `jurimetria` que nao existe neste marketplace.

## [1.13.0] - 2026-09-23

Adicionado:

- `dataframeit` (plugin 1.2.0): secao do provider experimental `codex` (extra `[codex]`, fora do
  `[all]`; login pelo Codex CLI, sem `api_key`; so `effort` em `model_kwargs`; sem busca web).

Corrigido:

- `dataframeit` (plugin 1.2.0) sincronizada com o dataframeit 0.9.0 publicado no PyPI:
  - provider padrao `openai` e modelo padrao por provider (`gpt-6-luna`, `gemini-3.8-flash`,
    `claude-sonnet-5`, `openai/gpt-oss-120b`); os demais providers exigem `model`, e `claude_code`
    e `codex` deixam a escolha ao runtime;
  - a biblioteca deixa de enviar `temperature=0`, e sai o contorno `{'temperature': None}`;
  - `condition`/`depends_on` sem `search_per_field=True` levantam `ValueError`, valem tambem com
    `search_groups`, e `depends_on` so e preciso com `condition` callable;
  - `resume=True` processa so as linhas sem status, e linha `'error'` so volta se o status for
    limpo; `max_retries` conta as tentativas totais;
  - classificacao de erro pelo status HTTP e coluna `_cached_input_tokens`;
  - provider `claude_code` sem ferramentas, com tokens reais e funcionando no Jupyter;
  - erros que ja existiam antes: `save_trace` exige `use_search=True`, o prompt sem `{texto}`
    recebe o texto ao fim, e o backoff com `max_retries=3` tem duas esperas, nao tres;
  - dependencia circular ou campo inexistente aparece por linha em `_error_details`, nao como
    excecao; `condition` callable nao funciona na 0.9.0 e deixa de ser recomendada;
  - reprocessar linha com erro exige limpar `_error_details` junto com o status, e o limite de
    saida muda de nome por provedor (`max_completion_tokens` na OpenAI).

## [1.12.1] — 2026-09-23

Corrigido:

- `dataframeit` (plugin 1.1.1): a `description` do frontmatter passa a caber no limite de 1024
  caracteres da especificacao de skills (tinha 1101); sairam gatilhos redundantes.
- `juscraper` (plugin 1.3.1): `comarca`, `tipo_decisao` e `count_only` deixam de aparecer como
  exclusivos do TJSP em `tribunais.md`, `api.md` e `tjsp.md`. Na v0.4.0 os tres valem para toda a
  familia eSAJ; a diferenca real do TJSP no `cjsg` e `baixar_sg` no lugar de `origem`, sem
  `numero_recurso` nem `data_publicacao_*`. O `cjpg` tambem deixa de constar como exclusivo do TJSP,
  porque TJES e TJTO tem o metodo.
- `openalex` (plugin 1.1.1): o custo de US$1 por mil de filtros `*.search*` passa a constar tambem
  no resumo de custos da `SKILL.md` e em `references/api.md`, e nao so em `references/cli.md`.

## [1.12.0] — 2026-09-23

Corrigido:

- `juscraper-builder` e `juscraper-builder-captcha` (plugin 1.1.0) sincronizadas com as
  convencoes do juscraper v0.4.0: validacao de entrada por `apply_input_pipeline_search`
  (a funcao `normalize_params` citada antes nao existe), scraper herdando de `HTTPScraper`
  sem User-Agent fixo, registro no dict `_SCRAPERS`, schemas pydantic em
  `courts/<xx>/schemas.py` com registro em `tests/schemas/`, nomes canonicos de coluna e
  docstrings estilo Google em portugues.
- Politica de testes invertida: o PR exige contratos offline com `responses`, samples
  capturados por `tests/fixtures/capture/<xx>.py` e testes de filtros e aliases
  deprecados; integracao e opcional e fica fora do `pytest` padrao (`pytest -m ""` roda
  tudo). `validate_scraper.py` deixou de exigir marker `integration` em todo teste e de
  reprovar mocks.
- `validate_scraper.py` passa a exigir `test_*_filters_contract.py` em scraper com endpoint
  de busca e, fora das subclasses de `_esaj`/`_trf`, `download.py`/`parse.py`/`schemas.py`
  e `build_*` publico. A falta de `tqdm` e de pausa entre paginas virou
  aviso. TJMG (captcha) e `_trf/base.py` (`cpopg`) substituem o TRF6 como modelo, porque
  o TRF6 e anterior a migracao para `HTTPScraper`.
- `juscraper-builder` deixa de encerrar ao encontrar captcha e encaminha para
  `juscraper-builder-captcha`. A skill de captcha usa a API real
  `txtcaptcha.decrypt([caminho], mask=..., length=...)` com import lazy, dependencia pelo
  extra `[tjmg]` e `txtcaptcha` mockado nos contratos.
- Retorno de `cpopg` (DataFrame nos scrapers novos; dict de DataFrames so no TJSP legado),
  tabela de captchas conhecidos e excecao do STF (Playwright opcional so para o token do
  WAF).

Adicionado:

- `assets/template_tribunal/` com `client.py`, `download.py` (`build_cjsg_payload`
  publico), `parse.py`, `schemas.py` e `__init__.py`, no lugar do antigo
  `template_tribunal.py`.

## [1.11.1] — 2026-09-23

Corrigido:

- `raspe-builder`: sincroniza a skill com as convencoes atuais do `bdcdo/raspe` (main `abc953c`). A fonte isolada passa a rodar com `pytest --no-cov`, porque o gate `fail_under = 80` do `addopts` reprova por cobertura qualquer execucao parcial, e a suite completa roda antes do PR. O CHANGELOG do raspe e citado como `## [Não lançado]` / `### Adicionado`, em pt-BR. Fontes HTTP exigem os tres cenarios typical, single_page e no_results, o script `tests/fixtures/capture/<fonte>.py` e matcher de payload sempre que possivel, sob `OrderedRegistry` (com aviso de que `strict_match` em `urlencoded_params_matcher` exige `responses>=0.26.1`). Fontes Playwright seguem o padrao `test_config.py` com `samples/parse/`. O registro da fonte inclui os testes de factory e, como convencao recente, o `mapping` de `scraper_manager.py`. Tambem entram `filterwarnings = ["error"]`, `mocker.patch.dict(sys.modules, ...)`, o override de mypy para fontes Playwright e o lint via `pre-commit` no lugar de `ruff`. O exemplo de `description` da skill `raspe` deixa de citar a fonte CNJ, removida do raspe.

## [1.11.0] — 2026-09-23

Removido:

- `raspe`: fonte CNJ, que saiu da biblioteca `raspe` (migrada para o juscraper como agregador `comunica_cnj`). Sai `references/cnj.md`, as linhas de CNJ nas tabelas e a keyword `cnj`. Pedido de comunicacoes processuais do CNJ passa a ser redirecionado para a skill `juscraper` (ComunicaCNJ).

Corrigido:

- `raspe`: contagem de fontes (11 no total, 8 HTTP) e Python minimo (>= 3.10, como no `pyproject.toml` da biblioteca).
- `raspe`: CAPES le o tamanho de pagina do atributo `data-per-page` (fallback 20), nao 30; `pesquisa` vazia levanta `ValidationError`.
- `raspe`: regra real da coluna `termo_busca` (busca por string unica em `texto`, de `cfm` e `nyt`, nao gera a coluna; fontes Playwright nao aceitam lista).
- `raspe`: retry de 429/5xx vale so para a requisicao inicial; nas paginas seguintes um 5xx e logado e a pagina pulada, e o DataFrame pode vir incompleto sem erro.
- `raspe`: dataframeit nao gera mais `_total_tokens` (removida no 0.6.0); o custo sai da soma de `_input_tokens` e `_output_tokens`.
- `raspe`: fontes Playwright (SaudeLegis, ANS, ANVISA) ignoram `paginas` e nao aceitam lista; o volume e limitado pelo atributo interno `_max_pages`. Assinaturas, exemplos e `playwright.md` corrigidos.
- `raspe`: lista de excecoes descreve o que de fato propaga. `RateLimitError` e 5xx esgotados na requisicao inicial nao chegam ao usuario: `.raspar()` devolve DataFrame vazio e o erro fica no log.
- `raspe`: CAPES incluida na lista de fontes das descriptions do plugin e do marketplace.
- `raspe`: `DriverNotInstalledError` so sai no `.raspar()` (o construtor funciona sem Playwright); `PaginationStrategy` com os valores reais; orientacao de logging (handler proprio, `logging.basicConfig` sem efeito); sinais de log de paginas puladas e o 4xx/429 sem rastro em paginas seguintes; `termo_busca` tratada como opcional nos exemplos.

Adicionado:

- `raspe`: `raspe.scraper_manager.scraper(nome)` e o alias `.scrape()` de `.raspar()`.

## [1.10.0] — 2026-09-23

Corrigido:

- `openalex`: instalacao da CLI passa a apontar para o GitHub (`uv tool install git+https://github.com/ourresearch/openalex-official`). A 0.3.3 do PyPI falha em todo download com `--content` desde 2026-07-30, quando o `content.openalex.org` passou a servir o arquivo direto (HTTP 200) em vez de redirecionar; a correcao esta na 0.3.4, ainda nao publicada no PyPI. Registra que `openalex --version` imprime 0.3.2 nas duas versoes.
- `openalex`: autenticacao documenta o header `Authorization: Bearer <key>`, o orcamento de US$0,10/dia sem chave (HTTP 429 ao estourar; download de conteudo da 401) e nega explicitamente o polite pool: `mailto`/`email` sao ignorados desde fevereiro de 2026 e nao servem de alternativa a chave (#15).
- `openalex`: busca semantica (`search.semantic=`) deixa de constar como descontinuada; documenta os limites (2.000 caracteres, 50 resultados, 1 req/s) e a lista fechada de 17 filtros aceitos, observada em 2026-09-23 (ficam de fora, entre outros, `cited_by_count`, `topics.id`, `has_content.*` e `cites`/`cited_by`).
- `openalex`: filtros `*.search*` (como `fulltext.search:`) passam a constar como cobrados a preco de busca (US$1 por mil requisicoes), inclusive na CLI.
- `openalex`: contagem de obras alinhada entre SKILL.md e api.md (320M+ no corpus padrao, 460M+ com `corpus=all`); api.md dizia 240M+.
- `openalex`: download de metadados deixa de constar como gratuito (~US$0,10 por mil requisicoes de listagem; so consulta por ID e gratis). Vazao da CLI atualizada para a documentacao oficial (5-15 arquivos/s, 20-50 mil por hora). Paginacao registra `page × per_page <= 10.000` e `per_page=200` como legado.
- `openalex`: receita da CLI usava o filtro invalido `search:` (a API responde 400); passa a usar `fulltext.search:`.
- `openalex`: links de `developers.openalex.org` trocados por `help.openalex.org`, para onde o dominio antigo redireciona.

Adicionado:

- `openalex`: opcoes `--sample N` (1-10.000) e `--seed` da CLI, e o filtro `has_content.*:true` que a CLI acrescenta sozinha com `--content`.
- `openalex`: na API, `search.exact`, busca booleana e por proximidade (`"..."~N`), `fulltext.search.exact` para misturar termos com e sem truncamento, limite de ~4 KB de URL, campo `content_urls`, TEI servido com gzip (`curl --compressed`) e os planos pagos.

## [1.9.0] — 2026-09-23

Adicionado:

- `juscraper` 1.3.0: alinha a skill ao juscraper v0.4.0 (PyPI, 2026-09-15). Entram o scraper do STF (`listar_decisoes` e `contar_decisoes`, com o extra `stf` para o cookie do AWS WAF e o teto de 10.000 registros por busca), TRF6 (`cpopg` via eproc/txtcaptcha), `download_pecas` em TRF1/TRF3/TRF5, `count_only=True` em `cjsg`/`cjpg` quando suportado e os metodos eSAJ de descoberta de filtros (`listar_classes`, `listar_assuntos`, `listar_orgaos`, `listar_varas`).
- `juscraper`: tag `[unreleased]` para o que so existe na `main` do juscraper (snapshot `5ebde28`), com instalacao via `git+https://github.com/jtrecenti/juscraper.git`: checkpoint e retomada (`checkpoint_dir`, `resume=True`) e coleta integral do STF acima de 10.000 registros.

Alterado:

- `juscraper`: atualiza a matriz para 25 estaduais + 4 TRFs + STF e revisa Datajud, JusBR, ComunicaCNJ e PDPJ com os filtros, validacoes e retornos da v0.4.0. As mencoes a "release com `0bc0de5`" viram `[v0.4.0+]`, e recursos da v0.4.0 sem tag (TRFs, PDPJ, `count_only`, `listar_*`, escopo de `RetryExhaustedError`, `pesquisa=""` no TJSP, autopreenchimento de datas parciais) ganham a tag.
- `juscraper`: registra que TRF6 exige `txtcaptcha` fora das dependencias base e que `df.to_parquet` passa a exigir `pyarrow` instalado a parte.

Corrigido:

- `juscraper`: os nomes singulares `classe`/`assunto`/`vara` (TJSP `cjpg`), `classe` (TJBA) e `assunto` (Datajud) passam a constar como da v0.4.0, nao da v0.3.0; TJGO, TJMG e TJRJ passam a constar como da 0.2.1 (da 0.3.0 e so o extra `[tjmg]`); a linha 1.1.0 de `versao.md` separa o que veio da 0.3.0 do que veio da `main`, e a 1.2.0, nunca publicada, foi fundida na 1.3.0.
- `juscraper`: `RetryExhaustedError` deixa de ser prometido para Datajud e JusBR, que devolvem `None` internamente; o PDPJ nao detecta token expirado em `auth()`; o dedup do auto-chunk do `cjpg` do TJSP e so por `id_processo`; sai o filtro `contratos` do TJPE, que a biblioteca nao aceita.
- `juscraper`: a `description` da skill cabe no limite de 1024 caracteres da especificacao de Agent Skills.
- `juscraper`: documenta o contrato de `paginas` da v0.4.0 (selecao vazia, zero, negativo e `range` descendente levantam `ValueError`; no Datajud, `range(3, 6)` devolve as paginas 3 a 5) e a validacao de entrada do `download_documents` do JusBR.
- `juscraper`: remove a coluna `_total_tokens` e a regra da "primeira coluna" da integracao com o dataframeit, que nao valem desde o dataframeit 0.6.0.
- `juscraper`: esclarece que `tjsp.cjpg(id_processo=...)` recebe o numero CNJ do processo, com ou sem mascara, e cobre busca de jurisprudencia de 1o grau por CNJ alem da busca textual. Isso evita confundir `id_processo` com ID interno do eSAJ ou sugerir `cpopg` quando a tarefa pede jurisprudencia ou decisoes.

## [1.8.0] — 2026-09-23

Corrigido:

- `dataframeit` — coloca a descricao longa do frontmatter entre aspas para que o parser YAML do Claude Code preserve `name` e `description`; antes, o `:` na prosa invalidava todo o frontmatter e impedia a descoberta da skill.
- A validacao do CI agora executa `claude plugin validate` em cada plugin e bloqueia frontmatter que o runtime descartaria, em vez de verificar apenas a existencia de `SKILL.md`.
- `dataframeit` — alinha a skill ao dataframeit 0.6.0 (PyPI): extras reais de instalacao (nao existem `[cohere]` nem `[mistral]`; Mistral e Cohere seguem suportados via LangChain com `langchain-mistralai`/`langchain-cohere` instalados a parte; `[search]` e so Tavily; Claude Code via `[claude-code]`); provider `'mistralai'` em vez de `'mistral'`; remove a tabela de "modelo padrao por provedor", que nao existe no codigo (o unico default e `gemini-3-flash-preview`, e `model=` e obrigatorio ao trocar de provider, inclusive em `claude_code`).
- `dataframeit` — documenta que a biblioteca injeta `temperature=0` e que modelos sem `temperature` (Claude Sonnet 5, Opus 4.7+, GPT-6 com raciocinio, o1/o3, Gemini 3.5 Flash-Lite e 3.6+) precisam de `model_kwargs={'temperature': None}`.
- `dataframeit` — o total de tokens e `_input_tokens + _output_tokens`: `_reasoning_tokens` ja esta contido na saida, e a formula anterior contava o raciocinio duas vezes.
- `dataframeit` — campos condicionais (`depends_on`/`condition`) so sao avaliados com `use_search=True, search_per_field=True` e sem `search_groups`; o Exemplo 2 usava `search_groups` sem `search_per_field=True`, o que levanta `ValueError`. `checkpoint_path` aceita `.csv`, `.xlsx` e `.parquet`.
- `dataframeit` — tabela de modelos atualizada para setembro/2026 (Gemini 3.x, GPT-6, Claude 5, Mistral Small 4/Large 3, Cohere Command A, Groq GPT-OSS), com os aposentados listados e datas de desligamento.

Adicionado:

- `dataframeit` — coluna `_search_credits`, chave `prompt_replace` e, marcadas `[unreleased]`, as mudancas da main 0.7.x (`depends_on` derivado de `condition`; receitas de Vertex AI, Bedrock e Azure OpenAI hospedados no Brasil).

## [1.7.0] — 2026-06-05

Removido:

- As skills **institucionais** do LabDados foram separadas deste marketplace publico
  e migradas para o novo marketplace interno privado
  `lab-dados/labdados-skills-interno` (issue #18): `scrum-master`, `ata-reuniao`,
  `relatorio` e `relatorio-atividades-labdados`. Quem as instalava deve adicionar o
  marketplace interno (`/plugin marketplace add lab-dados/labdados-skills-interno`,
  acesso da org). O publico passa a conter so as skills de uso geral (juscraper,
  dataframeit, openalex, raspe, juscraper-builder, raspe-builder, explainer-video).
- `metadata.description` atualizada para refletir o escopo so-geral.

## [1.6.0] — 2026-05-30

Adicionado:

- `relatorio-atividades-labdados` — **skill INTERNA do LabDados** (assume as fontes,
  frentes e o pipeline FGV deste laboratorio; nao e replicavel direto em outros projetos,
  mas serve de guia). Gera os relatorios de prestacao de contas do LabDados que atendem a
  issue `lab-dados/adm#45`, voltados a diretoria e coordenacoes da FGV Direito SP. Produz
  os relatorios detalhados por frente (atividades/eventos; ferramentas/SDK; juscraper +
  revisao de literatura) e o resumo executivo macro que cobre toda a historia do projeto.
  A composicao da equipe muda com o tempo: quem esta em cada frente e dado de runtime, nao
  premissa fixa da skill. Consolida seis fontes (board
  e repos da org `lab-dados` + pessoais juscraper/dataframeit/dataframeitgui/raspe,
  Google Drive, OneDrive, Slack, WhatsApp e as atas em `adm/reunioes/`) sem janela de
  7 dias. **Fonte unica no Quarto:** um unico `.qmd` gera o PDF de alta diagramacao
  (peca principal, via `--to typst` com os template-partials `typst-template.typ` +
  `typst-show.typ` e as fontes de marca em `TYPST_FONT_PATHS`) e o `.docx` editavel
  (via `--to docx` + `_reference-fgv.docx`); a arte so-PDF (chips das frentes, agenda,
  skills, foto em 2 colunas, pull quotes) sai do mesmo arquivo por blocos `{=typst}`,
  divs `.content-visible`/`.content-hidden when-format` e o filtro `labfoto.lua`. Nunca
  manter um `.typ` de conteudo a mao em paralelo. Tres diagramas: estrutura por frentes
  e mapa de entregas E1-E9 (Graphviz pelo pacote python `graphviz`, sem browser) e linha
  do tempo (plotnine), com fallback de tabelas se o `dot` faltar. Estilo de escrita
  ajustado a pedido: linguagem simples e natural, sem travessoes, pouco jargao. Salva em
  `adm/relatorios/` e faz `git add` sem commitar. CCD (#43) e orcamento gerencial ficam
  fora do escopo.
- O plugin vendoriza copias de assets de outros plugins (isolamento de install):
  `_reference-fgv.docx`, `fgv_theme.py`, `fix_docx_tables.py` (de `relatorio`) e
  `parse_whatsapp.py` (de `scrum-master`), alem de references adaptadas de ambos. Cada
  copia leva um cabecalho `# copia de plugins/<x> — manter em sync`. Ao mudar o
  reference-doc da FGV ou o `fix_docx_tables.py`, propague manualmente aos tres plugins
  (`relatorio`, `scrum-master`, `relatorio-atividades-labdados`).

## [1.5.0] — 2026-05-29

Adicionado:

- `relatorio` — gera relatorios em `.docx` (e Markdown gfm) via Quarto com a
  identidade visual da FGV/LabDados. Inclui o template `relatorio_template.qmd`
  (header com `reference-doc`, formatos docx+gfm, exemplos de tabela e figura),
  o `_reference-fgv.docx` (tipografia Century Gothic, estilos de titulo,
  paragrafo e tabela), o `fgv_theme.py` (paleta FGV + tema plotnine sem titulo
  embutido) e o `fix_docx_tables.py`, que aplica o stroke da ultima linha das
  tabelas (o Pandoc deixa a ultima linha sem borda inferior) e zera o
  espacamento das celulas. Guia de escrita/formatacao em `references/estilo.md`.
  Pensado para substituir o fluxo de docx padrao por documentos consistentes.

## [1.4.0] — 2026-05-17

Adicionado:

- `ata-reuniao` — gera a ata de uma reuniao do LabDados a partir de gravacao/audio
  (Zoom, Google Drive) ou transcricao. Quando so ha audio, transcreve e diariza
  via `labdados-sdk` (WhisperX, modo nuvem do escritorio); resume num template
  markdown padrao (participantes, decisoes, encaminhamentos com responsavel/prazo,
  pendencias) e salva em `reunioes/AAAA-MM-DD-ata.md` no repo `lab-dados/adm`,
  deixando o `git add` feito sem commitar. Trata conteudo sensivel (processo
  seletivo, remuneracao) de forma neutra; modo degradado nao inventa atas.
## [1.4.0] — 2026-05-18

Adicionado:

- `raspe-builder` — gera scrapers Python para a biblioteca `raspe`
  (`bdcdo/raspe`) via engenharia reversa com Playwright MCP. Cobre os tres
  caminhos da arquitetura: HTTP/HTML (`BaseScraper` + `HTMLScraper`), HTTP/JSON
  (`BaseScraper`) e Playwright/stealth (`PlaywrightScraper`). Output completo:
  scraper em `src/raspe/scrapers/<fonte>.py`, registro de factory em
  `src/raspe/__init__.py`, testes de contrato offline em `tests/<fonte>/` com
  samples HTML versionados (padrao `responses` ja usado pelo repo), e sync
  automatico com a skill `raspe` deste marketplace (linha em tabelas + novo
  `references/<fonte>.md`). Workflow em 7 etapas: reconhecimento -> captura
  de requisicoes -> mapeamento -> geracao -> registro do factory ->
  testes offline -> validacao + documentacao. Inclui 6 references
  (arquitetura, protocolo Playwright MCP, padrao de testes, registro de
  factory, sync com a skill `raspe` e checklist final). Caminhos do repo
  raspe e do marketplace agora ficam como placeholders (`<RASPE_REPO>`,
  `<MARKETPLACE_ROOT>`) detectados em runtime, em vez de hardcoded.

Atualizado:

- `raspe` — adiciona referencia ao scraper `capes` (Portal de Periodicos
  da CAPES, ~29M itens via OpenAlex) com 15 colunas (incluindo Work ID
  do OpenAlex, DOI, acesso_aberto, producao_nacional, revisado_por_pares).
  Novo `references/capes.md` documenta sintaxe `all:contains(...)` e cross
  com `openalex-skill`. Matrizes em `references/fontes.md` atualizadas
  (12 fontes).
- `raspe` — converte SKILL.md e todos os 16 references para portugues
  com acentuacao plena (substitui `paginacao`/`publicacao`/`producao`
  pelas grafias corretas). Conteudo identico, apenas ortografia.

## [1.3.0] — 2026-05-03

Adicionado:

- `explainer-video` — gera videos explicativos curtos (30s–3min) de ferramentas
  web a partir de um repositorio ou URL ao vivo. Pipeline em 7 etapas: analise
  do repo, definicao de escopo, roteiro, gravacao via Playwright (CDP screencast
  H.264 ou `record_video_dir` legado), TTS (ElevenLabs/OpenAI/edge-tts com
  fallback), sincronizacao audio+video via ffmpeg e upload opcional no YouTube
  como nao-listado (OAuth Google Cloud).

## [1.2.0] — 2026-04-22

Adicionados dois novos plugins:

- `juscraper-builder` — gera scrapers Python para tribunais brasileiros
  seguindo a arquitetura do pacote juscraper. Inclui duas skills:
  `juscraper-builder` (paginas sem captcha) e `juscraper-builder-captcha`
  (paginas com captcha — text-based via `txtcaptcha`; desiste para
  reCAPTCHA/hCaptcha/Turnstile). Requer Playwright MCP.
- `scrum-master` — relatorio executivo semanal do LabDados, consolidando
  movimentacao do Kanban do GitHub, mensagens do WhatsApp, documentos do
  Google Drive e reunioes gravadas.

## [1.1.0] — 2026-04-20

### Adicionado

- `raspe` — raspagem de dados de fontes oficiais brasileiras (Presidencia,
  Camara, Senado, CNJ, IPEA, CFM, ANS, ANVISA, SaudeLegis) e imprensa (Folha
  de Sao Paulo, New York Times) via biblioteca raspe. Scrapers HTTP para 8
  fontes e Playwright (com stealth para Cloudflare) para ANS/ANVISA/SaudeLegis.
  References detalhados por fonte + guia de setup de navegador.

## [1.0.0] — 2026-04-20

Primeira publicacao do marketplace `labdados-skills` com tres plugins:

- `juscraper` — raspagem de dados judiciais brasileiros (22 tribunais estaduais
  + Datajud + JusBR) via biblioteca juscraper.
- `dataframeit` — enriquecimento de DataFrames com LLMs (extracao estruturada
  via Pydantic, classificacao, busca web, multi-provedor).
- `openalex` — busca e download de literatura academica via OpenAlex (460M+
  obras): API para descoberta + CLI para downloads em massa.
