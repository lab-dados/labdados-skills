# receita.decisoes_drj()

## Fonte e escopo

Pesquisa de ementas dos atos decisórios da Receita Federal — `https://atosdecisorios.receita.fazenda.gov.br/consultaweb/index.jsf`. Acórdãos das Delegacias de Julgamento (DRJ), a primeira instância do contencioso administrativo fiscal federal, das câmaras e turmas recursais e do CEJUL, e também decisões e soluções de consulta e de divergência. A segunda instância é o CARF (`carf.acordaos()`).

**Só ementas.** O inteiro teor fica de fora, porque o portal pede captcha para abrir cada ato. Avise o usuário antes da coleta e não tente contornar.

**Não é `receita.normas()`**, que busca no portal de normas da Receita (instruções normativas, portarias e soluções de consulta, com o texto integral). Para solução de consulta, prefira `receita.normas()`; para julgamento de impugnação de contribuinte, `receita.decisoes_drj()`.

## Assinatura

```python
receita = raspe.scraper("receita")
receita.decisoes_drj(
    pesquisa: str | list[str] = "",
    data_inicio: str | None = None,
    data_fim: str | None = None,
    ano: int | None = None,
    paginas: range | None = None,
    numero: str = "",
    tipo: str = "",
    unidade: str = "",
    assunto: str = "",
) -> pd.DataFrame
```

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `id` | inteiro | Identificador do ato no portal. | 2720831 |
| `tipo` | texto | Tipo do ato. | Acórdão |
| `unidade` | texto | Sigla da unidade que decidiu. | DRJ08 |
| `numero` | texto | Número do ato, que se repete entre unidades e anos. | 36883 |
| `data_ato` | texto | Data do ato, em YYYY-MM-DD. | 2023-03-22 |
| `ementa` | texto | Ementa inteira, com o assunto e o período de apuração, sem as marcas de HTML. | Assunto: Processo Administrativo Fiscal |
| `termo_busca` | texto | Termo de busca que gerou a linha: o valor de `pesquisa` ou, numa busca com lista, o item da lista. | natjus |

<!-- colunas-raspe:tabela:fim -->

## Parâmetros específicos

A busca precisa de `pesquisa` ou de algum filtro; sem nenhum, levanta `ValidationError`.

- `pesquisa`: palavras da ementa. É o único parâmetro que aceita lista.
- `data_inicio`, `data_fim` e `ano`: data do ato.
- `numero`: só com dígitos (`"36883"`).
- `tipo`, `unidade` e `assunto`: o nome ou a sigla do formulário do portal, sem diferenciar maiúsculas nem acentos (`tipo="Acórdão"`, `assunto="IRPF"`). O valor que o portal não tem levanta `ValidationError`.
- `unidade`: as delegacias têm duas séries de siglas, as por cidade (`"DRJ/SPO"`) e as numeradas (`"DRJ08"`).

## Operadores da busca

- **Palavras soltas são exigidas todas**: `stock options` é o mesmo que `stock AND options`. No site da Receita, qualquer uma serve, e por isso a contagem de lá é maior. Para a frase exata, aspas dentro da string: `'"stock options"'`.
- **`OR` só em maiúsculas.** Com `AND` e `OR` juntos, o `AND` vale antes; os parênteses agrupam: `(ações OR quotas) renda`.
- `-termo` tira os atos com o termo, e `termo*` busca pelo começo da palavra.
- Levantam `ValidationError`, porque o portal responderia zero atos sem avisar: aspas ou parênteses que não fecham, operador sem termo, busca ou parte dela só com negação (`-stock`, `stock OR (NOT options)`) e `: [ ] { }` fora das aspas.
- Para sinônimos, prefira um `OR` a uma lista: com lista, o ato que tem dois dos termos sai em duas linhas.

## Gotchas

- **Nem todo ato é acórdão de DRJ.** Sem `tipo="Acórdão"`, vêm também soluções de consulta e outros atos; e, entre os acórdãos, os das câmaras e turmas recursais e do CEJUL se separam pela coluna `unidade`.
- **Não traz o número do processo**, e por isso não se cruza caso a caso com `carf.acordaos()`.
- **Dígitos em `pesquisa` procuram também o número do ato**, mesmo entre aspas: a busca por uma lei ou um ano pode trazer atos que só têm aquele número. Confira pela ementa.
- **`numero` se repete** entre unidades e anos: identifique o ato por `id`.
- **Não use o `paginas=range(1, 4)` da `SKILL.md` aqui.** Sem `paginas`, a busca vem em pedidos de 1.000 atos, e até 1.000 atos saem em dois pedidos; com `paginas`, as páginas são de 100. Rode direto a busca com termo específico ou filtro; com termo genérico, sonde com `paginas=range(1, 2)`.
- Se o portal passar a pedir captcha na lista, a coleta para com `CaptchaError`: esperar não resolve, e a busca tem de ser feita no navegador.

## Exemplo

```python
import raspe

receita = raspe.scraper("receita")

# o mesmo objeto reaproveita o formulário do portal
df = receita.decisoes_drj(pesquisa='"stock options"', tipo="Acórdão", data_fim="2023-04-18")
df = receita.decisoes_drj(unidade="DRJ08", assunto="IRPF", ano=2023)
print(df[["unidade", "numero", "data_ato", "ementa"]].head())
```

## Recomendação para dataframeit

`text_column = "ementa"`.
