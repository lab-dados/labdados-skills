# Senado e Congresso: comissões, composições, mesas e reuniões

API de Dados Abertos do Senado. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Qual tabela usar

- Uma linha por vaga, composição atual: `raspe.senado_comissoes_membros()`. Na comissão encerrada, vem a última composição, se você tiver o código dela (2441 é a CPI da Pandemia).
- Composição num período passado: só nas comissões mistas permanentes, em `raspe.senado_comissoes_mistas_membros()`. Para as demais, parta dos senadores: `raspe.senado_senadores_comissoes()` (`references/senado-senadores.md`).
- Uma linha por comissão, com os membros em lista: `raspe.senado_composicoes()` (Senado) e `raspe.senado_composicoes_congresso()` (Congresso).

## Comissões

O `codigo` de `raspe.senado_comissoes()` é o `id_colegiado` das demais (34 é a CCJ, 38 a CAE).

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_comissoes()` | colegiado em atividade, do Senado e do Congresso | nenhum |
| `raspe.senado_comissoes_detalhes()` | colegiado, com cargos, eventos e composição em listas | `id_colegiado` (obrigatório) |
| `raspe.senado_comissoes_membros()` | vaga na composição atual | `id_colegiado` (obrigatório) |
| `raspe.senado_comissoes_mistas_membros()` | vaga numa comissão mista permanente no período | `id_colegiado` com `data_inicio`; `data_fim` |
| `raspe.senado_comissoes_tipo()` | comissão do Senado de um tipo | `tipo` (obrigatório) |
| `raspe.senado_comissoes_mistas()` | comissão mista permanente | nenhum |
| `raspe.senado_comissoes_mistas_composicao()` | comissão mista, com a composição por dono da vaga | `id_colegiado` (obrigatório) |
| `raspe.senado_composicoes()` | comissão do Senado, com membros, vagas e subcomissões em listas | `tipo` (obrigatório) |
| `raspe.senado_composicoes_congresso()` | colegiado do Congresso, com cargos e membros em listas | `tipo` ou `tipo_geral` |
| `raspe.senado_mesa_senado()` | Mesa do Senado, com os cargos | nenhum |
| `raspe.senado_mesa_congresso()` | Mesa do Congresso, com os cargos | nenhum |

```python
import raspe

comissoes = raspe.senado_comissoes().raspar()
membros = raspe.senado_comissoes_membros().raspar(id_colegiado=[34, 38])
cpis = raspe.senado_comissoes_tipo().raspar(tipo="cpi")
medidas_provisorias = raspe.senado_composicoes_congresso().raspar(tipo="mpv")
```

- `tipo` nas do Senado: `"permanente"`, `"cpi"`, `"temporaria"`. No Congresso, também `"mpv"`, `"cpmi"`, `"veto"` e outros; os conselhos vão em `tipo_geral="orgaos"`. O tipo sem colegiado em atividade sai vazio.
- As listas só trazem o que está em atividade hoje; o código de uma comissão encerrada sai de `raspe.senado_senadores_comissoes()`. A vaga vazia costuma vir como `VAGO`, sem código.
- `senado_comissoes_mistas_membros` só cobre a legislatura atual: antes de 01/02/2023, sai vazia.
- Em `senado_composicoes` e `senado_mesa_senado`, o código do parlamentar está na chave `Http` dos objetos das listas.

## Reuniões

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_reunioes()` | reunião de comissão, com situação, presidente e pauta (desde 2011) | `data_inicio` e `data_fim`, ou `id_reuniao` |
| `raspe.senado_reunioes_documentos()` | comissão, com o endereço do PDF da última reunião | `sigla_comissao` e `tipo_documento` (obrigatórios) |

```python
import raspe

reunioes = raspe.senado_reunioes().raspar(data_inicio="2024-11-01", data_fim="2024-11-30")
da_ccj = reunioes[reunioes["colegiado_criador_codigo"] == 34]
raspe.senado_reunioes_documentos().raspar(sigla_comissao=["CCJ", "CAE"], tipo_documento="pauta")
```

- Não há filtro de comissão em `senado_reunioes`: colete o período e filtre por `colegiado_criador_codigo`.
- `tipo_documento`: `"pauta"`, `"pautacheia"` (com os textos) ou `"resultado"`. `sigla_comissao` diferencia maiúsculas (`CEsp`): use a de `raspe.senado_comissoes()`. Os documentos das demais reuniões estão nas colunas `url_*` de `senado_reunioes`.
- As votações em comissão estão em `raspe.senado_votacoes_comissao()` (`references/senado-plenario.md`), e o texto das reuniões, em `raspe.senado_notas_taquigraficas()`.
