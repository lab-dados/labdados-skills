# Câmara: votações, órgãos e eventos

API de Dados Abertos da Câmara. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Votações

O `id` de `camara.votacoes()` (texto, como `"2196833-395"`) é o `id_votacao` das demais.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `camara.votacoes()` | votação | `data_inicio` e `data_fim`, com ou sem `id_orgao`; ou `id_proposicao`; ou `id_evento` |
| `camara.votacoes_detalhes()` | votação, com efeitos e proposições afetadas | `id_votacao` (obrigatório) |
| `camara.votos()` | voto de um deputado numa votação nominal | `id_votacao` (obrigatório) |
| `camara.orientacoes()` | orientação de um partido ou bloco | `id_votacao` (obrigatório) |

```python
import raspe

camara = raspe.scraper("camara")
da_pec = camara.votacoes(id_proposicao=2196833)   # PEC 45/2019; o id de camara.proposicoes
da_ccjc = camara.votacoes(id_orgao=2003, data_inicio="2023-05-01", data_fim="2023-05-31")
votos = camara.votos(id_votacao=da_pec["id"].tolist())
```

- A busca por período e a por `id_orgao` exigem `data_inicio`. `id_proposicao` e `id_evento` trazem tudo e não aceitam data: filtre o DataFrame depois.
- Votação simbólica não tem votos registrados: `camara.votos` sai vazio para ela.
- **Todos os votos de um ano**: `camara.arquivos()` com `arquivo="votacoesVotos"`, num pedido (`references/camara-arquivos.md`). Com 20 votações ou mais na lista, `camara.votos` e `camara.orientacoes` já leem esses arquivos sozinhos (`references/dados-abertos.md`).

## Órgãos (comissões, CPIs, Mesa, Plenário)

O `id` de `camara.orgaos()` é o `id_orgao` das demais, das votações e dos eventos (2003 é a CCJC).

| Comando | Uma linha por | Filtros |
|---|---|---|
| `camara.orgaos()` | órgão | `sigla`, `cod_tipo_orgao`, `data_inicio`, `data_fim` (data de criação) |
| `camara.orgaos_detalhes()` | órgão, com datas, sala e página | `id_orgao` (obrigatório) |
| `camara.orgaos_membros()` | deputado, cargo e período no órgão | `id_orgao` com `data_inicio`; `data_fim` |

```python
import raspe

camara = raspe.scraper("camara")
permanentes = camara.orgaos(cod_tipo_orgao=2)
cpis = camara.orgaos(cod_tipo_orgao=4, data_inicio="2019-02-01")
membros = camara.orgaos_membros(id_orgao=2003, data_inicio="2023-02-01")
```

- **As datas de `camara.orgaos` são as de criação**, e não o período de atividade: a CCJC, criada em 2011, não vem com `data_inicio="2024-01-01"`. Sem data, vêm só os órgãos sem data de fim. Para a lista mais completa, junte a busca sem data com a de `data_inicio="1900-01-01"`.
- `sigla` e datas não vão juntas.
- **Composição atual**: `camara.orgaos_membros` traz quem passou pelo órgão no período, inclusive quem já saiu. Quem segue nele tem `data_fim` nula.

## Eventos (sessões, reuniões, audiências públicas)

O `id` de `camara.eventos()` é o `id_evento` das demais e de `camara.votacoes()`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `camara.eventos()` | par evento e órgão que o promove | `data_inicio` (obrigatória), `data_fim`; `id_deputado` ou `id_orgao`; sem id, `cod_tipo_evento`, `cod_situacao`, `cod_tipo_orgao` |
| `camara.eventos_detalhes()` | evento, com órgãos e requerimentos em lista | `id_evento` (obrigatório) |
| `camara.eventos_deputados()` | deputado presente | `id_evento` (obrigatório) |
| `camara.eventos_orgaos()` | órgão do evento | `id_evento` (obrigatório) |
| `camara.eventos_pauta()` | item da pauta, com a proposição e o relator | `id_evento` (obrigatório) |

```python
import raspe

camara = raspe.scraper("camara")
audiencias = camara.eventos(cod_tipo_evento=120, data_inicio="2024-06-01", data_fim="2024-06-30")
pauta = camara.eventos_pauta(id_evento=audiencias["id"].unique().tolist())
```

- Com `id_orgao`, só `cod_tipo_evento` é aceito entre os códigos. Sem `data_fim`, vêm também os eventos já marcados para o futuro.
- A audiência conjunta de duas comissões sai em duas linhas: conte eventos por `id` único. A lista e os detalhes podem dar horas de início diferentes.

Os códigos de tipo e situação saem de `camara.referencias()` (`references/camara-arquivos.md`).
