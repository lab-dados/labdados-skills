# TJSP — Especificidades

Reference dedicada ao Tribunal de Justica do Estado de Sao Paulo. Leia
quando o estudo envolver TJSP ou quando o usuario pedir recorte
temporal, metodo de coleta ou endpoint especifico deste tribunal.

Para matriz comparativa cross-tribunal, parametros da `cjsg` e outros
scrapers, ver `tribunais.md`.

## Por que TJSP tem reference propria

Cada tribunal brasileiro tem peculiaridades de plataforma, janela de
cobertura temporal, parametros especificos e gotchas. Esta skill
convenciona que **cada tribunal pode ter sua propria reference**
(`references/tjsp.md`, `references/tjrs.md`, etc.) a medida que
especificidades sejam validadas. O TJSP e o primeiro porque tem suporte
completo (cpopg + cposg + cjsg + cjpg) e e o mais usado em pesquisa
empirica.

## Endpoints suportados

Na 0.7.0, o TJSP e o unico tribunal com os quatro endpoints do juscraper (na `main` `[unreleased]`, o TJMS tambem tem os quatro):

| Endpoint | Descricao | Construtor |
|---|---|---|
| `cjsg` | Consulta de Jurisprudencia (2º grau, acordaos e monocraticas) | `jus.scraper('tjsp').cjsg(...)` |
| `cjpg` | Consulta de Julgados de Primeiro Grau | `jus.scraper('tjsp').cjpg(...)` |
| `cpopg` | Consulta Processual Originaria de 1º grau | `jus.scraper('tjsp').cpopg(id_cnj, ...)` |
| `cposg` | Consulta Processual Originaria de 2º grau | `jus.scraper('tjsp').cposg(id_cnj, ...)` |

Construtor com `sleep_time=0.5` como default. Para descobrir IDs de filtros antes de consultar `[v0.4.0+]`, use `listar_classes(grau="2")`, `listar_assuntos(grau="2")`, `listar_orgaos(grau="2")` e `listar_varas(grau="1")`; todos retornam arvore com `id`, `nome`, `id_pai`, `nivel`, `selecionavel`, `caminho`. `listar_relatores()`, `listar_juizes_prolatores()` e `listar_comarcas()` `[v0.7.0+]` retornam `id` e `nome`.

## Parametros e endpoints especificos

### eSAJ ou eproc: `fonte` `[v0.7.0+]`

**Leia antes de qualquer recorte que chegue a 2025.** O TJSP leva as
competencias do eSAJ para o eproc em ciclos, e as decisoes tomadas no eproc nao
aparecem na busca do eSAJ, que e o padrao (`fonte='esaj'`). Inicio de cada
competencia, segundo a documentacao do juscraper:

| Busca | No eproc desde |
|---|---|
| `cjpg` (1º grau) | Juizado Especial Civel, 31/03/2025; civel, 21/07/2025; Fazenda Publica, de 24/08 a 16/11/2026 |
| `cjsg`, 2º grau | direito privado, 21/07/2025; direito publico, 24/08/2026 |
| `cjsg`, Colegio Recursal | turmas civeis, 31/03/2025; Fazenda Publica, 24/08/2026 |

Uma serie temporal feita so com o eSAJ cai depois dessas datas porque as decisoes
mudaram de sistema, nao porque se decidiu menos. Na 0.7.0, a busca do eSAJ que
alcanca esse periodo emite `DecisoesNoEprocWarning`
(`juscraper.courts.tjsp.exceptions`): nao silencie o aviso.

```python
df = tjsp.cjpg('golpe do pix', fonte='ambos',
               data_julgamento_inicio='01/01/2025', data_julgamento_fim='31/12/2025')
df.groupby('fonte').size()
```

- `fonte='eproc'` busca so no eproc; `'ambos'` junta os dois, com a coluna
  `fonte`. As colunas dos dois sistemas nao sao as mesmas: as que so um tem saem
  vazias no outro.
- Filtros por id (`classe`, `assunto`, `vara`, `relator`...) sao do eSAJ e levantam
  `ValidationError` com `'eproc'` ou `'ambos'`. Na `main` `[unreleased]`, o eproc
  tem os seus, pelo nome: `classe_eproc`, `assunto_eproc`, `relator_eproc`,
  `vara_eproc` (`cjpg`) e `orgao_julgador_eproc` (`cjsg`).
- No eproc, o portal so entrega a primeira pagina de cada busca: `paginas` acima
  de 1 levanta `ValueError`. Use `paginas=None`, que divide a busca ate cada
  pedaco caber numa resposta.
- `cpopg` e `cposg` consultam so o eSAJ. O processo que corre no eproc sai
  `nao_encontrado`, e o que migrou no meio pode vir com a historia cortada. Para
  eles, ofereca JusBR ou PDPJ (`agregadores.md`).

### Retorno de `cpopg` e `cposg`

Chame sem `method`: a API do TJSP deixou de devolver processos em novembro de
2026, e a 0.7.0 so tem o caminho por HTML. `method='api'` levanta
`ValidationError`. Os limites que esta skill listava para a 0.5.0 (movimentacoes
e `cposg` vazios, um processo por vez, advogada colada ao nome da parte) foram
corrigidos na 0.6.0 e na 0.7.0: se aparecerem, atualize o juscraper.

- **`cpopg`** aceita um numero ou uma lista e devolve `dict` de DataFrames, ligados
  por `file_path`:

  | Tabela | Colunas, alem de `file_path` |
  |---|---|
  | `basicos` | `id_processo`, `classe`, `assunto`, `foro`, `vara`, `juiz`, `data_distribuicao`, `valor_acao`, `situacao`, `tipo_distribuicao`, `area`, `controle`, `motivo_falha`; `processo_principal`, se algum processo da coleta o tiver |
  | `partes` | `tipo`, `nome`, `advogados`, `reu_preso` |
  | `movimentacoes` | `data`, `movimento`, `observacao`, `cd_documento`, `documento_publico`, `caminho_documento` |
  | `peticoes_diversas` | `data`, `tipo` |
  | `audiencias` | `data`, `audiencia`, `situacao`, `qt_pessoas` |
  | `historico_classes` | `data`, `tipo`, `classe`, `area`, `motivo` |
  | `incidentes` | `data`, `classe`, `id_incidente`, `cd_incidente` |
  | `delegacia` | `documento`, `numero`, `distrito_policial`, `municipio` |

- **Todo CNJ pedido aparece em `basicos`**; o que nao veio traz so `id_processo` e
  `motivo_falha`. A excecao e o processo em segredo de justica (a pagina pede
  senha), que fica fora das tabelas, com um `UserWarning` proprio.
- `situacao` e a do cabecalho ("Extinto", "Suspenso"). `reu_preso` diz que o reu
  esteve preso em algum momento do processo, nao que esta preso hoje.
- `baixar_movimentacoes=False` poupa pedidos quando so interessam os dados
  cadastrais. `download_pecas=True`, que exige `diretorio`, baixa os PDFs sem
  senha, a dois pedidos por documento.
- **`cposg`** devolve `DataFrame`, nao `dict`: uma linha por processo (colunas em
  `api.md`), com `motivo_falha`.
- Os dois aceitam `retomada='pasta'`.

`[unreleased]` Na `main`, `id_processo` passa a `processo`, `vara` a
`orgao_julgador` e, no `cjpg`, `decisao` a `inteiro_teor`; `data_distribuicao` sai so com a data, em `datetime.date`; todas
as tabelas trazem `id_cnj` e `cd_processo`, e e por eles que se faz a juncao;
`outro_sistema` marca o processo que saiu do eSAJ. `tjsp.vinculos(processos)` lista
os recursos e cumprimentos de cada processo (`varios-tribunais.md`).

Detalhes de uso do `cpopg` para enriquecer decisoes estao em
`decisoes-e-processos.md`.

### `cjpg` (1º grau)

```python
tjsp.cjpg(
    pesquisa='...', paginas=range(1, 4),
    fonte='esaj',        # 'esaj', 'eproc' ou 'ambos' [v0.7.0+]
    classe=None,         # int | str | list[int|str]
    assunto=None,        # int | str | list[int|str]
    vara=None,           # int | str | list[int|str]
    relator=None,        # magistrado da sentenca [v0.7.0+]
    id_processo=None,    # CNJ do processo, com ou sem mascara; normalizado via clean_cnj()
    data_julgamento_inicio=None, data_julgamento_fim=None,   # filtram a data de DISPONIBILIZACAO
    auto_chunk=True,     # divide a busca maior que um ano-calendario
    count_only=False,    # retorna int com o total estimado
    retomada=None        # pasta para continuar uma coleta interrompida [v0.7.0+]
)
```

Os plurais `classes`/`assuntos`/`varas` sairam na 0.7.0 (`TypeError`).

**Data:** o eSAJ filtra a data em que a sentenca foi disponibilizada, a da coluna `data_disponibilizacao`, que pode vir dias depois da assinatura, embora o parametro se chame `data_julgamento_*`. Diga isso na metodologia. Na `main` `[unreleased]`, o parametro se chama `data_disponibilizacao_inicio`/`_fim`.

```python
df = tjsp.cjpg(id_processo='1011654-78.2024.8.26.0566', paginas=range(1, 2))
```

`id_processo` aqui significa numero CNJ do processo, nao ID interno do eSAJ. Para jurisprudencia ou decisoes de 1o grau de um processo especifico, use `cjpg(id_processo=cnj)`; para dados cadastrais e andamento processual, use `cpopg(id_cnj=cnj)`.

Para juntar a base do `cjpg` ou do `cjsg` aos dados do `cpopg` de cada processo, ver `decisoes-e-processos.md`.

Para estimar volume antes de baixar sentencas, use `count_only=True`:

```python
n = tjsp.cjpg(pesquisa='fornecimento medicamento', assunto=[6688, 6715], count_only=True)
```

Retorna `int`; `paginas` e ignorado com `UserWarning`. Com `auto_chunk=True`, janelas longas sao somadas sem dedup, entao a contagem pode divergir de `len(tjsp.cjpg(...))`.

### `cjsg` — diferencas em relacao ao eSAJ padrao

Os parametros eSAJ estao em `tribunais.md`. `comarca`, `tipo_decisao` e `count_only` valem para toda a familia eSAJ. No TJSP:
- `baixar_sg=True` substitui `origem`;
- `fonte` escolhe entre eSAJ e eproc (ver acima);
- `numero_recurso` `[v0.6.0+]` traz todos os acordaos de um processo;
- `data_publicacao_*` nao existe, e passar da `TypeError`;
- **`pesquisa=""` aceito**: `tjsp.cjsg(classe='...', assunto='...')` sem termo textual funciona, como no `cjpg`.

Na `main` `[unreleased]`, `segundo_grau` e `turmas_recursais` substituem `baixar_sg`, e o padrao passa a trazer tambem o Colegio Recursal: para o recorte da 0.7.0, passe `turmas_recursais=False`.

`count_only=True` `[v0.4.0+]`, comum a toda a familia eSAJ, retorna `int` com o total estimado de resultados em vez de `DataFrame`. Mesmo contrato do `cjpg`: ignora `paginas` com warning e soma janelas longas sem dedup.

## Cobertura temporal

Validacao empirica (2026-04, `pesquisa='dano moral'`, primeira pagina
por ano):

| Endpoint | Inicio marginal | Inicio consistente |
|---|---|---|
| `cjpg` (1º grau) | **1994** (≤2 resultados/ano) | **1998** (1ª pag. saturada com 10) |
| `cjsg` (2º grau) | **1985** (registros historicos esparsos) | **1998** (1ª pag. saturada com 20) |
| `cpopg` / `cposg` | depende do processo | **verificar caso a caso** |

**O que isso significa:**
- Para recortes pre-1998 no `cjpg`/`cjsg`, ausencia de resultado e
  provavelmente ausencia de digitalizacao, nao ausencia do fenomeno.
  Documente a limitacao no protocolo.
- Em 1985-1993 o `cjpg` responde "Nao foi encontrado nenhum resultado...", que
  sai como DataFrame vazio.
- `cpopg`/`cposg` dependem de o processo especifico ter sido
  digitalizado, nao da data de referencia. Processos antigos
  fisicamente arquivados podem nao estar disponiveis mesmo com CNJ
  posterior.

**Se o usuario pedir recorte que comeca antes de 1998 no TJSP**:
alerte que ausencia de resultado provavelmente reflete ausencia de
digitalizacao. Considere comecar o recorte em 1998 ou depois para
evitar vies de cobertura, ou documente explicitamente a limitacao no
protocolo.

**Validacao propria**: testada apenas no TJSP. Cada TJ tem calendario
proprio de migracao SAJ/eSAJ — nao assumir cobertura equivalente em
outros tribunais sem testar.

## Gotchas praticos do cjpg

Tetos empiricos (validos em 2026-04) que afetam a implementacao de
raspagens do primeiro grau:

- **Janela temporal > 1 ano: `auto_chunk=True` (default).** O eSAJ aceita ate um
  ano por busca. A familia eSAJ (TJSP `cjpg`/`cjsg`, TJMS `cjpg`,
  TJAC/TJAL/TJAM/TJCE/TJMS `cjsg`) divide sozinha o intervalo maior, por
  ano-calendario, e junta as janelas sem repetir decisao. Se uma janela falha, a
  coleta levanta `ColetaParcialError` `[v0.7.0+]`, com o que veio em
  `.resultado`; ate a 0.6.0, saia so um `UserWarning`.

  ```python
  df = tjsp.cjpg(
      pesquisa=q, assunto=c,
      data_julgamento_inicio='01/01/2015',
      data_julgamento_fim='31/12/2022',
      retomada='cjpg_2015_2022',   # repita a chamada se cair no meio
  )
  ```

  Com intervalo maior que um ano, `paginas` tem de ser `None`: uma lista de
  paginas levanta `ValueError`, porque nao diria de qual janela.
  `auto_chunk=False` nesse intervalo tambem levanta `ValueError`, porque o portal
  recusa a busca.

  **A dedup entre janelas e por decisao** (`cd_documento` no `cjpg`,
  `cd_acordao` no `cjsg`) `[v0.7.0+]`: as varias decisoes de um processo ficam.
  Nas versoes antigas, era por `id_processo`, e uma se perdia. Para uma linha por
  processo, deduplique voce mesmo.

- **Campo `pesquisa` ≤ 120 caracteres — `QueryTooLongError` `[v0.3.0+]`.**
  O backend do eSAJ trunca strings com mais de 120 chars silenciosamente.
  O `cjpg` e o `cjsg` levantam
  `juscraper.courts.tjsp.exceptions.QueryTooLongError` (subclasse de
  `ValueError`) antes da requisicao. Priorize os termos mais
  discriminativos. Use `OR`/aspas/parenteses:
  `'criança OR adolescente OR "menor de idade"'`.

- **Filtro de `assunto` NAO e hierarquico** — aceita apenas codigos
  `selecionavel=True` da arvore do eSAJ. Agrupadores (ex: 6683) retornam
  zero. Use `tjsp.listar_assuntos(grau="1")`/`grau="2"` ou ver `assuntos-tjsp.md` antes de escolher o ID.

- **Regex pos-coleta e redundante quando os termos cabem em
  `pesquisa=`**: passar ja ao endpoint corta volume baixado em 10-100×.
