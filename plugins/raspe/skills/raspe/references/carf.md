# carf.acordaos()

## Fonte e escopo

Pesquisa de acórdãos do CARF (Conselho Administrativo de Recursos Fiscais) — `https://acordaos.economia.gov.br`. A base, de 590 mil acórdãos em dezembro de 2026, inclui os antigos Conselhos de Contribuintes e a Câmara Superior de Recursos Fiscais. É a segunda instância do contencioso administrativo fiscal federal; a primeira, das Delegacias de Julgamento, está em `receita.decisoes_drj()`. A busca traz a ementa e a decisão; o PDF do inteiro teor sai de `carf.inteiro_teor()`.

## Assinatura

```python
carf = raspe.scraper("carf")
carf.acordaos(
    pesquisa: str | list[str] = "",
    data_inicio: str | None = None,
    data_fim: str | None = None,
    paginas: range | None = None,
    processo: str = "",
    acordao: str = "",
    secao: str = "",
    camara: str = "",
    turma: str = "",
    relator: str = "",
    texto_decisao: str = "",
    ano_sessao: int | None = None,
    ano_publicacao: int | None = None,
    mes_publicacao: str = "",
    data_sessao_inicio: str | None = None,
    data_sessao_fim: str | None = None,
    exportacao: bool = False,
) -> pd.DataFrame
```

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `id` | texto ou nulo | Identificador do acórdão no portal; nulo com `exportacao=True`. | 9000712 |
| `processo` | texto ou nulo | Número do processo. | 10925.723207/2011-49 |
| `acordao` | texto ou nulo | Número do acórdão. | 9202-009.783 |
| `secao` | texto ou nulo | Seção de julgamento. | Segunda Seção de Julgamento |
| `camara` | texto ou nulo | Câmara. | Quarta Câmara |
| `turma` | texto ou nulo | Turma. | Segunda Turma Ordinária da Quarta Câmara da Segunda Seção |
| `relator` | texto ou nulo | Relator, na grafia do portal, que varia entre acórdãos da mesma pessoa. | MARIA HELENA COTTA CARDOZO |
| `data_sessao` | texto ou nulo | Data da sessão de julgamento, em YYYY-MM-DD, como o portal a traz: há erros de cadastro, como `0001-01-01`. | 2021-08-25 |
| `data_publicacao` | texto ou nulo | Data da publicação, em YYYY-MM-DD. | 2021-10-04 |
| `ementa` | texto ou nulo | Ementa, com as quebras de linha. | PROCESSO ADMINISTRATIVO FISCAL. RECURSO ESPECIAL DE DIVERGÊNCIA. |
| `decisao` | texto ou nulo | Texto da decisão (o resultado do julgamento e a composição), com as quebras de linha. | Acordam os membros do colegiado, por unanimidade de votos, em não conhecer do Recurso Especial. |
| `texto_indexado` | booleano ou nulo | Se o portal extraiu o texto do PDF; sem isso, `pesquisa` não alcança o inteiro teor. | True |
| `sem_conteudo` | booleano ou nulo | Se o portal marca o acórdão como sem conteúdo. | False |
| `arquivo_pdf` | texto ou nulo | Nome do PDF do inteiro teor, que `carf.inteiro_teor()` recebe. | 10925723207201149_6489966.pdf |
| `url_pdf` | texto ou nulo | Endereço do PDF. O portal o entrega dentro de um invólucro que os leitores de PDF podem recusar; `carf.inteiro_teor()` o tira. | https://acordaos.economia.gov.br/documentos/10925723207201149_6489966.pdf |
| `termo_busca` | texto | Termo de busca que gerou a linha: o valor de `pesquisa` ou, numa busca com lista, o item da lista. | natjus |

<!-- colunas-raspe:tabela:fim -->

## Parâmetros específicos

A busca precisa de `pesquisa` ou de algum filtro; sem nenhum, levanta `ValidationError`.

- `pesquisa`: procura no inteiro teor, na ementa e nos demais campos. É o único parâmetro que aceita lista.
- `texto_decisao`: só no texto da decisão (coluna `decisao`), com os mesmos operadores.
- `data_inicio`, `data_fim`, `ano_publicacao` e `mes_publicacao` (AAAAMM, como `"202110"`): data de publicação. `data_sessao_inicio`, `data_sessao_fim` e `ano_sessao`: data do julgamento. Não há `ano`.
- `processo`: com ou sem pontuação. `acordao`: com a pontuação do portal (`"9202-009.783"`).
- `secao`: uma das três seções de julgamento, a `"Câmara Superior de Recursos Fiscais"` ou o antigo conselho (`"Primeiro Conselho de Contribuintes"`, `"Segundo..."`, `"Terceiro..."`).
- `camara`, `turma` e `relator`: o nome inteiro, sem diferenciar maiúsculas nem acentos. O raspador busca todas as grafias do nome no portal; o nome que não existe levanta `ValidationError`, com os parecidos.

## Operadores da busca

- **Palavras soltas são exigidas todas**: `stock options` é o mesmo que `stock AND options`. Para a frase exata, aspas dentro da string: `'"stock options"'`.
- **`OR` só em maiúsculas.** Em minúsculas, `or` vira mais uma palavra que o acórdão precisa ter, sem erro nem aviso. Com os dois juntos, o `AND` vale antes; os parênteses agrupam: `(ações OR quotas) renda`.
- `-termo` tira os acórdãos com o termo, e `termo*` busca pelo começo da palavra.
- Aspas ou parênteses que não fecham e operador sem termo levantam `ValidationError`, porque o portal os descartaria sem avisar.
- Para sinônimos, prefira um `OR` a uma lista: com lista, o acórdão que tem dois dos termos sai em duas linhas.

## Busca normal ou exportação

| | Busca normal | `exportacao=True` |
|---|---|---|
| Máximo por busca | 20 mil acórdãos; acima disso, traz os 20 mil primeiros, com `UserWarning` | 100 mil acórdãos; acima disso, o portal recusa (`APIError`) |
| Pedidos | um por página de 100 acórdãos | um só |
| `id`, `arquivo_pdf` e `url_pdf` | vêm | nulos: não dá para baixar o PDF |
| Período da sessão | opcional | `data_sessao_inicio` e `data_sessao_fim` obrigatórios |
| `paginas` | aceita | levanta `ValidationError` |

Use a exportação para ementa e decisão em volume grande. Para ler o inteiro teor, use a busca normal.

Antes de coletar, rode com `paginas=range(1, 2)`: é um pedido só (mais um por filtro de `camara`, `turma` ou `relator`), e, acima de 20 mil, o `UserWarning` já traz o total. Nesse caso, vá direto à divisão: por `secao` ou por termos, que não dependem da data, ou por período, que perde os acórdãos sem data (veja "Gotchas"). Use o mesmo objeto nos blocos, que guarda os nomes já conferidos. Some os blocos, compare com o total e diga ao usuário a diferença, que é o que faltou.

## Inteiro teor em PDF

| Comando | Uma linha por | Filtros |
|---|---|---|
| `carf.inteiro_teor()` | PDF pedido, com os bytes em `conteudo` | `arquivo_pdf` (obrigatório, valor ou lista) |

- `arquivo_pdf` recebe a coluna de mesmo nome da busca, sem os nulos. É um pedido por PDF, a 1 s cada: filtre a lista antes e diga ao usuário quantos serão.
- `conteudo` é o PDF em bytes, pronto para gravar em disco, e não o texto. O arquivo que o portal não tem sai com `conteudo` nulo e um `UserWarning`.
- Não baixe a `url_pdf` por conta própria: o PDF vem num invólucro (veja a coluna).

## Gotchas

- **O filtro de data perde acórdãos.** Os cadastrados sem a data, ou com ela errada, ficam fora de qualquer filtro de data, ano ou mês: em dezembro de 2026, 8% da base não tinha a de publicação, e 6%, a de sessão. Repasse ao usuário o `UserWarning` que lembra disso. Para achá-los, busque sem filtro de data e veja as linhas com `data_publicacao` ou `data_sessao` nula ou de um ano impossível (há sessões de 2998); acima de 20 mil, divida como em "Busca normal ou exportação". A exportação, que exige o período, sempre os deixa de fora.
- **`texto_indexado` falso**: `pesquisa` não alcança o inteiro teor daquele acórdão. Antes de dizer que um termo não aparece, conte essas linhas.
- **`relator` varia de grafia** entre acórdãos da mesma pessoa: normalize caixa, acentos e espaços antes de agrupar.

## Exemplo

```python
from pathlib import Path

import raspe

carf = raspe.scraper("carf")
df = carf.acordaos(
    pesquisa='"stock options" OR "opção de compra de ações"',
    data_sessao_inicio="2021-01-01",
    data_sessao_fim="2021-12-31",
)

# Inteiro teor, um pedido por acórdão
pasta = Path("pdfs_carf")
pasta.mkdir(exist_ok=True)
faltam = [a for a in df["arquivo_pdf"].dropna() if not (pasta / a).exists()]
print(f"{len(faltam)} PDFs a baixar")

for i in range(0, len(faltam), 50):  # grava a cada 50, e rodar de novo só baixa o que falta
    pdfs = carf.inteiro_teor(arquivo_pdf=faltam[i:i + 50])
    for pdf in pdfs.dropna(subset=["conteudo"]).itertuples():
        (pasta / pdf.arquivo_pdf).write_bytes(pdf.conteudo)

# Um ano inteiro de ementas e decisões, num pedido só, sem os PDFs
ano = carf.acordaos(
    data_sessao_inicio="2021-01-01", data_sessao_fim="2021-12-31", exportacao=True
)
```

## Recomendação para dataframeit

`text_column = "ementa"`; para o resultado do julgamento, `"decisao"`.
