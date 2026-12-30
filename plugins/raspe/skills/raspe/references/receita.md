# receita.normas()

## Fonte e escopo

Portal de normas da Receita Federal — `https://normas.receita.fazenda.gov.br`. Instruções normativas, portarias, atos declaratórios, soluções de consulta e de divergência e os demais atos publicados, inclusive os revogados. A busca traz a ementa; o texto integral e as relações entre atos saem de `receita.normas_textos()` e `receita.normas_relacoes()`.

Os acórdãos das Delegacias de Julgamento não estão aqui: saem de `receita.decisoes_drj()`, e os do CARF, de `carf.acordaos()`.

## Assinatura

```python
receita = raspe.scraper("receita")
receita.normas(
    pesquisa: str | list[str] = "",
    data_inicio: str | None = None,
    data_fim: str | None = None,
    ano: int | None = None,
    paginas: range | None = None,
    numero: str = "",
    tipo: str = "",
    orgao: str = "",
    apenas_vigentes: bool = False,
) -> pd.DataFrame
```

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `id` | inteiro | Identificador do ato no portal. | 113050 |
| `tipo` | texto | Tipo do ato. | Instrução Normativa |
| `sigla_tipo` | texto | Sigla do tipo do ato. | IN |
| `numero` | texto | Número do ato. | 1982 |
| `ano` | inteiro | Ano do ato, que pode diferir do ano de `data_publicacao`. | 2020 |
| `orgao` | texto | Sigla do órgão que editou o ato; no ato conjunto, as siglas separadas por ponto e vírgula. | RFB |
| `data_ato` | texto | Data do ato, em YYYY-MM-DD. | 2020-10-09 |
| `data_publicacao` | texto | Data de publicação do ato, em YYYY-MM-DD. | 2020-10-13 |
| `ementa` | texto | Ementa do ato, sem as marcas de HTML. | Altera a Instrução Normativa RFB nº 1.702, de 21 de março de 2017 |
| `vigente` | booleano | Se o ato estava vigente na data da coleta, segundo o portal. | True |
| `url` | texto | Endereço da página do ato, com o texto integral. | https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/113050 |
| `termo_busca` | texto | Termo de busca que gerou a linha: o valor de `pesquisa` ou, numa busca com lista, o item da lista. | natjus |

<!-- colunas-raspe:tabela:fim -->

## Parâmetros específicos

- `pesquisa`: procura no texto dos atos; entre aspas (`'"regime de drawback"'`), a expressão. É o único parâmetro que aceita lista.
- `ano`: ano do ato (o 2022 de IN RFB 2121/2022), que pode não ser o de publicação.
- `data_inicio`, `data_fim`: data de publicação.
- `numero`: número do ato, com ou sem ponto, em texto.
- `tipo`: nome (`"Instrução Normativa"`) ou sigla (`"IN"`). `orgao`: sigla (`"RFB"`, `"Cosit"`). Um valor que o portal não tem levanta `ValidationError`, com o endereço da lista.
- `apenas_vigentes`: `True` tira os atos que não estão vigentes na data da busca.

## Texto integral e relações entre atos

| Comando | Uma linha por | Filtros |
|---|---|---|
| `receita.normas_textos()` | ato, com o texto em três versões | `id_ato` (obrigatório, valor ou lista) |
| `receita.normas_relacoes()` | relação entre o ato pedido e outro | `id_ato` (obrigatório, valor ou lista) |

- `texto_original` é o publicado; `texto_compilado`, a última redação de cada dispositivo, sem os revogados; `texto_anotado`, todas as redações, com as anotações do portal entre colchetes.
- Em `receita.normas_relacoes`, `direcao` diz se o ato pedido fez (`feita`) ou sofreu (`sofrida`) a alteração, revogação ou retificação. Quem pede os dois atos da relação recebe duas linhas.
- O ato que o portal não abre fica fora do resultado, com `UserWarning`.
- As colunas das duas: `receita.normas_textos.raspador.schema_saida.model_fields` (veja `references/dados-abertos.md`).

## Gotchas

- **Sem filtro nenhum, vem a base inteira** (cerca de 117 mil atos em dezembro de 2026). Cada página tem 1.000 atos, ou 200 quando se passa `paginas`: teste com `paginas=range(1, 2)`.
- **Uma consulta por ato no texto integral**: filtre a lista antes. Ato muito longo pode demorar minutos; se passar do limite, aumente-o ao criar o objeto, com `raspe.scraper("receita", timeout=(10, 600))`.
- **Série no tempo**: de 2012 para 2013 o número de atos passa de 1.000 para 9.286, sobretudo pela entrada de atos das unidades locais. Não leia isso como aumento da produção normativa.
- Anexo em PDF, Word ou imagem entra no texto só com o nome do arquivo.

## Exemplo

```python
import raspe

receita = raspe.scraper("receita")
atos = receita.normas(pesquisa="drawback", ano=2020)
textos = receita.normas_textos(id_ato=atos["id"].tolist())
completo = atos.merge(textos.drop(columns=["data_publicacao", "vigente"]), left_on="id", right_on="id_ato")
```

## Recomendação para dataframeit

`text_column = "ementa"`, ou `"texto_compilado"` em `receita.normas_textos`.
