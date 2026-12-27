# Câmara: votações, órgãos e eventos

API de Dados Abertos da Câmara. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Votações

O `id` de `raspe.camara_votacoes()` (texto, como `"2196833-395"`) é o `id_votacao` das demais.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_votacoes()` | votação | `data_inicio` e `data_fim`, com ou sem `id_orgao`; ou `id_proposicao`; ou `id_evento` |
| `raspe.camara_votacoes_detalhes()` | votação, com efeitos e proposições afetadas | `id_votacao` (obrigatório) |
| `raspe.camara_votos()` | voto de um deputado numa votação nominal | `id_votacao` (obrigatório) |
| `raspe.camara_orientacoes()` | orientação de um partido ou bloco | `id_votacao` (obrigatório) |

```python
import raspe

da_pec = raspe.camara_votacoes().raspar(id_proposicao=2196833)   # PEC 45/2019; o id de camara_proposicoes
da_ccjc = raspe.camara_votacoes().raspar(id_orgao=2003, data_inicio="2023-05-01", data_fim="2023-05-31")
votos = raspe.camara_votos().raspar(id_votacao=da_pec["id"].tolist())
```

- A busca por período e a por `id_orgao` exigem `data_inicio`. `id_proposicao` e `id_evento` trazem tudo e não aceitam data: filtre o DataFrame depois.
- Votação simbólica não tem votos registrados: `camara_votos` sai vazio para ela.
- **Todos os votos de um ano**: `raspe.camara_arquivos()` com `arquivo="votacoesVotos"`, num pedido, em vez de uma consulta por votação (`references/camara-arquivos.md`).

## Órgãos (comissões, CPIs, Mesa, Plenário)

O `id` de `raspe.camara_orgaos()` é o `id_orgao` das demais, das votações e dos eventos (2003 é a CCJC).

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_orgaos()` | órgão | `sigla`, `cod_tipo_orgao`, `data_inicio`, `data_fim` (data de criação) |
| `raspe.camara_orgaos_detalhes()` | órgão, com datas, sala e página | `id_orgao` (obrigatório) |
| `raspe.camara_orgaos_membros()` | deputado, cargo e período no órgão | `id_orgao` com `data_inicio`; `data_fim` |

```python
import raspe

permanentes = raspe.camara_orgaos().raspar(cod_tipo_orgao=2)
cpis = raspe.camara_orgaos().raspar(cod_tipo_orgao=4, data_inicio="2019-02-01")
membros = raspe.camara_orgaos_membros().raspar(id_orgao=2003, data_inicio="2023-02-01")
```

- **As datas de `camara_orgaos` são as de criação**, e não o período de atividade: a CCJC, criada em 2011, não vem com `data_inicio="2024-01-01"`. Sem data, vêm só os órgãos sem data de fim. Para a lista mais completa, junte a busca sem data com a de `data_inicio="1900-01-01"`.
- `sigla` e datas não vão juntas.
- **Composição atual**: `camara_orgaos_membros` traz quem passou pelo órgão no período, inclusive quem já saiu. Quem segue nele tem `data_fim` nula.

## Eventos (sessões, reuniões, audiências públicas)

O `id` de `raspe.camara_eventos()` é o `id_evento` das demais e de `raspe.camara_votacoes()`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_eventos()` | par evento e órgão que o promove | `data_inicio` (obrigatória), `data_fim`; `id_deputado` ou `id_orgao`; sem id, `cod_tipo_evento`, `cod_situacao`, `cod_tipo_orgao` |
| `raspe.camara_eventos_detalhes()` | evento, com órgãos e requerimentos em lista | `id_evento` (obrigatório) |
| `raspe.camara_eventos_deputados()` | deputado presente | `id_evento` (obrigatório) |
| `raspe.camara_eventos_orgaos()` | órgão do evento | `id_evento` (obrigatório) |
| `raspe.camara_eventos_pauta()` | item da pauta, com a proposição e o relator | `id_evento` (obrigatório) |

```python
import raspe

audiencias = raspe.camara_eventos().raspar(cod_tipo_evento=120, data_inicio="2024-06-01", data_fim="2024-06-30")
pauta = raspe.camara_eventos_pauta().raspar(id_evento=audiencias["id"].unique().tolist())
```

- Com `id_orgao`, só `cod_tipo_evento` é aceito entre os códigos. Sem `data_fim`, vêm também os eventos já marcados para o futuro.
- A audiência conjunta de duas comissões sai em duas linhas: conte eventos por `id` único. A lista e os detalhes podem dar horas de início diferentes.

Os códigos de tipo e situação saem de `raspe.camara_referencias()` (`references/camara-arquivos.md`).
