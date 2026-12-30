# Matriz de fontes — raspe

Visão comparada das fontes da biblioteca. Use este arquivo quando precisar escolher entre fontes, estimar volume/limites, ou verificar se uma tarefa cabe na skill.

## Matriz geral

### Fontes com busca por termo

| Fonte | Coleta | URL oficial | Tecnologia | Auth | Parâmetro-chave |
|---|---|---|---|---|---|
| Presidência da República | `presidencia.legislacao()` | legislacao.presidencia.gov.br | HTTP POST | nenhuma | `pesquisa` |
| Câmara dos Deputados | `camara.legislacao()` | camara.leg.br/legislacao/busca | HTTP GET | nenhuma | `pesquisa` |
| Senado Federal | `senado.legislacao()` | www6g.senado.leg.br/busca | HTTP GET | nenhuma | `pesquisa` |
| Câmara (proposições) | `camara.proposicoes()` | dadosabertos.camara.leg.br/api/v2/proposicoes | HTTP GET (JSON) | nenhuma | `pesquisa` |
| Senado (processos) | `senado.processos()` | legis.senado.leg.br/dadosabertos/processo | HTTP GET (JSON) | nenhuma | `pesquisa` |
| Câmara (busca do site) | `camara.proposicoes_busca()` | www.camara.leg.br/busca-portal | HTTP (JSON) | nenhuma | `pesquisa` |
| IBAMA | `ibama.autos()` | pamgia.ibama.gov.br | HTTP (JSON) | nenhuma | `pesquisa` |
| IPEA | `ipea.publicacoes()` | ipea.gov.br/portal/.../busca-publicacoes | HTTP GET | nenhuma | `pesquisa` |
| CAPES Periódicos | `capes.periodicos()` | www.periodicos.capes.gov.br/.../buscador.html | HTTP GET | nenhuma | `pesquisa` |
| CFM | `cfm.normas()` | portal.cfm.org.br/buscar-normas-cfm-e-crm | HTTP GET | nenhuma | `pesquisa` |
| Receita Federal | `receita.normas()` | normas.receita.fazenda.gov.br | HTTP (JSON) | nenhuma | `pesquisa` |
| CARF | `carf.acordaos()` | acordaos.economia.gov.br | HTTP POST (JSON) | nenhuma | `pesquisa` |
| Receita Federal (julgamentos das DRJ) | `receita.decisoes_drj()` | atosdecisorios.receita.fazenda.gov.br | HTTP POST | nenhuma | `pesquisa` |
| Folha de São Paulo | `folha.noticias()` | search.folha.uol.com.br | HTTP GET | nenhuma | `pesquisa` |
| New York Times | `nyt.noticias()` | api.nytimes.com (Article Search API) | HTTP GET (JSON) | API key | `pesquisa` |
| SaudeLegis (Min. Saúde) | `saudelegis.normas()` | saudelegis.saude.gov.br | Playwright | nenhuma | `pesquisa` |
| ANS (ANSLegis) | `ans.normas()` | anslegis.datalegis.net | Playwright + stealth | nenhuma | `pesquisa` |
| ANVISA (ANVISALegis) | `anvisa.normas()` | anvisalegis.datalegis.net | Playwright + stealth | nenhuma | `pesquisa` |

### Tabelas de Dados Abertos

Sem busca por termo: pedem-se por id, período ou código. Todas por HTTP, sem autenticação. A lista por área, com a fonte de partida e a reference de cada uma, está em "Tabelas de Dados Abertos da Câmara e do Senado", na `SKILL.md`. O texto integral e as relações entre atos da Receita, também pedidos por id, estão em `references/receita.md`, e os PDFs do CARF, em `references/carf.md`.

### Corte Interamericana de Direitos Humanos

`corteidh.casos()` lê as listas de supervisão de www.corteidh.or.cr, por HTTP GET, sem autenticação nem busca por termo: filtra por `pais`, `caso` e período.

### Banco Central

`bcb.juros_diarios()` e `bcb.juros_mensais()` leem a API de dados abertos do Banco Central (olinda.bcb.gov.br), por HTTP GET (JSON), sem autenticação nem busca por termo: filtram por modalidade, instituição e período (`references/bcb.md`).

## Colunas retornadas

A tabela de colunas de cada fonte com busca por termo está na reference dela. As das tabelas de Dados Abertos saem do pacote instalado: veja `references/dados-abertos.md`. Uma busca sem resultado devolve DataFrame vazio com as mesmas colunas (menos em `camara.arquivos()`, que não tem schema de saída).

## Limites de coleta

| Coleta | Limite | Observação |
|---|---|---|
| `presidencia.legislacao` | nenhum explícito | Sítio tem workaround SSL interno por certificado incompleto |
| `camara.legislacao` | **10.000 resultados (500 páginas de 20)** | Acima disso, `UserWarning`; divida por `ano` ou `tipo_materia` |
| `senado.legislacao` | nenhum explícito; 10 itens/página | Uma linha por versão do texto da norma |
| `camara.proposicoes` | nenhum explícito; 100 itens/página | Período de mais de 3 meses entre `data_inicio` e `data_fim` sai em várias consultas, e aí `paginas` levanta `ValidationError` |
| `senado.processos` | nenhum explícito; a API não pagina | Cada consulta volta inteira (`paginas` não limita). Sem `ano` nem outro filtro que dispense o período, ele sai em consultas de até um ano |
| `camara.proposicoes_busca` | **10.000 proposições** | As mais recentes da busca; acima disso, `UserWarning`: divida por período, `ano` ou `sigla_tipo` |
| `ibama.autos` | nenhum explícito; a base inteira são cerca de 360 pedidos | Sem filtro, `ValidationError`, a não ser com `base_inteira=True` |
| `ipea.publicacoes` | nenhum explícito | — |
| `capes.periodicos` | nenhum explícito; o tamanho da página vem dos itens da página 1 (30 hoje) | Buscas genéricas passam de 1 milhão de páginas: sempre use `paginas=range(1, N)` com N pequeno |
| `cfm.normas` | 15 itens/página, 1-based | — |
| `receita.normas` | nenhum explícito; 1.000 itens/página (200 com `paginas`) | Sem filtro, a base inteira: cerca de 117 mil atos |
| `carf.acordaos` | **20.000 acórdãos (200 páginas de 100)**; 100.000 com `exportacao=True` | Acima de 20 mil, `UserWarning`. Como dividir sem perder os acórdãos sem data, e quando usar a exportação: `references/carf.md` |
| `receita.decisoes_drj` | nenhum explícito; 1.000 itens/página (100 com `paginas`) | Sem `pesquisa` nem filtro, `ValidationError` |
| `corteidh.casos` | nenhum explícito; as duas listas vêm inteiras | Um pedido a cada 2 s. Com `baixar_pdfs=True`, um por PDF: filtre antes |
| `bcb.juros_diarios` | nenhum explícito; 20 mil linhas por pedido | Sem modalidade, instituição nem `data_inicio`, `ValidationError` |
| Tabelas de Dados Abertos | nenhum explícito | Uma consulta por id pedido, a 0,5 s cada. Para um ano inteiro da Câmara, `camara.arquivos()` baixa tudo num pedido |
| `folha.noticias` | **10.000 resultados (400 páginas)** | Biblioteca emite `UserWarning` ao atingir o teto; divida por `data_inicio`/`data_fim` |
| `nyt.noticias` | **1000 resultados (100 páginas), 5 req/min, 500 req/dia** | Scraper já aplica `sleep_time=12s`. Acima de 1000 resultados, `UserWarning`; divida por `ano` ou datas |
| `saudelegis.normas` | 50 páginas por padrão; muda com a opção `max_paginas` | Paginação por links numerados |
| `ans.normas` | 100 páginas por padrão; muda com a opção `max_paginas` | Paginação via SELECT dropdown |
| `anvisa.normas` | 100 páginas por padrão; muda com a opção `max_paginas` | Paginação via SELECT dropdown |

## Cobertura e volume típico

- **Legislação federal**: Presidência (atos da chefia do executivo), Câmara e Senado (busca de legislação dos dois portais). Buscas genéricas como "saúde" retornam >10.000 resultados por fonte. Use filtros.
- **Proposições e processos legislativos**: `camara.proposicoes` e `senado.processos` leem as APIs oficiais de Dados Abertos e listam projetos de lei, PECs, requerimentos e demais proposições, tenham virado norma ou não. A do Senado inclui os processos do Congresso Nacional e traz autoria, situação e norma gerada; a da Câmara traz só identificação, ementa e data de apresentação.
- **Atividade parlamentar e gestão das Casas**: as tabelas de Dados Abertos cobrem votações, discursos, comissões, gastos de gabinete e tramitação das duas casas, e os servidores e contratos do Senado. As séries começam em anos diferentes, e algumas têm lacunas: a reference da área diz quais.
- **Atos tributários e aduaneiros**: `receita.normas` traz os atos da Receita Federal, inclusive os revogados, com o texto integral em `receita.normas_textos()`.
- **Contencioso administrativo fiscal**: `carf.acordaos` traz os acórdãos da segunda instância, inclusive os dos antigos Conselhos de Contribuintes, com o PDF do inteiro teor em `carf.inteiro_teor()`; `receita.decisoes_drj` traz os da primeira, só com a ementa, e outros atos decisórios da Receita (filtre com `tipo="Acórdão"`).
- **Direitos humanos**: `corteidh.casos` traz os casos da Corte Interamericana em supervisão de cumprimento de sentença e os arquivados, de todos os países; caso sem supervisão não entra.
- **Atos regulatórios**: ANS (saúde suplementar), ANVISA (vigilância sanitária), SaudeLegis (Ministério da Saúde em geral), CFM (ética médica). Juntos cobrem quase todo o universo normativo de saúde pública no Brasil.
- **CAPES Periódicos**: base bibliográfica acadêmica indexada via OpenAlex, com 29+ milhões de itens (artigos, livros, capítulos). Cobre tanto produção nacional quanto internacional, com flags para acesso aberto e revisão por pares. Acesso ao **texto completo** dos artigos geralmente exige login institucional via CAFe — o raspador coleta apenas metadados da página pública de busca.
- **Imprensa**: Folha cobre desde 1994 para jornal impresso, online varia por período. NYT tem cobertura desde 1851 na API.

## Nomes de coluna em dataframeit / análise textual

Ao aplicar `dataframeit-skill` sobre um DataFrame coletado, identifique o campo com texto significativo:

| Coleta | `text_column` recomendada |
|---|---|
| `presidencia.legislacao` | `descricao` |
| `camara.legislacao` | `ementa` (fallback: `titulo`) |
| `senado.legislacao` | `ementa` (fallback: `titulo`) |
| `camara.proposicoes` | `ementa` |
| `senado.processos` | `ementa` |
| `receita.normas` | `ementa` |
| `receita.normas_textos` | `texto_compilado` (fallback: `texto_original`) |
| `carf.acordaos` | `ementa` (para o resultado do julgamento, `decisao`) |
| `receita.decisoes_drj` | `ementa` |
| `camara.discursos` | `transcricao` |
| `senado.discursos_texto` | `texto` |
| `senado.normas` | `ementa` |
| `camara.proposicoes_busca` | `ementa` |
| `ibama.autos` | `descricao` |
| `ipea.publicacoes` | `titulo` (não há abstract) |
| `capes.periodicos` | `resumo` (fallback: `titulo` + `topicos`) |
| `cfm.normas` | `ementa` |
| `folha.noticias` | `resumo` (fallback: `titulo`) |
| `nyt.noticias` | `resumo` (em inglês) |
| `saudelegis.normas` | `ementa` |
| `ans.normas` | `descricao` |
| `anvisa.normas` | `descricao` |

## Quando combinar fontes

Pedidos comuns e estratégia:

- **"Legislação federal sobre X"**: rode `presidencia.legislacao` + `camara.legislacao` + `senado.legislacao`, concatene, deduplique por `link`/`titulo`. As três cobrem normas já publicadas.
- **"Como o deputado ou senador X votou, gastou, discursou"**: ache o código em `camara.deputados()` ou `senado.senadores()` e leve-o às tabelas de votos, despesas e discursos. Os códigos das duas casas são diferentes: quem foi deputado e senador tem um em cada.
- **"O caminho de uma lei"**: `senado.processos(numero_norma=13989, ano_norma=2020)` acha o processo que a gerou; a `identificacao` dele leva à proposição na Câmara, e as votações e vetos saem pelo id.
- **"Projetos de lei sobre X"**: rode `camara.proposicoes` + `senado.processos`. O mesmo projeto aparece nas duas casas com `id` diferente: para cruzar, compare `sigla_tipo`, `numero` e `ano` da Câmara com a `identificacao` do Senado (`PL 696/2020`).
- **"O que o contencioso administrativo fiscal decidiu sobre X"**: rode `receita.decisoes_drj` com `tipo="Acórdão"` (primeira instância) + `carf.acordaos` (segunda). Não compare os volumes: a do CARF procura no inteiro teor, e a das DRJ, só na ementa, com regras de busca mais estritas (`references/drj.md`). As bases não se cruzam caso a caso, porque a das DRJ não traz o número do processo. Para normas e soluções de consulta, some `receita.normas`.
- **"Tudo o que ANS, ANVISA e Ministério da Saúde publicaram sobre X"**: rode `ans.normas` + `anvisa.normas` + `saudelegis.normas`. Cada um retorna ementas próprias.
- **"Como a imprensa cobriu X"**: rode `folha.noticias` + `nyt.noticias`. Atenção: NYT retorna em inglês, Folha em português — ao usar `dataframeit` para classificar, rode em batches separados ou peça ao LLM que seja língua-agnóstico.
- **Cross-referência legislação <-> notícia**: colete a legislação e, em seguida, use a data de publicação como `data_inicio` em `folha.noticias`/`nyt.noticias` para ver a cobertura midiática.
