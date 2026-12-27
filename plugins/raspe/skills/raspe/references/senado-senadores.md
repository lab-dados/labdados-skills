# Senado: senadores, lideranças, discursos e gastos de gabinete

APIs de Dados Abertos do Senado, a legislativa e a administrativa. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Senadores

O `codigo_parlamentar` das listas é o `id_senador` das demais tabelas, inclusive de `raspe.senado_votacoes()`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_senadores()` | senador em exercício hoje | `uf`, `participacao` |
| `raspe.senado_senadores_afastados()` | senador afastado hoje | nenhum |
| `raspe.senado_senadores_legislatura()` | titular ou suplente com mandato na legislatura | `legislatura`, ou `legislatura_inicio` com `legislatura_fim`; `uf`, `participacao`, `exercicio` |
| `raspe.senado_senadores_detalhes()` | senador, com nascimento, naturalidade e contato | `id_senador` (obrigatório) |
| `raspe.senado_senadores_mandatos()` | mandato, com suplentes, exercícios e partidos | `id_senador` (obrigatório) |
| `raspe.senado_senadores_licencas()` | licença, pelo dia de início | `id_senador` (obrigatório), `data_inicio`, `data_fim` |
| `raspe.senado_senadores_filiacoes()` | filiação partidária | `id_senador` (obrigatório) |
| `raspe.senado_senadores_comissoes()` | participação em comissão | `id_senador` (obrigatório), `ativo`, `sigla_comissao` |
| `raspe.senado_senadores_cargos()` | cargo em comissão (presidência, vice) | `id_senador` (obrigatório), `ativo`, `sigla_comissao` |
| `raspe.senado_senadores_profissoes()` | profissão | `id_senador` (obrigatório) |
| `raspe.senado_senadores_historico_academico()` | curso | `id_senador` (obrigatório) |

```python
import raspe

df = raspe.senado_senadores_legislatura().raspar(legislatura=[56, 57], exercicio="S")
ids = df["codigo_parlamentar"].unique().tolist()
filiacoes = raspe.senado_senadores_filiacoes().raspar(id_senador=ids)
```

- Com lista em `legislatura`, o senador de mandato que atravessa duas aparece uma vez em cada. Com o intervalo, vem uma vez só, e a coluna `legislatura` fica nula.
- `senado_senadores_legislatura` inclui suplentes que nunca assumiram: `exercicio="S"` os tira.
- Código inexistente sai sem linhas, sem erro.

## Blocos e lideranças

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_blocos()` | bloco em atividade no Senado | nenhum |
| `raspe.senado_blocos_detalhes()` | bloco, com composição e lideranças em listas (também os da Câmara) | `codigo_bloco` (obrigatório) |
| `raspe.senado_liderancas()` | designação de líder ou vice, no Senado, na Câmara ou no Congresso | `casa`, `vigente`, `codigo_parlamentar`, `codigo_partido`, `codigo_bloco`, `codigo`, `sigla_tipo_lideranca`, `id_tipo_unidade_lideranca` |

`senado_liderancas` sem filtro de código traz só as vigentes; `vigente=["S", "N"]` traz a história, desde 1995. Não há filtro de período: filtre `data_designacao`.

## Discursos e apartes

O `codigo_pronunciamento` das listas vai às tabelas de texto.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_discursos()` | pronunciamento de sessão plenária, de qualquer orador | `data_inicio` (obrigatória), `data_fim`, `sigla_casa`, `tipo_sessao`, `numero_sessao` |
| `raspe.senado_senadores_discursos()` | discurso do senador | `id_senador` com `data_inicio`; `data_fim`, `casa`, `tipo_sessao`, `numero_sessao` |
| `raspe.senado_senadores_apartes()` | pronunciamento aparteado pelo senador | `id_senador` (obrigatório), `data_inicio`, `data_fim`, `casa`, `tipo_sessao`, `numero_sessao` |
| `raspe.senado_discursos_texto()` | pronunciamento, com o texto integral | `codigo_pronunciamento` (obrigatório) |
| `raspe.senado_discursos_arquivo()` | pronunciamento, com o arquivo RTF ou DOCX em bytes | `codigo_pronunciamento` (obrigatório) |

```python
import raspe

discursos = raspe.senado_discursos().raspar(data_inicio="2024-11-01", data_fim="2024-11-30")
textos = raspe.senado_discursos_texto().raspar(codigo_pronunciamento=discursos["codigo_pronunciamento"].tolist())
completo = discursos.merge(textos, on="codigo_pronunciamento")
```

- **Não há busca por tema.** Colete o período e procure o termo no `texto`; o resumo e a indexação sozinhos podem deixar discursos de fora.
- Nos apartes, o partido e a UF (`orador_*`) são os do orador aparteado, e não os do senador pedido.
- O pronunciamento sem texto puro sai com `texto` nulo.

## Gastos, benefícios e gabinetes

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_ceaps()` | despesa da cota parlamentar (CEAPS) de todos os senadores | `ano` (obrigatório), `formato` |
| `raspe.senado_recursos_utilizados()` | senador em exercício e ano: cota, outros gastos, benefícios e pessoal | `id_senador` (obrigatório), `ano` |
| `raspe.senado_auxilio_moradia()` | senador, com auxílio-moradia ou imóvel funcional | nenhum |
| `raspe.senado_escritorios_apoio()` | escritório de apoio no estado | nenhum |
| `raspe.senado_gabinetes()` | gabinete de senador em exercício, com contato | `id_senador`, `formato` |
| `raspe.senado_quantitativos_senadores()` | data, com a contagem de senadores e ex-senadores na folha (2017 a 2021) | `formato` |

```python
import raspe

ceaps = raspe.senado_ceaps().raspar(ano=2025)
```

- A CEAPS começa em 2008, ano que só traz o tipo de despesa e o valor. Um ano recente tem cerca de 24 mil despesas, num pedido.
- `senado_recursos_utilizados` só vale para quem está em exercício: outro senador levanta `APIError`. Sem `ano`, é o ano corrente.
- Auxílio-moradia e escritórios não trazem o código do senador: cruze pelo nome.
- O CPF de fornecedor vem mascarado pela API, mas com o nome.

## Ex-senadores aposentados e pensionistas

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_senadores_aposentados()` | ex-senador aposentado, com a remuneração | `formato` |
| `raspe.senado_senadores_aposentados_regime()` | ex-senador aposentado de um regime, com a data | `regime` (obrigatório: IPC ou PSSC) |
| `raspe.senado_senadores_pensionistas()` | pensionista de ex-senador, pelo IPC | nenhum |

A API não diz o mês da remuneração nem se ela é bruta, e a lista de pensionistas não diz de qual ex-senador é a pensão.
