# ibama.autos()

## Fonte e escopo

Autos de infração do IBAMA desde 1977, pela camada de dados abertos do PAMGIA (`https://pamgia.ibama.gov.br`), atualizada todo dia: mais de 700 mil autos. Traz os dados de cada auto, com o número do processo, e não os documentos do processo. HTTP, sem autenticação.

## Assinatura

```python
ibama = raspe.scraper("ibama")
ibama.autos(
    pesquisa: str | list[str] = "",
    uf: str = "",
    municipio: str = "",
    auto: str = "",
    processo: str = "",
    tipo_infracao: str = "",
    tipo_pessoa: str = "",
    cancelado: bool | None = None,
    base_inteira: bool = False,
    data_inicio: str | None = None,
    data_fim: str | None = None,
    paginas: range | None = None,
) -> pd.DataFrame
```

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `id` | inteiro ou nulo | Identificador do auto na base (`seq_auto_infracao`); falta em cerca de 1% dela. | 900665 |
| `auto` | texto ou nulo | Número do auto. | 900665 |
| `serie` | texto ou nulo | Série do auto; nula nos mais recentes. | E |
| `processo` | texto ou nulo | Número do processo administrativo. | 02006.000665/2018-00 |
| `situacao` | texto ou nulo | Situação do formulário do auto. | Lavrado |
| `cancelado` | booleano ou nulo | Se o auto foi cancelado. | False |
| `tipo` | texto ou nulo | Multa simples, multa diária ou advertência. | Multa simples |
| `tipo_multa` | texto ou nulo | Multa aberta ou fechada, como a base traz (há códigos soltos, como `4`). | Fechada |
| `valor` | número ou nulo | Valor do auto, como foi lançado: os antigos podem estar na moeda da época. | 5500.0 |
| `gravidade` | texto ou nulo | Gravidade da infração; só nos autos recentes. | Baixa |
| `descricao` | texto ou nulo | Descrição da infração. O nome do autuado pessoa física e os CPFs saem trocados por `[nome omitido]` e `[CPF omitido]`; nomes de outras pessoas podem ter ficado. | Descrição fictícia da infração, por EMPRESA FICTICIA LTDA, CPF 000.000.000-00 ou 00000000000. |
| `codigo_infracao` | texto ou nulo | Código da infração. | 409999 |
| `infracao` | texto ou nulo | Nome da infração. | Infração da Flora(Não Classificada-Móvel) |
| `tipo_infracao` | texto ou nulo | Tipo da infração. | Flora |
| `enquadramento_administrativo` | texto ou nulo | Dispositivos do enquadramento administrativo. | Art. 70 1°, Art. 72 II - Lei 9605/98, Art. 3 II - Decreto 6514/2008. |
| `enquadramento_nao_administrativo` | texto ou nulo | Dispositivos do enquadramento que a base chama de não administrativo. | Art. 50 § 1 - Decreto 6514/2008. |
| `enquadramento_complementar` | texto ou nulo | Outros dispositivos. | 60II 6514/2008. |
| `data_auto` | texto ou nulo | Data e hora do auto, no horário de Brasília; meia-noite nos que só têm o dia. | 2018-05-17 15:01:00 |
| `data_fato` | texto ou nulo | Data do fato, em YYYY-MM-DD. | 2023-12-05 |
| `data_ciencia` | texto ou nulo | Data em que o autuado teve ciência, em YYYY-MM-DD. | 2018-05-17 |
| `tipo_pessoa` | texto ou nulo | Autuado pessoa física (`PF`) ou jurídica (`PJ`); nulo se a base não diz. | PJ |
| `nome_infrator` | texto ou nulo | Nome do autuado pessoa jurídica; nulo nos demais. | EMPRESA FICTICIA LTDA |
| `cnpj_infrator` | texto ou nulo | CNPJ do autuado pessoa jurídica; nulo nos demais. | 00.000.000/0000-00 |
| `uf` | texto ou nulo | Estado da infração. | BA |
| `codigo_municipio` | inteiro ou nulo | Código do município no IBGE. | 2906303 |
| `municipio` | texto ou nulo | Município da infração, na grafia da base, que varia. | CANAVIEIRAS |
| `latitude` | número ou nulo | Latitude; há zeros nos autos antigos. | -15.7 |
| `longitude` | número ou nulo | Longitude; há zeros nos autos antigos. | -39.0 |
| `biomas` | texto ou nulo | Biomas atingidos. | Mata Atlantica |
| `unidade_conservacao` | texto ou nulo | Unidade de conservação; quase sempre nula. | RESEX do Alto Juruá |
| `operacao` | texto ou nulo | Operação de fiscalização. | INOPNUS BIODIVERSIDADE |
| `termos_apreensao` | texto ou nulo | Termos de apreensão ligados ao auto. | TERMO1 |
| `termos_embargo` | texto ou nulo | Termos de embargo ligados ao auto. | TERMO2 |
| `atualizado_em` | texto ou nulo | Quando o IBAMA atualizou a base, no horário de Brasília. | 2026-12-29 18:15:15 |
| `termo_busca` | texto | Termo de busca que gerou a linha: o valor de `pesquisa` ou, numa busca com lista, o item da lista. | natjus |

<!-- colunas-raspe:tabela:fim -->

## Gotchas

- **A busca sem filtro levanta `ValidationError`**, e `tipo_pessoa` e `cancelado` não bastam sozinhos. `base_inteira=True` autoriza a base toda: cerca de 360 pedidos, 12 minutos e 2 GB de memória. Com pouca memória, colete por período.
- **`pesquisa` procura um trecho da descrição**, com as palavras juntas e nessa ordem. Escreva os acentos: `vegetação` acha também `VEGETACAO`, mas `vegetacao` não acha `vegetação`.
- **`municipio` é o nome inteiro**, e há nomes que se repetem em mais de um estado: use com `uf`.
- **`tipo_infracao` deixa de fora os autos sem tipo**, cerca de 40% da base.
- **`valor` vem como foi lançado**: o dos autos antigos pode estar na moeda da época. Não some a série inteira sem conferir.
- **Dados pessoais.** O raspe tira o nome e o CPF das pessoas físicas; o nome e o CNPJ de empresas vêm. A `descricao` é texto livre e pode citar outras pessoas: confira antes de publicar.

## Exemplo

```python
import raspe

ibama = raspe.scraper("ibama")
df = ibama.autos(pesquisa="carvão", uf="BA", data_inicio="2024-01-01")
print(df[["data_auto", "municipio", "tipo_infracao", "valor"]].head())
```

## Recomendação para dataframeit

`text_column = "descricao"`
