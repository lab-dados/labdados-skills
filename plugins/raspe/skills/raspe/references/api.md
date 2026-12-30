# Referência de API — raspe

`raspe.scraper("<fonte>")` devolve o objeto de um órgão ou fonte, e cada método dele é uma coleta, que recebe os parâmetros por nome e devolve um `pandas.DataFrame`:

```python
import raspe

camara = raspe.scraper("camara")
votos = camara.votos(id_votacao="2265603-43")
```

Nesta skill, `camara.votos()` é o método `votos` de `raspe.scraper("camara")`, e assim nas demais. A versão instalada fica em `raspe.__version__`.

## Coletas

As fontes com busca por termo estão nas duas tabelas abaixo. As tabelas de Dados Abertos da Câmara e do Senado (`camara.votacoes()`, `senado.servidores()` e outras), as de atos da Receita, `carf.inteiro_teor()`, `corteidh.casos()` e as de `bcb` não têm busca por termo: os filtros de cada uma estão na reference da área, e as regras comuns, em `references/dados-abertos.md`.

### Fontes HTTP (não precisam de `[browser]`)

As opções que vão em `raspe.scraper(...)`, comuns a todas, estão em "Opções do objeto", abaixo. Entre estas, só o NYT tem uma própria, `api_key: str | None = None` (na falta dela, vale a variável de ambiente `NYT_API_KEY`).

| Coleta | Parâmetros |
|---|---|
| `presidencia.legislacao()` | `pesquisa: str \| list[str]`, `paginas: range = None` |
| `camara.legislacao()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `tipo_materia: str = ''`, `paginas: range = None` |
| `senado.legislacao()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `tipo_materia: str = ''`, `paginas: range = None` |
| `camara.proposicoes()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `sigla_tipo: str = ''`, `numero: int = None`, `autor: str = ''`, `id_autor: int = None`, `sigla_partido_autor: str = ''`, `sigla_uf_autor: str = ''`, `cod_tema: int = None`, `data_inicio: str = None`, `data_fim: str = None`, `paginas: range = None` |
| `senado.processos()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `sigla_tipo: str = ''`, `numero: int = None`, `autor: str = ''`, `id_autor: int = None`, `sigla_situacao: str = ''`, `tramitando: bool = None`, `sigla_tipo_deliberacao: str = ''`, `casa: str = ''`, `tipo_norma: str = ''`, `numero_norma: int = None`, `ano_norma: int = None`, `data_inicio: str = None`, `data_fim: str = None`, `paginas: range = None` |
| `camara.proposicoes_busca()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `sigla_tipo: str = ''`, `data_inicio: str = None`, `data_fim: str = None`, `paginas: range = None` |
| `ibama.autos()` | em `references/ibama.md` |
| `ipea.publicacoes()` | `pesquisa: str \| list[str]`, `paginas: range = None` |
| `capes.periodicos()` | `pesquisa: str \| list[str]`, `paginas: range = None` |
| `cfm.normas()` | `pesquisa: str \| list[str] = ''`, `uf: str = ''`, `revogada: str = ''`, `numero: str = ''`, `ano: int = None`, `paginas: range = None` |
| `folha.noticias()` | `pesquisa: str \| list[str]`, `site: Literal['todos','online','jornal'] = 'todos'`, `data_inicio: str = None`, `data_fim: str = None`, `paginas: range = None` |
| `receita.normas()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `data_inicio: str = None`, `data_fim: str = None`, `numero: str = ''`, `tipo: str = ''`, `orgao: str = ''`, `apenas_vigentes: bool = False`, `paginas: range = None` |
| `carf.acordaos()` | `pesquisa: str \| list[str] = ''`, `data_inicio: str = None`, `data_fim: str = None`, `processo: str = ''`, `acordao: str = ''`, `secao: str = ''`, `camara: str = ''`, `turma: str = ''`, `relator: str = ''`, `texto_decisao: str = ''`, `ano_sessao: int = None`, `ano_publicacao: int = None`, `mes_publicacao: str = ''`, `data_sessao_inicio: str = None`, `data_sessao_fim: str = None`, `exportacao: bool = False`, `paginas: range = None` |
| `receita.decisoes_drj()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `data_inicio: str = None`, `data_fim: str = None`, `numero: str = ''`, `tipo: str = ''`, `unidade: str = ''`, `assunto: str = ''`, `paginas: range = None` |
| `nyt.noticias()` | `pesquisa: str \| list[str] = ''`, `ano: int = None`, `data_inicio: str = None`, `data_fim: str = None`, `sort: Literal['best','newest','oldest','relevance'] = 'newest'`, `filtro: str = ''`, `paginas: range = None` |

### Fontes Playwright (requerem `raspe[browser]`)

| Coleta | Opção própria de `raspe.scraper(...)` | Parâmetros |
|---|---|---|
| `saudelegis.normas()` | `headless: bool = True`, `max_paginas: int = 50` | `pesquisa: str` |
| `ans.normas()` | `headless: bool = True`, `max_paginas: int = 100` | `pesquisa: str` |
| `anvisa.normas()` | `headless: bool = True`, `max_paginas: int = 100` | `pesquisa: str` |

Essas três fontes não aceitam `paginas`: passá-lo levanta `ValidationError` antes de abrir o navegador. A coleta começa na primeira página e lê todas as que o site informa, até o limite da opção `max_paginas` (padrão: 50 no SaudeLegis, 100 em ANS e ANVISA), que é o único controle de volume. Se a busca tiver mais páginas que o limite, a coleta para nele e um `UserWarning` diz quantas páginas são. Use um valor baixo numa coleta de teste e um maior que o padrão para ir além dele:

```python
anvisa = raspe.scraper("anvisa", max_paginas=3)
df = anvisa.normas(pesquisa="dispositivo médico")
```

O limite vale para o objeto, e não para a chamada: para outro limite, crie outro objeto. Valor que não seja inteiro maior ou igual a 1 levanta `ValidationError` na primeira coleta, antes de abrir o navegador. Se `raspe.scraper()` recusar a opção com `TypeError`, o raspe instalado é anterior a ela: atualize-o.

## Parâmetros comuns

### `paginas: range | None`

Controla quantas páginas baixar, **só nas fontes HTTP com busca por termo** (nas Playwright e nas tabelas de Dados Abertos, levanta `ValidationError`). `range(1, 4)` baixa páginas 1, 2, 3 (1-based). Default `None` = todas as páginas disponíveis até o limite da fonte.

**Sempre passe um range pequeno em buscas novas** para checar o volume antes de expandir.

### Listas em parâmetros de busca

As fontes com busca por termo usam `pesquisa`. Os nomes antigos (`texto` em `cfm` e `nyt`, `assunto` em `saudelegis`, `termo` em `ans` e `anvisa`) ainda são aceitos, com `DeprecationWarning`. Nas fontes HTTP, `pesquisa` aceita `str` ou `list[str]`. Com lista, o scraper roda a raspagem em sequência para cada valor e concatena, adicionando uma coluna `termo_busca` para rastreabilidade. As fontes Playwright (`saudelegis`, `ans`, `anvisa`) recusam lista com `ValidationError`: passe uma string por chamada.

```python
senado = raspe.scraper("senado")
df = senado.legislacao(pesquisa=["educação", "saúde"])
# df['termo_busca'].unique() -> ['educação', 'saúde']
```

Nessas fontes, só `pesquisa` aceita lista. Nas tabelas de Dados Abertos, os ids e alguns códigos aceitam. Lista em outro parâmetro, ou parâmetro desconhecido, levanta `ValidationError`, em todas as fontes.

### Datas

`data_inicio` e `data_fim` aceitam três formatos, normalizados internamente para `YYYY-MM-DD`:

- `"2024-03-15"` (ISO)
- `"15/03/2024"` (brasileiro)
- `"20240315"` (sem separadores)

## O que a coleta devolve

Sempre `pandas.DataFrame`. As colunas variam por fonte: estão na reference da fonte ou, nas tabelas de Dados Abertos, no próprio pacote (`references/dados-abertos.md`). Em qualquer uma, `cfm.normas.raspador.schema_saida.colunas()` as lista sem fazer pedido (sem parênteses depois do nome da coleta).

Nas fontes com busca por termo, o DataFrame sempre termina na coluna `termo_busca`, com o valor de `pesquisa` ou, numa busca com lista, o item de cada linha; as colunas saem na ordem do schema, e uma busca sem resultado devolve DataFrame vazio com essas mesmas colunas. Nas tabelas de Dados Abertos não há `termo_busca`: a coluna do id pedido diz de onde veio cada linha. Só `camara.arquivos()` não tem schema de saída.

## Utilitários exportados

Em `raspe.*`:

| Função | Uso |
|---|---|
| `expand(expressao)` | Recebe uma expressão com `E`, `OU` e parênteses e devolve a lista de buscas equivalentes: `"doença E (rara OU órfã)"` vira `["doença rara", "doença órfã"]`, que serve de `pesquisa`. Palavras seguidas sem operador formam um termo só: `"inteligência artificial E saúde"` vira `["inteligência artificial saúde"]`. O que está entre aspas fica inteiro. Expressão que não se lê até o fim (operador sem termo, parêntese ou aspas sem par) levanta `ValueError`. Versão do raspe instalada antes de 27/12/2026 corta os termos de várias palavras sem avisar: atualize. |
| `remove_duplicates(df)` | Junta as linhas de mesmo `link` e soma os termos em `termo_busca`. Só serve a DataFrame com essas duas colunas; nos demais, use `df.drop_duplicates(subset=...)`. |
| `extract(df, col)` | Baixa a página de cada endereço da coluna `col`, um pedido por linha, e põe o texto em `<col>_content`. O link que falha (erro de conexão ou HTTP, PDF e outros arquivos, `file://`, linha sem link) sai com texto vazio, e um `UserWarning` no fim diz quantos e quais. |
| `check(df)` | Conta quantas vezes cada palavra de `termo_busca` aparece em `link_content` (depois de `extract(df, "link")`), uma coluna por palavra. |
| `validar_data(data_str)` | Normaliza string de data para `YYYY-MM-DD`. |
| `validar_intervalo_datas(inicio, fim)` | Valida e normaliza intervalo. |

## Exceções

Em `raspe.exceptions` (todas também disponíveis em `raspe.*`). O que fazer com cada uma e os avisos de resultado incompleto (`UserWarning`) estão em "Tratamento de erros" na `SKILL.md`.

| Classe | Quando sobe | Atributos |
|---|---|---|
| `ScraperError` | Base de todas. Sozinha: resposta inicial que não é página de resultados (manutenção, acesso recusado, verificação anti-robô, layout novo); nenhuma página baixada rendeu linhas (a mensagem traz o erro de cada página, e o primeiro fica em `__cause__`; página em que nenhum item pôde ser lido conta como sem linhas, com esse erro); nas fontes Playwright, página da contagem que não abre | — |
| `APIKeyError` | NYT sem API key (já em `raspe.scraper("nyt")`) ou com key inválida (401) | — |
| `RateLimitError` | 429 persistente após `max_retries`, em qualquer página | `retry_after: int \| None` (o `Retry-After` do servidor, em segundos) |
| `CaptchaError` | O portal pediu captcha, que o raspe não resolve (hoje, só em `receita.decisoes_drj`). Não herda de `RateLimitError`, porque esperar não adianta | — |
| `APIError` | 5xx persistente após `max_retries`, em qualquer página; em algumas coletas (`nyt.noticias`, `carf.acordaos`, `receita.decisoes_drj`), também outro 4xx na página 1 ou resposta que não é a esperada | `status_code: int`, `response_text: str` (truncado em 500 chars) |
| `ValidationError` | Parâmetro inválido ou desconhecido (data mal formatada, valor fora de enum, `pesquisa` vazia onde é obrigatória), antes de qualquer requisição; em algumas fontes, o nome que um filtro recebe é conferido no portal, depois de um pedido | — |
| `BrowserError` | Falha em Playwright (elemento não encontrado, timeout, bypass de Cloudflare) | — |
| `DriverNotInstalledError` | Fonte Playwright sem o extra `[browser]`, na coleta, e não ao criar o objeto; subclasse de `BrowserError` | — |

Fora da hierarquia, sobem os erros do `requests` descritos em "Retry automático". `SeleniumError` existe como alias de `BrowserError` para retrocompatibilidade com código antigo. Não use em código novo.

## Retry automático

Nas fontes HTTP, toda requisição, da página 1 (que também dá a contagem de páginas) às seguintes, passa por `_request_with_retry`, com até `max_retries=3` tentativas:

- **429 (rate limit)**: espera o header `Retry-After`, limitado a `max_retry_after=300` segundos, ou `2^tentativa` segundos sem ele. Esgotadas as tentativas, `RateLimitError`.
- **5xx (erro de servidor)**: espera `2^tentativa` segundos. Esgotadas as tentativas, `APIError`.
- **Falha de conexão** (inclusive `ConnectTimeout` e resposta cortada no meio): mesmo esquema. Esgotadas as tentativas, sobe o `requests.ConnectionError`.
- **`ReadTimeout`** (o servidor recebeu o pedido e não respondeu dentro de `timeout`): sobe na hora, sem nova tentativa.
- **Outro 4xx**: sem nova tentativa; sobe como `requests.HTTPError` (na página 1, no NYT, como `APIKeyError` ou `APIError`, e em `carf.acordaos` e `receita.decisoes_drj`, como `APIError`).

Qualquer um desses erros interrompe a coleta e sobe para quem a chamou: nenhuma página é pulada. Numa busca com lista, interrompe só a coleta daquele valor, que fica de fora com `UserWarning`.

## Opções do objeto

Vão em `raspe.scraper("<fonte>", ...)` e valem para todas as coletas do objeto. O nome da fonte vale em qualquer caixa e pode vir de uma variável. São `ans`, `anvisa`, `bcb`, `camara`, `capes`, `carf`, `cfm`, `corteidh`, `folha`, `ibama`, `ipea`, `nyt`, `presidencia`, `receita`, `saudelegis` e `senado`; outro nome levanta `ValueError`, e opção que a fonte não tem, `TypeError`.

| Opção | Padrão | O que faz |
|---|---|---|
| `debug` | `True` | Mostra cada passo e guarda em disco as respostas baixadas; `debug=False` as apaga |
| `download_path` | pasta temporária | Onde ficam as respostas baixadas. Não vale em `corteidh`, que usa `cache_path` |
| `sleep_time` | 1 (0,5 nas tabelas de Dados Abertos; 12 no NYT, por causa do rate limit; 2 em `corteidh`) | Intervalo mínimo, em segundos, entre dois pedidos da mesma coleta. Aumentar é seguro; reduzir causa bloqueio |
| `timeout` | `(10, 30)`; nas coletas de resposta lenta (`cfm.normas`, `carf.acordaos`, os textos da Receita, as contratações do Senado, as de `bcb`), `(10, 120)` | `(connect, read)`, em segundos |
| `max_retries` | 3 | Máximo de tentativas de cada pedido |
| `headless` | `True` | Só em `ans`, `anvisa` e `saudelegis`: `False` mostra o navegador |
| `max_paginas` | 100 em `ans` e `anvisa`, 50 em `saudelegis` | Só nessas três: máximo de páginas de resultado por busca |
| `api_key` | variável `NYT_API_KEY` | Só no `nyt` |
| `cache_path` | `~/.cache/raspe/corteidh` | Só em `corteidh`: pasta do cache das listas e dos PDFs, que `debug=False` não apaga |

`sleep_time`, `timeout` e `max_retries` não têm efeito nas três fontes com navegador. Não os mude sem motivo claro (ex.: rede muito lenta justifica `timeout=(30, 120)`), e passe-os ao criar o objeto: `camara.timeout = (30, 120)` depois não dá erro nem muda nada.

```python
import raspe

receita = raspe.scraper("receita", timeout=(10, 600), debug=False)
```

A espera máxima que o `Retry-After` de um 429 pode pedir, `max_retry_after`, é de 300 segundos e não é opção.

## Código da API antiga

Até 30/12/2026, cada fonte era uma função de `raspe`, seguida de `.raspar(...)`. Essas funções saíram sem período de aviso: a chamada antiga levanta `AttributeError`. Para trocar, crie o objeto do órgão e chame o método, com os mesmos parâmetros; o que ia no construtor vai em `raspe.scraper(...)`. O nome antigo vira o novo com o primeiro `_` trocado por ponto (`senado_vetos` é `senado.vetos()`), menos nestes:

| Nome antigo | Coleta |
|---|---|
| `presidencia` | `presidencia.legislacao()` |
| `camara` | `camara.legislacao()` |
| `senado` | `senado.legislacao()` |
| `camara_despesas` | `camara.deputados_despesas()` |
| `receita` | `receita.normas()` |
| `receita_textos` | `receita.normas_textos()` |
| `receita_relacoes` | `receita.normas_relacoes()` |
| `drj` | `receita.decisoes_drj()` |
| `carf` | `carf.acordaos()` |
| `ipea` | `ipea.publicacoes()` |
| `capes` | `capes.periodicos()` |
| `cfm`, `ans`, `anvisa`, `saudelegis` | `cfm.normas()`, `ans.normas()`, `anvisa.normas()`, `saudelegis.normas()` |
| `folha`, `nyt` | `folha.noticias()`, `nyt.noticias()` |

## Exemplo mínimo

```python
import raspe

presidencia = raspe.scraper("presidencia")
senado = raspe.scraper("senado")
folha = raspe.scraper("folha")

# Busca simples
df = presidencia.legislacao(pesquisa="meio ambiente", paginas=range(1, 3))
print(df.shape, df.columns.tolist())

# Múltiplos termos
df = senado.legislacao(pesquisa=["educação", "saúde"], ano=2024)

# Com datas
df = folha.noticias(
    pesquisa="reforma tributária",
    site="online",
    data_inicio="2024-01-01",
    data_fim="2024-06-30",
    paginas=range(1, 5),
)
```
