# senado.legislacao()

## Fonte e escopo

Busca no portal do Senado Federal — `https://www6g.senado.leg.br/busca`. Retorna resultados filtrados pela coleção "Legislação Federal" (normas já publicadas). Projetos de lei e demais processos legislativos saem de `senado.processos()`.

## Assinatura

```python
senado = raspe.scraper("senado")
senado.legislacao(
    pesquisa: str | list[str] = "",
    ano: int | None = None,
    tipo_materia: str = "",
    paginas: range | None = None,
) -> pd.DataFrame
```

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `titulo` | texto | Tipo, número e data da norma e, entre parênteses, a versão do texto. | Decreto nº 10.558 de 03/12/2020 (Publicação Original) |
| `link_norma` | texto | Endereço do texto da norma nessa versão. | https://legis.senado.leg.br/norma/32956034/publicacao/32957954 |
| `link_detalhes` | texto ou nulo | Endereço da ficha da norma, ou nulo quando o resultado não traz o botão da ficha. | https://legis.senado.leg.br/norma/32956034 |
| `ementa` | texto ou nulo | Ementa da norma, inteira (a página a mostra cortada quando é longa). | Institui o Comitê Interministerial de Doenças Raras. |
| `data_norma` | texto ou nulo | Data da norma, em DD/MM/AAAA. | 03/12/2020 |
| `trecho` | texto ou nulo | Trecho do texto da norma que a busca mostra, em geral em volta do termo pesquisado. | Institui o Comitê Interministerial de Doenças Raras. |
| `termo_busca` | texto | Termo de busca que gerou a linha: o valor de `pesquisa` ou, numa busca com lista, o item da lista. | natjus |

<!-- colunas-raspe:tabela:fim -->

## Parâmetros específicos

- `pesquisa`: opcional; vazia, a busca fica só com `ano` e `tipo_materia`. É o único parâmetro que aceita lista, e a coluna `termo_busca` sai sempre, com o valor dela (vazio se não veio). Sem `pesquisa`, `ano` nem `tipo_materia`, a busca cobre toda a coleção: limite com `paginas`.
- `ano`: ano do ato, com quatro dígitos (ex.: `ano=2024`). Fora disso (`ano=0`, `ano=23`), `ValidationError` antes da busca.
- `tipo_materia`: tipo de norma no formato `"SIGLA - Nome"` do filtro da busca do Senado, como `"LEI - Lei"`. A sigla sozinha (`"LEI"`) dá zero resultados, sem erro. O formato não é o da Câmara (`"Lei Ordinária"`). Vazio, não filtra.

## Gotchas

- **Uma linha por versão do texto da norma** (a original, a compilada), e não por norma: o `titulo` diz qual é a versão. Para contar normas, tire as repetidas por `link_detalhes`, que é o endereço da norma. Ele vem nulo quando o portal não o traz: conte essas linhas à parte, porque `drop_duplicates` trata os nulos como iguais.
- O portal às vezes pede uma verificação anti-robô; o raspe a resolve sozinho.
- 10 resultados por página.

## Exemplo

```python
import raspe

senado = raspe.scraper("senado")
df = senado.legislacao(
    pesquisa=["educação", "saúde"],
    ano=2024,
    paginas=range(1, 3),
)
print(df["termo_busca"].value_counts())
```
