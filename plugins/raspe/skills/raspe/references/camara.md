# camara.legislacao()

## Fonte e escopo

Busca de legislação federal no portal da Câmara dos Deputados — `https://www.camara.leg.br/legislacao/busca`. Retorna normas já publicadas, com âmbito "Legislação Federal", indexadas pela Câmara. Projetos de lei e demais proposições saem de `camara.proposicoes()`.

## Assinatura

```python
camara = raspe.scraper("camara")
camara.legislacao(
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
| `link` | texto | Endereço da norma no portal da Câmara. | https://www2.camara.leg.br/legin/fed/decret/1910-1919/decreto-8332-3-novembro-1910-498462-norma-pe.html |
| `titulo` | texto | Tipo, número e data da norma. | Decreto nº 8.332, de 3 de Novembro de 1910 |
| `ementa` | texto ou nulo | Ementa da norma, ou nulo quando o portal não a traz. | Approva o Codigo do Processo Civil e Commercial do Distrito Federal |
| `situacao` | texto ou nulo | Situação da norma, ou nulo quando o portal não a preenche. | Revogada |
| `termo_busca` | texto | Termo de busca que gerou a linha: o valor de `pesquisa` ou, numa busca com lista, o item da lista. | natjus |

<!-- colunas-raspe:tabela:fim -->

## Parâmetros específicos

- `pesquisa`: opcional; vazia, a busca fica só com `ano` e `tipo_materia`. É o único parâmetro que aceita lista, e a coluna `termo_busca` sai sempre, com o valor dela (vazio se não veio). Sem `pesquisa`, `ano` nem `tipo_materia`, a busca cobre toda a coleção: limite com `paginas`.
- `ano`: ano da norma, com quatro dígitos (ex.: `ano=2024`). Fora disso (`ano=0`, `ano=23`), `ValidationError` antes da busca.
- `tipo_materia`: tipo de norma escrito por extenso, como no filtro da busca da Câmara: `"Lei Ordinária"`, `"Medida Provisória"`. Vale em qualquer caixa, com ou sem acentos, e vários vão separados por vírgula (`"Lei Ordinária,Decreto"`). Sigla (`"LEI"`, `"MPV"`) ou outro valor fora das opções levanta `ValidationError` antes da busca. Vazio, não filtra.

## Gotchas

- **Busca pequena sai pela exportação do portal**: sem `paginas` e com até 300 resultados, o raspe baixa tudo num pedido só, em vez de página a página. Nesses casos, não passar `paginas` é mais econômico.
- **20 resultados por página**: paginação via `pagina` 1-based. O portal só serve as 500 primeiras páginas (10.000 resultados): uma busca maior coleta só essas e emite `UserWarning`. Divida por `ano` ou `tipo_materia`.

## Exemplo

```python
import raspe

camara = raspe.scraper("camara")
df = camara.legislacao(
    pesquisa="educação",
    ano=2024,
    paginas=range(1, 4),
)
print(df.shape, df.columns.tolist())
# (..., 5) ['link', 'titulo', 'ementa', 'situacao', 'termo_busca']
```
