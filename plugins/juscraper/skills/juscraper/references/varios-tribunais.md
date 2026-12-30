# Varios tribunais numa chamada `[unreleased]`

Funcoes do modulo `juscraper`, sem `jus.scraper(...)`, que so existem na `main` (ver a instalacao pelo git em `versao.md`). Na 0.7.0, chame o scraper de cada tribunal e junte as tabelas com `pd.concat`, criando a coluna `tribunal`.

| Funcao | Entrada | Devolve |
|---|---|---|
| `jus.cjsg(tribunais, pesquisa, ...)` | siglas ou `"todos"` | uma tabela de jurisprudencia, com a coluna `tribunal` |
| `jus.cjpg(tribunais, pesquisa, ...)` | siglas ou `"todos"` | uma tabela de decisoes de 1o grau |
| `jus.cpopg(processos, ...)`, `jus.cposg(processos, ...)` | numeros CNJ de tribunais quaisquer | dicionario de tabelas |
| `jus.vinculos(processos, ...)` | numeros CNJ de tribunais quaisquer | recursos, cumprimentos e processos ligados a cada numero |

O que vale para todas:

- Um tribunal por vez, na ordem da lista. Com `retomada='pasta'`, cada um grava na subpasta com a sigla dele, e repetir a chamada pede so o que falta. Use uma pasta por funcao.
- A falha de um tribunal nao descarta os outros: a chamada segue e, **no fim**, levanta `ColetaParcialError`, com o que deu certo em `.resultado`.

```python
import juscraper as jus
from juscraper.core.exceptions import ColetaParcialError

try:
    df = jus.cjsg(['tjsp', 'tjpr', 'tjsc'], '"dano moral"', paginas=range(1, 4), retomada='coleta')
except ColetaParcialError as erro:
    print(erro)          # quais tribunais falharam e por que
    df = erro.resultado
```

## `jus.cjsg` — a mesma busca em varios tribunais

```python
tribunais = ['tjsp', 'tjpr', 'tjsc']
filtros = dict(data_julgamento_inicio='01/01/2025', data_julgamento_fim='31/01/2025')

jus.cjsg(tribunais, '"dano moral"', **filtros, count_only=True)   # conte antes

df = jus.cjsg(
    tribunais, '"dano moral"', **filtros,
    paginas=1,                      # None traz tudo
    retomada='cjsg_dano_moral',
)
df.groupby('tribunal').size()
```

**Parametros:** `pesquisa`, `paginas` (`None` = todas), `data_julgamento_inicio`/`_fim`, `data_publicacao_inicio`/`_fim`, `retomada`, `count_only`. So os que querem dizer o mesmo em todo tribunal. `classe`, `relator` e `orgao_julgador` ficam de fora de proposito, porque cada portal recebe um valor diferente (codigo do eSAJ, codigo CNJ, nome): para usa-los, chame o `cjsg` de cada tribunal e junte com `pd.concat`.

**Colunas comuns**, sempre presentes, na frente: `tribunal`, `processo`, `data_julgamento`, `data_publicacao`, `classe`, `assunto`, `orgao_julgador`, `instancia`, `tipo_decisao`, `relator`, `ementa`. Depois vem as proprias de cada tribunal, vazias nas linhas dos outros.

- **Lista explicita:** o filtro que algum tribunal nao tem levanta `ValueError` antes de qualquer pedido, com os nomes. Nao filtram por data de julgamento TJBA, TJGO, TJMT, TJPI e TJRJ (e o TJES, nas bases do PJe); nao filtram por data de publicacao TJES, TJPB, TJPE, TJRJ, TJRN, TJRO, TJSP e TJTO.
- **`"todos"`:** esses tribunais saem da busca, e um `UserWarning` diz quais e por que. Leia o aviso: "todos" com data nao e todos.
- **Volume:** sem `paginas`, `"todos"` baixa tudo de cada portal e leva horas. Comece com `count_only=True` ou `paginas=1`.
- **Chrome:** TJGO e TSE abrem o navegador da maquina para o captcha. Com `"todos"`, vao no fim (como o TJMS, que so o abre no `cpopg`); numa lista, ponha-os no fim. Sem tela, falham, e a falha sai no `ColetaParcialError`.
- STF e Falcao ficam de fora: buscam por `listar_decisoes`.

### Os portais nao sao iguais

- **Contagens por tribunal nao se comparam.** Uns incluem monocraticas e turmas recursais, outros nao. Com tribunais de escopo diferente, sai um `EscoposDiferentesWarning` (`juscraper.common.exceptions`), que diz quem inclui o que: relate isso ao usuario.
- **Mais de uma palavra em `pesquisa`:** uns portais exigem todas, outros aceitam qualquer uma. Ponha a expressao entre aspas (no TJPB, as aspas nao mudam a busca).
- **Mesmo nome nao quer dizer mesmo valor:** a classe sai "Apelação Cível" num tribunal e "AC - Apelação Cível" em outro, e a `ementa` de alguns traz a decisao inteira.

### `instancia` e `tipo_decisao`

`instancia` e `segundo_grau`, `turma_recursal` ou vazia (o portal nao diz; no TJPB, sempre). Para tirar as turmas sem perder as vazias: `df[df['instancia'] != 'turma_recursal']`.

| `tipo_decisao` | O que e | Onde aparece |
|---|---|---|
| `acordao` | Decisao colegiada | todos os que dizem o tipo |
| `monocratica` | Decisao de um so relator | quase todos |
| `sentenca` | Sentenca do 1o grau | TJRN, TJRO, TJSC, TJTO, TRF2, TSE |
| `decisao_primeiro_grau` | Decisao do 1o grau que nao e sentenca | TJRN, TJRO, TJSC |
| `decisao_presidencia` | Presidencia ou Vice-Presidencia | TJDFT, TJMG, TJSC, TRF2, TRF4 |
| `admissibilidade` | Admite ou nao um recurso | TJRS |
| `termo_audiencia` | Termo de audiencia do 1o grau | TJSC |
| `decisao_sem_resolucao`, `resolucao` | Nomes do portal | TSE |
| `sumula`, `tese` | Enunciado, tese de uniformizacao | TJPI |
| `ementa`, `relatorio`, `voto`, `ata` | Partes de um julgamento, em linha propria | TJRO e turmas recursais do TJMG |

O mesmo acordao pode ocupar mais de uma linha no TJRO e nas turmas recursais do TJMG: conte processos, nao linhas. No TJRO, o texto da ementa so vem na linha `ementa`. A coluna sai vazia em toda linha do TJGO e do STM e nas bases antigas do TJES.

```python
fora = ['ementa', 'relatorio', 'voto', 'ata', 'sumula', 'tese', 'termo_audiencia']
decisoes = df[~df['tipo_decisao'].isin(fora)]   # mantem as linhas sem tipo
```

### `count_only=True`

Uma linha por tribunal, com `tribunal`, `total`, `limite` (`exato`, `minimo`, `maximo` ou `aproximado`) e `ressalva`. Serve para planejar a coleta, nao para comparar tribunais. `paginas` e `retomada` sao ignorados, com aviso.

## `jus.cjpg` — sentencas

```python
df = jus.cjpg(
    ['tjsp', 'tjes', 'tjto'],
    '"dano moral"',
    data_inicio='01/01/2025',
    data_fim='31/01/2025',
    paginas=1,                      # None traz tudo
)
```

Tem `cjpg` TJSP, TJMS, TJES, TJMG, TJTO e TRF4. Colunas comuns: `tribunal`, `processo`, `data_julgamento`, `classe`, `assunto`, `orgao_julgador`, `relator`, `comarca`, `inteiro_teor`. Os filtros proprios ficam no `cjpg` de cada um.

`data_inicio` e `data_fim` valem para **datas diferentes** em cada portal, e a coluna `data_julgamento` fica vazia onde o portal nao da a data da sentenca:

| Tribunal | O que vem por padrao | Data filtrada |
|---|---|---|
| TJSP | Sentencas do eSAJ; as do eproc so com `fonte='eproc'` ou `'ambos'` no `cjpg` do TJSP | disponibilizacao |
| TJMS | Sentencas do eSAJ | disponibilizacao |
| TJES | Decisoes do PJe de 1o grau | juntada ao processo |
| TJMG | Sentencas quase so antigas, sem o texto (baixe com `baixar_sentencas`) | publicacao |
| TJTO | Sentencas; as demais decisoes so com `tipo_documento='decisoes'` no `cjpg` do TJTO | julgamento |
| TRF4 | As poucas sentencas que o portal publica (centenas) | julgamento |

## `jus.cpopg` e `jus.cposg` — processos de tribunais quaisquer

O tribunal sai do proprio numero (`J.TR`).

```python
res = jus.cpopg([
    '1000149-71.2024.8.26.0346',   # TJSP
    '0800123-45.2023.4.05.8300',   # TRF5
    '1008828-35.2021.4.01.3502',   # TRF1
], retomada='processos')
res['processos'][['tribunal', 'processo', 'classe', 'orgao_julgador', 'motivo_falha']]
```

| Metodo | Tribunais |
|---|---|
| `cpopg` | TJAC, TJAL, TJAM, TJCE, TJMS, TJSP, TJPE, TRF1, TRF3, TRF5, TRF6 |
| `cposg` | TJAC, TJAL, TJAM, TJCE, TJMS, TJSP, TJMG, TRF1, TRF3 |

- Numero de outro tribunal: sai em `processos` com `motivo_falha` `sem_consulta`, sem pedido. Numero invalido: `entrada_invalida`. Para os outros tribunais, ofereca JusBR ou PDPJ (pedem login) ou o Datajud (so metadados).
- **Tabelas:** `processos`, `partes`, `movimentacoes` e as que so parte dos tribunais tem (`documentos`, `assuntos`, `peticoes_diversas`, `audiencias`, `historico_classes`, `incidentes`, `delegacia`; no `cposg` do eSAJ, `decisoes`, `composicao`, `primeira_inst`, `historico`). Todas comecam por `tribunal`, `id_cnj` (o pedido), `processo` (o devolvido) e `pagina`: junte pelas quatro.
- **`pagina`:** no eSAJ, o mesmo numero pode trazer mais de uma pagina (o processo e um incidente). Contar linhas de `processos` nao e contar processos.
- **`nao_encontrado` no TJSP** pode ser processo do eproc, que o eSAJ nao mostra. O mesmo vale para TJAC (eproc), TJAM (Projudi) e TJCE (PJe). O processo que mudou de sistema no meio vem com a historia cortada, com `ProcessoEmOutroSistemaWarning`.
- **Justica Federal de Minas** (`4.01.38xx`): o `cpopg` consulta o TRF6 e, so para o que ele nao tem, o TRF1. O `cposg` so tem o TRF1.
- **Pecas:** `download_pecas=True` com `diretorio='pecas'`, os dois juntos. No `cpopg`, o TRF6 nao baixa; no `cposg`, o eSAJ e o TJMG nao baixam: a lista com eles e recusada antes de qualquer pedido.
- TRF5 (processos no PJe 1.x) e TRF6 pedem o extra `captcha`.

## `jus.vinculos` — recursos e cumprimentos de cada processo

```python
v = jus.vinculos(numeros, retomada='vinculos')
v[['id_cnj', 'tribunal', 'fonte', 'situacao', 'sentido', 'tipo', 'processo_vinculado', 'motivo_falha']]
```

Uma linha por vinculo; o numero sem vinculo sai com uma linha por consulta feita. Colunas: `id_cnj`, `tribunal`, `fonte` (`cpopg` ou `cposg`), `situacao`, `sentido` (`derivado`, `principal`, `relacionado`), `tipo` (`cumprimento`, `recurso`, `outro`), `processo_vinculado`, `id_vinculado`, `classe`, `relacao`, `data`, `motivo_falha`. Para um tribunal so, `jus.scraper('tjsp').vinculos(...)` da a mesma tabela.

| Tribunal | O que mostra |
|---|---|
| TJSP, TJAC, TJAL, TJAM, TJCE, TJMS | 1o e 2o graus: cumprimentos, incidentes, apelacao, agravos, e a volta ao principal |
| TJMG | so o 2o grau: recursos, sem os cumprimentos |
| TRF1, TRF3 | so o recurso que mantem o numero, como a apelacao |
| TRF5, TJPE | processos de 1o grau que citam o numero, sem os recursos |
| TRF6 | os "Processos relacionados", sem dizer qual e o principal |

- **`sem_vinculo` nao e "processo sem recurso"**: vale so para a consulta da coluna `fonte`, e a pagina do 1o grau pode nao mostrar a apelacao. `nao_informado` quer dizer que nao da para saber se ha vinculo. Nunca conte nenhum dos dois como ausencia de recurso.
- **Taxas nao se comparam entre tribunais**: cada portal mostra uma parte das ligacoes.
- **Um nivel so**: para os embargos de um agravo, chame de novo com o numero do agravo.
- O cumprimento nos mesmos autos nao aparece, porque o numero nao muda.
