# corteidh.casos()

## Fonte e escopo

Corte Interamericana de Direitos Humanos: as duas listas de supervisão de cumprimento de sentença, a dos casos em supervisão (`https://www.corteidh.or.cr/casos_en_supervision_por_pais.cfm`) e a dos arquivados por cumprimento. Uma linha por caso, com a sentença e as resoluções da Corte. Em 27/12/2026 eram 340 casos em supervisão e 62 arquivados.

**Casos sem supervisão não entram**: ficam fora, por exemplo, as sentenças que não acharam violação, as opiniões consultivas e as medidas provisórias sem caso. Não substitui a busca de jurisprudência da Corte; se o usuário pedir "todas as sentenças", avise.

## Assinatura

```python
corteidh = raspe.scraper("corteidh")  # aceita cache_path="..."; veja abaixo
corteidh.casos(
    pais: str | list[str] = "",
    caso: str | list[str] = "",
    data_inicio: str | None = None,
    data_fim: str | None = None,
    baixar_pdfs: bool = False,
    atualizar: bool = False,
) -> pd.DataFrame
```

Sem `pesquisa` e sem `paginas`: as listas vêm inteiras, e os filtros são aplicados depois da leitura.

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `id_expediente` | inteiro | Número do expediente de supervisão no site da Corte. | 104 |
| `caso` | texto | Nome do caso, como a Corte o escreve; só parte dos nomes traz o país (`Vs. Chile`). | Comunidad indígena Yakye Axa |
| `pais` | texto | País condenado, em espanhol. | Paraguay |
| `situacao` | um de 'supervisao', 'supervisao_artigo_65', 'arquivado' | Lista em que o caso está: `supervisao`, `supervisao_artigo_65` (a Corte informou o descumprimento à Assembleia Geral da OEA, pelo artigo 65 da Convenção) ou `arquivado` (sentença cumprida). | supervisao |
| `data_sentenca` | texto | Data da sentença que determinou as reparações, em YYYY-MM-DD. Nos casos com sentenças separadas, a de mérito é anterior e não está nas listas. | 2005-06-17 |
| `serie_c` | inteiro ou nulo | Número da sentença na Série C da jurisprudência. | 125 |
| `url_sentenca` | texto | Endereço do PDF da sentença, em espanhol. | https://www.corteidh.or.cr/docs/casos/articulos/seriec_125_esp.pdf |
| `arquivo_sentenca` | texto ou nulo | Caminho do PDF da sentença no cache; nulo sem `baixar_pdfs` ou se o download falhou. | None |
| `resolucoes` | lista de objetos | Resoluções da Corte sobre o caso, da mais recente para a mais antiga, cada uma com `data` (YYYY-MM-DD, nula se ilegível), `url` e `arquivo` (como em `arquivo_sentenca`). Lista vazia se não há nenhuma. | [{'data': '2007-12-14', 'url': 'https://www.corteidh.or.cr/docs/supervisiones/sawhoyamaxa_14_12_07.pdf', 'arquivo': None}] |
| `url_medidas_cumpridas` | texto ou nulo | Endereço do PDF com as reparações declaradas cumpridas. | https://www.corteidh.or.cr/docs/supervisiones/SCS/paraguay/yakyeaxa/yakyeaxac.pdf |
| `url_medidas_pendentes` | texto ou nulo | Endereço do PDF com as reparações pendentes de cumprimento. | https://www.corteidh.or.cr/docs/supervisiones/SCS/paraguay/yakyeaxa/yakyeaxap.pdf |
| `url_ficha` | texto ou nulo | Endereço da ficha técnica do caso, que os casos mais recentes ainda não têm. | https://www.corteidh.or.cr/ver_ficha_tecnica.cfm?nId_Ficha=258&lang=es |
| `url_escritos` | texto ou nulo | Endereço dos escritos públicos da supervisão; nulo nos casos arquivados. | https://www.corteidh.or.cr/ver_supervision_escritos.cfm?nId_expediente=104&lang=es |

<!-- colunas-raspe:tabela:fim -->

## Parâmetros específicos

- `pais`: nome em espanhol, como a Corte o escreve (`"Brasil"`, `"Ecuador"`), ou lista. País que não está nas listas levanta `ValidationError`, com os que estão.
- `caso`: nome do caso ou parte dele, ou lista. Como `pais`, não diferencia caixa nem acentos.
- `data_inicio` e `data_fim`: data da sentença que determinou as reparações, e não a da sentença de mérito, quando são separadas.
- `baixar_pdfs=True`: baixa a sentença e as resoluções dos casos encontrados e põe o caminho de cada PDF em `arquivo_sentenca` e em `resolucoes`.
- `atualizar=True`: pede as listas de novo mesmo que as do cache tenham menos de um dia.

## Gotchas

- **Cache local**: as listas (por um dia) e os PDFs ficam em `~/.cache/raspe/corteidh`, também com `debug=False`. Para mudar a pasta, use `raspe.scraper("corteidh", cache_path="...")`; `download_path` não vale aqui.
- **Filtre antes de baixar PDFs**: sem filtro são mais de mil arquivos, um pedido a cada 2 segundos. O PDF que já está no cache não é pedido de novo.
- **Verificação antirrobô**: o raspador para com `CaptchaError`. Espere algumas horas e repita a chamada, que continua de onde parou. PDF que falhou sai com caminho nulo e `UserWarning`.
- **`resolucoes` é uma lista por caso**: `df.explode("resolucoes")` dá uma linha por resolução.
- **Sem coluna de texto**: para usar a `dataframeit-skill`, extraia antes o texto dos PDFs.

## Exemplo

```python
import raspe

corteidh = raspe.scraper("corteidh")

df = corteidh.casos(pais="Brasil")
print(df[["caso", "situacao", "data_sentenca"]].head())

# A sentença e as resoluções de um caso, em PDF
df = corteidh.casos(caso="Yakye Axa", baixar_pdfs=True)
print(df["arquivo_sentenca"].tolist())
```
