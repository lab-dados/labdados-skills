# Matriz de fontes — raspe

Visão comparada das fontes da biblioteca. Use este arquivo quando precisar escolher entre fontes, estimar volume/limites, ou verificar se uma tarefa cabe na skill.

## Matriz geral

### Fontes com busca por termo

| Fonte | Factory | URL oficial | Tecnologia | Auth | Parâmetro-chave |
|---|---|---|---|---|---|
| Presidência da República | `raspe.presidencia()` | legislacao.presidencia.gov.br | HTTP POST | nenhuma | `pesquisa` |
| Câmara dos Deputados | `raspe.camara()` | camara.leg.br/legislacao/busca | HTTP GET | nenhuma | `pesquisa` |
| Senado Federal | `raspe.senado()` | www6g.senado.leg.br/busca | HTTP GET | nenhuma | `pesquisa` |
| Câmara (proposições) | `raspe.camara_proposicoes()` | dadosabertos.camara.leg.br/api/v2/proposicoes | HTTP GET (JSON) | nenhuma | `pesquisa` |
| Senado (processos) | `raspe.senado_processos()` | legis.senado.leg.br/dadosabertos/processo | HTTP GET (JSON) | nenhuma | `pesquisa` |
| IPEA | `raspe.ipea()` | ipea.gov.br/portal/.../busca-publicacoes | HTTP GET | nenhuma | `pesquisa` |
| CAPES Periódicos | `raspe.capes()` | www.periodicos.capes.gov.br/.../buscador.html | HTTP GET | nenhuma | `pesquisa` |
| CFM | `raspe.cfm()` | portal.cfm.org.br/buscar-normas-cfm-e-crm | HTTP GET | nenhuma | `pesquisa` |
| Receita Federal | `raspe.receita()` | normas.receita.fazenda.gov.br | HTTP (JSON) | nenhuma | `pesquisa` |
| Folha de São Paulo | `raspe.folha()` | search.folha.uol.com.br | HTTP GET | nenhuma | `pesquisa` |
| New York Times | `raspe.nyt(api_key=...)` | api.nytimes.com (Article Search API) | HTTP GET (JSON) | API key | `pesquisa` |
| SaudeLegis (Min. Saúde) | `raspe.saudelegis()` | saudelegis.saude.gov.br | Playwright | nenhuma | `pesquisa` |
| ANS (ANSLegis) | `raspe.ans()` | anslegis.datalegis.net | Playwright + stealth | nenhuma | `pesquisa` |
| ANVISA (ANVISALegis) | `raspe.anvisa()` | anvisalegis.datalegis.net | Playwright + stealth | nenhuma | `pesquisa` |

### Tabelas de Dados Abertos

Sem busca por termo: pedem-se por id, período ou código. Todas por HTTP, sem autenticação.

| Área | Lista de partida | Reference |
|---|---|---|
| Deputados, cota parlamentar, discursos, partidos, blocos, líderes, Mesa, frentes | `raspe.camara_deputados()` | `references/camara-deputados.md` |
| Votações, votos, orientações, órgãos e eventos da Câmara | `raspe.camara_votacoes()`, `raspe.camara_orgaos()`, `raspe.camara_eventos()` | `references/camara-votacoes-eventos.md` |
| Arquivos anuais inteiros e códigos da Câmara | `raspe.camara_arquivos()`, `raspe.camara_referencias()` | `references/camara-arquivos.md` |
| Autores, temas e tramitação de proposições da Câmara | `raspe.camara_proposicoes()` | `references/camara_proposicoes.md` |
| Senadores, lideranças, discursos, CEAPS e gabinetes | `raspe.senado_senadores()`, `raspe.senado_ceaps()` | `references/senado-senadores.md` |
| Votações, sessões, vetos e notas taquigráficas do Senado e do Congresso | `raspe.senado_votacoes()`, `raspe.senado_sessoes()`, `raspe.senado_vetos()` | `references/senado-plenario.md` |
| Comissões, mesas e reuniões do Senado e do Congresso | `raspe.senado_comissoes()`, `raspe.senado_reunioes()` | `references/senado-comissoes.md` |
| Documentos, emendas, relatorias e prazos de processos do Senado | `raspe.senado_processos()` | `references/senado_processos.md` |
| Catálogo de normas federais, emendas ao orçamento e códigos do Senado | `raspe.senado_normas()`, `raspe.senado_referencias()` | `references/senado-normas-orcamento.md` |
| Servidores, folha de pagamento e quadros do Senado | `raspe.senado_servidores()`, `raspe.senado_remuneracoes()` | `references/senado-servidores.md` |
| Contratos, licitações, terceirizados e suprimento de fundos do Senado | `raspe.senado_contratos()` | `references/senado-contratacoes.md` |
| Texto integral e relações entre atos da Receita | `raspe.receita()` | `references/receita.md` |

## Colunas retornadas

A tabela de colunas de cada fonte com busca por termo está na reference dela. As das tabelas de Dados Abertos saem do pacote instalado: veja `references/dados-abertos.md`. Uma busca sem resultado devolve DataFrame vazio com as mesmas colunas (menos em `raspe.camara_arquivos()`, que não tem schema de saída).

## Limites de coleta

| Fonte | Limite | Observação |
|---|---|---|
| `presidencia` | nenhum explícito | Sítio tem workaround SSL interno por certificado incompleto |
| `camara` | **10.000 resultados (500 páginas de 20)** | Acima disso, `UserWarning`; divida por `ano` ou `tipo_materia` |
| `senado` | nenhum explícito; 10 itens/página | Uma linha por versão do texto da norma |
| `camara_proposicoes` | nenhum explícito; 100 itens/página | Período de mais de 3 meses entre `data_inicio` e `data_fim` sai em várias consultas, e aí `paginas` levanta `ValidationError` |
| `senado_processos` | nenhum explícito; a API não pagina | Cada consulta volta inteira (`paginas` não limita). Sem `ano` nem outro filtro que dispense o período, ele sai em consultas de até um ano |
| `ipea` | nenhum explícito | — |
| `capes` | nenhum explícito; o tamanho da página vem dos itens da página 1 (30 hoje) | Buscas genéricas passam de 1 milhão de páginas: sempre use `paginas=range(1, N)` com N pequeno |
| `cfm` | 15 itens/página, 1-based | — |
| `receita` | nenhum explícito; 1.000 itens/página (200 com `paginas`) | Sem filtro, a base inteira: cerca de 117 mil atos |
| Tabelas de Dados Abertos | nenhum explícito | Uma consulta por id pedido, a 0,5 s cada. Para um ano inteiro da Câmara, `raspe.camara_arquivos()` baixa tudo num pedido |
| `folha` | **10.000 resultados (400 páginas)** | Biblioteca emite `UserWarning` ao atingir o teto; divida por `data_inicio`/`data_fim` |
| `nyt` | **1000 resultados (100 páginas), 5 req/min, 500 req/dia** | Scraper já aplica `sleep_time=12s`. Acima de 1000 resultados, `UserWarning`; divida por `ano` ou datas |
| `saudelegis` | 50 páginas (limite do `_max_pages`) | Paginação por links numerados |
| `ans` | 100 páginas (limite do `_max_pages`) | Paginação via SELECT dropdown |
| `anvisa` | 100 páginas (limite do `_max_pages`) | Paginação via SELECT dropdown |

## Cobertura e volume típico

- **Legislação federal**: Presidência (atos da chefia do executivo), Câmara e Senado (busca de legislação dos dois portais). Buscas genéricas como "saúde" retornam >10.000 resultados por fonte. Use filtros.
- **Proposições e processos legislativos**: `camara_proposicoes` e `senado_processos` leem as APIs oficiais de Dados Abertos e listam projetos de lei, PECs, requerimentos e demais proposições, tenham virado norma ou não. A do Senado inclui os processos do Congresso Nacional e traz autoria, situação e norma gerada; a da Câmara traz só identificação, ementa e data de apresentação.
- **Atividade parlamentar e gestão das Casas**: as tabelas de Dados Abertos cobrem votações, discursos, comissões, gastos de gabinete e tramitação das duas casas, e os servidores e contratos do Senado. As séries começam em anos diferentes, e algumas têm lacunas: a reference da área diz quais.
- **Atos tributários e aduaneiros**: `receita` traz os atos da Receita Federal, inclusive os revogados, com o texto integral em `raspe.receita_textos()`.
- **Atos regulatórios**: ANS (saúde suplementar), ANVISA (vigilância sanitária), SaudeLegis (Ministério da Saúde em geral), CFM (ética médica). Juntos cobrem quase todo o universo normativo de saúde pública no Brasil.
- **CAPES Periódicos**: base bibliográfica acadêmica indexada via OpenAlex, com 29+ milhões de itens (artigos, livros, capítulos). Cobre tanto produção nacional quanto internacional, com flags para acesso aberto e revisão por pares. Acesso ao **texto completo** dos artigos geralmente exige login institucional via CAFe — o raspador coleta apenas metadados da página pública de busca.
- **Imprensa**: Folha cobre desde 1994 para jornal impresso, online varia por período. NYT tem cobertura desde 1851 na API.

## Nomes de coluna em dataframeit / análise textual

Ao aplicar `dataframeit-skill` sobre um DataFrame coletado, identifique o campo com texto significativo:

| Fonte | `text_column` recomendada |
|---|---|
| `presidencia` | `descricao` |
| `camara` | `ementa` (fallback: `titulo`) |
| `senado` | `ementa` (fallback: `titulo`) |
| `camara_proposicoes` | `ementa` |
| `senado_processos` | `ementa` |
| `receita` | `ementa` |
| `receita_textos` | `texto_compilado` (fallback: `texto_original`) |
| `camara_discursos` | `transcricao` |
| `senado_discursos_texto` | `texto` |
| `senado_normas` | `ementa` |
| `ipea` | `titulo` (não há abstract) |
| `capes` | `resumo` (fallback: `titulo` + `topicos`) |
| `cfm` | `ementa` |
| `folha` | `resumo` (fallback: `titulo`) |
| `nyt` | `resumo` (em inglês) |
| `saudelegis` | `ementa` |
| `ans` | `descricao` |
| `anvisa` | `descricao` |

## Quando combinar fontes

Pedidos comuns e estratégia:

- **"Legislação federal sobre X"**: rode `presidencia` + `camara` + `senado`, concatene, deduplique por `link`/`titulo`. As três cobrem normas já publicadas.
- **"Como o deputado ou senador X votou, gastou, discursou"**: ache o código em `raspe.camara_deputados()` ou `raspe.senado_senadores()` e leve-o às tabelas de votos, despesas e discursos. Os códigos das duas casas são diferentes: quem foi deputado e senador tem um em cada.
- **"O caminho de uma lei"**: `raspe.senado_processos().raspar(numero_norma=13989, ano_norma=2020)` acha o processo que a gerou; a `identificacao` dele leva à proposição na Câmara, e as votações e vetos saem pelo id.
- **"Projetos de lei sobre X"**: rode `camara_proposicoes` + `senado_processos`. O mesmo projeto aparece nas duas casas com `id` diferente: para cruzar, compare `sigla_tipo`, `numero` e `ano` da Câmara com a `identificacao` do Senado (`PL 696/2020`).
- **"Tudo o que ANS, ANVISA e Ministério da Saúde publicaram sobre X"**: rode `ans` + `anvisa` + `saudelegis`. Cada um retorna ementas próprias.
- **"Como a imprensa cobriu X"**: rode `folha` + `nyt`. Atenção: NYT retorna em inglês, Folha em português — ao usar `dataframeit` para classificar, rode em batches separados ou peça ao LLM que seja língua-agnóstico.
- **Cross-referência legislação <-> notícia**: colete a legislação e, em seguida, use a data de publicação como `data_inicio` em `folha`/`nyt` para ver a cobertura midiática.
