# Agregadores — Datajud, JusBR, ComunicaCNJ, PDPJ, Falcao, CNJ

Fontes nacionais que cobrem multiplos tribunais a partir de um unico endpoint. Cada uma resolve um problema diferente — escolha pela tabela abaixo. Para a mesma busca no portal proprio de varios tribunais, ver `varios-tribunais.md` `[unreleased]`.

## Quando usar cada agregador

| Agregador | Quando usar | Autenticacao | Status |
|---|---|---|---|
| **Datajud** | Listar/contar processos em qualquer tribunal (estaduais, federais, superiores, trabalho, eleitoral) por sigla ou por numero CNJ. Metadados sem texto. | Nenhuma (API key publica embutida) | Estavel desde v0.1.x |
| **JusBR** | Consultar processo por CNJ em **qualquer tribunal** e **baixar texto das pecas** (`download_documents`). Para texto integral em processos da Justica Estadual ou Federal. | Obrigatoria (JWT do SSO do PJe) | Estavel desde v0.1.x |
| **ComunicaCNJ** | Coletar **comunicacoes processuais** publicadas pelos tribunais no PJe (DJe digital, intimacoes publicas). Util para acompanhar publicacoes em determinado tema sem percorrer Diarios Oficiais. | Nenhuma | `[v0.3.0+]` |
| **PDPJ** | Consulta unificada via API DATALAKE do PDPJ (mesmo SSO do PJe). Substitui parcialmente JusBR e oferece endpoints granulares: existe, cpopg, documentos, movimentos, partes, pesquisa, contar, download_documents. | Obrigatoria (JWT do SSO do PJe) | `[v0.4.0+]` |
| **Falcao** | Jurisprudencia Nacional da Justica do Trabalho (CSJT): acordaos, sentencas, decisoes monocraticas, precedentes e recursos de revista do TST e dos 24 TRTs numa so busca (`listar_decisoes`). | Nenhuma | `[v0.5.0+]` |
| **CNJ** | Base do **Justica em Numeros** (indicadores por tribunal e ano, desde 2009: casos novos, magistrados, despesa) e **atos normativos** do CNJ. Nao traz processo nem decisao: serve de denominador e de fonte normativa. | Nenhuma | `[unreleased]` |

Comparativo de capacidade:

| Capacidade | Datajud | JusBR | ComunicaCNJ | PDPJ |
|---|:---:|:---:|:---:|:---:|
| Metadados de processo (cpopg) | parcial (sem texto) | sim | nao | sim |
| Texto integral de pecas | nao | sim | nao | sim |
| Consultar por nome de parte / OAB | nao | nao | nao | sim (`pesquisa`) |
| Comunicacoes/intimacoes publicas | nao | nao | sim | nao |
| Filtro por tipo de movimentacao | sim (`tipos_movimentacao`) | nao | nao | nao |
| Consultar varios tribunais numa chamada | sim, pelos numeros CNJ (um indice por tribunal); por filtro, um tribunal | sim, pelos numeros CNJ | sim | sim |
| Auth | nenhuma | JWT do SSO do PJe | nenhuma | JWT do SSO do PJe |

## Metodos por agregador

<!-- cobertura-juscraper:agregadores:inicio (gerado por scripts/cobertura_juscraper.py; nao editar a mao) -->

| Agregador | Metodos |
|---|---|
| **CNJ** | `detalhar_atos`, `listar_atos`, `listar_indicadores`, `listar_justica_em_numeros` |
| **ComunicaCNJ** | `listar_comunicacoes` |
| **Datajud** | `contar_processos`, `listar_processos` |
| **Falcao** | `contar_por_tribunal`, `listar_decisoes` |
| **JusBR** | `cpopg`, `download_documents` |
| **PDPJ** | `cpopg`, `contar`, `documentos`, `download_documents`, `existe`, `movimentos`, `partes`, `pesquisa` |

<!-- cobertura-juscraper:agregadores:fim -->

Gerado do codigo da `main` do juscraper; a versao em que cada recurso entrou esta na coluna Status acima e nas secoes abaixo.

## Datajud — API publica do CNJ

API centralizada baseada em Elasticsearch. Cobre 40+ tribunais.

**Tribunais mapeados:**
- **Estaduais:** TJAC, TJAL, TJAM, TJAP, TJBA, TJCE, TJDFT, TJES, TJGO, TJMA, TJMG, TJMS, TJMT, TJPA, TJPB, TJPE, TJPI, TJPR, TJRJ, TJRN, TJRO, TJRR, TJRS, TJSC, TJSE, TJSP, TJTO
- **Federais:** TRF1, TRF2, TRF3, TRF4, TRF5, TRF6
- **Superiores:** STF, STJ, TST, TSE. Para jurisprudencia do STF (ementas, texto de decisoes, facetas), use o scraper proprio `jus.scraper('stf')` `[v0.4.0+]`, documentado em `references/tribunais.md` §STF; o alias do Datajud so traz metadados de processos.
- **Trabalho:** TRT1 a TRT24
- **Eleitoral:** TRE-AC a TRE-TO (27 tribunais). Na 0.7.0, o TRE-DF vai a um indice que nao existe (404); corrigido na `main` `[unreleased]`
- **Militar:** STM, TJMMG, TJMRS, TJMSP. Para acordaos do STM, use o scraper proprio `jus.scraper('stm')` `[v0.6.0+]` (`references/tribunais.md` §STM).

**Deteccao automatica de tribunal**: quando `numero_processo` e fornecido sem `tribunal`, o Datajud extrai o tribunal dos digitos `J.TT` do proprio CNJ. A lista pode cruzar tribunais. O numero da Justica Federal de Minas anterior ao TRF6 (`4.01.38xx`) vai so ao indice do TRF1 na 0.7.0, que nao tem todos; na `main` `[unreleased]`, vai aos dois. Na 0.7.0, repita com `tribunal='TRF6'`.

### Construtor

```python
datajud = jus.scraper('datajud',
    api_key=None,        # None = usa chave publica embutida
    verbose=1,           # 0 = silencioso
    download_path=None,  # nao usado: o Datajud nao grava arquivo
    sleep_time=0.5,
    politica=None        # [v0.5.0+] timeout e novas tentativas; ver Gotchas
)
```

`[unreleased]` Na `main`, `verbose` so existe no Falcao, e `download_path` nao existe no Datajud, no JusBR nem no PDPJ. Vale para os construtores de todos os agregadores abaixo: deixe os dois de fora quando nao precisar deles.

### `listar_processos`

```python
df = datajud.listar_processos(
    # Identificacao
    numero_processo=None,         # str ou list[str] — CNJ(s)
    tribunal=None,                # sigla (ex: 'TJSP', 'TRF1', 'STJ')

    # Filtros temporais (mutuamente exclusivos entre si)
    ano_ajuizamento=None,         # int (ex: 2023)
    data_ajuizamento_inicio=None, # 'YYYY-MM-DD'   [v0.3.0+]
    data_ajuizamento_fim=None,    # 'YYYY-MM-DD'   [v0.3.0+]

    # Filtros de conteudo
    classe=None,                  # codigo CNJ da classe
    assunto=None,                 # list[int|str] — codigos TPU (`assuntos` saiu na 0.7.0)
    tipos_movimentacao=None,      # list[str] — nomes amigaveis [v0.3.0+]:
                                  #   'decisao', 'sentenca', 'julgamento', 'tutela', 'transito_julgado'
    movimentos_codigo=None,       # list[int|str] — codigos TPU diretos [v0.3.0+]
    orgao_julgador=None,          # match em orgaoJulgador.nome [v0.3.0+]

    # Escape-hatch (mutuamente exclusivo com filtros amigaveis acima)
    query=None,                   # dict — query Elasticsearch literal [v0.3.0+]
                                  # exige tribunal explicito

    # Resposta
    mostrar_movs=False,           # incluir movimentos no _source
    paginas=None,                 # 1-based, range/list/int/None
    tamanho_pagina=5000,          # 10 a 10000
    retomada=None                 # pasta para continuar uma coleta interrompida [v0.7.0+]
)
```

**Requer:** `tribunal` OU `numero_processo` (pelo menos um). Faltar os dois, ou passar sigla nao mapeada, levanta `ValidationError` (subclasse de `ValueError`) antes de qualquer pedido.

**Filtros expandidos `[v0.3.0+]`:**

```python
# Range de data ajuizamento + categoria de movimentacao
df = datajud.listar_processos(
    tribunal='TRF1',
    data_ajuizamento_inicio='2024-01-01',
    data_ajuizamento_fim='2024-03-31',
    tipos_movimentacao=['decisao', 'sentenca'],
    paginas=range(1, 3)
)

# Escape-hatch: query Elasticsearch arbitraria
df = datajud.listar_processos(
    tribunal='TRF1',
    query={
        'bool': {
            'must_not': [{'exists': {'field': 'orgaoJulgador.nome'}}],
            'should': [{'match': {'classe.nome': 'tutela'}}],
            'minimum_should_match': 1
        }
    },
    paginas=1
)
```

**Retorna:** `pd.DataFrame` com uma linha por processo. Colunas tipicas (camelCase do CNJ): `classe`, `numeroProcesso`, `sistema`, `formato`, `tribunal`, `dataHoraUltimaAtualizacao`, `grau`, `dataAjuizamento`, `movimentos` (se `mostrar_movs=True`), `id`, `nivelSigilo`, `orgaoJulgador`, `assuntos`.

`[unreleased]`: `numeroProcesso` (20 digitos) passa a `processo` (com a mascara), e os dicionarios `classe` e `orgaoJulgador` saem abertos em `classe`, `classe_codigo`, `orgao_julgador`, `orgao_julgador_codigo` e `orgao_julgador_codigo_municipio_ibge`. `assuntos` continua a lista da API, que nao diz qual e o assunto principal.

**Categorias de `tipos_movimentacao`:** na 0.7.0, `julgamento` traz tambem processo so baixado, e `decisao`, processo que so tem despacho. Na `main` `[unreleased]`, foram refeitas pela tabela de movimentos do CNJ, e o mesmo filtro traz outros processos: anote a versao usada. Na 0.7.0, prefira `movimentos_codigo` quando a categoria for variavel da pesquisa.

### Movimentos e resultado do julgamento `[unreleased]`

As duas leem a tabela de `listar_processos(mostrar_movs=True)`, sem pedido novo:

```python
processos = datajud.listar_processos(
    tribunal='TJES', tipos_movimentacao=['sentenca'], mostrar_movs=True, paginas=1
)
movimentos = datajud.tabela_movimentos(processos)    # uma linha por movimento
resultados = datajud.tabela_resultados(processos)    # uma linha por registro
```

- `tabela_movimentos`: `processo`, `tribunal`, `grau`, `id`, `data`, `data_hora`, `codigo`, `movimento`, `complementos`, `orgao_julgador`, `agente` (`Magistrado` ou `Serventuario`, com acento na tabela) e `ramo`. O agente e o da tabela do CNJ, nao a pessoa que praticou o ato: a juntada de peticao sai como serventuario.
- `tabela_resultados`: `resultado` (`procedente`, `improcedente`, `acordo`, `sem_resolucao_do_merito`, `provido`, `nao_provido`...), `codigo`, `movimento`, `data` e `demais_resultados`. Vale o primeiro julgamento; os outros ficam em `demais_resultados`. E o registro do tribunal, nao a leitura da decisao. `resultado` vazio nao quer dizer improcedente nem pendente: o Datajud pode nao ter o movimento.
- A tabela que volta de um CSV, com `movimentos` em texto, levanta `TypeError`: guarde em parquet ou pickle.

### `contar_processos` `[v0.3.0+]`

Conta processos sem baixar nenhum documento (mais leve que `listar_processos`). Aceita o mesmo conjunto de filtros (exceto `paginas`/`tamanho_pagina`/`mostrar_movs`).

```python
df_count = datajud.contar_processos(tribunal='TJSP', ano_ajuizamento=2023, classe='436')
#   tribunal             alias  count relation error
# 0     TJSP  api_publica_tjsp  12345       eq   None
```

Retorna uma linha por tribunal: `tribunal`, `alias` (indice ES), `count`, `relation` (`"eq"` exato ou `"gte"` truncado), `error`. O tribunal cuja contagem falhou sai com `count` vazio (`<NA>`) e o motivo em `error`, no vocabulario de `motivo_falha`: confira antes de somar. Util para checagem de viabilidade antes de uma raspagem grande.

### Gotchas

- **Tamanho de pagina:** default de `5000`, entre 10 e 10000. Em caso de `HTTP 504`/`Timeout`, o client refaz com `size // 4` automaticamente (1 retry com `UserWarning`); valores proximos de 10000 sao instaveis. Por isso `paginas=None` num tribunal grande pode demorar.
- **Conte antes de coletar.** Sem `paginas`, vem tudo: o TJSP sem filtro tem dezenas de milhoes de processos. Na `main` `[unreleased]`, um `UserWarning` avisa quando a coleta passa de 100 pedidos num tribunal.
- **`paginas=1` nao e amostra.** Os processos vem na ordem do identificador interno (tribunal, classe, grau): a primeira pagina tende a ter uma classe so. Para amostrar, colete tudo e sorteie.
- **Alias plural `assuntos`** saiu na 0.7.0 (`TypeError`): use `assunto`. `assunto` aceita `int | str | list[int|str]`; `movimentos_codigo` aceita `int | str | list[int|str]`.
- **CNJ com whitespace ou separadores** (vindos de CSV/Excel) sao limpos automaticamente antes do envio. O numero solto invalido levanta `ValidationError`.
- **Numero que o Datajud nao tem** some do resultado: a base nao tem todos os processos. Na 0.7.0, compare a lista pedida com a que voltou; na `main` `[unreleased]`, um `NumerosNaoEncontradosWarning` diz quais faltaram.
- **Paginacao por cursor:** `paginas=range(3, 6)` devolve as paginas 3 a 5 e `paginas=[3, 5]`, so a 3 e a 5, mas o scraper pede da pagina 1 ate a maior, porque o cursor `search_after` so avanca. `paginas=[]`, `0`, negativos e `range` descendente levantam `ValueError` antes de qualquer requisicao.
- **Timeout e novas tentativas:** o perfil e `jus.scraper('datajud').perfis_http['busca']` (60 s, 3 tentativas em 429, 502 e 503), ajustavel com `politica={'busca': {'timeout': 180, 'max_retries': 5}}`. Aceita `timeout` (segundos ou o par `(conexao, leitura)`), `max_retries`, `base_backoff`, `max_backoff` e `max_retry_after`; os outros campos e `timeout=None` levantam `ValueError`. Consulta grande, como um ano inteiro de um assunto num TRF, pode passar de 60 s ja na pagina 1.
- **Falha no meio levanta `ColetaParcialError`** `[v0.7.0+]`, e nao mais `UserWarning` com a tabela curta. O que veio esta em `erro.resultado`, e a causa, em `causa_original(erro)` (`juscraper.core.exceptions`). Com `retomada='pasta'`, repita a mesma chamada para continuar. Ver `api.md`.
- **401 = chave publica trocada.** O CNJ troca a chave de tempos em tempos (em 09/12/2026, por exemplo). A coleta para com `CredencialRecusadaError` (subclasse de `requests.HTTPError`), e a nota do erro diz onde esta a chave vigente: atualize o juscraper ou passe-a em `jus.scraper('datajud', api_key='...')`.
- **`orgao_julgador` e buscado como expressao** `[v0.7.0+]`. Ate a 0.6.0, casava qualquer palavra do nome, e a contagem saia muito maior: refaca a que veio de versao antiga.
- **`data_inicio`/`data_fim` NAO sao aceitos** no Datajud — esses nomes valem para a data do julgamento nos scrapers de jurisprudencia, e o Datajud filtra por **ajuizamento**, nao julgamento. Use `data_ajuizamento_inicio`/`_fim`. Quem usar o nome generico recebe `TypeError` direto.

---

## JusBR — Plataforma Digital do Poder Judiciario (PDPJ Legacy)

Portal unificado mantido pelo CNJ. Consulta processos de **qualquer tribunal** e permite **baixar o texto dos documentos/pecas**. Autenticacao, falhas por linha e politica HTTP sao as mesmas do PDPJ: ver §"JusBR e PDPJ" abaixo.

### Construtor

```python
jusbr = jus.scraper('jusbr',
    verbose=0,
    download_path=None,
    sleep_time=0.5,
    token=None,          # JWT; ver §"JusBR e PDPJ"
    politica=None        # [v0.5.0+]; ver §"JusBR e PDPJ"
)
```

O `auth_firefox()` e o extra `firefox` sairam na 0.7.0: use `auth_govbr()` ou `auth(token)`.

### `cpopg`

```python
df = jusbr.cpopg(id_cnj='3005317-12.2025.8.06.0000')   # str ou list[str]; aceita retomada= [v0.7.0+]
```

**Retorna:** `pd.DataFrame` com coluna canonica `processo` (tambem nas linhas de fallback `[v0.4.0+]`), alem de `numeroProcesso`, `idCodexTribunal`, `detalhes` (dict com metadados completos), `status_consulta` e `motivo_falha` `[v0.5.0+]`. Em linhas de fallback, `processo_pesquisado` pode aparecer como sinonimo historico, mas codigo novo deve usar `processo`. CNJ que a listagem nao acha sai com `status_consulta="Nao encontrado na lista inicial"`. Na 0.7.0, o `motivo_falha` dele e `None`, o mesmo do processo lido: separe os dois por `status_consulta`. Na `main` `[unreleased]`, sai `nao_encontrado`, e `processo` ganha a mascara do CNJ.

### `download_documents`

```python
df_docs = jusbr.download_documents(
    base_df=resultado_cpopg,     # DataFrame retornado por cpopg()
    max_docs_per_process=None,   # int ou None (todos)
    retomada='jusbr_docs'        # opcional [v0.7.0+]
)
```

**Retorna:** `pd.DataFrame` onde cada linha e um documento, com colunas `numero_processo`, `idDocumento`, `descricao`, `nome`, `tipo`, `dataHoraJuntada`, `nivelSigilo`, `hrefTexto`, `hrefBinario`, `texto` (conteudo extraido), `_raw_text_api`, `_raw_binary_api` e `motivo_falha` `[v0.5.0+]`. O downloader e tolerante a disponibilidade parcial: baixa o que existir quando ha so texto ou so binario; quando ambos os links faltam, pula o documento. `[v0.5.0+]`: documento sem arquivo no metadado nao gera requisicao (conteudo `None`, `motivo_falha` `None`), e texto so com espacos sai `texto=None`.

Diferencas da `main` `[unreleased]`:

- Vem os documentos de **todas as tramitacoes**, com a coluna nova `grau` (`G1`, `G2`). Na 0.7.0, vem so os da tramitacao atual, em geral a do 2o grau, sem aviso: para as pecas do 1o grau, use a `main` ou o PDPJ.
- O arquivo original (`_raw_binary_api`, em geral o PDF) so e baixado com `with_binary=True`; na 0.7.0, texto e binario sao sempre baixados.
- `numero_processo` passa a `processo`.
- O documento que a API diz nao existir sai com `motivo_falha` `nao_encontrado`, e nao `http_404`.

Contrato `[v0.4.0+]`:

- `base_df` que nao seja `pd.DataFrame` e `max_docs_per_process` negativo levantam `ValidationError` (subclasse de `ValueError`) antes de qualquer chamada de rede; kwarg desconhecido vira `TypeError`. `max_docs_per_process=0` nao baixa nada.
- O limite vale para o processo inteiro (`numeroProcesso`), mesmo quando o processo aparece em mais de uma linha de `base_df`.
- Quando `dadosBasicos.documentos` ou `documentos` vem malformado, o downloader tenta a proxima fonte de metadados em vez de pular o processo. Metadados externos nao sobrescrevem `numero_processo`, `texto` nem as colunas brutas calculadas pelo scraper (jtrecenti/juscraper#312).

### Workflow completo

```python
jusbr = jus.scraper('jusbr')
jusbr.auth(token='...')        # se PDPJ_JWT ou o cache nao autenticaram

# 1. Buscar metadados do processo
resultado = jusbr.cpopg('3005317-12.2025.8.06.0000')

# 2. Baixar documentos desse processo
docs = jusbr.download_documents(resultado)
print(docs[['numero_processo', 'descricao', 'texto']].head())
```

### Gotchas

- **Falha de requisicao**: ver `motivo_falha` em §"JusBR e PDPJ".
- **Listar por nome de parte / OAB:** nao e suportado pelo JusBR. Para isso, use o **PDPJ** abaixo.

---

## JusBR e PDPJ — autenticacao, falhas por linha e politica HTTP

### Autenticacao (obrigatoria, o mesmo token nos dois)

JusBR e PDPJ usam o mesmo token: o JWT do SSO do PJe, obtido com login gov.br no portal de servicos do PDPJ. Sem token, a primeira consulta levanta `RuntimeError("Autenticacao necessaria...")`. Caminhos, do mais facil ao manual:

1. **Ja autenticado ao construir** `[v0.5.0+]`: sem `token=`, o construtor carrega a credencial da variavel `PDPJ_JWT` (o JusBR aceita tambem `JUSBR_JWT`) e depois do cache gravado por um `auth_govbr()` anterior (`$XDG_CONFIG_HOME/juscraper/pdpj_token.json`, default `~/.config/...`), ignorando com aviso a que estiver vencida. O cache vale para os dois scrapers.
2. **`auth_govbr()`** `[v0.5.0+]`, na maquina do usuario: abre o Chrome, Chromium ou Edge instalado para o login gov.br e captura o token, que grava no cache (`salvar=False` desliga) e renova sozinho quando ha refresh token. Na 0.7.0, exige `pip install 'juscraper[navegador]'` (o extra `govbr` saiu; sem ele, `ExtraAusenteError`, que e um `ImportError`); na `main` `[unreleased]`, extra nenhum. Precisa de navegador com janela: nao roda no Colab nem em CI. `navegador=` aponta o executavel quando ele nao e achado; demais parametros em `help(jus.scraper('pdpj').auth_govbr)`.
3. **`auth(token)`** com um JWT copiado do portal logado (DevTools > Network > header `Authorization: Bearer <token>`), ou `token=` no construtor. Token malformado ou vencido levanta `ValueError` (`"Token JWT expirado."`), nos dois; token sem `exp` continua aceito. Um `auth()` que falha mantem o token anterior.

Se a renovacao pelo SSO falhar, a requisicao levanta uma subclasse de `RuntimeError` e a coleta para: `RenovacaoPdpjError` (recusa: peca novo `auth_govbr()`) ou `SsoPdpjIndisponivelError` (a chamada seguinte tenta renovar de novo).

### Falhas por linha: `motivo_falha` `[v0.5.0+]`

Nos metodos com uma linha por item (JusBR: `cpopg` e `download_documents`; PDPJ: `cpopg`, `documentos`, `movimentos`, `partes`, `existe` com lista e `download_documents`), a requisicao que falha nao derruba a chamada: a linha sai com o conteudo `None` e a coluna `motivo_falha` diz por que, em vocabulario fechado:

| `motivo_falha` | Significado |
|---|---|
| `None` | Deu certo |
| `http_<status>` | Status HTTP de erro sem retry (ex.: `http_404`, `http_403`). No JusBR, o 403 na listagem aparece com processo ausente do data lake e tambem com acesso negado: para separar, cruze com o PDPJ, que marca o ausente com `nao_encontrado` |
| `retry_esgotado_<status>` | O servidor respondeu com status retentavel ate o fim das tentativas |
| `timeout` | Leitura lenta: o `timeout` do perfil pode estar curto (ver `politica=`) |
| `conexao` | Host inalcancavel (inclui timeout de conexao) |
| `json_invalido` | Resposta 200 com corpo que nao e o JSON esperado |
| `nao_encontrado` | Processo ausente do data lake. Na 0.7.0, so no PDPJ (`status_consulta="Nao encontrado"` fica para a resposta 200 com lista vazia); na `main` `[unreleased]`, nos dois |
| `entrada_invalida` | O item da lista nao e um numero CNJ de 20 digitos: sai sem pedido |
| `resposta_inesperada` | A resposta nao pode ser lida, ou erro sem motivo proprio; a causa fica no log |
| `bloqueio_anti_bot` | O portal bloqueou. Encerra o lote: os itens seguintes saem com o mesmo motivo, sem pedido |
| `erro_de_gravacao` | Disco ou pasta de `retomada`. Tambem encerra o lote |

A lista completa esta em `juscraper.core.failures.MOTIVOS_FALHA`.

- Um unico `UserWarning` ao fim da chamada conta as falhas e cita algumas. Para refazer so o que falhou: `df[df['motivo_falha'].notna()]`.
- O **401** (token ausente, vencido ou invalido) nao vira linha: propaga `CredencialRecusadaError` (subclasse de `requests.HTTPError`) e interrompe o lote, com as falhas anteriores numa nota do erro (`__notes__`).
- Com `retomada='pasta'` `[v0.7.0+]`, repetir a chamada pede so o que falta, inclusive o que falhou por motivo passageiro.
- No `cpopg`, a linha de falha sai com `status_consulta="Falha na consulta"`.
- No `download_documents` com texto e binario, `motivo_falha` traz o motivo do texto quando o texto falhou, senao o do binario.

### Politica HTTP: `politica=` `[v0.5.0+]`

O construtor dos dois aceita `politica=`, que ajusta campo a campo os perfis `"listagem"` (lista de processos e detalhes) e `"documento"` (texto e binario). O que nao for passado fica com o default do scraper. Perfil ou campo desconhecido levanta `ValueError`.

```python
pdpj = jus.scraper('pdpj', politica={'documento': {'timeout': 120, 'max_retries': 3}})
```

Campos (os de `juscraper.core.http.RequestPolicy`): `timeout` (segundos ou `(conexao, leitura)`), `max_retries` (tentativas, inclusive a primeira), `base_backoff`, `max_backoff`, `max_retry_after`, `retryable_statuses`, `retry_on_timeout`, `retry_on_connection_error`. Os defaults de cada perfil estao em `jus.scraper('pdpj').perfis_http` (ou `'jusbr'`): na 0.7.0, 6 tentativas, 30 s na listagem e 60 s no documento no PDPJ; 3 tentativas, 15 s e 30 s no JusBR. O 403 fica fora do retry de proposito: a API o usa para negar um documento isolado, como um sigiloso. Muitos `motivo_falha="timeout"` pedem um `timeout` maior no perfil correspondente.

---

## ComunicaCNJ — Comunicacoes processuais publicas `[v0.3.0+]`

API publica do CNJ para acessar **comunicacoes processuais** publicadas via PJe (intimacoes, DJe digital). Util para acompanhar publicacoes em um tema sem percorrer Diarios Oficiais.

**Endpoint:** `https://comunicaapi.pje.jus.br/api/v1/comunicacao`

### Construtor

```python
comunica = jus.scraper('comunica_cnj',   # nota: underline, nao hifen; 'cnj' e outro scraper [unreleased]
    verbose=1,                       # 0 = silencioso
    sleep_time=0.5
)
```

Construtor **nao aceita** `download_path` (a API e leve, sem arquivos intermediarios).

### `listar_comunicacoes`

```python
df = comunica.listar_comunicacoes(
    pesquisa='resolucao',                          # pesquisa, numero_processo ou os dois
    numero_processo=None,                          # CNJ, so os digitos vao a API [v0.5.0+]
    paginas=range(1, 4),                           # 1-based; None = todas
    data_disponibilizacao_inicio='2024-01-01',     # 'YYYY-MM-DD' ou 'DD/MM/YYYY'
    data_disponibilizacao_fim='2024-01-31',
    itens_por_pagina=100,                          # 5 a 100; default 100 (na main [unreleased], 5 a 1000, default 1000)
    auto_chunk=True,                               # divide por data acima de 10.000 [v0.6.0+]
    retomada=None                                  # pasta para continuar uma coleta interrompida [v0.7.0+]
)
```

**Por que os nomes sao `data_disponibilizacao_*` e nao `data_inicio/fim`:** o ComunicaCNJ filtra por **data de disponibilizacao** no Diario Eletronico, nao por data de julgamento. O alias generico `data_inicio`/`data_fim` no projeto mapeia para `data_julgamento_*` em scrapers de jurisprudencia — usar o nome canonico explicito evita ambiguidade.

**Retorna:** `pd.DataFrame` com uma linha por comunicacao. Colunas refletem o JSON `items` da API (`numero_processo`, `siglaTribunal`, `texto`, `link`, etc.). `[unreleased]`: `numero_processo` passa a `processo` (com a mascara), `nomeClasse` a `classe` e `nomeOrgao` a `orgao_julgador`.

### Gotchas

- **Datas em dois formatos** (ISO e BR) sao aceitas e convertidas para ISO antes do schema. Intervalo invalido (fim antes de inicio) levanta `ValueError`.
- **`pesquisa` ou `numero_processo`.** O termo livre nao acha as comunicacoes de um processo pelo numero: use `numero_processo` `[v0.5.0+]`. Sem nenhum dos dois, `ValidationError` (subclasse de `ValueError`) antes da requisicao.
- **Teto de 10.000 por busca.** Com `paginas=None` e `auto_chunk=True` (o padrao), a busca maior e dividida por data de disponibilizacao `[v0.6.0+]`; passe as datas. O dia que sozinho passa do teto sai incompleto, com `UserWarning`. Na `main` `[unreleased]`, `sigla_tribunal='TRT2'` restringe a um tribunal e ajuda nesses dias; na 0.7.0, use um termo mais especifico.
- **Falhas:** 429/5xx persistente levanta `RetryExhaustedError` quando nada veio ainda e `ColetaParcialError` `[v0.7.0+]`, com o que veio em `.resultado`, quando a falha e no meio da coleta. `pesquisa` ausente ou intervalo invalido continuam erros de input.

---

## PDPJ — DATALAKE Processos `[v0.4.0+]`

Agregador para a API DATALAKE - Processos do PDPJ (`https://api-processo-integracao.data-lake.pdpj.jus.br/processo-api/api/v1`). Sucessor parcial do JusBR, com o mesmo token (JWT do SSO do PJe): autenticacao, `motivo_falha` e `politica=` em §"JusBR e PDPJ" acima. Oferece endpoints granulares e suporte a busca por nome de parte / OAB.

### Construtor

```python
pdpj = jus.scraper('pdpj',
    verbose=0,
    download_path=None,
    sleep_time=0.5,
    token=None,          # JWT; ver §"JusBR e PDPJ"
    politica=None        # [v0.5.0+]; ver §"JusBR e PDPJ"
)
```

### Endpoints

| Metodo | Para que serve | Retorno |
|---|---|---|
| `existe(id_cnj)` | Checa se o processo existe no Data Lake (rapido) | `bool` para `str`; `DataFrame[processo, existe, motivo_falha]` para `list[str]`. Numero ausente: ver Gotchas |
| `cpopg(id_cnj)` | Detalhes do processo (uma linha por tramitacao) | `DataFrame[processo, numero_processo, id, sigla_tribunal, segmento_justica, nivel_sigilo, data_atualizacao, detalhes, status_consulta, motivo_falha]` |
| `documentos(id_cnj)` | Lista documentos do processo (sem texto) | `DataFrame` (uma linha por documento) |
| `movimentos(id_cnj)` | Lista movimentos do processo | `DataFrame` |
| `partes(id_cnj)` | Lista partes do processo | `DataFrame` |
| `pesquisa(paginas=None, **filtros)` | Busca profunda em `/processos` (filtros por parte, OAB, classe, assunto, orgao, etc.) | `DataFrame` |
| `contar(**filtros)` | Conta processos para os mesmos filtros de `pesquisa` | `int` |
| `download_documents(base_df, ...)` | Baixa textos e/ou binarios dos documentos | `DataFrame` |

Todos, menos `contar`, aceitam `retomada='pasta'` `[v0.7.0+]`.

### `pesquisa` — filtros principais

```python
df = pdpj.pesquisa(
    paginas=range(1, 4),
    numero_processo=None,
    numero_processo_sintetico=None,
    cpf_cnpj_parte=None,             # com ou sem formatacao
    nome_parte=None,
    polo_parte=None,                 # 'ATIVO' ou 'PASSIVO'
    situacao_parte=None,
    nome_representante=None,
    oab_representante=None,
    cpf_representante=None,          # com ou sem formatacao [v0.7.0+]
    id_classe=None,                  # codigos separados por virgula
    id_assunto_judicial=None,        # ids separados por virgula
    id_orgao_julgador=None,          # str ou list[str]
    instancia=None,                  # 'PRIMEIRO_GRAU' | 'SEGUNDO_GRAU' | ...
    segmento_justica=None,           # 'JUSTICA_FEDERAL' | 'JUSTICA_ESTADUAL' | ...
    tribunal=None,                   # siglas separadas por virgula (max 5)
    data_atualizacao_inicio=None,    # ISO datetime
    data_atualizacao_fim=None,
    data_primeiro_ajuizamento_inicio=None,
    data_primeiro_ajuizamento_fim=None,
    campo_ordenacao=None,            # campo de ordenacao decrescente
    itens_por_pagina=100             # a API ignora: a pagina tem o tamanho dela
)
```

Outros filtros: `outro_nome_parte`, `numero_historico`, `fase`, `situacao_atual`, `tipo_operacao`. A lista completa, com a descricao, sai de `InputPesquisaPdpj.model_json_schema()` (de `juscraper.aggregators.pdpj.schemas`).

A paginacao usa cursor `searchAfter` (forwards-only) — o client itera ate exaurir ou atingir o limite solicitado em `paginas`. Para limitar o volume, use `paginas`, nao `itens_por_pagina`. Colunas na 0.7.0: `numero_processo`, `id`, `sigla_tribunal`, `segmento_justica`, `data_atualizacao`, `data_ultimo_movimento`, `data_primeiro_ajuizamento`; na `main` `[unreleased]`, `numero_processo` passa a `processo`.

### `download_documents`

```python
df_docs = pdpj.download_documents(
    base_df=resultado_documentos_ou_cpopg,
    max_docs_per_process=None,
    with_text=True,                  # baixa texto via /documentos/{id}/texto
    with_binary=False                # baixa binario via /documentos/{id}/binario
)
```

`with_text` e `with_binary` sao keyword-only `[v0.5.0+]`: `download_documents(df, None, True, False)` levanta `TypeError`.

`base_df` pode vir tanto de `pdpj.documentos(...)` (uma linha por documento, ja com `id_documento`) quanto de `pdpj.cpopg(...)` (uma linha por processo — o client extrai documentos de `detalhes['documentos']` ou `detalhes['tramitacoes'][*]['documentos']`).

Pelo menos um de `with_text` ou `with_binary` deve ser `True` (senao `ValueError`).

### Workflow tipico

```python
pdpj = jus.scraper('pdpj')
pdpj.auth(token='...')       # se PDPJ_JWT ou o cache nao autenticaram

# Caminho A: ja tenho lista de CNJs
docs = pdpj.documentos(['1000149-71.2024.8.26.0346', '...'])
texts = pdpj.download_documents(docs, max_docs_per_process=20)

# Caminho B: busca por parte/OAB e depois baixa pecas
filtros = dict(nome_parte='Joao da Silva', tribunal='TJSP', instancia='PRIMEIRO_GRAU')
pdpj.contar(**filtros)       # conte antes: nome comum traz muitos homonimos
processos = pdpj.pesquisa(**filtros, paginas=range(1, 3))
docs = pdpj.documentos(processos['numero_processo'].tolist())   # 'processo' na main [unreleased]
texts = pdpj.download_documents(docs, max_docs_per_process=20, retomada='pdpj_docs')
```

### PDPJ vs JusBR — qual usar?

| Criterio | JusBR | PDPJ |
|---|---|---|
| Status | Estavel | `[v0.4.0+]` |
| cpopg por CNJ | sim | sim |
| Download de pecas | sim (texto e binario; na 0.7.0, so da tramitacao atual) | sim (texto e/ou binario, granular) |
| Busca por nome de parte/OAB | nao | sim (`pesquisa`) |
| Contagem rapida | nao | sim (`contar`) |
| Endpoints granulares (`existe`/`movimentos`/`partes`) | nao | sim |

Se ja esta implementado com JusBR, nao ha necessidade de migrar. Para casos novos com requisitos de busca por parte/OAB ou contagem pre-coleta, PDPJ e a opcao mais rica.

### Gotchas

- **`existe` retorna tipos diferentes** conforme o input: `bool` quando recebe `str`, `DataFrame` quando recebe `list[str]`. Pense duas vezes antes de usar em codigo generico.
- **`existe` de um numero ausente**: na 0.7.0, o `str` levanta `requests.HTTPError` (404), e na lista sai `existe` `None` com `motivo_falha` `nao_encontrado`. Na `main` `[unreleased]`, da `False` nos dois casos, sem motivo.
- **`existe` com `str`, `contar` e `pesquisa` levantam o erro da requisicao** `[v0.5.0+]`, em vez de devolver `False`, `0` ou o resultado truncado. Corpo fora do JSON esperado levanta `InvalidJSONResponseError`.
- **Cursor `searchAfter` em `pesquisa`** e forwards-only — `paginas=[3, 5]` devolve so a 3 e a 5, mas pede da 1 a 5.
- **Validacao `extra="forbid"`** em todos os endpoints: kwarg desconhecido vira `TypeError` com sugestao de typo via difflib (ex: `nome_part` -> "voce quis dizer 'nome_parte'?").

## Falcao — Jurisprudencia Nacional da Justica do Trabalho `[v0.5.0+]`

Sistema do CSJT em `jurisprudencia.jt.jus.br` (endpoint publico `/no-auth/pesquisa`). Uma busca cobre o TST e os 24 TRTs. Sem autenticacao.

```python
falcao = jus.scraper('falcao')
df = falcao.listar_decisoes(
    pesquisa='"horas extras"',        # obrigatorio; so a frase entre aspas restringe (ver Gotchas)
    paginas=range(1, 4),              # 1-based; None = todas (ver o teto de 200 em Gotchas)
    colecao='acordaos',               # acordaos | sentencas | decisoesmonocraticas | precedentes | recursorevista
    tribunais=['TST', 'TRT2'],        # str ou list[str]
    classe='ROT',                     # sigla, igual a coluna classe_sigla; o nome por extenso devolve zero sem erro
    data_juntada_inicio='01/01/2025', # cada limite pode ser usado sozinho
    retomada='falcao_horas_extras',   # opcional [v0.7.0+]; ver Gotchas
)
```

Outros filtros: `relator`, `orgao_julgador`, `fase_processual`, `prioridade`, `tem_ementa`, `somente_ementa`, `ordenacao` (`mais_relevante`, `mais_recente`, `menos_recente`), `tamanho_pagina` (so `5` ou `10`). Colunas canonicas: `processo`, `colecao`, `tribunal`, `relator`, `classe`, `classe_sigla`; `ementa`, `data_julgamento` e `data_juntada` aparecem quando a colecao os expoe. O texto da decisao vem em HTML, com um nome por colecao (`textoAcordao`, `textoSentenca`, `conteudoDocumento`, `textoRecursoRevista`); na `main` `[unreleased]`, tambem limpo em `inteiro_teor`, com `orgao_julgador` padronizado. Para guardar as paginas cruas, `listar_decisoes_download` + `listar_decisoes_parse`.

**Gotchas:**

- **Teto de 200 documentos por busca** para quem nao esta autenticado, desde 05/12/2026: pagina alem do 200o documento levanta `ValueError`. A contagem do site tambem para em 10.000.
- `paginas=None` divide a busca por `data_juntada` (`auto_chunk=True`) em janelas de ate 200 documentos: um tema comum vira **milhares de pedidos**. Restrinja por `tribunais`, `colecao` e periodo, e use `retomada=`, porque o bloqueio de IP dura horas. O dia que sozinho passa de 200 sai incompleto, com `UserWarning`. `precedentes` nao tem data de juntada e nao e dividida.
- **Operadores nao restringem.** `AND`, `E`, `+` e aspas em cada palavra trazem quem tem qualquer uma; so a frase entre aspas restringe. Para exigir duas palavras, busque a mais rara e filtre a outra no texto.
- **Filtro que a colecao nao tem** e ignorado pelo site e devolve a busca inteira, sem erro, na 0.7.0: `fase_processual` so vale em `sentencas`; `tem_ementa` e `somente_ementa`, so em `acordaos`; `classe` e `prioridade`, em todas menos `precedentes`. Na `main` `[unreleased]`, levanta `ValidationError`.
- **Escreva sigla, relator e orgao como o site escreve** na 0.7.0: outra caixa ou falta de acento da zero, sem erro. Na `main` `[unreleased]`, o nome e casado com a lista do site.
- **Tribunal que parou de mandar decisoes** nao gera erro na 0.7.0: compare os periodos. Na `main` `[unreleased]`, `falcao.contar_por_tribunal(pesquisa, colecao='acordaos', data_juntada_inicio=..., data_juntada_fim=...)` da `tribunal` e `n` num pedido so, sem o teto, e a busca avisa com `BuscaIncompletaWarning`. Em novembro de 2026, TRT14 e TRT16 nao tinham nenhum acordao.
- Bloqueio do WAF levanta `BotChallengeBlockedError`; bloqueio de IP por excesso de requisicoes (dura horas) levanta `requests.HTTPError` sem retry.
- Na colecao `precedentes`, `processo` e uma chave como `TST-SUM-392`, nao um CNJ.
- Se a coleta falhar no meio, `ColetaParcialError` traz o que veio em `.resultado`; com `retomada='pasta'`, repita a mesma chamada. `checkpoint_dir` e `resume` da 0.6.0 sairam.

## CNJ — Justica em Numeros e atos normativos `[unreleased]`

So na `main`. Dados que o proprio CNJ publica, sem login. Nao confundir com `comunica_cnj` (comunicacoes processuais) nem com o Datajud (processos).

### Justica em Numeros

```python
cnj = jus.scraper('cnj')             # cache_path= troca a pasta da copia local

indicadores = cnj.listar_indicadores()     # sigla e descricao de cada indicador
indicadores[indicadores['descricao'].str.contains('casos novos', case=False)]

df = cnj.listar_justica_em_numeros(
    ano=range(2020, 2026),           # int, lista ou range
    ramo='Estadual',
    tribunal=None,                   # 'TJSP' ou lista
    indicadores=['ch', 'mag'],       # ch = casos novos por 100 mil habitantes; mag = magistrados
    totais=False,                    # True inclui a soma de cada ramo
    atualizar=True                   # False le a ultima copia sem acessar o site
)
```

Uma linha por tribunal e ano, desde 2009, com `ano`, `ramo`, `tribunal`, `nome_tribunal`, os indicadores, `data_versao` e `arquivo_versao`. Filtro que nao esta na base levanta erro com os nomes parecidos. O arquivo (4 MB) fica em `~/.cache/juscraper/cnj` e so e baixado de novo quando o CNJ publica outro.

- **A base e revista**, inclusive os anos passados: cite `data_versao` e `arquivo_versao` na metodologia.
- **As somas ficam de fora** por padrao; com `totais=True`, somar a coluna conta tudo duas vezes.
- **Vazio nao e zero**: e o "nao disponivel" do CNJ. O infinito e uma divisao por zero feita pelo CNJ.
- **O STM aparece em dois ramos**: os numeros estao na linha do ramo `Superior`.
- **Nem todo tribunal comeca em 2009**: em 2009 e 2010 so ha os tribunais de justica, os federais, os do trabalho, o STJ e o TST.

### Atos normativos

```python
atos = cnj.listar_atos('audiência de custódia', tipo=['Resolução', 'Recomendação'], paginas=None)
textos = cnj.detalhar_atos(atos['id_ato'])   # um pedido por ato: filtre antes
```

Filtros de `listar_atos`: `tipo`, `numero`, `ano`, `situacao`, `origem`, `tema`, pelo nome do formulario. Em `detalhar_atos`, `texto` e a redacao de hoje (no ato revogado, vazio ou quase), `texto_com_riscado` e a pagina inteira, `alteracao` diz que atos o mudaram, e `url_original` e `url_compilado` sao os PDFs.

- **`pesquisa` e uma frase exata**, na ementa e no texto. Evite o "nº": o portal o guarda de dois jeitos.
- **A pagina tem 10 atos**, e a base inteira custa uns 680 pedidos: filtre, ou use `retomada=`.
- **`situacao` e a de hoje**: `'Vigente'` nao traz o ato que valia na epoca pesquisada e foi revogado depois.
- **Nem todo ato tem `tema`**: o filtro deixa de fora os nao classificados.
