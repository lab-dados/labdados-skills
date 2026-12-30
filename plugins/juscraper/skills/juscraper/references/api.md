# JusScraper — Referencia da API

Nomes, padroes e colunas da **0.7.0** (PyPI). O que so vale na `main` esta marcado com `[unreleased]`; a secao "O que muda na `main`", no fim, junta as mudancas de nome de coluna e de parametro.

## Instalacao

```bash
pip install -U juscraper                                              # PyPI (recomendado)
pip install -U 'juscraper[navegador]' && playwright install chromium  # Playwright: auth_govbr(), e STF e TJPE cpopg quando o portal desafia
pip install -U 'juscraper[captcha]'                                   # txtcaptcha: TRF6 e TJMG
pip install -U 'juscraper[tls]'                                       # curl_cffi: TRF3 cpopg/cposg e TRF1 cposg
pip install pyarrow                                                   # so para df.to_parquet(); nao vem nas dependencias base
pip install "git+https://github.com/jtrecenti/juscraper.git"          # recursos [unreleased], so na main
uv add -U juscraper                                                   # com uv
```

Python >= 3.11 obrigatorio.

Os extras tem nome de recurso desde a 0.7.0. Os antigos sairam, e o pip nao falha com um extra que nao existe: instala sem ele e so avisa (`WARNING: juscraper 0.7.0 does not provide the extra 'stf'`).

| Extra antigo | Extra na 0.7.0 |
|---|---|
| `waf`, `stf`, `govbr` | `navegador` |
| `tjmg` | `captcha` |
| `firefox` | removido junto com `auth_firefox()`; use `auth_govbr()` |

A chamada que precisa de um extra ausente levanta `ExtraAusenteError` (de `juscraper.core.exceptions`, subclasse de `ImportError`), com o comando de instalacao na mensagem.

`[unreleased]` Na `main`, `auth_govbr()` nao pede mais extra nenhum (usa o Chrome, o Chromium ou o Edge da maquina), o STF pede `navegador` tambem nos downloads e em `listar_pecas`, e tres raspadores resolvem o captcha com o Chrome da maquina, sem extra, mas com janela (nao rodam no Colab nem em CI): `cjsg` do TJGO, `cpopg` do TJMS e `cjsg` do TSE.

## Factory function

```python
import juscraper as jus

scraper = jus.scraper(sigla, **kwargs)
```

**Siglas validas na 0.7.0 (23 estaduais, 4 TRFs, STF, STM, TSE e 5 agregadores):**

| Categoria | Siglas |
|---|---|
| Estaduais (23) | `tjac`, `tjal`, `tjam`, `tjba`, `tjce`, `tjdft`, `tjes`, `tjmg` (extra `captcha`: sempre no `cjsg`, e em parte do dia no `cposg`), `tjms`, `tjmt`, `tjpa`, `tjpb`, `tjpe`, `tjpi`, `tjpr`, `tjrj`, `tjrn`, `tjro`, `tjrr`, `tjrs`, `tjsc`, `tjsp`, `tjto` |
| Federais `[v0.4.0+]` | `trf1`, `trf3`, `trf5`, `trf6` (TRF6 requer o extra `captcha`) |
| Superior `[v0.4.0+]` | `stf` (extra `navegador` ou `waf_token` so quando o portal desafia) |
| Superiores `[v0.6.0+]` | `stm` (acordaos, processos, sessoes e pautas), `tse` (inteiro teor pelo codigo da decisao e catalogos) |
| Agregadores estaveis | `datajud`, `jusbr`, `comunica_cnj` (`[v0.3.0+]`) |
| Agregador `[v0.4.0+]` | `pdpj` |
| Agregador `[v0.5.0+]` | `falcao` (jurisprudencia trabalhista do TST e dos TRTs) |
| So na `main` `[unreleased]` | `tjgo` (saiu na 0.7.0 e voltou), `trf2`, `trf4`, agregador `cnj` (Justica em Numeros e atos do CNJ) |

`tjap`, `tjma` e `tjse` nao tem scraper. O TJAP saiu na 0.7.0: a busca passou a exigir um captcha com clique de uma pessoa.

A factory retorna a instancia do scraper correspondente. Qualquer `**kwargs` e passado ao construtor, e um argumento de construtor desconhecido levanta `TypeError`.

**Sigla `comunica_cnj` usa underline, nao hifen.** Ela e a API de comunicacoes do DJEN; `cnj` e outro agregador.

## Construtores

Todos aceitam `sleep_time`: o intervalo minimo, em segundos, entre o fim de um pedido e o comeco do seguinte. O padrao e 1.0, menos no TJSP, no Datajud, no JusBR, no PDPJ e no ComunicaCNJ (0.5) e no TSE (10).

### eSAJ (TJSP, TJAC, TJAL, TJAM, TJCE, TJMS), TJTO, TJPI, TJRN, TJRO, TJRR, TJSC e TRFs

```python
tjsp = jus.scraper('tjsp',
    verbose=0,           # 0=silencioso, 1=progresso
    download_path=None,  # None=diretorio temporario
    sleep_time=0.5       # 1.0 nos demais
)
```

O TRF6 aceita tambem `max_captcha_attempts=3`, `max_captcha_esgotado_seguidos=3` e `timeout=30.0`; o TRF5, `max_renovacoes_falhas_seguidas=2`.

### TJBA, TJDFT, TJES, TJMG, TJMT, TJPA, TJPB, TJPE, TJPR, TJRJ, TJRS

```python
tjdft = jus.scraper('tjdft', sleep_time=1.0, politica=None)
```

Sem `verbose` nem `download_path`. O TJPE aceita `download_path` e `max_renovacoes_falhas_seguidas=2`. `politica` ajusta prazo e novas tentativas de cada tipo de pedido (ver §"Novas tentativas e pausa").

### STF `[v0.4.0+]`

```python
stf = jus.scraper('stf',
    waf_token=None,      # cookie aws-waf-token ja obtido; None = obtem via Playwright se o WAF desafiar
    verbose=0,
    sleep_time=1.0
)
```

A busca vai sem cookie; so quando o WAF desafia o scraper usa o Playwright (extra `navegador`), e sem ele levanta `ExtraAusenteError`. Metodos e gotchas em `references/tribunais.md` §STF.

### STM e TSE `[v0.6.0+]`

```python
stm = jus.scraper('stm', sleep_time=1.0, download_path=None, verbose=0)
tse = jus.scraper('tse', sleep_time=10.0, download_path=None, verbose=0)   # 10 s: o servico recusa pedidos proximos
```

Metodos e gotchas em `references/tribunais.md` §STM e §TSE.

### Agregadores

Detalhes completos em `references/agregadores.md`. Sumario dos construtores:

```python
datajud = jus.scraper('datajud',
    api_key=None,        # None = usa chave publica embutida
    verbose=1,
    download_path=None,
    sleep_time=0.5,
    politica=None        # [v0.5.0+]
)

jusbr = jus.scraper('jusbr',
    verbose=0,
    download_path=None,
    sleep_time=0.5,
    token=None,          # JWT; ver agregadores.md §"JusBR e PDPJ"
    politica=None        # [v0.5.0+]
)

comunica = jus.scraper('comunica_cnj',   # [v0.3.0+]
    verbose=1,
    sleep_time=0.5
)
# Nao aceita download_path.

pdpj = jus.scraper('pdpj',   # [v0.4.0+]
    verbose=0,
    download_path=None,
    sleep_time=0.5,
    token=None,          # o mesmo token do JusBR
    politica=None        # [v0.5.0+]
)

falcao = jus.scraper('falcao',   # [v0.5.0+]
    verbose=1,
    download_path=None,
    sleep_time=1.0,
    politica=None
)
```

`[unreleased]` Na `main`, `verbose` saiu de todos os construtores menos o do Falcao (o progresso vai para o logger `juscraper` do modulo `logging`), `download_path` so existe onde o scraper grava arquivo, e os argumentos so valem pelo nome.

---

## Metodos — Tribunais

### cpopg — Consulta de processo (1o grau)

**Disponivel em:** TJSP; TJAC, TJAL, TJAM e TJCE `[v0.7.0+]`; TRF1, TRF3 e TRF5 `[v0.4.0+]`; TRF6 `[v0.4.0+]`; TJPE `[v0.5.0+]`; TJMS `[unreleased]` (abre o Chrome); JusBR e PDPJ (qualquer tribunal, com login).

Em todos, `id_cnj` aceita um numero ou uma lista, e a lista devolve uma linha por CNJ pedido, com `motivo_falha` no que nao veio. Um numero solto invalido levanta `ValidationError`; numa lista, vira a linha `entrada_invalida`.

#### eSAJ (TJSP, TJAC, TJAL, TJAM, TJCE)

```python
res = tjsp.cpopg(
    id_cnj,                      # str ou list[str]
    baixar_movimentacoes=True,   # False poupa o pedido da lista completa de movimentacoes
    download_pecas=False,        # True baixa os PDFs publicos do processo; exige diretorio
    diretorio=None,              # <diretorio>/cpopg/<cnj>/documentos/<cdDocumento>.pdf
    retomada=None                # pasta de coleta retomavel (ver §retomada)
)
falhas = res['basicos'].query('motivo_falha.notna()')
```

**Retorna:** `dict` com DataFrames: `basicos` (uma linha por processo, com `motivo_falha`), `partes`, `movimentacoes`, `peticoes_diversas`, `audiencias`, `historico_classes`, `incidentes` e `delegacia`. As tabelas se ligam por `file_path`. Variantes granulares: `cpopg_download`, `cpopg_parse`. Colunas e limites em `references/tjsp.md` §Retorno.

#### TRF1, TRF3, TRF5 e TJPE

```python
trf1 = jus.scraper('trf1')   # ou 'trf3', 'trf5', 'tjpe'
df = trf1.cpopg(
    id_cnj='1003063-27.2023.4.01.3304',  # str ou list[str]
    download_pecas=False,
    diretorio=None
)
```

**Retorna:** `pd.DataFrame` com uma linha por processo. Colunas: `id_cnj`, `processo`, `classe`, `assunto`, `data_distribuicao`, `orgao_julgador`, `orgao_julgador_colegiado` (TRF1 e TRF3), `jurisdicao`, `endereco_orgao`, `polo_ativo`, `polo_passivo`, `outros_interessados` (TRF1 e TRF3), `movimentacoes`, `documentos`, `motivo_falha`. Com `download_pecas=True`, passe tambem `diretorio`: sem ele, os arquivos vao para o `download_path` do construtor, que por padrao e uma pasta temporaria. Salva cada peca em `<diretorio>/<cnj>/<id>.pdf` no TRF1 e no TRF3 e em `<id>.html` no TRF5 e no TJPE, e acrescenta `pecas` (os caminhos) e `pecas_falhas`.

**Diferenca para o eSAJ:** o eSAJ devolve `dict` com varios DataFrames; os TRFs e o TJPE, **um unico DataFrame**. **Processo que o portal nao acha** (inexistente ou em segredo de justica) volta, na 0.7.0, numa linha so com `id_cnj` e com `motivo_falha` vazio, igual ao do processo lido: confira `df['processo'].isna()`. `[unreleased]` Na `main`, sai com `nao_encontrado`. Falha individual nao interrompe o lote, menos o bloqueio anti-robo e o erro de disco, que encerram o lote e marcam as linhas seguintes com o mesmo motivo.

**TRF1:** a versao 0.6.0 e as anteriores nao funcionam mais, porque o portal antigo saiu do ar em novembro de 2026: atualize. **TRF3:** precisa do extra `tls` e, segundo a documentacao do juscraper, esta bloqueado pelo portal desde 15/11/2026 (`bloqueio_anti_bot` em todas as linhas).

#### TRF6

```python
trf6 = jus.scraper('trf6')
df = trf6.cpopg(id_cnj='1000149-71.2024.4.06.3800')  # str ou list[str]
```

**Retorna:** `pd.DataFrame` com uma linha por processo. Colunas: `id_cnj`, `processo`, `classe`, `data_autuacao`, `situacao`, `relator` (era `magistrado` antes da 0.7.0), `orgao_julgador`, `assuntos`, `polo_ativo`, `polo_passivo`, `mpf`, `perito`, `movimentacoes`, `motivo_falha`. Na 0.7.0, `movimentacoes` traz so os 10 eventos mais recentes; na `main` `[unreleased]`, todos. O portal e o eproc da Seção Judiciaria de Minas Gerais (`eproc1g.trf6.jus.br/eproc/`) e exige captcha textual validado server-side; o scraper resolve via `txtcaptcha`, do extra `captcha`, com `max_captcha_attempts=3` por default.

**Sem `download_pecas`:** nao prometa download de pecas no TRF6.

Para JusBR e PDPJ, ver `references/agregadores.md`.

### cposg — Consulta de processo (2o grau)

**Disponivel em:** TJSP; TJMG `[v0.5.0+]` (uma linha por recurso; ver `references/tribunais.md` §TJMG); TRF3 `[v0.6.0+]` e TRF1 `[v0.7.0+]`, os dois com o extra `tls`; TJAC, TJAL, TJAM, TJCE e TJMS `[unreleased]`.

```python
df = tjsp.cposg(id_cnj, retomada=None)                             # str ou list[str]
df = trf1.cposg(id_cnj, download_pecas=False, diretorio=None)       # mesmas colunas do cpopg dos TRFs
```

**Retorna:** `pd.DataFrame`, nao `dict` como o `cpopg` do eSAJ. No TJSP, uma linha por processo, com `processo`, `status`, `classe`, `assunto`, `orgao_julgador`, `relator`, `origem`; `movimentacoes`, `partes`, `decisoes`, `composicao` e `primeira_inst` como listas, entre outras, e `motivo_falha`. Variantes granulares no TJSP: `cposg_download`, `cposg_parse`.

### cjsg — Busca de jurisprudencia (2o grau)

**Disponivel em:** os 23 tribunais estaduais da 0.7.0, o TRF3 `[v0.5.0+]` e o STM `[v0.6.0+]`, com parametros diferentes por tribunal; TJGO, TRF2, TRF4 e TSE `[unreleased]`. Consulte `references/tribunais.md` para os parametros de cada um. Abaixo apenas os exemplos principais — TJSP, TJRS, TJPR, TJDFT. O STF e o Falcao buscam por `listar_decisoes`.

`pesquisa` e `paginas` podem ir por posicao; os demais, so pelo nome.

#### TJSP

```python
df = tjsp.cjsg(
    pesquisa='dano moral',                  # aceita "" para buscar so por filtros
    fonte='esaj',                           # 'esaj', 'eproc' ou 'ambos' [v0.7.0+]
    ementa=None,                            # termo exigido na ementa, somado a pesquisa
    numero_recurso=None,                    # [v0.6.0+] todos os acordaos de um processo
    classe=None,                            # id de listar_classes(), ou lista
    assunto=None,                           # id de listar_assuntos(), ou lista
    comarca=None,                           # id de listar_comarcas() [v0.7.0+], ou lista
    orgao_julgador=None,                    # id de listar_orgaos(), ou lista
    relator=None,                           # id de listar_relatores() [v0.7.0+], ou lista
    juiz_prolator=None,                     # id de listar_juizes_prolatores() [v0.7.0+]: juiz da decisao recorrida
    data_julgamento_inicio=None,
    data_julgamento_fim=None,
    baixar_sg=True,                         # True = 2o grau; False = Colegio Recursal
    tipo_decisao='acordao',                 # 'acordao' ou 'monocratica'
    paginas=range(1, 4),                    # 1-based
    auto_chunk=True                         # divide a busca por ano-calendario
)
```

Nos demais eSAJ (TJAC, TJAL, TJAM, TJCE, TJMS), os mesmos parametros sem `fonte`, mais `data_publicacao_inicio`/`_fim`, e `origem='T'` (tribunal) ou `'R'` (turmas recursais) no lugar de `baixar_sg`.

`count_only=True` `[v0.4.0+]` retorna o total de resultados sem baixar as paginas (ver §count_only).

`QueryTooLongError` (de `juscraper.courts.tjsp.exceptions`) para `pesquisa` com mais de 120 caracteres; so no TJSP.

#### TJRS

```python
df = tjrs.cjsg(
    pesquisa='dano moral',
    paginas=range(1, 4),
    classe=None,                            # codigo do portal (coluna cod_classe_cnj)
    assunto=None,                           # codigo do portal
    orgao_julgador=None,                    # codigo do portal (coluna cod_org_julg)
    relator=None,                           # codigo do portal (coluna cod_relator)
    data_julgamento_inicio=None,
    data_julgamento_fim=None,
    data_publicacao_inicio=None,
    data_publicacao_fim=None,
    tipo_processo=None,
    secao=None                              # 'civel', 'crime'
)
```

#### TJPR

```python
df = tjpr.cjsg(
    pesquisa='dano moral',
    paginas=range(1, 4),
    data_julgamento_inicio=None,
    data_julgamento_fim=None,
    data_publicacao_inicio=None,
    data_publicacao_fim=None,
    incluir_corte_idh=False                 # [v0.6.0+] precedentes da Corte IDH que o portal mistura
)
```

#### TJDFT

```python
df = tjdft.cjsg(
    pesquisa='dano moral',
    paginas=range(1, 4),
    sinonimos=True,
    espelho=True,
    buscar_em='ementa',                     # [v0.6.0+] 'inteiro_teor' soma o texto completo ao espelho
    tamanho_pagina=40,                      # o maximo; o padrao da 0.7.0 e 10
    data_julgamento_inicio=None,
    data_julgamento_fim=None,
    data_publicacao_inicio=None,
    data_publicacao_fim=None
)
```

O parametro `inteiro_teor=` do TJDFT saiu na 0.7.0: use `buscar_em`. O texto inteiro dos acordaos so vem na `main` `[unreleased]`, na coluna `inteiro_teor`.

**Retorna:** `pandas.DataFrame` com colunas que variam por tribunal (`processo`, `relator`, `orgao_julgador`, `data_julgamento`, `ementa`, etc.).

**Variantes granulares (todos os tribunais):**

```python
raw = scraper.cjsg_download(pesquisa='...', paginas=range(1, 4))
df = scraper.cjsg_parse(raw)
```

### buscar_em — onde procurar o termo `[v0.6.0+]`

`buscar_em='ementa'` (padrao) ou `'inteiro_teor'`, nos portais que deixam escolher: TJDFT, TJRN, TJSC e STF; o STM aceita tambem `'numero'`. Substitui `campo` (STM e TJSC) e `inteiro_teor` (STF e TJDFT). `[unreleased]` Na `main`, vale tambem em TJPR, TJRS, TSE, TRF2 e TRF4 (nos dois ultimos, o padrao e `'inteiro_teor'`).

No eSAJ e no TRF3, `pesquisa` ja procura no documento inteiro, e `ementa` e um filtro a parte. No TJMG, o equivalente e `pesquisar_por='ementa'|'acordao'`. Para achar decisao sem ementa (monocraticas, sentencas), use `'inteiro_teor'`.

### Filtros pelo nome da opcao

Parte dos filtros que recebem o nome de uma opcao do formulario casa sem diferenca de acento, caixa e espacos. O nome que nao esta entre as opcoes levanta `ValueError` antes da busca, com os mais parecidos; o que casa com mais de uma opcao tambem. Nos filtros que aceitam lista, `None`, `[]` e `""` buscam sem o filtro, e um item vazio dentro da lista (comum em `df["coluna"].tolist()`) levanta `ValidationError`.

**Sem conferencia do nome:** nos demais, o nome vai ao portal como escrito. Um nome errado volta vazio, sem erro: copie o valor da coluna de uma busca anterior. Ha ainda filtros que so aceitam codigo. A tabela de quais filtros caem em cada caso esta em `references/tribunais.md` §"O que vale para todas as buscas".

### Buscas que o portal recusa

`ValidationError` antes de qualquer pedido quando falta o minimo que o portal exige:

| Metodo | Exige |
|---|---|
| `cjpg` do TJSP e do TJMS | um de `pesquisa`, `classe`, `assunto`, `vara`, `relator`, `id_processo` ou uma data |
| `cjsg` do TJMG | `pesquisa`, `orgao_julgador` ou `relator` |
| `cjsg` do TJPE | `pesquisa`, `relator`, `classe`, `assunto` ou uma data de julgamento |
| `cjsg` do TJPI e do TJRJ | `pesquisa` |
| `cjsg` do TRF3 | `pesquisa` ou um filtro |
| `listar_comunicacoes` do ComunicaCNJ | `pesquisa` ou `numero_processo` |

Quando o portal recusa mesmo assim, sobe `BuscaRecusadaError` (de `juscraper.core.exceptions`), com o texto do portal em `mensagem_do_portal`.

### cjpg — Busca de jurisprudencia (1o grau)

**Disponivel em:** TJSP, TJES, TJTO; TJMS `[v0.6.0+]`; TJMG e TRF4 `[unreleased]`.

```python
df = tjsp.cjpg(
    pesquisa='golpe do pix',
    fonte='esaj',                           # 'esaj', 'eproc' ou 'ambos' [v0.7.0+]; so no TJSP
    classe=None,                            # id de listar_classes(grau='1'), ou lista
    assunto=None,                           # id de listar_assuntos(grau='1'), ou lista
    vara=None,                              # id de listar_varas(), como '1-1-1', ou lista
    relator=None,                           # [v0.7.0+] magistrado da sentenca: id de listar_relatores(grau='1')
    id_processo=None,                       # CNJ do processo, com ou sem mascara
    data_julgamento_inicio=None,            # filtra a data de disponibilizacao (ver abaixo)
    data_julgamento_fim=None,
    paginas=range(1, 4),
    auto_chunk=True
)
```

No TJMS, os mesmos parametros sem `fonte`. Os plurais `classes`/`assuntos`/`varas`, que a 0.5.0 aceitava com aviso, levantam `TypeError`.

**A data do filtro e a da disponibilizacao da sentenca**, a coluna `data_disponibilizacao`, embora o parametro se chame `data_julgamento_*`. `[unreleased]` Na `main` ele se chama `data_disponibilizacao_inicio`/`_fim` no eSAJ, e o nome antigo e aceito com aviso ate a 0.9.0.

```python
cnj = '1011654-78.2024.8.26.0566'
df = tjsp.cjpg(id_processo=cnj, paginas=range(1, 2))
```

`id_processo` em `cjpg` e o numero CNJ do processo, com ou sem mascara, normalizado internamente por `clean_cnj()`. Nao e o `cd_processo` nem outro identificador interno do eSAJ. Use `cjpg(id_processo=cnj)` quando a pergunta for por jurisprudencia ou decisoes de 1o grau de um processo especifico; use `cpopg(id_cnj=cnj)` quando a pergunta for por dados cadastrais ou andamentos do processo.

`count_only=True` `[v0.4.0+]` tambem funciona em `tjsp.cjpg` e `tjms.cjpg`:

```python
n = tjsp.cjpg(pesquisa='home care', assunto=[6688, 6715], count_only=True)   # medicamentos: rede publica e plano de saude
```

**Retorna:** `pandas.DataFrame` com colunas: `id_processo`, `classe`, `assunto`, `relator` (era `magistrado` antes da 0.7.0), `comarca`, `foro`, `vara`, `data_disponibilizacao`, `decisao`, `cd_processo`, `cd_foro`, `cd_documento`, `nm_alias` (e `fonte`, no TJSP).

**Decisoes que foram para o eproc:** o TJSP passou a decidir no eproc por competencia desde 31/03/2025, e essas decisoes nao aparecem na busca do eSAJ, o padrao de `fonte`. Quando o periodo alcanca essas datas, sai um `DecisoesNoEprocWarning`: use `fonte='eproc'` ou `'ambos'`. Ver `references/tjsp.md`.

**Sentencas que o portal embaralha:** o eSAJ troca a ordem das decisoes entre as paginas, e uma passada pode perder algumas. Na busca inteira (`paginas=None`), o `cjpg` repete a leitura ate `max_passadas=3` vezes para completar o total, e confirma um resultado vazio com ate `tentativas_no_zero=5` consultas `[v0.7.0+]`.

**TJES e TJTO tambem suportam cjpg:**

```python
tjes = jus.scraper('tjes')
df = tjes.cjpg(pesquisa='...', paginas=range(1, 4))  # core='pje1g'; aceita comarca= [v0.7.0+]

tjto = jus.scraper('tjto')
df = tjto.cjpg(pesquisa='...', paginas=range(1, 4), tipo_documento='sentencas')
```

No TJTO, o padrao da 0.7.0 e `tipo_documento='acordaos'`, que no `cjpg` traz acordaos de turma recursal: passe `'sentencas'`. `[unreleased]` Na `main`, o padrao ja e `'sentencas'`. O TJES `cjpg` rejeita `data_publicacao_*`.

**Variantes granulares:**

```python
path = tjsp.cjpg_download(pesquisa='...', paginas=range(1, 4))
df = tjsp.cjpg_parse(path)
```

**Gotchas praticos do cjpg do TJSP** (`auto_chunk`, `QueryTooLongError`, hierarquia de assuntos, dedup) — ver `references/tjsp.md` §"Gotchas praticos do cjpg".

### Descoberta de filtros eSAJ `[v0.4.0+]`
Use estes metodos antes de adivinhar IDs na familia eSAJ:

```python
tjsp = jus.scraper('tjsp')
classes = tjsp.listar_classes(grau='2')
assuntos = tjsp.listar_assuntos(grau='2')
orgaos = tjsp.listar_orgaos(grau='2')
relatores = tjsp.listar_relatores()            # [v0.7.0+]; grau='1' para o cjpg
juizes = tjsp.listar_juizes_prolatores()       # [v0.7.0+]
comarcas = tjsp.listar_comarcas()              # [v0.7.0+]
varas = tjsp.listar_varas(grau='1')            # TJSP e TJMS cjpg

ids = relatores.loc[relatores['nome'].str.contains('Lazzarini'), 'id'].tolist()
df = tjsp.cjsg('dano moral', relator=ids, paginas=1)
```

`listar_varas` e especifico do `cjpg` de 1o grau: TJSP e TJMS `[v0.6.0+]`. `listar_classes`, `listar_assuntos`, `listar_orgaos` e `listar_varas` retornam `pd.DataFrame` com arvore de filtros: `id`, `nome`, `id_pai`, `nivel`, `selecionavel`, `caminho`. Use apenas linhas `selecionavel=True` como filtro final quando o backend exigir nó folha. `listar_relatores`, `listar_juizes_prolatores` e `listar_comarcas` retornam `id` e `nome`; o mesmo nome pode ter mais de uma linha.

---

## Baixar o inteiro teor

A maioria das buscas devolve a ementa. Onde o scraper baixa o PDF da decisao, o metodo de lote recebe a tabela da busca e acrescenta o caminho do arquivo e `motivo_falha`:

```python
tjsp = jus.scraper('tjsp')
df = tjsp.cjsg('golpe do pix', paginas=1)
df = tjsp.baixar_acordaos(df, 'pdfs')                     # <pdfs>/acordaos/<cd_acordao>.pdf
df[['processo', 'caminho_acordao', 'motivo_falha']]

sentencas = tjsp.baixar_sentencas(tjsp.cjpg('golpe do pix', paginas=1), 'pdfs')   # caminho_sentenca
```

| Metodo | Onde e desde quando |
|---|---|
| `baixar_acordaos(cjsg, diretorio)` | TJSP, TJCE e TJMS `[v0.6.0+]`; TJBA, TJGO, TJMG, TJPB, TJPI, TJPR, TJRJ, TJSC, TJTO, TRF2, TRF3, TRF4 e STF `[unreleased]` |
| `baixar_acordaos_por_processo(cjsg, diretorio)`, pelas movimentacoes do processo | TJSP e TJAC `[v0.6.0+]`; TJAL e TJAM `[v0.7.0+]` |
| `baixar_sentencas(cjpg, diretorio)` | TJSP e TJMS `[v0.6.0+]`; TJMG `[unreleased]` |
| `baixar_inteiros_teores(...)` | TSE `[v0.6.0+]` (recebe os codigos das decisoes); STM `[v0.7.0+]` (recebe a tabela do `cjsg`) |

No TJAC, no TJAL e no TJAM, o caminho pelas movimentacoes e o unico: o link direto do acordao pede reCAPTCHA. Segundo a documentacao do juscraper, o portal do TJCE nao entregava nenhum PDF em 24 e 25/12/2026.

E um pedido por decisao, ou mais: filtre a tabela antes de baixar.

**`sem_acordao` nao prova que nao ha acordao:** o processo pode ter ido para outro sistema (o eproc no TJSP, o Projudi no TJAM), e a decisao estar la. `[unreleased]` Na `main`, `baixar_acordaos_por_processo` desses dois diz quais processos num `ProcessoEmOutroSistemaWarning`, quando a pagina registra a mudanca; sem o aviso, a duvida continua.

Um PDF que ja esta na pasta nao e pedido de novo: repetir a chamada baixa so o que falta. **Tambem existem na 0.7.0 as versoes no singular** (`baixar_acordao`, `baixar_acordao_por_processo`, `baixar_sentenca` e `baixar_inteiro_teor`), que recebem os codigos de uma decisao e devolvem o caminho. Elas sairam na `main` `[unreleased]`: use as de lote, que valem nas duas versoes e aceitam uma tabela de uma linha.

O texto da decisao em coluna, sem PDF, ja vem na busca em varios tribunais: ver a tabela em `references/tribunais.md` §"Onde esta o texto da decisao". Para tirar o texto dos PDFs, ver a skill `dataframeit`.

---

## count_only — contar antes de baixar

```python
n = tjsp.cjsg(pesquisa='dano moral', classe=417, count_only=True)
```

Na 0.7.0, `count_only=True` existe no `cjsg` e no `cjpg` da familia eSAJ e devolve `int`, com um pedido de busca por ano-calendario. `paginas` e ignorado com `UserWarning`; com mais de um ano, as janelas sao somadas sem dedup, entao o valor pode passar de `len(tjsp.cjsg(...))`. Nos outros tribunais, estreite a busca com `paginas=1` antes de baixar tudo.

`[unreleased]` Na `main`, todo `cjsg` e todo `cjpg` aceitam `count_only=True`. O numero traz dois atributos: `limite` (`'exato'`, `'minimo'`, `'maximo'` ou `'aproximado'`) e `ressalva`, o motivo por escrito. Quando o total do portal nao e exato (TJPA e TJPE param em 10.000; TJBA, TJES, TJGO, TJPR e TJRJ contam a mais), sai um `ContagemInexataWarning`.

---

## Teto de resultados e divisao por data

Alguns portais informam o total, mas so entregam os primeiros resultados: 10.000 no TJBA, TJMT, TJPA, TJPB, TJPE, TJRO e ComunicaCNJ; cerca de 5.000 no TJMG; 200 no Falcao sem login. Com `paginas=None` e `auto_chunk=True` (os padroes), o juscraper divide a busca por data ate cada parte caber no teto e avisa o numero de pedidos com um `UserWarning`. Isso vale desde a 0.6.0 (TJBA, TJMT, TJPB, TJRO, ComunicaCNJ, Falcao) e a 0.7.0 (TJPA, TJPE, TJMG).

- Com `paginas` explicito, a busca nunca e dividida, e uma pagina alem do teto levanta `ValueError`.
- Com `auto_chunk=False`, vem o que cabe no teto, com aviso.
- Um unico dia acima do teto nao se divide: vem os primeiros 10.000 (no TJMG, nenhum), e o aviso do fim lista esses dias.
- Registro sem a data do filtro fica de fora de uma busca dividida.
- Termo amplo gera milhares de pedidos e horas de coleta. Estreite por data e use `retomada`.

Na familia eSAJ, `auto_chunk=True` divide todo periodo de mais de um ano-calendario, e `paginas` explicito junto com um periodo que seria dividido levanta `ValueError`: tire `paginas` ou encurte o periodo para ate um ano. `auto_chunk=False` com mais de um ano tambem levanta `ValueError`, porque o portal recusa. `data_publicacao_*` nunca e dividido, e aceita no maximo um ano.

---

## retomada — coleta que continua de onde parou `[v0.7.0+]`

```python
tjdft = jus.scraper('tjdft')
filtros = dict(data_julgamento_inicio='01/01/2025', data_julgamento_fim='31/01/2025', tamanho_pagina=40)
df = tjdft.cjsg('"golpe do pix"', **filtros, retomada='coletas/tjdft')   # interrompida...
df = tjdft.cjsg('"golpe do pix"', **filtros, retomada='coletas/tjdft')   # ...continua dali
```

Cada pagina (ou processo, no `cpopg`/`cposg`) e gravada na pasta, num banco `retomada.sqlite`. Repetir a chamada com os mesmos parametros e a mesma pasta pede so o que falta; uma coleta completa volta sem nenhum pedido.

- Uma pasta por busca. Outra busca na mesma pasta, inclusive com outro `paginas`, levanta `PastaRecusadaError` (um `ValueError`), com os parametros diferentes.
- Duas execucoes ao mesmo tempo na mesma pasta sao recusadas.
- `cjsg_download(..., retomada=pasta)` devolve a pasta, que o `cjsg_parse` le.
- Vale em toda busca paginada, nas consultas em lista e nos downloads em lote. Substitui `checkpoint_dir=` e `resume=`, que sairam na 0.7.0: STF e Falcao tambem usam `retomada`.

---

## Quando parte da coleta falha

**Buscas:** se um pedido falha depois de alguma pagina baixada, sobe `ColetaParcialError`, com o que ja veio em `.resultado`:

```python
from juscraper.core.exceptions import ColetaParcialError

try:
    df = tjsp.cjpg('"golpe do pix"', data_julgamento_inicio='01/01/2024', data_julgamento_fim='31/01/2024',
                   retomada='cjpg_pix')   # com a pasta, repetir a chamada pede so o que falta
except ColetaParcialError as erro:
    print(erro)            # o que falta e como pedir so isso
    df = erro.resultado
```

**Lotes** (`cpopg`, `cposg`, downloads): cada item tem sua linha, e `motivo_falha` diz o que houve (`None` no que deu certo). Um `UserWarning` resume as falhas no fim.

| `motivo_falha` | O que quer dizer |
|---|---|
| `nao_encontrado` | A fonte diz que o item nao existe (ou esta em segredo de justica). No `cpopg`/`cposg` dos TRFs e do TJPE e no `cpopg` do JusBR, so na `main` `[unreleased]` |
| `entrada_invalida` | O CNJ, a data ou o codigo da linha nao serve; nada foi pedido |
| `http_<status>`, `retry_esgotado_<status>`, `timeout`, `conexao` | Falha de rede ou do servidor; peca de novo essas linhas |
| `resposta_inesperada`, `json_invalido`, `compressao_nao_suportada` | A resposta veio fora do formato conhecido |
| `nao_pdf` | O endereco do PDF respondeu com outra coisa |
| `sem_acordao` | O processo existe, mas sem acordao acessivel naquela data |
| `bloqueio_anti_bot` | O portal bloqueou; encerra o lote |
| `captcha_esgotado` | O portal recusou o captcha em todas as tentativas |
| `limite_de_requisicoes` | Pedidos demais; espere e repita |
| `resposta_parcial` | Contagem incompleta no Datajud |
| `erro_de_gravacao` | O arquivo chegou e nao foi gravado (disco, permissao); encerra o lote |

O HTTP 401 de uma credencial sua (chave do Datajud, token do JusBR ou do PDPJ) sobe como `CredencialRecusadaError`, e nao vira linha.

### Novas tentativas e pausa

O padrao e tentar ate 3 vezes nos status 403, 429, 500, 502, 503 e 504, com espera crescente e respeito ao `Retry-After`; depois sobe `RetryExhaustedError` (de `juscraper.core.exceptions`). Timeout e conexao caida nao sao repetidos, salvo em alguns portais. Ha scrapers com perfil proprio: JusBR, PDPJ e Datajud nao repetem o 403, e JusBR e PDPJ repetem o timeout (ver `references/agregadores.md`). Se um scraper levanta `RetryExhaustedError` com 403 ou 429 varias vezes, aumente `sleep_time` no construtor; se continuar, o bloqueio provavelmente e do IP da rede.

---

## Metodos — Agregadores

Movidos para `references/agregadores.md`. Sumario dos endpoints publicos:

| Agregador | Metodos principais |
|---|---|
| **Datajud** | `listar_processos`, `contar_processos` (`[v0.3.0+]`) |
| **JusBR** | `auth`, `auth_govbr` `[v0.5.0+]`, `cpopg`, `download_documents` |
| **ComunicaCNJ** `[v0.3.0+]` | `listar_comunicacoes` |
| **PDPJ** `[v0.4.0+]` | `auth`, `auth_govbr` `[v0.5.0+]`, `existe`, `cpopg`, `documentos`, `movimentos`, `partes`, `pesquisa`, `contar`, `download_documents` |
| **Falcao** `[v0.5.0+]` | `listar_decisoes` |
| **CNJ** `[unreleased]` | `listar_justica_em_numeros`, `listar_indicadores`, `listar_atos`, `detalhar_atos` |

As funcoes `jus.cjsg`, `jus.cjpg`, `jus.cpopg`, `jus.cposg` e `jus.vinculos` `[unreleased]`, que consultam varios tribunais numa chamada, estao em `references/varios-tribunais.md`.

---

## Validacao de kwargs

Todos os endpoints validam os parametros antes do primeiro pedido. Kwarg desconhecido vira `TypeError` com mensagem amigavel:

```python
>>> tjsp.cjsg(pesquisa='teste', data_juglamento_inicio='2024-01-01')
TypeError: TJSPScraper.cjsg() got unexpected keyword argument(s):
  'data_juglamento_inicio' (você quis dizer 'data_julgamento_inicio'?)
```

A sugestao de typo compara com os campos aceitos. Um valor fora do permitido vira `ValidationError` (subclasse de `ValueError`). Os parametros de um metodo saem de `help(tjsp.cjsg)`.

**Datas:** `"DD/MM/AAAA"`, `"DD-MM-AAAA"`, `"AAAA-MM-DD"`, `"AAAA/MM/DD"`, `date` ou `datetime`. As duas pontas do intervalo entram.

---

## Padrao download/parse

As buscas de jurisprudencia seguem o padrao:

```python
# Combinado (padrao — baixa e devolve a tabela)
df = scraper.cjsg(pesquisa='teste', paginas=range(1, 4))

# Granular (controle sobre a resposta bruta)
raw = scraper.cjsg_download(pesquisa='teste', paginas=range(1, 4))
df = scraper.cjsg_parse(raw)
```

Use o modo granular quando:

- Quiser preservar os arquivos HTML/JSON brutos.
- Precisar reprocessar dados sem baixar novamente.
- Quiser inspecionar a resposta bruta do tribunal.

No eSAJ, `cjsg_download` grava os HTML numa pasta e devolve o caminho; passe `diretorio='./dados_brutos'` para escolher onde (ou `download_path` no construtor). Nos demais tribunais, devolve a lista das respostas em memoria, ou a pasta, com `retomada=`.

---

## Parametro paginas — detalhes

| Valor | Comportamento |
|-------|---------------|
| `range(1, 4)` | Baixa paginas 1, 2, 3 |
| `3` | Equivale a `range(1, 4)` |
| `[1, 3, 5]` | Devolve as paginas 1, 3 e 5. O Datajud e o PDPJ paginam por cursor: percorrem as paginas do meio e as descartam |
| `None` | Baixa TODAS as paginas (usar com cautela) |

A paginacao e **1-based** em todos os scrapers. `[v0.4.0+]` `paginas=[]`, `0`, inteiro ou pagina negativa, `range(0, 3)` e `range` descendente levantam `ValueError` (um `ValidationError` do pydantic) antes de qualquer requisicao.

`[v0.4.0+]` No Datajud, `paginas=range(3, 6)` devolve as paginas 3 a 5: o scraper percorre o prefixo pelo cursor e descarta as paginas nao pedidas.

---

## Utilitarios CNJ

Funcoes auxiliares para manipulacao de numeros de processo no padrao CNJ. Importacao: `from juscraper.utils.cnj import clean_cnj, split_cnj, format_cnj`.

### clean_cnj

```python
clean_cnj('1000149-71.2024.8.26.0346')
# → '10001497120248260346'
```

Remove pontos e tracos, retornando apenas os 20 digitos.

### split_cnj

```python
split_cnj('10001497120248260346')
# → {'num': '1000149', 'dv': '71', 'ano': '2024', 'justica': '8', 'tribunal': '26', 'orgao': '0346'}
```

Divide os 20 digitos nas partes do padrao CNJ. Lanca `ValueError` se nao tiver 20 digitos.

### format_cnj

```python
format_cnj('10001497120248260346')
# → '1000149-71.2024.8.26.0346'
```

Formata os digitos no padrao visual NNNNNNN-DD.AAAA.J.TT.OOOO.

---

## Codigo escrito para versoes antigas

Ate a 0.6.0, quase todos os nomes antigos eram aceitos com `DeprecationWarning`. **A 0.7.0 removeu todos**: um nome antigo de parametro levanta `TypeError`, um valor antigo levanta `ValidationError`, e um filtro passado por posicao levanta `TypeError`. O guia completo esta em `docs/api-conventions.md`, no repositorio do juscraper.

| Use | Nomes removidos |
|----------|---------------------|
| `pesquisa` | `query`, `termo` (o `query` do Datajud, uma query Elasticsearch, e outra coisa e continua) |
| `data_julgamento_inicio` / `_fim` | `data_julgamento_de` / `_ate`, `data_inicio` / `data_fim` |
| `data_publicacao_inicio` / `_fim` | `data_publicacao_de` / `_ate` |
| `paginas` (1-based) | `paginas` 0-based |
| `tamanho_pagina` | `items_per_page` (TJBA), `quantidade_por_pagina` (TJDFT/TJMT), `per_page` (TJES), `qtde_itens_pagina` (TJGO), `linhas_por_pagina` (TJMG) |
| `classe`, `assunto`, `vara` | `classes`, `assuntos`, `varas` (TJSP `cjpg`; `classes` no TJBA; `assuntos` no Datajud); `classe_cnj`, `assunto_cnj` (TJPE); `classe_judicial` (TJES, TJRO); `id_classe_judicial` (TJRN) |
| `id_classe` | `id_classe_judicial` (TJPB) |
| `classe`, `relator`, `orgao_julgador`, `colegiado` no TJRN | `id_classe`, `id_relator`, `id_orgao_julgador`, `id_colegiado` |
| `numero_processo` | `nr_processo` (TJPB, TJRN, TJRO) |
| `relator` | `magistrado` (TJES, TJRO) |
| `buscar_em` | `campo` (STM, TJSC), `inteiro_teor` (STF, TJDFT), `query_scope` (TJPA; retire: o portal ignora a escolha) |
| `retomada` | `checkpoint_dir`, `resume` |
| `data_publicacao_inicio` / `_fim` no TJMT | `data_julgamento_*`: o portal so filtra pela publicacao |

Tambem sairam os filtros que nunca filtraram: `query_type` do TJPA (ligue as palavras com `E`), `especie` do TJRR (filtre a coluna `tipo_decisao`), `jurisdicao` do `cjpg` do TJES (use `comarca`), `tipo_decisoes_monocraticas` do TJBA (`tipo_acordaos=False` traz so as monocraticas) e `method='api'` do TJSP. As colunas `magistrado` do `cjpg` do eSAJ e do TRF6 viraram `relator`.

**O nome diz julgamento, mas o filtro e outro (0.7.0):** `data_julgamento_*` age sobre a juntada no TJES (cores do PJe), sobre a publicacao no TJPI, sobre uma data interna do portal no TJPB (o scraper refiltra pelo julgamento) e sobre a disponibilizacao no `cjpg` do TJSP e do TJMS. Diga na metodologia qual data foi usada.

**Onde nao valem os dois pares, `data_julgamento_*` e `data_publicacao_*`, juntos:**

- **Datajud:** `data_ajuizamento_inicio`/`data_ajuizamento_fim`. Ver `references/agregadores.md`.
- **ComunicaCNJ:** `data_disponibilizacao_inicio`/`data_disponibilizacao_fim`, no DJe.
- **Falcao:** `data_juntada_inicio`/`data_juntada_fim`.
- **TJRJ:** rejeita `data_julgamento_*` e `data_publicacao_*`. Use `ano_inicio`/`ano_fim` (granularidade anual).
- **Demais tribunais** (so um dos pares, ou um par por busca): lista em `references/tribunais.md` §"O que vale para todas as buscas".

---

## O que muda na `main` `[unreleased]`

A `main` unificou nomes. Codigo da 0.7.0 que usa as colunas abaixo precisa de ajuste ao instalar pelo git.

| Onde | Coluna na 0.7.0 | Coluna na `main` |
|---|---|---|
| `cjpg` do TJSP e do TJMS | `id_processo`, `vara`, `decisao` | `processo`, `orgao_julgador`, `inteiro_teor` |
| `basicos` do `cpopg` do eSAJ | `id_processo` | `processo`; todas as tabelas ganham `id_cnj` e `cd_processo` |
| Datajud | `numeroProcesso`, `classe` e `orgaoJulgador` (dicionarios) | `processo`, `classe`, `classe_codigo`, `orgao_julgador`, `orgao_julgador_codigo` |
| ComunicaCNJ | `numero_processo`, `nomeClasse`, `nomeOrgao` | `processo`, `classe`, `orgao_julgador` |
| `pesquisa` do PDPJ | `numero_processo` | `processo` |
| TJDFT | `inteiroTeor` (so nas monocraticas) | `inteiro_teor` |
| TJBA e TJRN | `tipo_decisao` com o rotulo do portal (`'ACORDAO'`, `'Acórdão'`) | `tipo_decisao` com os valores comuns (`'acordao'`); o rotulo vai para `tipo_decisao_portal` |
| TRF3 `cjsg`, acordaos antigos | o paragrafo do resultado em `inteiro_teor` | `decisao`, com `inteiro_teor` vazio |
| TJRS | `tribunal` | `nome_tribunal`; o texto limpo vem na coluna nova `inteiro_teor` (`documento_text` continua) |
| `download_documents` do JusBR | `numero_processo` | `processo`, com a mascara do CNJ |

As datas do eSAJ, que na 0.7.0 vem como texto, sao `datetime.date` na `main`. As buscas ganham `tipo_decisao` com os mesmos valores em todo tribunal (`acordao`, `monocratica`, `sentenca`...) e `instancia` (`segundo_grau` ou `turma_recursal`); o rotulo do portal fica em `tipo_decisao_portal`.

| Parametro na 0.7.0 | Na `main` (o antigo e aceito com aviso ate a 0.9.0) |
|---|---|
| `baixar_sg` (TJSP), `origem` (demais eSAJ) | `segundo_grau=True`, `turmas_recursais=True`. **O padrao mudou:** a busca passa a trazer tambem as turmas recursais |
| `data_julgamento_*` no `cjpg` do TJSP e do TJMS | `data_disponibilizacao_*` |
| `data_julgamento_*` no TJES (cores do PJe) | `data_juntada_*` |
| `data_julgamento_*` no TJPI | `data_publicacao_*` |

**Padroes que mudam:** a mesma chamada pode trazer outra coisa na `main`.

| Onde | Padrao na 0.7.0 | Padrao na `main` |
|---|---|---|
| `base` do STF | `'decisoes'` (monocraticas) | `'acordaos'` |
| `tipo` do TJRO | `['EMENTA']` | `['EMENTA', 'ACÓRDÃO']` |
| `tipo_documento` do `cjpg` do TJTO | `'acordaos'` | `'sentencas'` |
| `tamanho_pagina` | TJBA, TJDFT, TJMG e TRF3, 10; TJES, 20 | TJBA e TJES, 250; TJDFT, 40; TJMG e TRF3, 50 |

`segundo_grau`/`turmas_recursais` valem tambem em TJES, TJGO, TJPA, TJRJ, TJSC, TJTO, TRF2, TRF3 e TRF4 (e no TJBA, que ja os tinha). No TJRJ, o padrao passa a ser todos os anos, competencias e origens.
