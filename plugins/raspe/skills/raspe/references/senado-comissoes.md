# Senado e Congresso: comissões, composições, mesas e reuniões

API de Dados Abertos do Senado. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Qual tabela usar

- Uma linha por vaga, composição atual: `senado.comissoes_membros()`. Na comissão encerrada, vem a última composição, se você tiver o código dela (2441 é a CPI da Pandemia).
- Composição num período passado: só nas comissões mistas permanentes, em `senado.comissoes_mistas_membros()`. Para as demais, parta dos senadores: `senado.senadores_comissoes()` (`references/senado-senadores.md`).
- Uma linha por comissão, com os membros em lista: `senado.composicoes()` (Senado) e `senado.composicoes_congresso()` (Congresso).

## Comissões

O `codigo` de `senado.comissoes()` é o `id_colegiado` das demais (34 é a CCJ, 38 a CAE).

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.comissoes()` | colegiado em atividade, do Senado e do Congresso | nenhum |
| `senado.comissoes_detalhes()` | colegiado, com cargos, eventos e composição em listas | `id_colegiado` (obrigatório) |
| `senado.comissoes_membros()` | vaga na composição atual | `id_colegiado` (obrigatório) |
| `senado.comissoes_mistas_membros()` | vaga numa comissão mista permanente no período | `id_colegiado` com `data_inicio`; `data_fim` |
| `senado.comissoes_tipo()` | comissão do Senado de um tipo | `tipo` (obrigatório) |
| `senado.comissoes_mistas()` | comissão mista permanente | nenhum |
| `senado.comissoes_mistas_composicao()` | comissão mista, com a composição por dono da vaga | `id_colegiado` (obrigatório) |
| `senado.composicoes()` | comissão do Senado, com membros, vagas e subcomissões em listas | `tipo` (obrigatório) |
| `senado.composicoes_congresso()` | colegiado do Congresso, com cargos e membros em listas | `tipo` ou `tipo_geral` |
| `senado.mesa_senado()` | Mesa do Senado, com os cargos | nenhum |
| `senado.mesa_congresso()` | Mesa do Congresso, com os cargos | nenhum |

```python
import raspe

senado = raspe.scraper("senado")
comissoes = senado.comissoes()
membros = senado.comissoes_membros(id_colegiado=[34, 38])
cpis = senado.comissoes_tipo(tipo="cpi")
medidas_provisorias = senado.composicoes_congresso(tipo="mpv")
```

- `tipo` nas do Senado: `"permanente"`, `"cpi"`, `"temporaria"`. No Congresso, também `"mpv"`, `"cpmi"`, `"veto"` e outros; os conselhos vão em `tipo_geral="orgaos"`. O tipo sem colegiado em atividade sai vazio.
- As listas só trazem o que está em atividade hoje; o código de uma comissão encerrada sai de `senado.senadores_comissoes()`. A vaga vazia costuma vir como `VAGO`, sem código.
- `senado.comissoes_mistas_membros` só cobre a legislatura atual: antes de 01/02/2023, sai vazia.
- Em `senado.composicoes` e `senado.mesa_senado`, o código do parlamentar está na chave `Http` dos objetos das listas.

## Reuniões

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.reunioes()` | reunião de comissão, com situação, presidente e pauta (desde 2011) | `data_inicio` e `data_fim`, ou `id_reuniao` |
| `senado.reunioes_documentos()` | comissão, com o endereço do PDF da última reunião | `sigla_comissao` e `tipo_documento` (obrigatórios) |

```python
import raspe

senado = raspe.scraper("senado")
reunioes = senado.reunioes(data_inicio="2024-11-01", data_fim="2024-11-30")
da_ccj = reunioes[reunioes["colegiado_criador_codigo"] == 34]
senado.reunioes_documentos(sigla_comissao=["CCJ", "CAE"], tipo_documento="pauta")
```

- Não há filtro de comissão em `senado.reunioes`: colete o período e filtre por `colegiado_criador_codigo`.
- `tipo_documento`: `"pauta"`, `"pautacheia"` (com os textos) ou `"resultado"`. `sigla_comissao` diferencia maiúsculas (`CEsp`): use a de `senado.comissoes()`. Os documentos das demais reuniões estão nas colunas `url_*` de `senado.reunioes`.
- As votações em comissão estão em `senado.votacoes_comissao()` (`references/senado-plenario.md`), e o texto das reuniões, em `senado.notas_taquigraficas()`.
