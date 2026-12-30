# Tribunais — Matriz de Capacidades e Parametros

Esta reference cobre os tribunais com scraper direto: na 0.7.0, 23 estaduais, 4 TRFs, STF, STM e TSE; na `main`, tambem TJGO, TRF2 e TRF4. Para Datajud, JusBR, ComunicaCNJ, PDPJ, Falcao e CNJ, veja `references/agregadores.md`.

Os parametros e os padroes abaixo sao os da **0.7.0**. O que so vale na `main` esta em linhas com `[unreleased]`.

## Matriz de capacidades

A matriz e gerada da `main` e inclui o que ainda nao saiu no PyPI.

<!-- cobertura-juscraper:tribunais:inicio (gerado por scripts/cobertura_juscraper.py; nao editar a mao) -->

| Tribunal | cjsg | cjpg | cpopg | cposg | Outros metodos |
|---|:---:|:---:|:---:|:---:|---|
| **STF** | - | - | - | - | `baixar_acordaos`, `baixar_documentos_audiencias`, `baixar_pecas`, `consultar_processos`, `contar_decisoes`, `listar_audiencias`, `listar_decisoes`, `listar_estatisticas`, `listar_facetas`, `listar_informativos`, `listar_noticias`, `listar_pecas` |
| **TSE** | sim | - | - | - | `baixar_inteiros_teores` |
| **STM** | sim | - | - | - | `baixar_inteiros_teores`, `baixar_modais`, `listar_processos`, `listar_sessoes`, `movimentacoes`, `pautas` |
| **TJAC** | sim | - | sim | sim | `baixar_acordaos_por_processo`, `vinculos` |
| **TJAL** | sim | - | sim | sim | `baixar_acordaos_por_processo`, `vinculos` |
| **TJAM** | sim | - | sim | sim | `baixar_acordaos_por_processo`, `vinculos` |
| **TJBA** | sim | - | - | - | `baixar_acordaos` |
| **TJCE** | sim | - | sim | sim | `baixar_acordaos`, `vinculos` |
| **TJDFT** | sim | - | - | - | - |
| **TJES** | sim | sim | - | - | - |
| **TJGO** | sim | - | - | - | `baixar_acordaos` |
| **TJMG** | sim | sim | - | sim | `baixar_acordaos`, `baixar_sentencas`, `vinculos` |
| **TJMS** | sim | sim | sim | sim | `baixar_acordaos`, `baixar_sentencas`, `vinculos` |
| **TJMT** | sim | - | - | - | - |
| **TJPA** | sim | - | - | - | - |
| **TJPB** | sim | - | - | - | `baixar_acordaos` |
| **TJPE** | sim | - | sim | - | `vinculos` |
| **TJPI** | sim | - | - | - | `baixar_acordaos` |
| **TJPR** | sim | - | - | - | `baixar_acordaos` |
| **TJRJ** | sim | - | - | - | `baixar_acordaos` |
| **TJRN** | sim | - | - | - | - |
| **TJRO** | sim | - | - | - | - |
| **TJRR** | sim | - | - | - | - |
| **TJRS** | sim | - | - | - | - |
| **TJSC** | sim | - | - | - | `baixar_acordaos`, `listar_diario` |
| **TJSP** | sim | sim | sim | sim | `baixar_acordaos`, `baixar_acordaos_por_processo`, `baixar_sentencas`, `vinculos` |
| **TJTO** | sim | sim | - | - | `baixar_acordaos`, `cjsg_ementa` |
| **TRF1** | - | - | sim | sim | `vinculos` |
| **TRF2** | sim | - | - | - | `baixar_acordaos` |
| **TRF3** | sim | - | sim | sim | `baixar_acordaos`, `vinculos` |
| **TRF4** | sim | sim | - | - | `baixar_acordaos` |
| **TRF5** | - | - | sim | - | `vinculos` |
| **TRF6** | - | - | sim | - | `vinculos` |

<!-- cobertura-juscraper:tribunais:fim -->

**Legenda:** `sim` = implementado | `-` = nao implementado ou so stub que levanta `NotImplementedError`. O STF nao tem `cjsg`: a busca de jurisprudencia e `listar_decisoes`, e a contagem, `contar_decisoes`. O `cjsg_ementa(uuid)` do TJTO baixa a ementa de um documento pelo `uuid` que o `cjsg`/`cjpg` devolvem.

#### O que so existe na `main` `[unreleased]`

| Recurso | Tribunais |
|---|---|
| Scraper inteiro | TJGO, TRF2, TRF4 |
| `cjsg` | TSE |
| `cjpg` e `baixar_sentencas` | TJMG |
| `cpopg` | TJMS |
| `cposg` | TJAC, TJAL, TJAM, TJCE, TJMS |
| `vinculos` | todos os que o tem |
| `baixar_acordaos` | todos, menos TJSP, TJCE e TJMS |
| `listar_diario` | TJSC |
| `listar_facetas_eproc` | TJSP |
| Os metodos do STF alem de `listar_decisoes` e `contar_decisoes` | STF |

O resto da matriz esta na 0.7.0. Nela existem ainda os downloads no singular (`baixar_acordao`, `baixar_acordao_por_processo`, `baixar_sentenca`, `baixar_inteiro_teor`), que sairam na `main`: use os de lote. Ver `references/api.md` §"Baixar o inteiro teor".

#### Plataforma e requisitos

| Tribunal | Plataforma | Requisito e tag |
|---|---|---|
| **TJSP** | eSAJ; eproc por `fonte=` | `fonte` `[v0.7.0+]` |
| **TJAC**, **TJAL**, **TJAM**, **TJCE** | eSAJ | `cpopg` `[v0.7.0+]` |
| **TJMS** | eSAJ | `cjpg` `[v0.6.0+]`; `cpopg` `[unreleased]`, com o Chrome da maquina |
| **TJES** | PJe/Solr API |  |
| **TJTO** | Custom HTML |  |
| **TJBA** | GraphQL |  |
| **TJDFT** | REST API |  |
| **TJGO** | Projudi HTML, atras de Cloudflare Turnstile | `[unreleased]`, com o Chrome da maquina |
| **TJMG** | Custom HTML + captcha | extra `captcha`; `cposg` `[v0.5.0+]` pede o captcha so em parte do dia |
| **TJMT** | REST API |  |
| **TJPA** | BFF REST API |  |
| **TJPB** | PJe/Elasticsearch |  |
| **TJPE** | API +Jurisprudencia; `cpopg` na consulta publica do PJe, atras de AWS WAF | `cjsg` so funciona na `[v0.7.0+]`; `cpopg` `[v0.5.0+]`, com o extra `navegador` quando o WAF desafia |
| **TJPI** | HTML server-rendered |  |
| **TJPR** | HTML form + sessao |  |
| **TJRJ** | ASPX + JSON |  |
| **TJRN** | PJe/Elasticsearch |  |
| **TJRO** | JURIS/Elasticsearch |  |
| **TJRR** | JSF/PrimeFaces |  |
| **TJRS** | Google Search (GSA) |  |
| **TJSC** | eproc HTML |  |
| **TRF1** | API do PJe | `cpopg` `[v0.4.0+]`, mas so a 0.7.0 funciona com o portal atual; `cposg` `[v0.7.0+]`, com o extra `tls` |
| **TRF2**, **TRF4** | eproc (jurisprudencia) | `[unreleased]` |
| **TRF3** | API do PJe; `cjsg` no portal web.trf3 | `cpopg` `[v0.4.0+]` e `cposg` `[v0.6.0+]`, com o extra `tls`; `cjsg` `[v0.5.0+]` |
| **TRF5** | PJe ConsultaPublica | `[v0.4.0+]` |
| **TRF6** | eproc/SJMG + captcha textual | `[v0.4.0+]`, extra `captcha` |
| **STF** | API do portal + AWS WAF | `[v0.4.0+]`; extra `navegador` ou `waf_token` so quando o portal desafia |
| **STM** | Consulta Judicial Unificada da JMU (HTML), atras de WAF que recusa por IP; sessoes e pautas no eproc | `cjsg` `[v0.6.0+]`; o resto `[v0.7.0+]` |
| **TSE** | Servicos REST do portal de jurisprudencia | inteiro teor e catalogos `[v0.6.0+]`; busca `[unreleased]`, com o Chrome da maquina |

Os extras estao em `references/api.md` §Instalacao. "Com o Chrome da maquina" quer dizer que o scraper abre uma janela do Chrome, do Chromium ou do Edge para gerar o token do captcha: nao roda no Colab, em CI nem em servidor sem tela.

### Tribunais sem scraper

`jus.scraper()` levanta erro com a explicacao para os tres:

- **TJSE**: a busca exige o Cloudflare Turnstile, com clique de uma pessoa.
- **TJMA**: exige captcha de texto e reCAPTCHA v2, validados no servidor.
- **TJAP**: teve scraper ate a 0.6.0. A busca passou a exigir o Turnstile com clique de uma pessoa, e o scraper saiu na 0.7.0.

Os metadados de processo dos tres continuam no Datajud. O **TJGO** nao tem scraper na 0.7.0 (saiu pelo mesmo motivo) e voltou na `main` `[unreleased]`. Para TRF2 e TRF4, `cpopg` e `cposg` levantam `NotImplementedError`: a consulta processual deles exige o Turnstile.

---

## O que vale para todas as buscas

**Nomes de parametro:** use os canonicos (`pesquisa`, `tamanho_pagina`, `classe`, `assunto`, `vara`, `numero_processo`, `relator`). Os antigos levantam `TypeError` na 0.7.0; a lista esta em `references/api.md` §"Codigo escrito para versoes antigas".

**Filtros de id em eSAJ aceitam `int | str | list[int|str]` `[v0.4.0+]`:** `tjsp.cjsg('...', classe=[417], assunto=[3607, 5885])`. Os ids saem de `listar_classes`, `listar_assuntos`, `listar_orgaos`, `listar_relatores`, `listar_comarcas` e, no `cjpg` de TJSP e TJMS, `listar_varas`.

**Filtros por nome, fora do eSAJ:** na 0.7.0, o nome so e conferido em parte dos tribunais. Onde nao e, um nome errado devolve zero resultados, sem erro: copie o valor da coluna de uma busca anterior e nao conclua que nao ha decisoes.

| Na 0.7.0 | Tribunais e filtros |
|---|---|
| Nome conferido: acento e caixa nao importam, e o que nao existe levanta `ValueError` com os parecidos | TJMG (`orgao_julgador`, `relator`, `classe`, `assunto`); TJRR (`relator`, `classe`); TJBA (`relatores`); TJPE (`relator`); TJPA (`tipo`, `origem`); TRF3 (`orgao_julgador`, `sistema_interamericano`) |
| Nome sem conferencia, na grafia do portal | TJES, TJPI, TJRN, TJMT e STM; TJPA (`relator`, `orgao_julgador_colegiado`, `classe`); TJRO (`relator`, `classe`); TRF3 (`relator`, `classe`) |
| So codigo ou id do portal | TJRS (`classe`, `assunto`, `orgao_julgador`, `relator`); TJPB (`id_*`); TJRO (`orgao_julgador`, `orgao_julgador_colegiado`); TJBA (`orgaos`, `classe`); TJRJ (`orgao_codigo`, `magistrado_codigo`); TJRR (`orgao_julgador`, como `PRIMEIRA_TURMA_CIVEL`); TJPE (`classe` e `assunto`, codigo CNJ) |

`[unreleased]` Na `main`, quase todos aceitam o nome e o conferem. Continuam sem conferencia os do TJMT e `relator` e `classe` do TRF3; so por codigo, `classe` e `assunto` do TJPE, `assunto` do TJRS e `id_classe` do TJPB.

**Datas:** `'DD/MM/AAAA'`, `'DD-MM-AAAA'`, `'AAAA-MM-DD'`, `'AAAA/MM/DD'`, `datetime.date` ou `datetime.datetime`.

**Auto-completar datas parciais `[v0.4.0+]`:** quando o usuario informa apenas `data_*_inicio`, `data_*_fim` vira a data atual. Quando informa apenas `data_*_fim`, `data_*_inicio` vira `01/01/1990` (menos no STF, que deixa a ponta aberta). Um `UserWarning` sugere passar a data explicitamente.

**Mais de uma palavra em `pesquisa`:** a maioria dos portais exige todas; TJBA, TJES, TJRO, TJTO e Falcao aceitam qualquer uma (medicao do juscraper em 12/2026). Ponha a expressao entre aspas (no TJPB, elas nao mudam a busca). Antes de juntar ou comparar tribunais, leia `references/varios-tribunais.md` §"Os portais nao sao iguais", que vale nas duas versoes.

**Tribunais que nao aceitam os dois tipos de data:**

- **TJBA** e **TJMT**: so `data_publicacao_*`.
- **TJSP**, **TJES**, **TJPB**, **TJPE**, **TJPI**, **TJRN**, **TJRO** e **TJTO**: so `data_julgamento_*`. No TJES, no TJPB e no TJPI, o portal aplica o filtro a outra data (ver cada um).
- **TJRR** e **TRF3**: um par por busca.
- **TJRJ**: nenhum dos dois; a granularidade e anual, com `ano_inicio`/`ano_fim`.
- **TJGO** `[unreleased]`: so `data_publicacao_*`.

---

## Onde esta o texto da decisao

A busca de quase todo tribunal traz a ementa. A coluna com o texto inteiro, quando existe, muda de nome:

| Busca | Na 0.7.0 | Na `main` `[unreleased]` |
|---|---|---|
| TJSP e TJMS `cjpg` (sentenca) | `decisao` | `inteiro_teor` |
| TJES `cjsg` | `acordao`; monocraticas (`core='pje2g_mono'`) e `cjpg`, `inteiro_teor` | igual |
| TJPE | `acordao`; monocraticas, `decisao` | igual |
| TJBA | `ementa`, que costuma ser a decisao inteira | `inteiro_teor` (menos os acordaos do PJe) |
| TJRO | `ementa`; os acordaos so com `tipo=['ACÓRDÃO']` | `inteiro_teor`, na linha do tipo `ACÓRDÃO` |
| TJSC, monocraticas, sentencas e despachos | `decisao` | igual |
| TJSP com `fonte='eproc'`, monocraticas | `decisao` | igual |
| TJPI, decisoes terminativas | `inteiro_teor` (nos acordaos, ela so repete a ementa) | `inteiro_teor`; nos acordaos, vazia |
| TRF3 | `inteiro_teor`; em quase todos os acordaos ate 2016, so o paragrafo do resultado | `inteiro_teor`, vazia nesses |
| TJRS | `documento_text` (em Base64 nas decisoes do eproc) | `inteiro_teor` |
| TJDFT | `inteiroTeor`, so nas monocraticas | `inteiro_teor` |
| STF, monocraticas | `decisao_texto` | igual |
| STF, acordaos | so `ementa` | `inteiro_teor`; quase sempre vazia ate 2011 |
| Falcao | HTML em `textoAcordao`, `textoSentenca` e afins | `inteiro_teor` |
| TJMT, TJRN, TJRR, TJTO | so `ementa` (o TJTO, nem isso: `cjsg_ementa(uuid)`) | `inteiro_teor` |
| TJPR | so `ementa` | `inteiro_teor`, com `incluir_inteiro_teor=True` |

Nos demais, o texto vem em PDF ou HTML pelos downloads (`references/api.md` §"Baixar o inteiro teor"). No `dataframeit`, passe `text_column=` com o nome certo.

---

## Parametros da cjsg por tribunal

Todos os tribunais aceitam `pesquisa` e `paginas`. Os filtros adicionais variam.

### Tribunais eSAJ (TJAC, TJAL, TJAM, TJCE, TJMS, TJSP)

Compartilham a mesma estrutura de parametros:

```python
scraper.cjsg(
    pesquisa='dano moral',            # str; "" para buscar so por filtros
    paginas=range(1, 4),              # 1-based
    ementa=None,                      # termo exigido na ementa, somado a pesquisa
    numero_recurso=None,              # todos os acordaos de um processo (no TJSP, desde a 0.6.0)
    classe=None,                      # id de listar_classes(), ou lista
    assunto=None,                     # id de listar_assuntos(), ou lista
    comarca=None,                     # id de listar_comarcas(), ou lista
    orgao_julgador=None,              # id de listar_orgaos(), ou lista
    relator=None,                     # id de listar_relatores(), ou lista [v0.7.0+]
    juiz_prolator=None,               # id de listar_juizes_prolatores(), ou lista [v0.7.0+]
    data_julgamento_inicio=None,      # aceita DD/MM/AAAA, AAAA-MM-DD, etc.
    data_julgamento_fim=None,
    data_publicacao_inicio=None,      # nao no TJSP (TypeError)
    data_publicacao_fim=None,         # nao no TJSP
    origem='T',                       # 'T' (2o grau) ou 'R' (turma recursal); no TJSP, baixar_sg
    tipo_decisao='acordao'            # 'acordao' ou 'monocratica'
)
```

**Construtor eSAJ:** `(verbose=0, download_path=None, sleep_time=1.0)`. TJSP usa `sleep_time=0.5`.

`[unreleased]` Na `main`, `segundo_grau` e `turmas_recursais` substituem `origem` e `baixar_sg`, e o padrao passa a incluir as turmas recursais: quem quer so o tribunal passa `turmas_recursais=False`. A coluna `instancia` diz de quem e cada decisao.

**Auto-chunk para janelas longas `[v0.3.0+]`:** o eSAJ so aceita ate um ano por busca. Um periodo maior em `data_julgamento_*` e dividido em anos-calendario, e as partes sao juntadas sem repeticao. Se um ano falha, os demais sao baixados e, no fim, sobe `ColetaParcialError`, com o que veio em `.resultado`. Com `auto_chunk=False`, o periodo longo levanta `ValueError`. Veja `references/tjsp.md` para detalhes.

**Acordaos em PDF:** `baixar_acordaos` em TJSP, TJCE e TJMS, e `baixar_acordaos_por_processo` em TJSP, TJAC, TJAL e TJAM. Versoes, e o aviso sobre o TJCE, em `references/api.md` §"Baixar o inteiro teor".

**`cpopg` de TJAC, TJAL, TJAM e TJCE `[v0.7.0+]`:** as mesmas tabelas do TJSP (ver `references/tjsp.md` §Retorno). Processo que esta em outro sistema nao aparece no eSAJ e sai `nao_encontrado`: o eproc no TJAC, o Projudi no TJAM, o PJe no TJCE.

**Notas TJSP:** no lugar de `origem` o TJSP usa `baixar_sg`; `count_only=True`, que conta antes da coleta, vale para toda a familia eSAJ. O `cjpg` do TJMS `[v0.6.0+]` tem os filtros, as colunas, o auto-chunk e o `count_only` do `cjpg` do TJSP, sem `fonte` e sem o limite de 120 caracteres de `pesquisa`, alem de `listar_varas()` e `grau="1"` em `listar_classes()`/`listar_assuntos()`/`listar_relatores()`. Ver `references/tjsp.md`.

**Guard de tamanho de `pesquisa` em TJSP `[v0.3.0+]`:** mais de 120 caracteres levanta `QueryTooLongError` (subclasse de `ValueError`) antes do HTTP.

### TJRS

```python
tjrs.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    classe=None, orgao_julgador=None, relator=None,   # codigo do portal: colunas cod_classe_cnj, cod_org_julg, cod_relator
    assunto=None,                       # codigo do portal; um nome levanta erro, aqui e nos tres acima
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None,
    tipo_processo=None,
    secao=None                          # 'civel', 'crime'
)
```

`[unreleased]` Na `main`, o `cjsg` ganha `buscar_em` e `numero_processo`, e `classe`, `orgao_julgador` e `relator` aceitam o nome. Com `buscar_em='inteiro_teor'`, o portal nao acha as decisoes do eproc, que comecam em 2019.

### TJPR

```python
tjpr.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None,
    incluir_corte_idh=False             # [v0.6.0+] True mantem os precedentes da Corte IDH que o portal mistura
)
```

A busca padrao procura na ementa e deixa de fora as monocraticas sem ementa. `[unreleased]` Na `main`, o `cjsg` ganha `buscar_em='inteiro_teor'`, `numero_processo` e `incluir_inteiro_teor=True` (coluna `inteiro_teor`, sem pedido a mais).

### TJDFT

```python
tjdft.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    sinonimos=True,
    espelho=True,
    buscar_em='ementa',                 # [v0.6.0+] 'inteiro_teor' soma o texto completo ao espelho
    tamanho_pagina=40,                  # o maximo e o padrao na main; o da 0.7.0 e 10
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None
)
```

O texto inteiro dos acordaos so vem na `main` `[unreleased]` (coluna `inteiro_teor`). A coluna `decisao` e so o resultado do julgamento.

### TJES

```python
tjes.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    core='pje2g',                       # 'pje2g', 'pje2g_mono', 'legado', 'turma_recursal_legado'
    busca_exata=False,
    relator=None,
    orgao_julgador=None,
    classe=None,
    jurisdicao=None, assunto=None,      # jurisdicao: 'Tribunal de Justiça' ou 'Turma Recursal'
    ordenacao=None,                     # ex.: 'dt_juntada desc'; None = relevancia
    tamanho_pagina=250,                 # o padrao na main; o da 0.7.0 e 20
    data_julgamento_inicio=None, data_julgamento_fim=None,
)
# cjpg usa core='pje1g' e tem comarca= [v0.7.0+] no lugar de jurisdicao
tjes.cjpg(pesquisa='...', paginas=range(1, 4), comarca='Vitória')
```

**Gotchas:**

- Rejeita `data_publicacao_*` com `TypeError`.
- **O filtro `data_julgamento_*` age sobre a data da juntada** (coluna `dt_juntada`) nos cores do PJe, e nao sobre o julgamento. `[unreleased]` Na `main` ele se chama `data_juntada_*` nesses cores.
- O core padrao so traz acordaos. Monocraticas: `core='pje2g_mono'`. Decisoes antigas: `legado` e `turma_recursal_legado`, que recusam os filtros que nao tem.

### TJTO

```python
tjto.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    tipo_documento='acordaos',          # 'acordaos', 'decisoes', 'sentencas'
    ordenacao='DESC',                   # 'DESC', 'ASC', 'RELEV'
    numero_processo=None,
    soementa=False,                     # buscar so na ementa
    data_julgamento_inicio=None, data_julgamento_fim=None
)
# cjpg tem os mesmos parametros: passe tipo_documento='sentencas' (o padrao da 0.7.0 e 'acordaos')
# metodo extra: tjto.cjsg_ementa(uuid) para buscar ementa completa
```

A busca da 0.7.0 nao traz ementa nem texto: a ementa vem de `cjsg_ementa(uuid)`, um pedido por documento. `[unreleased]` Na `main`, `ementa` e `inteiro_teor` ja vem na busca, sem pedido a mais.

### TJBA

```python
tjba.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    numero_recurso=None,
    orgaos=None,                        # id do orgao, ou lista
    relatores=None,                     # nome do relator, ou lista
    classe=None,                        # id da classe, ou lista
    data_publicacao_inicio=None,
    data_publicacao_fim=None,
    segundo_grau=True,
    turmas_recursais=True,
    tipo_acordaos=True,                 # False traz so o que o portal rotula de monocratica
    ordenado_por='dataPublicacao',      # ou 'relevancia'
    tamanho_pagina=250,                 # o padrao na main; o da 0.7.0 e 10
    auto_chunk=True                     # [v0.6.0+] teto de 10.000: divide por data de publicacao
)
```

- **Filtra por data de publicacao**, e nao de julgamento.
- **Mais de um id em `orgaos` ou `classe`:** passe lista; na `main` `[unreleased]` valem tambem os nomes.
- **Acordaos do SAJ rotulados de monocraticas:** as decisoes que vieram do sistema antigo das Camaras (ate 2022) saem como `DECISAO_MONOCRATICA`, mas sao acordaos. Nao conte monocraticas por esse rotulo.

### TJMT

```python
tjmt.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    tipo_consulta='Acordao',            # ou 'DecisaoMonocratica'
    relator=None, orgao_julgador=None,  # nome exato, sem conferencia
    classe=None,                        # nome exato, ou lista
    tipo_processo=None,                 # 'Civel' ou 'Criminal'
    thesaurus=False,
    tamanho_pagina=10,
    data_publicacao_inicio=None,
    data_publicacao_fim=None,
    auto_chunk=True                     # [v0.6.0+] teto de 10.000
)
```

**Gotcha `[v0.6.0+]`:** `data_julgamento_*` virou `data_publicacao_*`, porque e a publicacao que o portal filtra. O nome antigo levanta `TypeError`. As monocraticas mais antigas nao tem data de publicacao e ficam fora de qualquer busca com data.

### TJPA

```python
tjpa.cjsg(
    pesquisa='...',                     # 'furto E roubo' exige as duas; soltas, basta uma
    paginas=range(1, 4),
    relator=None, orgao_julgador_colegiado=None,
    classe=None, assunto=None,
    origem=None,                        # str ou list
    tipo=None,                          # 'acórdão' ou 'decisão monocrática'
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None,
    sort_by='datajulgamento',           # ou 'datapublicacao', 'relevancia'
    sort_order='desc',
    auto_chunk=True                     # [v0.7.0+] teto de 10.000
)
```

`query_type` e `query_scope` sairam: o portal ignora os dois e procura na ementa e no inteiro teor. O indice tem datas de julgamento impossiveis (ano 8201), que vem primeiro na ordem padrao.

### TJPB

```python
tjpb.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    numero_processo=None,
    id_classe=None,                     # id interno da classe no PJe
    id_orgao_julgador=None,             # id interno do PJe (nome so na main [unreleased])
    id_relator=None,                    # id interno do PJe (nome so na main [unreleased])
    id_origem='8,2',                    # '8' turmas recursais, '2' Pleno e camaras
    decisoes=False,                     # True = so as monocraticas
    data_julgamento_inicio=None, data_julgamento_fim=None,
    auto_chunk=True                     # [v0.6.0+] teto de 10.000
)
```

O portal filtra por uma data interna de liberacao, e nao pela do julgamento; o scraper refiltra o resultado por `data_julgamento`. A `ementa` vem cortada em 500 caracteres.

### TJPE

**`cpopg` `[v0.5.0+]`:** consulta publica do PJe de 1o grau (`pje.cloud.tjpe.jus.br/1g/`), com o mesmo retorno do `cpopg` dos TRFs (DataFrame, uma linha por processo), inclusive `download_pecas=True` e `diretorio=...`. Processo sob segredo de justica nao aparece e sai como linha so com `id_cnj`. O site fica atras de AWS WAF intermitente: o cookie `aws-waf-token` e obtido com Playwright (extra `navegador` + `playwright install chromium`) so quando o desafio aparece; sem Playwright, `ExtraAusenteError` quando o WAF desafia. Desafio repetido ou cookie nao obtido levanta `WafChallengeError` (subclasse de `BotChallengeBlockedError`) e interrompe o lote.

`cjsg`:

```python
tjpe.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    data_julgamento_inicio=None,
    data_julgamento_fim=None,
    relator=None,                       # nome inteiro
    classe=None,                        # codigo CNJ: '198' e apelacao civel
    assunto=None,                       # codigo CNJ
    meio_tramitacao=None,               # 'FISICO' ou 'ELETRONICO'
    tipo_decisao='acordaos',            # 'acordaos', 'monocraticas', 'todos'
    auto_chunk=True                     # [v0.7.0+] teto de 10.000
)
```

O TJPE levou a pesquisa para o +Jurisprudencia em dezembro de 2026, e a consulta antiga responde vazio a toda busca: com o juscraper 0.6.0 ou anterior, o `cjsg` volta sem resultados. Atualize para a 0.7.0.

### TJPI

```python
tjpi.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    tipo=None,                          # 'Acórdão', 'Decisão Terminativa', 'Súmula', 'Tese de Turma de Uniformização'
    relator=None, classe=None, orgao=None,
    data_julgamento_inicio=None,
    data_julgamento_fim=None
)
```

`pesquisa` e obrigatoria. **O filtro de data age sobre a publicacao**, embora se chame `data_julgamento_*`; `[unreleased]` na `main` ele se chama `data_publicacao_*`.

### TJRN

```python
tjrn.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    numero_processo=None,
    classe=None,                        # nome, como 'APELAÇÃO CÍVEL'
    orgao_julgador=None,                # nome
    relator=None, colegiado=None,       # nomes
    sistema=None,                       # 'PJE', 'SAJ' ou None
    decisoes=None,                      # 'Acórdão', 'Decisão' (monocraticas) ou 'Sentença'
    jurisdicoes=None,                   # 'TJ' ou 'TR'; so com o 2o grau
    grau=None,                          # '1' ou '2'
    buscar_em='ementa',                 # [v0.6.0+] ou 'inteiro_teor'
    data_julgamento_inicio=None,
    data_julgamento_fim=None
)
```

- `classe`, `orgao_julgador`, `relator` e `colegiado` substituem `id_classe`, `id_orgao_julgador`, `id_relator` e `id_colegiado` `[v0.7.0+]`: o portal sempre quis o nome.
- **Sentencas e monocraticas quase nunca tem ementa:** busque com `buscar_em='inteiro_teor'`, senao somem do resultado.
- **Coluna `data_julgamento`** vem de `dt_assinatura_teor` (`dt_julgamento` nao existe no indice Elasticsearch do TJRN).

### TJRO

```python
tjro.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    tipo=None,                          # list; default ['EMENTA']. Outros: 'ACÓRDÃO', 'DECISÃO', 'SENTENÇA', 'VOTO'
    numero_processo=None,
    relator=None,
    orgao_julgador=None, orgao_julgador_colegiado=None,
    classe=None,
    instancia=None,                     # list, como [2] ou [1, 2]
    termo_exato=False,
    data_julgamento_inicio=None,
    data_julgamento_fim=None,
    auto_chunk=True                     # [v0.6.0+] teto de 10.000
)
```

Cada documento do julgamento (ementa, acordao, voto) e uma linha. Na 0.7.0, o texto de todos os tipos sai em `ementa`. `[unreleased]` Na `main`, o padrao e `['EMENTA', 'ACÓRDÃO']`, e o texto dos acordaos sai em `inteiro_teor`: o mesmo julgamento ocupa duas linhas. Para so as ementas, `tipo=['EMENTA']`.

### TJRR

```python
tjrr.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    relator=None,                       # nome regimental, ou lista
    orgao_julgador=None,                # list
    classe=None,                        # [v0.7.0+] especie de recurso
    numero_processo=None,               # [v0.7.0+]
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None   # [v0.7.0+]; um par de datas por busca
)
```

Acordaos e monocraticas vem juntos, separados pela coluna `tipo_decisao`. O portal pagina as duas listas a parte: a pagina `n` traz a pagina `n` de cada uma, ate 20 linhas. Data anterior a 01/01/2006 e recusada. `[unreleased]` Com `diretorio=`, a busca baixa o PDF das monocraticas.

### TJSC

```python
tjsc.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    buscar_em='ementa',                 # [v0.6.0+] ou 'inteiro_teor'
    processo=None,
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None
)
```

**Monocraticas, sentencas e despachos quase nunca tem ementa** e so aparecem com `buscar_em='inteiro_teor'`. `[unreleased]` `tipo_documento` filtra pelo tipo, e `listar_diario(pesquisa, caderno=..., data_disponibilizacao_inicio=..., data_disponibilizacao_fim=...)` busca no Diario da Justica do TJSC desde julho de 2006: uma linha por pagina do diario, e nao por ato, 20 por pedido. Restrinja pelo periodo ou pelo caderno.

### TJGO `[unreleased]`

Fora da 0.7.0: o portal passou a exigir o Cloudflare Turnstile em 12/11/2026. O scraper da `main` gera o token com o Chrome da maquina.

```python
with jus.scraper('tjgo') as tjgo:       # fecha a janela do Chrome no fim
    df = tjgo.cjsg(
        pesquisa='...',
        paginas=range(1, 4),
        segundo_grau=True, turmas_recursais=True,
        id_area=0,                      # 0 todas / 1 civel / 2 criminal
        id_serventia_subtipo=0,         # codigo do seletor "Orgao"
        numero_processo=None,
        tamanho_pagina=50,
        data_publicacao_inicio=None,    # DD/MM/AAAA ou AAAA-MM-DD
        data_publicacao_fim=None
    )
    df = tjgo.baixar_acordaos(df.head(5), 'pdfs')   # um pedido por decisao: filtre antes
```

- Use um scraper so para varias buscas. Muitas aberturas seguidas do Chrome bloqueiam o IP por uns 15 minutos.
- Rejeita `data_julgamento_inicio`/`fim` com `TypeError`: o Projudi so filtra pela publicacao, e a busca nao da a data do julgamento.
- A busca nao diz se a decisao e acordao ou monocratica.
- O portal so entrega os 10.000 primeiros resultados, sem divisao automatica: divida por `data_publicacao_*`.
- Faltam no portal quase todas as decisoes publicadas de 22/03/2021 a 27/10/2022. Uma busca que passa por esse periodo levanta `PaginaInesperadaError`: colete antes e depois dele em buscas separadas.

### TJMG `[v0.3.0+]`

Captcha numerico de 5 digitos, uma vez por sessao, resolvido automaticamente via `txtcaptcha`. Requer `pip install 'juscraper[captcha]'`.

**`cposg` `[v0.5.0+]`:** consulta processual de 2o grau; pede o captcha em parte do dia. Aceita CNJ (20 digitos) ou o numero TJMG de 17 digitos (`processo_interno` do `cjsg`), um ou uma lista, e devolve DataFrame com uma linha por recurso: classe, assunto, camara (`orgao_julgador`), situacao, datas, `motivo_falha` e a coluna `partes` (lista de `{tipo, nome, baixa, advogados}`, com nome e OAB). Recurso em segredo de justica vem com `segredo_justica=True` e sem partes.

```python
tjmg.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    pesquisar_por='ementa',             # 'ementa' ou 'acordao' (inteiro teor)
    order_by=2,                         # 2 data julgamento / 1 data publicacao / 0 precisao
    tamanho_pagina=50,                  # 10, 20 ou 50; 50 poupa pedidos e e o padrao na main (0.7.0: 10)
    orgao_julgador=None,                # [v0.7.0+] nome, ou lista: '1ª CÂMARA CÍVEL'
    relator=None,                       # [v0.7.0+] nome, ou lista
    classe=None,                        # [v0.7.0+] nome, ou lista
    assunto=None,                       # [v0.7.0+] caminho: 'CIVIL > Responsabilidade'
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None,
    auto_chunk=True                     # [v0.7.0+]
)
```

**Construtor:** `(sleep_time=1.0, politica=None)`.

**Gotchas:**

- O portal nao lista busca com mais de cerca de **5.000 resultados**: responde "muitos resultados", so com o total. Com `paginas=None`, a busca e dividida por data de julgamento; com `paginas` explicito, levanta `ValueError`. Um dia que sozinho passa do teto nao vem.
- Exige `pesquisa`, `orgao_julgador` ou `relator`.
- Cada pedido leva de alguns segundos a mais de um minuto.
- A tabela nao traz orgao julgador nem assunto.

`[unreleased]` `base='monocraticas'`, `'vice_presidencia'`, `'turmas_recursais'` ou `'turmas_recursais_pje'` buscam as decisoes que nao sao acordaos do tribunal; `numero_processo` traz todos os acordaos de um processo; `cjpg` busca sentencas, quase so antigas ("dano moral" tinha 71.112 de 2016 e 3 de 2025).

### TJRJ

Backend ASPX com reCAPTCHA renderizado, mas **nao validado server-side**.

```python
tjrj.cjsg(
    pesquisa='...',
    paginas=range(1, 4),
    ano_inicio=None,                    # str | int — granularidade anual
    ano_fim=None,                       # str | int
    competencia=None,                   # '1' civel (o que vem sem valor) / '2' criminal / '3' fazendaria (so na Turma Recursal)
    origem='1',                         # '1' 2a instancia, '2'/'3' Alcada Civel/Criminal (1975-1998), '4' Turma Recursal, '5' Conselho da Magistratura
    tipo_acordao=True,                  # bool
    tipo_monocratica=True,              # bool
    magistrado_codigo=None,             # str — codigos separados por ';'
    orgao_codigo=None                   # str — codigos separados por ';'
)
```

**Construtor:** `(sleep_time=1.0, politica=None)`.

**Gotchas:**

- **Rejeita `data_julgamento_*` e `data_publicacao_*` com `TypeError`** — o backend ASPX so expoe granularidade anual via `ano_inicio`/`ano_fim`.
- **Sem `ano_inicio`/`ano_fim`, a 0.7.0 busca so o ano corrente**, na competencia civel da 2a instancia. Passe os anos e a competencia que a pesquisa precisa.
- `pesquisa` e obrigatoria.
- Cada linha e um processo, e pode reunir mais de uma decisao dele.
- `[unreleased]` Na `main`, sem filtro vem todos os anos, competencias e origens, e uma contagem custa 17 pedidos. A coluna `decisoes` lista todas as decisoes de cada processo.

### TRF3 — `cjsg` `[v0.5.0+]`

Portal `web.trf3.jus.br/jurisprudencia`. Exige `pesquisa` ou um filtro. Filtros: `base` (`acordaos`, default; `turmas_recursais`; `monocraticas`; `monocraticas_turmas_recursais`), `numero_processo`, `relator` e `classe` (texto na grafia do portal, como `"NERY JUNIOR"` ou `"AI - AGRAVO DE INSTRUMENTO"`, sem conferencia do nome), `orgao_julgador`, `ementa`, `indexacao`, `numero_classe`, `legislacao` e `sistema_interamericano` `[v0.6.0+]`, `tamanho_pagina` (`10`, `30` ou `50`; `50` e o padrao na main) e **um** par de datas: `data_julgamento_*` ou `data_publicacao_*`. Passar os dois pares levanta `ValueError`, assim como `ementa` ou `indexacao` nas bases de monocraticas. O perfil HTTP da busca esta em `jus.scraper('trf3').perfis_http['cjsg']`; para dar mais tempo de leitura, `jus.scraper('trf3', politica={'cjsg': {'timeout': (10, 120)}})` (campos em `references/agregadores.md` §"Politica HTTP").

A lista traz `ementa` e `inteiro_teor`, mas em quase todos os acordaos ate 2016, e em parte dos de 2017 a 2023, o portal so manda o paragrafo do resultado, que a 0.7.0 poe em `inteiro_teor`. `[unreleased]` Na `main`, esse paragrafo vai para `decisao`, `inteiro_teor` fica vazio, e `baixar_acordaos` baixa o documento.

### TRF2 e TRF4 — `cjsg` `[unreleased]`

Jurisprudencia do eproc dos dois tribunais, sem captcha e sem extra. No TRF4 ha tambem `cjpg`.

```python
trf4 = jus.scraper('trf4')              # ou 'trf2'
df = trf4.cjsg(
    pesquisa='...',                     # palavras soltas = todas; aspas = frase; 'ou', 'não', 'prox' e '*'
    paginas=1,                          # 500 decisoes por pagina (7 a 11 MB)
    buscar_em='inteiro_teor',           # padrao; 'ementa' ou 'caput'
    segundo_grau=True, turmas_recursais=True,
    tipo_documento=None,                # nome do tipo, ou lista
    classe=None, relator=None, orgao_julgador=None,   # nomes, ou listas
    processo=None,
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None, data_publicacao_fim=None,
    so_precedentes_relevantes=False,
    agrupar_resultados=False            # no site do TRF4 vem marcado, e a contagem de la sai menor
)
df = trf4.baixar_acordaos(df.head(5), 'docs')   # HTML; um pedido por decisao: filtre antes
```

- **O que ha no acervo** (documentacao do juscraper, 26/12/2026): TRF2, 933.677 documentos desde maio de 2018, com volume cheio so a partir de 2020; TRF4, 5.518.071 desde 1989, com volume cheio a partir de 2007. Uma serie do TRF2 que atravesse 2018 a 2020 mostra a troca de sistema, e nao o movimento do tribunal.
- **Sentencas do TRF4:** o `cjpg` tem so 279, quase todas de 2026. Nao servem de amostra do 1o grau.
- Monocraticas nao tem ementa e so aparecem com a busca no inteiro teor, o padrao.
- A coluna `decisao` traz o texto das monocraticas e, nos acordaos, so o resultado.

### TRF1 e TRF3 — `cpopg` e `cposg`; TRF5 — `cpopg`

`cpopg` `[v0.4.0+]`, mas no TRF1 so a 0.7.0 funciona; `cposg` do TRF3 `[v0.6.0+]` e do TRF1 `[v0.7.0+]`.

```python
trf1 = jus.scraper('trf1')   # ou 'trf3', 'trf5'
df = trf1.cpopg(
    id_cnj='1003063-27.2023.4.01.3304',  # str ou list[str]
    download_pecas=True,
    diretorio='dados/trf1_pecas'
)
df2 = trf1.cposg('1003063-27.2023.4.01.3304')   # extra tls
```

**Construtor:** `(verbose=0, download_path=None, sleep_time=1.0)`.

**Retorna:** `pd.DataFrame` com uma linha por processo. Colunas: `id_cnj`, `processo`, `classe`, `assunto`, `data_distribuicao`, `orgao_julgador`, `jurisdicao`, `endereco_orgao`, `polo_ativo`, `polo_passivo`, `movimentacoes`, `documentos` e `motivo_falha`; no TRF1 e no TRF3, tambem `orgao_julgador_colegiado` e `outros_interessados`. Processo nao encontrado no portal publico devolve linha so com `id_cnj`, e na 0.7.0 com `motivo_falha` vazio (na `main` `[unreleased]`, `nao_encontrado`). Com `download_pecas=True`, o scraper baixa cada peca para `<diretorio>/<cnj>/<id>.pdf` (TRF1 e TRF3) ou `.html` (TRF5) e adiciona as colunas `pecas`, com os caminhos, e `pecas_falhas`. A peca que ja esta na pasta nao e pedida de novo.

**Movimentacoes e documentos vem completos:** o scraper percorre as paginas das duas tabelas, e `download_pecas=True` nao para nas primeiras 15 pecas.

**Situacao de cada um:**

- **TRF1:** o portal antigo saiu do ar em novembro de 2026. So a 0.7.0 le o atual; o `cpopg` nao pede extra, e o `cposg` pede o extra `tls`.
- **TRF3:** `cpopg` e `cposg` pedem o extra `tls`. Segundo a documentacao do juscraper, o `cpopg` esta bloqueado pela Akamai desde 15/11/2026, tambem para um navegador comum (verificado em 23/12/2026): todas as linhas saem `bloqueio_anti_bot`. O `cposg` e o `cjsg` funcionam.
- **TRF5:** sem extra. `[unreleased]` Na `main`, o processo que nao foi migrado para o PJe 2.x e procurado no PJe 1.x, com o extra `captcha`.

**Gotcha:** o bloqueio anti-robo encerra o lote, e as linhas seguintes recebem o mesmo motivo. Reduza o ritmo, tente outro horario ou IP, ou use o Datajud quando bastarem metadados.

### TRF6 — `cpopg` via eproc/SJMG `[v0.4.0+]`

O TRF6 acessa o eproc de 1º grau da Seção Judiciaria de Minas Gerais (`https://eproc1g.trf6.jus.br/eproc/`). O formulario exige captcha textual em imagem PNG embutida no HTML e validada server-side; o scraper resolve via `txtcaptcha` e refaz o GET do form a cada tentativa porque o captcha e vinculado ao cookie `PHPSESSID`.

```python
trf6 = jus.scraper('trf6', max_captcha_attempts=3)
df = trf6.cpopg(id_cnj='1000149-71.2024.4.06.3800')
```

**Construtor:** `(verbose=0, download_path=None, sleep_time=1.0, max_captcha_attempts=3, max_captcha_esgotado_seguidos=3, timeout=30.0)`. Nao aceita `politica`.

**Retorna:** `pd.DataFrame` com uma linha por processo. Colunas: `id_cnj`, `processo`, `classe`, `data_autuacao`, `situacao`, `relator`, `orgao_julgador`, `assuntos`, `polo_ativo`, `polo_passivo`, `mpf`, `perito`, `movimentacoes`, `motivo_falha`. **Nao documentar `download_pecas` para TRF6** — esse parametro e dos TRFs PJe acima.

**Movimentacoes incompletas na 0.7.0:** a pagina do eproc so mostra os 10 eventos mais recentes, e so eles saem. `[unreleased]` Na `main`, vem todos.

**Instalacao:** `pip install -U 'juscraper[captcha]'`. Sem o extra, `cpopg` levanta `ImportError` pedindo o pacote.

**Processos antigos de Minas Gerais:** o numero `4.01.38xx` diz TRF1, mas quase todos passaram ao TRF6 em 2022. Consulte primeiro o TRF6.

### STF (busca de jurisprudencia) `[v0.4.0+]`

Raspa a busca de jurisprudencia do portal `jurisprudencia.stf.jus.br` (acordaos e decisoes monocraticas), com o mesmo corpo de requisicao que o site envia (jtrecenti/juscraper#345).

**Instalacao e cookie do WAF:** o portal fica atras de um AWS WAF, que pode responder com um desafio JavaScript. Na 0.7.0, a busca vai sem cookie, e so quando o WAF desafia o scraper obtem o `aws-waf-token` com Playwright. Segundo o codigo do juscraper, desde novembro de 2026 o portal responde sem desafio: tente antes de instalar o extra.

```bash
# so se a busca levantar ExtraAusenteError
pip install -U 'juscraper[navegador]'
playwright install chromium
```

Alternativa sem Playwright: passar um cookie ja obtido no navegador em `jus.scraper('stf', waf_token='...')`. Sem o extra e sem cookie, `listar_decisoes`/`contar_decisoes` levantam `ExtraAusenteError` se o WAF desafiar.

```python
stf = jus.scraper('stf', waf_token=None, sleep_time=1.0)

df = stf.listar_decisoes(
    pesquisa='pejotização',           # None = tudo o que os filtros selecionam
    paginas=range(1, 3),              # 1-based; None = todas
    base='acordaos',                  # 'acordaos' ou 'decisoes' (monocraticas): passe sempre
    classe='Rcl',                     # sigla da classe; str ou list[str]
    buscar_em='ementa',               # [v0.6.0+] 'inteiro_teor' pesquisa tambem no inteiro teor
    data_julgamento_inicio=None, data_julgamento_fim=None,
    data_publicacao_inicio=None,
    data_publicacao_fim='20/08/2023',
    tamanho_pagina=250                # 1 a 250; default 250
)

contagem = stf.contar_decisoes(pesquisa='pejotização', base='acordaos')
```

**Passe sempre `base`:** acordaos e monocraticas ficam em bases separadas, e cada busca traz uma. O padrao da 0.7.0 e `'decisoes'`, e o da `main` `[unreleased]`, `'acordaos'`. Para as duas, faca duas buscas e junte.

**`listar_decisoes` retorna** `pd.DataFrame` com uma linha por documento: `processo`, `classe`, `relator`, `orgao_julgador`, `base`, `data_julgamento`, `data_publicacao`, `ementa` (acordaos), `decisao_texto` (monocraticas), `inteiro_teor_url` e o restante do `_source` da API. No `dataframeit`, o texto das monocraticas esta em `decisao_texto`, que a inferencia de `text_column` nao encontra: passe `text_column=` explicito.

**`contar_decisoes` retorna** `pd.DataFrame` com colunas `faceta`, `valor` e `n`, sem baixar documentos. A primeira linha e `faceta='total'`; as demais sao facetas do portal (base, ministro, classe, UF de procedencia, orgao julgador e indicadores). Uma decisao pode ter mais de um ministro, entao a soma da faceta de ministro pode passar do total. Aceita os mesmos filtros de `listar_decisoes`, exceto `tamanho_pagina` (que vira `TypeError`). `[unreleased]` Na `main`, `contar_decisoes` nao recebe `base` e devolve um dicionario, `{'acordaos': 441, 'decisoes': 3491, 'sumulas': 0, 'informativos': 0}`; a tabela de facetas vem de `listar_facetas`.

**Sintaxe de `pesquisa`:** a do portal. Sem operador, exige todas as palavras. `$` e curinga (`terceiriz$` vira `terceiriz*`); `e`, `ou` e `nao`/`não` como palavras soltas viram `AND`, `OR` e `NOT`; `AND`/`OR`/`NOT`, `?`, `~` e parenteses passam como sintaxe do Elasticsearch. Trechos entre aspas ficam intactos, sem funcao de operador. **`adj` e `prox`, da pesquisa antiga do STF, nao existem mais** e quase sempre dao zero, sem erro; a distancia vai depois das aspas: `'"direito saúde"~3'`.

**Teto da API e coleta completa:** a API entrega os 10.000 primeiros registros de uma busca, com no maximo 250 por pagina. Com `paginas=None` `[v0.5.0+]`, a busca acima do teto e dividida em janelas de datas disjuntas (de publicacao, quando ha esse filtro; senao, de julgamento) e devolve todas as linhas ou levanta erro. Um unico dia acima do teto e contagens divergentes levantam `ValueError`. Pagina explicita que comeca depois do registro 10.000 levanta `ValueError` antes de qualquer requisicao. Datas abertas ficam abertas, sem o autopreenchimento dos demais tribunais.

**Coleta longa:** `retomada='pasta'` `[v0.7.0+]` (substitui `checkpoint_dir`/`resume`). `contar_decisoes` nao a aceita. Rode `contar_decisoes` antes para saber o tamanho.

**Uma linha pode valer por varias decisoes:** o STF junta decisoes iguais numa linha so, com as dos outros processos numa lista "no mesmo sentido". `len(df)` conta linhas, e nao decisoes. `[unreleased]` Na `main`, `n_decisoes` e `processos_mesmo_sentido` mostram a lista, e sai um `LinhaComVariasDecisoesWarning`.

**Nao use a busca como estatistica oficial:** ela nao reune todos os acordaos publicados (4.068 de 2006 na busca, contra 11.421 na estatistica do tribunal, segundo a documentacao do juscraper).

**Gotchas:**

- Se o WAF desafiar de novo logo apos a renovacao do cookie, o scraper levanta `WafChallengeError`; espere alguns minutos antes de tentar outra vez.
- `classe` recebe a **sigla** da classe processual (`'Rcl'`, `'ADI'`), nao codigo numerico da TPU.
- A obtencao do cookie funciona com loop asyncio ativo, inclusive em notebooks Jupyter.
- Para metadados processuais do STF (sem texto), o Datajud continua servindo; para ementas e decisoes, use este scraper.

#### O que o STF ganhou na `main` `[unreleased]`

| Metodo | O que traz |
|---|---|
| `listar_decisoes(..., incluir_inteiro_teor=True)` | Texto inteiro dos acordaos em `inteiro_teor` (padrao). Quase vazio nos julgados ate 2011. `False` deixa a resposta seis vezes menor |
| `baixar_acordaos(df, diretorio)` | PDF dos acordaos. Nos antigos, o PDF e imagem, sem texto |
| `listar_facetas(pesquisa, base=...)` | Contagens por ministro, classe, UF e orgao |
| `consultar_processos(['ADI 4277', 'Rcl 11000'], abas=[...])` | Acompanhamento processual: dicionario com `processos`, `partes`, `andamentos` (padrao), `decisoes` e `deslocamentos`; `informacoes` soma colunas a `processos` |
| `listar_pecas(['ADI 3220'])` e `baixar_pecas(df, diretorio)` | Pecas dos autos eletronicos; os dois pedem o extra `navegador` |
| `listar_audiencias()` e `baixar_documentos_audiencias(df, diretorio)` | Audiencias publicas desde 2007 e seus arquivos |
| `listar_informativos()` | Planilha oficial dos informativos desde 1995 |
| `listar_noticias(pesquisa, data_publicacao_inicio=..., data_publicacao_fim=...)` | Noticias do portal desde 2001, com texto |
| `listar_estatisticas(serie='movimento')` | Estatisticas oficiais: `movimento`, `classes` ou `controle_concentrado` |

`consultar_processos` e `listar_pecas` recebem classe e numero (`'ADI 4277'`) ou o incidente; o numero CNJ nao e aceito. Andamento lancado por engano sai com `invalido=True`: tire-o antes de contar. Audiencia tem uma linha por documento: conte por `titulo`.

### STM (Superior Tribunal Militar) `[v0.6.0+]`

Acordaos do STM, pela aba de jurisprudencia da Consulta Judicial Unificada da Justica Militar da Uniao (`jurisprudencia.stm.jus.br`), e, desde a 0.7.0, processos, movimentacoes, sessoes de julgamento e pautas.

```python
stm = jus.scraper('stm')          # sleep_time=1.0 entre paginas
df = stm.cjsg(
    pesquisa='peculato',          # aceita os operadores do portal: E (padrao), OU, NÃO, aspas, * e ?
    paginas=1,                    # 100 documentos por pagina; None baixa todas
    buscar_em='ementa',           # 'ementa' | 'inteiro_teor' | 'numero' (numero do processo)
    classe=None,                  # valor exibido pelo portal: 'APELAÇÃO'
    relator=None,                 # 'CARLOS VUYK DE AQUINO'
    relator_acordao=None,
    revisor=None,
    assunto=None,                 # 'PECULATO'
    data_julgamento_inicio=None, data_julgamento_fim=None,   # DD/MM/AAAA ou AAAA-MM-DD
    data_publicacao_inicio=None, data_publicacao_fim=None,
)
df = stm.baixar_inteiros_teores(df.head(5), 'pdfs')    # [v0.7.0+] caminho_inteiro_teor, motivo_falha
```

**Retorna:** uma linha por acordao, do julgamento mais recente para o mais antigo, com `processo`, `classe`, `relator`, `relator_acordao`, `revisor`, `assunto`, `data_autuacao`, `data_julgamento`, `data_publicacao`, `ementa`, `url_inteiro_teor`, `id_documento` e `modais`. Busca sem resultados devolve o DataFrame vazio com as mesmas colunas.

**Outros metodos `[v0.7.0+]`:**

| Metodo | O que traz |
|---|---|
| `baixar_modais(df, tipos=['referencia_legislativa', 'notas', 'thesaurus'])` | Legislacao citada, notas e indexacao de cada acordao, um pedido por modal |
| `listar_processos(pesquisa, orgao=..., meio='FÍSICO')` | Processos do STM e das Auditorias, 200 por pagina; filtros `meio`, `cjm`, `orgao`, `conselho`, `classe`, `assunto`, `situacao`, no valor exato do portal |
| `movimentacoes(df['id_processo'])` | Movimentacoes dos processos **em papel**; os eletronicos nao tem `id_processo` |
| `listar_sessoes(data_julgamento_inicio=..., data_julgamento_fim=...)` | Sessoes de julgamento desde agosto de 2022 |
| `pautas(sessoes['id_sessao'])` | Processos pautados em cada sessao |

**Gotchas:**

- **WAF por IP de origem:** em 16/11/2026 o portal recusou todos os pedidos de um IP de datacenter fora do Brasil e aceitou os de um IP residencial no Brasil. Na recusa, o scraper levanta `BotChallengeBlockedError` (nao devolve busca vazia). Em Colab ou servidor em nuvem, espere esse erro; rode da maquina do usuario.
- **Filtro de data muda a busca:** com `data_julgamento_*` ou `data_publicacao_*`, a busca vai pela pesquisa avancada do portal, que procura `pesquisa` como **expressao exata** no campo de `buscar_em` (sem `E`, `OU`, `NÃO` nem curingas) e aceita `pesquisa=""` para trazer tudo do intervalo. Termo com mais de uma palavra ou com curinga, fora de aspas, emite `UserWarning`. So um lado do intervalo: o outro e preenchido (01/01/1990 ou hoje), com `UserWarning`.
- `classe`, `relator`, `relator_acordao`, `revisor` e `assunto` casam com o valor que o portal exibe.
- Os PDFs antigos sao imagem digitalizada, sem texto.

### TSE `[v0.6.0+]`

**Na 0.7.0, o scraper `tse` nao busca jurisprudencia:** o portal (`jurisprudencia.tse.jus.br`) exige um token de captcha, e `tse.cjsg(...)` levanta `NotImplementedError`. O que existe e o download do PDF do inteiro teor de uma decisao cujo codigo ja se tem, e os catalogos do formulario de pesquisa. A busca so existe na `main`, abaixo.

```python
tse = jus.scraper('tse')                       # sleep_time=10 entre pedidos de inteiro teor
df = tse.baixar_inteiros_teores([2972172, 3522031], diretorio=None)   # <diretorio>/inteiro_teor/<codigo>.pdf

tse.listar_classes(tribunal='tse')             # tambem listar_relatores, listar_eleicoes e listar_normas
```

- **O codigo da decisao** e o `codigoDecisao` do portal, o ultimo trecho do link de inteiro teor (`.../rest/download/pdf/<codigo>`). O mesmo servico atende os TREs: o codigo de uma decisao de TRE baixa igual.
- **`baixar_inteiros_teores`** devolve `codigo_decisao`, `caminho_inteiro_teor` (`None` na falha) e `motivo_falha` (`None`, `nao_pdf`, `limite_de_requisicoes`, `entrada_invalida`, `erro_de_gravacao` ou um motivo de rede). A falha de uma decisao nao interrompe o lote; duas recusas seguidas por excesso de requisicoes, sim.
- **Limite de requisicoes:** o servico recusa pedidos proximos (aceitou um a cada 10 s e recusou a 5 s, em 16/11/2026). O default `sleep_time=10` vale entre todas as instancias do scraper no mesmo processo; sao 10 s por decisao.
- **Catalogos:** `tribunal` aceita `'tse'` (default), um TRE (`'tre-sp'`) ou `'tres'` (os 27 juntos); valor desconhecido levanta `ValueError`.
- O PDF vem como o tribunal o publica; a extracao de texto fica por conta de quem usa.

**Busca `[unreleased]`:** o `cjsg` da `main` abre o Chrome da maquina para gerar o token do hCaptcha.

```python
with jus.scraper('tse') as tse:
    df = tse.cjsg(
        'abuso de poder econômico',            # AND, OR, NOT e aspas; E, OU e NÃO aqui sao palavras comuns
        tribunal='tse',                        # 'tse', 'tres' (os 27 juntos) ou 'tre-sp'
        tipo_decisao=None,                     # sem valor, so acordaos e resolucoes
        classe=None,
        buscar_em='ementa',                    # ou 'inteiro_teor'
        data_julgamento_inicio='01/01/2024',
        data_julgamento_fim='31/12/2024',
        paginas=1
    )
    df = tse.baixar_inteiros_teores(df.head(5), 'pdfs')   # 10 s por decisao
```

- **Monocraticas e sentencas so vem com `tipo_decisao`** (`'Decisão monocrática'`, por exemplo); o texto delas ja sai em `inteiro_teor`. Nos acordaos, `decisao` e so o resultado, e o texto esta no PDF.
- Exige `pesquisa`, `classe` ou uma data. O portal entrega so os 10.000 primeiros resultados, sem divisao automatica: divida por data.

---

## TJSP — Detalhes extras

Na 0.7.0, e o unico tribunal com suporte completo (cpopg + cposg + cjsg + cjpg); na `main` `[unreleased]`, o TJMS tambem tem os quatro.

Detalhes do `cjpg` e do `cpopg`, a divisao entre eSAJ e eproc (`fonte`), diferencas da `cjsg` (`baixar_sg`, `pesquisa=""`), cobertura temporal validada, `QueryTooLongError` e `auto_chunk` na reference dedicada **`references/tjsp.md`**.

Convencao da skill: cada tribunal pode ter sua propria reference a medida que especificidades sejam validadas (ex: `tjsp.md`, futuramente `tjrs.md`, `tjpr.md` etc.). Este arquivo (`tribunais.md`) mantem a matriz comparativa e os parametros da `cjsg` por familia de plataforma.

---

## Gotchas comuns

1. **`paginas=None` baixa TODAS as paginas** — para buscas amplas pode gerar milhares de requisicoes. Sempre prefira um range explicito.

2. **`sleep_time=0` causa bloqueio** — os tribunais detectam acesso agressivo.

3. **O cpopg do eSAJ retorna dict** (TJSP, TJAC, TJAL, TJAM, TJCE) — `cjsg`, `cjpg`, `cposg` e o `cpopg` dos TRFs e do TJPE retornam DataFrame. Nao trate todos igual.

4. **Numero CNJ: separadores opcionais mas zeros a esquerda importam** — `1000149-71.2024.8.26.0346` e `10001497120248260346` sao aceitos.

5. **O tamanho da pagina varia por tribunal** (de 10 a 500) — `paginas=1` nao traz o mesmo numero de decisoes em todos. Onde ha `tamanho_pagina`, aumente-o para fazer menos pedidos. `[unreleased]` Na `main`, os padroes ja sao maiores.

6. **Formatos de data:** `DD/MM/AAAA`, `DD-MM-AAAA`, `AAAA-MM-DD`, `AAAA/MM/DD` e objetos `datetime.date`/`datetime.datetime`.

7. **Filtros parciais auto-completam `[v0.4.0+]`:** informar apenas `data_*_inicio` ou apenas `data_*_fim` faz o outro lado virar respectivamente "hoje" ou `01/01/1990` (menos no STF, que deixa a ponta aberta). Emite `UserWarning`.

8. **`method='api'` do TJSP saiu** — a API do TJSP deixou de devolver processos. Chame `cpopg`/`cposg` sem `method` (ver `references/tjsp.md`).

9. **JusBR e PDPJ exigem autenticacao antes de qualquer chamada.** Detalhes em `references/agregadores.md`.

10. **Datajud requer `tribunal` ou `numero_processo`** — sem nenhum dos dois, levanta `ValueError`.

11. **Nome antigo de parametro levanta `TypeError` `[v0.7.0+]`** — sempre use o nome canonico (`pesquisa`, `data_julgamento_inicio`, `tamanho_pagina`, `classe`, `assunto`, `vara`, `numero_processo`, `relator`). Tabela completa em `references/api.md`.

12. **Erros de rede:** quando esgota as tentativas em 403/429/5xx persistente, a excecao e `juscraper.core.exceptions.RetryExhaustedError`, e nao `requests.HTTPError`; se alguma pagina ja tinha vindo, ela chega dentro de `ColetaParcialError`, com o parcial em `.resultado`. Timeout e conexao caida sobem como `requests.RequestException`. Para codigo defensivo, capture as tres.

13. **`auto_chunk=True` substitui workaround manual de iteracao por ano:** na familia eSAJ, periodos `data_julgamento_*` de mais de um ano sao automaticamente divididos e concatenados com dedup. O `pd.concat([cjpg(...) for ano in range(...)])` antigo ja nao e necessario. Nos portais com teto de resultados, a divisao e pela contagem (`references/api.md` §"Teto de resultados").

14. **Os nomes de coluna mudam entre a 0.7.0 e a `main`** — ver `references/api.md` §"O que muda na `main`". Ao integrar com `dataframeit` (`text_column=...`), conferir o DataFrame retornado.

15. **Busca vazia nem sempre quer dizer que nao ha decisao:** pode ser termo procurado so na ementa (`buscar_em`), decisao que esta no eproc (`fonte`, no TJSP) ou nome de filtro que o portal nao conhece e que a 0.7.0 nao confere (ver a tabela em §"O que vale para todas as buscas").
