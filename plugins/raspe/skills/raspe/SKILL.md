---
name: raspe
description: "Usar em coleta, para DataFrame, de legislação, atos normativos e diário oficial federais; projetos de lei, votações, deputados, senadores, cota parlamentar (CEAP, CEAPS), discursos, comissões e vetos da Câmara, do Senado e do Congresso; servidores, folha e contratos do Senado; normas e soluções de consulta da Receita Federal; acórdãos administrativos fiscais do CARF (antigos Conselhos de Contribuintes) e das Delegacias de Julgamento (DRJ); casos da Corte Interamericana de Direitos Humanos em supervisão de cumprimento; taxas de juros por banco, do Banco Central; autos de infração do IBAMA; normas da ANS, ANVISA, SaudeLegis ou CFM, publicações do IPEA, periódicos da CAPES ou notícias da Folha e do NYT, mesmo sem citar \"raspe\". Não confundir com openalex (só quando o usuário cita o OpenAlex) nem com juscraper (acórdãos e jurisprudência de tribunais); revisão de literatura ou bibliometria sem citar a CAPES não é raspe."
---

# Raspe Skill

`raspe` é uma biblioteca Python para coleta automatizada de dados de **fontes oficiais brasileiras**, da Corte Interamericana de Direitos Humanos e de duas fontes de imprensa (Folha de São Paulo e New York Times). São duas famílias: as **fontes com busca por termo** (`pesquisa`) e as **tabelas de Dados Abertos** da Câmara e do Senado, mais de cem, pedidas por id, período ou código. Cada órgão ou fonte é um objeto, criado com `raspe.scraper("<fonte>")`, e cada coleta é um método dele, que devolve um `pandas.DataFrame`: `raspe.scraper("camara").votos(...)` — sem parsing manual, sem autenticação na maioria dos casos.

- Repositório: <https://github.com/bdcdo/raspe>
- Licença: MIT
- Autor: Bruno da Cunha de Oliveira

## Escopo desta skill

Esta skill cobre **uso** da biblioteca — escolher a fonte certa, chamar a coleta, interpretar resultados e erros. **Não cobre** criação de novos scrapers (estender `BaseScraper`/`PlaywrightScraper` para adicionar uma fonte nova) — para isso, use a skill `raspe-builder`.

## Antes de começar

Complete este checklist antes de qualquer chamada. Fonte a fonte, a instalação muda.

### 1. Instalação básica (todas as fontes, menos ANS, ANVISA e SaudeLegis)

```bash
pip install git+https://github.com/bdcdo/raspe.git
```

Python >= 3.11. Verifique com `uv pip show raspe` (com uv) ou `python -c "import raspe; print(raspe.__version__)"`.

A biblioteca ganha tabelas novas com frequência. Se um método citado nesta skill, ou o próprio `raspe.scraper`, não existir na instalação (`AttributeError`), ou uma opção citada aqui for recusada por `raspe.scraper()` (`TypeError`), atualize o pacote: `uv add --upgrade-package raspe git+https://github.com/bdcdo/raspe.git` num projeto (sem `--upgrade-package`, o `uv.lock` mantém a versão antiga), `uv pip install --upgrade` ou `pip install --upgrade` com o mesmo endereço fora dele. Se quem falha é código escrito para a API antiga, de antes de 30/12/2026, com uma função por fonte seguida de `.raspar(...)`, troque as chamadas (`references/api.md`, "Código da API antiga").

Prefira o [uv](https://docs.astral.sh/uv/): `uv add git+https://github.com/bdcdo/raspe.git` num projeto com `pyproject.toml`, `uv venv` + `uv pip install git+https://github.com/bdcdo/raspe.git` fora dele; vale para todo `pip install` da skill e das references. O pacote fica no `.venv`: rode o Python e o `python -m playwright install chromium` com `uv run`. Sem o uv, sugira instalá-lo ou siga com o pip.

### 2. Instalação com navegador (3 fontes Playwright)

Para ANS, ANVISA e SaudeLegis (sites dinâmicos com JavaScript e/ou Cloudflare):

```bash
pip install "raspe[browser] @ git+https://github.com/bdcdo/raspe.git"
python -m playwright install chromium
```

Se o agente tentar usar esses scrapers sem o extra `[browser]`, a própria biblioteca levanta `DriverNotInstalledError` com a mensagem de instalação — não tente contornar, instale e tente novamente.

### 3. Autenticação (apenas NYT)

Apenas o scraper do NYT pede credencial:

- Cadastre um app gratuito em <https://developer.nytimes.com/get-started>, ative "Article Search API", copie a key.
- Passe via parâmetro (`raspe.scraper("nyt", api_key="...")`) ou exporte `NYT_API_KEY` no ambiente. A biblioteca tenta a variável automaticamente se o argumento for omitido.
- Sem chave, `raspe.scraper("nyt")` levanta `APIKeyError` com o passo a passo no texto da mensagem.

As demais fontes são públicas e não exigem cadastro.

## Roteamento de decisão — qual fonte usar?

Comece identificando a **natureza do dado** que o usuário quer, depois confirme com as tabelas.

`camara.votos()` é o método `votos` do objeto que `raspe.scraper("camara")` devolve, e assim nas demais; vale para toda a skill.

### Busca por termo

| Quero... | Coleta | Tecnologia | Parâmetro-chave | Autenticação |
|---|---|---|---|---|
| Leis, decretos, MPs publicadas pela Presidência | `presidencia.legislacao()` | HTTP | `pesquisa` | nenhuma |
| Legislação federal já publicada, na busca do portal da Câmara | `camara.legislacao()` | HTTP | `pesquisa`, `ano`, `tipo_materia` | nenhuma |
| Legislação federal já publicada, na busca do portal do Senado | `senado.legislacao()` | HTTP | `pesquisa`, `ano`, `tipo_materia` | nenhuma |
| Projetos de lei, PECs e demais proposições da Câmara, viradas norma ou não | `camara.proposicoes()` | HTTP (JSON) | `pesquisa`, `ano`, `sigla_tipo`, `data_inicio`, `data_fim` | nenhuma |
| Proposições da Câmara com o termo no inteiro teor, e não só na ementa | `camara.proposicoes_busca()` | HTTP (JSON) | `pesquisa`, `ano`, `sigla_tipo`, `data_inicio`, `data_fim` | nenhuma |
| Projetos de lei, PECs e demais processos legislativos do Senado e do Congresso | `senado.processos()` | HTTP (JSON) | `pesquisa`, `ano`, `sigla_tipo`, `data_inicio`, `data_fim` | nenhuma |
| Normas da Receita Federal (instruções normativas, soluções de consulta, portarias) | `receita.normas()` | HTTP (JSON) | `pesquisa`, `ano`, `tipo`, `orgao`, `data_inicio`, `data_fim` | nenhuma |
| Acórdãos do CARF e dos antigos Conselhos de Contribuintes, com ementa e decisão; o PDF do inteiro teor sai de `carf.inteiro_teor()` | `carf.acordaos()` | HTTP (JSON) | `pesquisa`, `relator`, `data_sessao_inicio`, `data_sessao_fim`, `exportacao` | nenhuma |
| Ementas dos acórdãos das Delegacias de Julgamento da Receita (DRJ), com `tipo="Acórdão"`, e dos demais atos decisórios | `receita.decisoes_drj()` | HTTP | `pesquisa`, `tipo`, `unidade`, `assunto`, `ano`, `data_inicio`, `data_fim` | nenhuma |
| Autos de infração e multas ambientais do IBAMA | `ibama.autos()` | HTTP (JSON) | `pesquisa`, `uf`, `municipio`, `processo`, `data_inicio`, `data_fim` | nenhuma |
| Estudos e publicações do IPEA | `ipea.publicacoes()` | HTTP | `pesquisa` | nenhuma |
| Artigos acadêmicos no buscador do Portal de Periódicos da CAPES | `capes.periodicos()` | HTTP | `pesquisa` | nenhuma |
| Normas do CFM e conselhos regionais de medicina | `cfm.normas()` | HTTP | `pesquisa`, `uf`, `ano`, `numero` | nenhuma |
| Notícias da Folha de São Paulo (online/jornal) | `folha.noticias()` | HTTP | `pesquisa`, `site`, `data_inicio`, `data_fim` | nenhuma |
| Artigos do New York Times por termo/ano/seção | `nyt.noticias()` | HTTP (API) | `pesquisa`, `ano`, `data_inicio`, `data_fim`, `filtro` | API key |
| Normas sanitárias do Ministério da Saúde (SaudeLegis) | `saudelegis.normas()` | Playwright | `pesquisa` (sem `paginas`) | nenhuma, requer `[browser]` |
| Atos normativos da ANS (plano de saúde) | `ans.normas()` | Playwright + stealth | `pesquisa` (sem `paginas`) | nenhuma, requer `[browser]` |
| Atos normativos da ANVISA (vigilância sanitária) | `anvisa.normas()` | Playwright + stealth | `pesquisa` (sem `paginas`) | nenhuma, requer `[browser]` |

Sem busca por termo, `corteidh.casos()` traz os casos da Corte Interamericana de Direitos Humanos em supervisão de cumprimento de sentença e os arquivados, por `pais`, `caso` e período (`references/corteidh.md`). `bcb.juros_diarios()` e `bcb.juros_mensais()` trazem a taxa média de juros de cada instituição financeira por modalidade de crédito, pelo Banco Central (`references/bcb.md`).

### Tabelas de Dados Abertos da Câmara e do Senado

Sem `pesquisa`: comece pela fonte de partida, pegue os ids e leve-os às demais tabelas da reference. Leia antes `references/dados-abertos.md`, que vale para todas.

| Quero... | Comece por | Reference |
|---|---|---|
| Deputados, cota parlamentar, discursos, partidos, blocos, líderes, Mesa, frentes parlamentares | `camara.deputados()`, `camara.deputados_despesas()`, `camara.discursos()` | `references/camara-deputados.md` |
| Votações e votos de deputados, comissões e CPIs da Câmara, audiências, pautas | `camara.votacoes()`, `camara.orgaos()`, `camara.eventos()` | `references/camara-votacoes-eventos.md` |
| Todos os votos, despesas, proposições ou licitações da Câmara num ano, num pedido só | `camara.arquivos()` | `references/camara-arquivos.md` |
| Autores, temas, tramitação e apensados de proposições da Câmara | `camara.proposicoes()` | `references/camara_proposicoes.md` |
| Pareceres, emendas, relatorias, prazos de processos do Senado; quanto tramita hoje e onde | `senado.processos()` | `references/senado_processos.md` |
| Senadores, mandatos, lideranças, discursos, CEAPS, gabinetes, ex-senadores aposentados | `senado.senadores()`, `senado.ceaps()` | `references/senado-senadores.md` |
| Votações e sessões do Senado e do Congresso, vetos presidenciais, notas taquigráficas, vídeos | `senado.votacoes()`, `senado.sessoes()`, `senado.vetos()` | `references/senado-plenario.md` |
| Comissões, CPIs, CPMIs, conselhos, mesas e reuniões do Senado e do Congresso | `senado.comissoes()`, `senado.reunioes()` | `references/senado-comissoes.md` |
| Lista completa de normas federais por tipo e ano, o que alterou uma lei, emendas ao orçamento | `senado.normas()`, `senado.orcamento_lotes()` | `references/senado-normas-orcamento.md` |
| Servidores, remuneração, horas extras, estagiários e quadros do Senado | `senado.servidores()`, `senado.remuneracoes()` | `references/senado-servidores.md` |
| Códigos e siglas que os filtros aceitam | `camara.referencias()`, `senado.referencias()` | `references/camara-arquivos.md`, `references/senado-normas-orcamento.md` |
| Contratos, licitações, empenhos, fornecedores, terceirizados e suprimento de fundos do Senado | `senado.contratos()`, `senado.licitacoes()` | `references/senado-contratacoes.md` |

Para detalhes de cobertura, limites e quirks de cada fonte, leia a reference dela **antes** de gerar código. A comparação entre fontes e os limites estão em `references/fontes.md`.

## Vocabulário do pesquisador → coleta

O usuário raramente diz "presidência" ou "câmara" diretamente. Traduza termos informais:

| O usuário disse... | Coleta mais provável |
|---|---|
| "legislação federal", "leis publicadas", "decretos", "medidas provisórias", "diário oficial" | `presidencia.legislacao` (primeira opção) + `camara.legislacao`/`senado.legislacao` (fonte original) |
| "projetos de lei", "PL", "PEC", "proposições em tramitação", "tramitação no Congresso" | `camara.proposicoes` ou `senado.processos` — pergunte a casa legislativa se não disser |
| "como votou", "votação nominal", "orientação do partido" | `camara.votacoes` + `camara.votos`, ou `senado.votacoes` |
| "cota parlamentar", "CEAP", "gastos de deputado" | `camara.deputados_despesas` (alguns deputados) ou `camara.arquivos` (todos, num ano). A "verba de gabinete", que paga os secretários parlamentares, é outra coisa e não está no raspe |
| "CEAPS", "gastos de senador", "auxílio-moradia" | `senado.ceaps` e as demais de `references/senado-senadores.md` |
| "discurso", "pronunciamento", "aparte" | `camara.discursos`, `senado.discursos` |
| "CPI", "CCJ", "membros da comissão", "audiência pública" | `camara.orgaos` e `camara.eventos`, ou `senado.comissoes` e `senado.reunioes` |
| "veto presidencial", "derrubada de veto" | `senado.vetos` (os vetos são do Congresso) |
| "parecer", "relator", "emenda ao projeto" | `senado.documentos`, `senado.relatorias`, `senado.emendas`; na Câmara, `camara.proposicoes_relacionadas` |
| "salário de servidor", "folha do Senado", "contratos do Senado", "licitação" | `senado.remuneracoes`, `senado.contratos`, `senado.licitacoes`; licitações da Câmara, em `camara.arquivos` |
| "instrução normativa", "IN RFB", "solução de consulta", "Cosit", "norma tributária" | `receita.normas` |
| "CARF", "Conselho de Contribuintes", "Câmara Superior de Recursos Fiscais" | `carf.acordaos`, e `carf.inteiro_teor` para os PDFs |
| "DRJ", "Delegacia de Julgamento", "decisão de primeira instância da Receita" | `receita.decisoes_drj` |
| "contencioso administrativo fiscal", "acórdão tributário administrativo" | `carf.acordaos` (segunda instância) e `receita.decisoes_drj` (primeira, só ementas): pergunte qual das duas, se o usuário não disser |
| "Corte Interamericana", "Corte IDH", "condenações do Brasil na Corte", "supervisão de cumprimento de sentença" | `corteidh.casos` (só casos com supervisão, em curso ou arquivada) |
| "taxa de juros do banco X", "juros do rotativo", "juros do crédito imobiliário" | `bcb.juros_diarios`; no financiamento imobiliário, `bcb.juros_mensais`. São taxas por instituição: a "taxa média de mercado" da modalidade não está no raspe |
| "multa ambiental", "auto de infração do IBAMA", "infrator ambiental" | `ibama.autos` |
| "portarias do Ministério da Saúde", "normas sanitárias federais" | `saudelegis.normas` |
| "resoluções da ANS", "RN da ANS", "normativo de plano de saúde" | `ans.normas` |
| "RDC", "resoluções da ANVISA", "portarias ANVISA", "registro sanitário" | `anvisa.normas` |
| "código de ética médica", "resolução CFM", "parecer CFM" | `cfm.normas` |
| "estudo do IPEA", "texto para discussão", "publicação do IPEA" | `ipea.publicacoes` |
| "Portal de Periódicos da CAPES", "buscador da CAPES", "periódicos da CAPES" | `capes.periodicos` |
| "artigo acadêmico", "paper", "periódicos científicos", "revisão de literatura", "revisão sistemática", "bibliometria", sem citar a CAPES | não é raspe: use busca na web; `openalex-skill` só se o usuário pedir o OpenAlex pelo nome |
| "intimação processual", "comunicado oficial do tribunal", "comunicações do CNJ" | não é raspe: a fonte CNJ saiu da biblioteca. Use `juscraper-skill` (ComunicaCNJ, `juscraper.scraper("comunica_cnj")`) |
| "matéria da Folha", "Folha de São Paulo escreveu sobre" | `folha.noticias` |
| "NYT sobre Brasil", "matéria do New York Times" | `nyt.noticias` |

Se o tema é **jurisprudência de tribunal, acórdão judicial, número CNJ de processo**: **não é raspe**, é `juscraper-skill`. Avise o usuário e redirecione. Os acórdãos do CARF e das DRJ são decisões administrativas, e ficam aqui, como os casos da Corte Interamericana.

## Conceitos-chave

**Um objeto por órgão, um método por coleta.** Toda fonte segue o padrão:

```python
import raspe

presidencia = raspe.scraper("presidencia")
df = presidencia.legislacao(pesquisa="meio ambiente", paginas=range(1, 4))
```

O método sempre retorna `pandas.DataFrame`, e só aceita parâmetros por nome. Crie o objeto uma vez e reaproveite-o: ele guarda a sessão e o intervalo entre os pedidos de uma chamada para a outra. As opções da coleta (`debug`, `download_path`, `timeout`, `sleep_time`, `max_retries` e, onde cabem, `headless`, `max_paginas` e `api_key`) vão em `raspe.scraper(...)`, e não no método: `raspe.scraper("presidencia", debug=False)`.

**Coluna `termo_busca`.** Nas fontes com busca por termo, o DataFrame termina na coluna `termo_busca`, com o valor de `pesquisa`. Nas fontes HTTP, se você passar uma lista (`pesquisa=["a", "b"]`), o scraper roda cada valor, concatena e preenche `termo_busca` com o valor de cada linha. As fontes Playwright recusam lista com `ValidationError`. Busca sem resultado devolve DataFrame vazio com as mesmas colunas da busca com resultado.

**Paginação 1-based via `paginas=range(...)`.** `paginas=range(1, 4)` baixa páginas 1, 2, 3. `paginas=None` (default) baixa todas — **use com cautela**: buscas genéricas podem ter centenas ou milhares de páginas. **Só nas fontes HTTP com busca por termo.** As tabelas de Dados Abertos vêm inteiras, e o volume se controla pelos filtros. As fontes Playwright (`saudelegis`, `ans`, `anvisa`) não aceitam `paginas`: limite o volume com `raspe.scraper("anvisa", max_paginas=3)` (detalhes em `references/api.md`).

**Parâmetro de busca por termo: sempre `pesquisa`.** Os nomes antigos de cada fonte (lista em `references/api.md`) ainda funcionam, com `DeprecationWarning`; em código novo, use `pesquisa`. Parâmetro desconhecido levanta `ValidationError`, em todas as fontes. A reference por fonte tem a assinatura exata.

**Filtros de data.** `folha.noticias`, `nyt.noticias`, `receita.normas`, `carf.acordaos`, `receita.decisoes_drj`, `camara.proposicoes`, `senado.processos` e as tabelas de Dados Abertos com período aceitam `data_inicio` e `data_fim`. Formatos aceitos: `YYYY-MM-DD`, `DD/MM/YYYY`, `YYYYMMDD`. A biblioteca normaliza internamente.

**Filtro por ano.** `camara.legislacao`, `senado.legislacao`, `camara.proposicoes`, `senado.processos`, `cfm.normas`, `nyt.noticias`, `receita.normas`, `receita.decisoes_drj` e várias tabelas de Dados Abertos aceitam `ano=2024`. O sentido varia: ano da norma, da numeração do projeto ou da despesa. Confira na reference. O `carf.acordaos` não tem `ano`: use `ano_sessao` ou `ano_publicacao`.

**Id em lista.** Nas tabelas de Dados Abertos, `id_deputado=[1, 2]` faz uma consulta por item, e o id volta como coluna.

**O pacote se descreve.** `help(camara.votos)` mostra os parâmetros, com a descrição de cada um, e `camara.votos.raspador.schema_saida.model_fields`, as colunas, sem fazer pedido. Use isso, e não a memória, para nomes de parâmetro e coluna (`references/dados-abertos.md`).

## Rate limiting, ética e boas práticas de coleta

Sites governamentais são infraestrutura pública — raspagem agressiva derruba serviço para outros pesquisadores. Regras operacionais:

- **Comece pequeno.** Para qualquer busca nova numa fonte HTTP, rode primeiro com `paginas=range(1, 4)`, confira o volume de resultados (há logs indicando "X páginas" após a primeira requisição) e **pergunte ao usuário** se faz sentido expandir. Termos genéricos ("saúde", "educação") podem render dezenas de milhares de registros.
- **Não toque em `sleep_time`.** O default (1 s entre requisições HTTP; 0,5 s nas tabelas de Dados Abertos) foi escolhido para cada fonte. Reduzir leva a bloqueio de IP do lado do servidor — o usuário vai ficar horas sem acesso. Se precisar **aumentar** por causa de 429, faça; nunca diminuir.
- **Conte as consultas antes.** Uma tabela de Dados Abertos pedida com mil ids faz, em geral, mil consultas (exceções em `references/dados-abertos.md`). Filtre a lista de partida e veja se `camara.arquivos()` já traz o ano inteiro num pedido.
- **Dado pessoal.** Algumas tabelas trazem CPF, remuneração nominal ou nascimento. Avise o usuário, colete só o necessário e tire essas colunas do que for compartilhado (`references/dados-abertos.md`).
- **NYT tem hard limit.** 5 requisições por minuto, 500 por dia, máximo de 1000 resultados por busca (100 páginas; acima disso, `UserWarning`). O scraper já aplica `sleep_time=12` automaticamente. Para coletar mais de 1000 resultados, divida por intervalos de datas (`data_inicio`/`data_fim`).
- **`folha.noticias` e `camara.legislacao` têm teto de 10.000 resultados.** Uma busca que chega ao teto coleta só os 10.000 primeiros e emite `UserWarning`. Divida em períodos menores (na Câmara, por `ano` ou `tipo_materia`).
- **Snapshot da data da coleta.** Para reprodutibilidade, registre quando você coletou. Sugira salvar junto com os dados: `df.assign(data_coleta=pd.Timestamp.today().isoformat()).to_parquet(...)`.
- **Republicar dados brutos.** Dados públicos coletados de sites oficiais são livres para pesquisa — mas republicar em datasets abertos merece atenção a direito autoral (conteúdo editorial de Folha/NYT, por exemplo). Em dúvida, publique apenas links e metadados, não o texto integral.

## Tratamento de erros

O `raspe` não devolve resultado vazio ou incompleto em silêncio: um erro que impede a coleta sobe para quem a chamou, e um resultado que pode estar incompleto vem com `UserWarning`.

As exceções (em `raspe.exceptions`) e quando cada uma sobe estão em `references/api.md`. O que fazer com as mais comuns:

- `ValidationError`: parâmetro inválido ou desconhecido, antes de qualquer requisição. Corrija a chamada pela reference da fonte.
- `RateLimitError` (429) ou `APIError` (5xx) depois das tentativas: o servidor recusou. Espere alguns minutos ou aumente `sleep_time` em `raspe.scraper(...)` (nunca diminua) e rode de novo. `APIError` com 4xx é recusa do pedido, e repetir não resolve: leia o motivo na mensagem.
- `CaptchaError`: o portal pediu captcha (hoje, só `receita.decisoes_drj` detecta isso). Esperar não resolve: avise o usuário, que pode fazer a busca no navegador.
- `APIKeyError`: NYT sem API key ou com key inválida. Mostre ao usuário como cadastrar.
- `ScraperError` sozinha: a resposta não era uma página de resultados (manutenção, acesso recusado, verificação anti-robô, layout novo), nenhuma página baixada rendeu linhas (inclusive quando nenhum item delas pôde ser lido) ou, nas fontes Playwright, uma página não abriu. Rode com `debug=True`, o padrão de `raspe.scraper(...)`, para guardar os arquivos baixados e olhe o que veio; se persistir, o site mudou.
- `DriverNotInstalledError`: fonte Playwright sem o extra `[browser]`. Criar o objeto funciona sem Playwright; o erro só sai na coleta. Solução: `pip install "raspe[browser]"` + `playwright install chromium`.

**Página que falha interrompe a coleta.** Nas fontes HTTP, cada página passa pelas mesmas tentativas (veja "Retry automático" em `references/api.md`). Se o erro persiste, a coleta para, o log registra `Coleta interrompida na página N` e o erro sobe (numa busca com lista, só a coleta daquele valor para, e o erro vai para o aviso descrito abaixo). Nenhuma página é pulada, mas as já baixadas também não voltam. Com `debug=False`, a pasta de download é apagada; com `debug=True`, a mensagem diz onde ficaram os arquivos. Confirme com o usuário e rode a busca de novo, de preferência em outro horário (sites governamentais ficam lentos em horário comercial). Em coletas longas, divida `paginas` em blocos (`range(1, 51)`, `range(51, 101)`...) e salve cada um, para que uma falha custe só um bloco.

**Avisos de resultado incompleto (`UserWarning`).** O DataFrame volta, mas pode faltar dado. Repasse o aviso ao usuário:

- Parte das páginas baixadas não rendeu linhas (erro de leitura, página de bloqueio, layout novo). A mensagem lista as páginas e o erro de cada uma.
- Parte dos itens de uma página não pôde ser lida e ficou fora. A mensagem diz a página, quantos itens e o primeiro erro.
- A busca passou do teto da fonte (limites em `references/fontes.md`). Divida a busca por período ou filtro; em `ans`, `anvisa` e `saudelegis`, combine com o usuário e passe em `max_paginas` o total que o aviso informa, porque a coleta recomeça da página 1.
- Busca com lista: um valor de `pesquisa` falhou e ficou de fora, e os demais voltam no resultado. Depois de um `RateLimitError` ou `CaptchaError`, os valores seguintes não são tentados e entram no aviso. Se nenhum der certo, sobe esse erro ou, sem ele, o primeiro.

## O que fazer com os dados coletados

- **Exploração rápida**: `df.head()`, `df.shape` e `df["termo_busca"].value_counts()`.
- **Salvar para análise**: `df.to_parquet("coleta.parquet")` (melhor para volumes grandes) ou `df.to_excel("coleta.xlsx", index=False)` (compatível com o fluxo Excel da maioria dos pesquisadores).
- **Múltiplas fontes**: colete em DataFrames separados e concatene com `pd.concat([df1, df2], ignore_index=True)`; as colunas variam entre scrapers, então o concat fica com `NaN` nos campos específicos.
- **Deduplicação**: `raspe.remove_duplicates(df)` junta as linhas de mesmo `link` achadas por termos diferentes; só serve a DataFrame com as colunas `link` e `termo_busca`. Nos demais, `df.drop_duplicates(subset=...)` com a coluna que identifica o registro.

## Workflow típico do agente

1. Já leu este SKILL.md (feito).
2. Rode o checklist "Antes de começar" — confira instalação, extras `[browser]` se aplicável, `NYT_API_KEY` se for NYT.
3. Traduza o pedido do usuário via "Vocabulário do pesquisador → coleta" e confirme a fonte.
4. Para cada fonte envolvida, leia a reference dela (`references/<fonte>.md` ou a da área) **antes** de gerar código — assinaturas e colunas mudam por coleta. Nas tabelas de Dados Abertos, leia também `references/dados-abertos.md`.
5. Se há dúvida sobre limites/cobertura, leia `references/fontes.md`.
6. Se for Playwright (ANS/ANVISA/SaudeLegis), leia `references/playwright.md`.
7. Nas fontes HTTP com busca por termo, gere código com `paginas=range(1, 4)` por default e confirme com o usuário se ele quer expandir. Nas tabelas de Dados Abertos, teste com um id ou um período curto. Nas fontes Playwright, não passe `paginas` (levanta `ValidationError`): veja `references/api.md` para limitar o volume.
8. Execute. Se der erro ou `UserWarning`, consulte "Tratamento de erros" acima.
9. Sugira `to_parquet` ou `to_excel` para persistir.

## Arquivos de referência

Leia a referência apropriada **antes** de gerar código. A tabela abaixo indica quando ler cada uma.

| Arquivo | Quando ler |
|---|---|
| `references/api.md` | Antes de usar fonte com busca por termo; nas tabelas de Dados Abertos, só para exceções, retry e `timeout`. Assinaturas exatas das fontes com busca por termo, parâmetros comuns, utilitários, exceções. |
| `references/fontes.md` | Quando precisar escolher entre fontes, comparar cobertura ou checar limites (NYT rate limit, teto da Folha, SELECT de ANS/ANVISA). |
| `references/dados-abertos.md` | Antes de usar qualquer tabela de Dados Abertos (de `camara` ou `senado`): regras comuns, como ver parâmetros e colunas no pacote, dados pessoais. |
| `references/playwright.md` | Quando for usar `ans`, `anvisa` ou `saudelegis`. Cobre instalação, Cloudflare, `headless`/`debug`, sintomas de falha. |
| `references/exemplos.md` | Quando quiser um workflow ponta a ponta (coleta → filtro → export). 3 casos reais. |
| `references/presidencia.md` | Antes de chamar `presidencia.legislacao()`. |
| `references/camara.md` | Antes de chamar `camara.legislacao()`. |
| `references/senado.md` | Antes de chamar `senado.legislacao()`. |
| `references/camara_proposicoes.md` | Antes de chamar `camara.proposicoes()` ou `camara.proposicoes_busca()` — cobre a busca no inteiro teor, a busca dividida por período e as tabelas de autores, temas e tramitação. |
| `references/senado_processos.md` | Antes de chamar `senado.processos()` — cobre a exigência de período e as tabelas de documentos, emendas, relatorias, prazos e o que tramita hoje. |
| `references/camara-*.md`, `references/senado-*.md` | As de área, na tabela "Tabelas de Dados Abertos" acima. |
| `references/receita.md` | Antes de chamar `receita.normas()`, `receita.normas_textos()` ou `receita.normas_relacoes()`. |
| `references/carf.md` | Antes de chamar `carf.acordaos()` ou `carf.inteiro_teor()` — cobre operadores, exportação e os acórdãos que o filtro de data perde. |
| `references/drj.md` | Antes de chamar `receita.decisoes_drj()` — cobre operadores e a diferença para `receita.normas()`. |
| `references/corteidh.md` | Antes de chamar `corteidh.casos()` — cobre o que fica fora das listas, o cache local e o download dos PDFs. |
| `references/bcb.md` | Antes de chamar qualquer coleta de `bcb`: cobre os códigos de modalidade e as janelas que se sobrepõem. |
| `references/ibama.md` | Antes de chamar `ibama.autos()`: cobre os filtros exigidos, a base inteira e os dados pessoais. |
| `references/ipea.md` | Antes de chamar `ipea.publicacoes()`. |
| `references/capes.md` | Antes de chamar `capes.periodicos()` — cobre sintaxe `all:contains(...)` e colunas. |
| `references/cfm.md` | Antes de chamar `cfm.normas()`. |
| `references/folha.md` | Antes de chamar `folha.noticias()`. |
| `references/nyt.md` | Antes de chamar `nyt.noticias()` — cobre API key, rate limit, sintaxe Lucene do `filtro`. |
| `references/saudelegis.md` | Antes de chamar `saudelegis.normas()`. |
| `references/ans.md` | Antes de chamar `ans.normas()` — cobre Cloudflare. |
| `references/anvisa.md` | Antes de chamar `anvisa.normas()` — cobre Cloudflare. |

## Integração com outras skills

`raspe` entrega **dados brutos** (DataFrames). O fluxo típico de uma pesquisa empírica usando esta skill combina:

| Etapa | Skill | Produto |
|---|---|---|
| Coleta em fontes oficiais brasileiras/imprensa | **raspe-skill** (esta) | DataFrame pandas com colunas específicas da fonte |
| Codificação via LLM (classificar, extrair campos) | **dataframeit-skill** | DataFrame enriquecido com colunas estruturadas + `_input_tokens`, `_output_tokens`, `_reasoning_tokens` (não há `_total_tokens`; para o custo total, some `_input_tokens` e `_output_tokens`) |
| Revisão de literatura que motiva/dialoga com os dados | busca na web; **openalex-skill** só se o usuário pedir o OpenAlex pelo nome | Lista de artigos relevantes |
| Se o pedido for sobre **tribunais, jurisprudência, acórdãos judiciais** | **juscraper-skill** | `raspe` só cobre os acórdãos administrativos do CARF e das DRJ e os casos da Corte Interamericana — redirecione |

Se o usuário vai codificar/classificar o que foi coletado com LLM, lembre-o da **dataframeit-skill**. A `text_column` recomendada varia por fonte — consulte a tabela em `references/fontes.md` (seção "Nomes de coluna em dataframeit / análise textual"). Sempre passe `text_column=` explicitamente ao chamar `dataframeit`.
