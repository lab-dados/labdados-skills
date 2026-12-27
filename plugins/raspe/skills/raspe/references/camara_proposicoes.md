# raspe.camara_proposicoes

## Fonte e escopo

Proposições da Câmara dos Deputados pela API oficial de Dados Abertos — `https://dadosabertos.camara.leg.br/api/v2/proposicoes`. Lista projetos de lei, PECs, requerimentos e demais proposições, tenham virado norma ou não. Para a legislação já publicada, a fonte é outra: `raspe.camara()` (veja `references/camara.md`).

## Assinatura

```python
raspe.camara_proposicoes().raspar(
    pesquisa: str | list[str] = "",
    ano: int | None = None,
    sigla_tipo: str = "",
    numero: int | None = None,
    autor: str = "",
    id_autor: int | None = None,
    sigla_partido_autor: str = "",
    sigla_uf_autor: str = "",
    cod_tema: int | None = None,
    data_inicio: str | None = None,
    data_fim: str | None = None,
    paginas: range | None = None,
) -> pd.DataFrame
```

A busca precisa de um filtro de tempo (`ano`, `data_inicio` ou `data_fim`) ou de um destes: `pesquisa`, `numero`, `autor`, `id_autor`, `sigla_partido_autor`, `sigla_uf_autor`, `cod_tema`. Só `sigla_tipo` não basta.

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `id` | inteiro | Identificador da proposição na Câmara. | 2239462 |
| `uri` | texto | Endereço da proposição na API, que devolve os detalhes dela. | https://dadosabertos.camara.leg.br/api/v2/proposicoes/2239462 |
| `sigla_tipo` | texto | Sigla do tipo de proposição. | PL |
| `cod_tipo` | inteiro | Código numérico do tipo de proposição. | 139 |
| `numero` | inteiro | Número da proposição. | 696 |
| `ano` | inteiro | Ano da identificação da proposição, que pode diferir do ano de `data_apresentacao`. | 2020 |
| `ementa` | texto | Ementa da proposição. | Dispõe sobre o uso da telemedicina durante a crise causada pelo coronavírus |
| `data_apresentacao` | texto | Data e hora de apresentação, em ISO 8601 sem fuso, como a API devolve. | 2020-03-18T10:54 |
| `termo_busca` | texto | Termo de busca que gerou a linha: o valor de `pesquisa` ou, numa busca com lista, o item da lista. | natjus |

<!-- colunas-raspe:tabela:fim -->

## Parâmetros específicos

- `pesquisa`: termo procurado nas proposições. É o único parâmetro que aceita lista. Vazia, a busca fica só com os demais filtros.
- `ano`: ano da identificação da proposição (o 2020 de PL 696/2020), com quatro dígitos. Pode não ser o ano de apresentação, que se filtra com `data_inicio` e `data_fim`.
- `sigla_tipo`: sigla do tipo de proposição, como a Câmara a escreve (`"PL"`, `"PEC"`). Vazio, não filtra. O filtro não é o `tipo_materia` de `raspe.camara()`, que aqui levanta `ValidationError`.
- `numero`: número da proposição (o 696 de PL 696/2020).
- `autor`: nome do autor, ou parte dele. `id_autor`: o `id` de `raspe.camara_deputados()`.
- `sigla_partido_autor`, `sigla_uf_autor`: partido e UF de algum dos autores; vários separados por vírgula (`"PT,PSOL"`).
- `cod_tema`: código da área temática, de `raspe.camara_referencias()` com `tabela="proposicoes/codTema"`.
- `data_inicio`, `data_fim`: período da data de apresentação, em `YYYY-MM-DD`, `DD/MM/YYYY` ou `YYYYMMDD`.
- `paginas`: 100 proposições por página, 1-based. Não é aceito na busca dividida por período (veja abaixo).

## Gotchas

- **Sem filtro de tempo, a busca cobre a base inteira.** A API sozinha só devolveria os últimos 30 dias; o raspe pede a base inteira quando não vêm `ano`, `data_inicio` nem `data_fim`. Isso só funciona com `pesquisa` ou outro dos filtros listados acima: sem nenhum deles e sem filtro de tempo, `ValidationError` antes da busca (a API não responde a tempo).
- **Período de mais de 3 meses é dividido.** A API recusa `data_inicio` e `data_fim` a mais de 3 meses uma da outra. O raspe divide o período em janelas de até 3 meses e junta as proposições sem repetir, em ordem de `id`. Com `pesquisa`, `numero`, `autor` ou `id_autor`, ele tenta antes uma consulta só com `data_inicio` e tira o que foi apresentado depois de `data_fim`, o que costuma sair em 1 a 3 requisições. Sem eles, vai uma consulta por janela: um período de anos leva dezenas de requisições.
- **`paginas` na busca dividida levanta `ValidationError`**: cada janela tem a própria paginação. Tire `paginas` ou encurte o período. Uma data só, ou `ano`, não tem o limite de 3 meses e aceita `paginas`.
- **`ementa` é o único texto da lista.** Autor, situação e tramitação saem das tabelas de detalhe, abaixo.
- **Não há filtro de situação**: a API documenta um, mas o ignora. Filtre pelo status em `raspe.camara_proposicoes_detalhes()`.
- `data_apresentacao` vem como texto, com hora (`2020-03-18T10:54`). Converta com `pd.to_datetime` antes de ordenar ou filtrar por data.

## Detalhes de cada proposição

Cruzam com a lista pelo `id` dela (`id_proposicao`, valor ou lista, com uma consulta por item). Regras comuns, parâmetros e colunas: `references/dados-abertos.md`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_proposicoes_detalhes()` | proposição, com o status atual e o endereço do inteiro teor | `id_proposicao` (obrigatório) |
| `raspe.camara_proposicoes_autores()` | autor | `id_proposicao` (obrigatório) |
| `raspe.camara_proposicoes_relacionadas()` | proposição relacionada (parecer, requerimento, apensada) | `id_proposicao` (obrigatório) |
| `raspe.camara_proposicoes_temas()` | área temática | `id_proposicao` (obrigatório) |
| `raspe.camara_proposicoes_tramitacoes()` | tramitação | `id_proposicao` (obrigatório), `data_inicio`, `data_fim` |

Sem data, a tramitação traz o histórico inteiro. Nas relacionadas, separe pela coluna `sigla_tipo` (`PRL` é parecer do relator; as demais siglas estão em `raspe.camara_referencias()` com `tabela="proposicoes/siglaTipo"`). As votações de uma proposição saem de `raspe.camara_votacoes().raspar(id_proposicao=2239462)` (`references/camara-votacoes-eventos.md`). Para autores ou temas de um ano inteiro, `raspe.camara_arquivos()` com `arquivo="proposicoesAutores"` ou `arquivo="proposicoesTemas"` (`references/camara-arquivos.md`).

## Exemplo

```python
import raspe

# Projetos de lei de 2020 sobre telemedicina
df = raspe.camara_proposicoes().raspar(pesquisa="telemedicina", ano=2020, sigla_tipo="PL")
print(df[["sigla_tipo", "numero", "ano", "ementa"]].head())

# Tudo o que foi apresentado sobre o tema em dois anos (busca dividida: sem `paginas`)
df = raspe.camara_proposicoes().raspar(
    pesquisa="telemedicina",
    data_inicio="2020-01-01",
    data_fim="2021-12-31",
)
print(df["sigla_tipo"].value_counts())
```

```python
# Autores e tramitação das proposições encontradas
lista = raspe.camara_proposicoes().raspar(pesquisa="telemedicina", ano=2020, sigla_tipo="PL")
ids = lista["id"].tolist()
autores = raspe.camara_proposicoes_autores().raspar(id_proposicao=ids)
tramitacoes = raspe.camara_proposicoes_tramitacoes().raspar(id_proposicao=ids)
```

## Recomendação para dataframeit

`text_column = "ementa"`
