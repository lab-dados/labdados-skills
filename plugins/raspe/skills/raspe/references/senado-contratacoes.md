# Senado: contratos, licitações, terceirizados e suprimento de fundos

API de Dados Abertos Administrativos do Senado. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`. Só cobre as contratações do próprio Senado, e não as dos demais órgãos federais. As licitações da Câmara estão em `camara.arquivos()` (`references/camara-arquivos.md`).

## Listas

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.contratos()` | contrato, acordo, credenciamento ou ata | `status`, `ano`, `numero`, `fornecedor`, `cnpj_cpf`, `sub_especie`, `objeto`, `mao_de_obra`, `obra_engenharia`, `formato` |
| `senado.atas_registro_preco()` | ata de registro de preços | `status`, `ano`, `numero`, `fornecedor`, `cnpj_cpf`, `objeto`, `obra_engenharia`, `formato` |
| `senado.notas_empenho()` | nota de empenho | `status`, `ano`, `numero`, `fornecedor`, `cnpj_cpf`, `objeto`, `obra_engenharia`, `formato` |
| `senado.empresas_contratadas()` | empresa, com os contratos e as atas em lista | `nome`, `cnpj_cpf`, `status`, `mao_de_obra`, `formato` |
| `senado.licitacoes()` | licitação, com avisos e documentos em lista | `numero`, `objeto`, `formato` |
| `senado.contratacoes_diretas()` | dispensa ou inexigibilidade, com o valor | `ano`, `vigentes` |
| `senado.licitacoes_convocacoes()` | chamamento, audiência pública ou manifestação de interesse | nenhum |
| `senado.licitacoes_credenciamentos()` | edital de credenciamento | nenhum |

```python
import raspe

senado = raspe.scraper("senado")
vigentes = senado.contratos(status="VIGENTE", sub_especie="CT")
diretas = senado.contratacoes_diretas(ano=2024)
licitacoes = senado.licitacoes()
de_2024 = licitacoes[licitacoes["abertura"].str.startswith("2024", na=False)]
```

- `ano` é o da numeração, e não o da assinatura. Licitações não têm filtro de data: corte por `abertura`.
- **`objeto` diferencia maiúsculas e acentos** (`medicamentos` acha, `MEDICAMENTOS` não). `cnpj_cpf` vai completo, em texto, com ou sem pontuação, e é mais seguro que o nome do fornecedor.
- Cada lista tem a sua numeração de `id`. As atas também estão em `senado.contratos` (`sub_especie="RP"`), com o `id` mais 10.000.000: tire a repetição ao juntar.
- `senado.empresas_contratadas` omite algumas empresas, com aviso; confira a que faltar em `senado.contratos`.
- `formato="csv"` traz as mesmas linhas com menos colunas: fique no padrão, `"json"`.

## Detalhes de uma contratação

`id_contratacao` leva o tipo na frente, porque os números se repetem entre as listas: `contratos/9373`, `atas_registro_preco/423`, `notas_empenho/7593`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.contratacoes_itens()` | item contratado | `id_contratacao` (obrigatório), `formato` |
| `senado.contratacoes_garantias()` | garantia | `id_contratacao` (obrigatório), `formato` |
| `senado.contratacoes_pagamentos()` | pagamento | `id_contratacao` (obrigatório), `formato` |
| `senado.contratacoes_pagamentos_documentos()` | documento fiscal do pagamento | `id_pagamento` (obrigatório), `formato` |
| `senado.contratacoes_pagamentos_empenhos()` | empenho do pagamento | `id_pagamento` (obrigatório), `formato` |
| `senado.contratos_aditivos()` | aditivo do contrato | `id_contrato` (obrigatório), `formato` |
| `senado.atas_acionamentos()` | acionamento da ata | `id_ata` (obrigatório), `formato` |
| `senado.licitacoes_detalhamentos()` | documento ou aviso da licitação | `id_licitacao` ou `id_detalhamento`; `formato` |

```python
import raspe

senado = raspe.scraper("senado")
itens = senado.contratacoes_itens(id_contratacao=["contratos/9373", "notas_empenho/7593"])
aditivos = senado.contratos_aditivos(id_contrato=9373)
pagamentos = senado.contratacoes_pagamentos(id_contratacao="contratos/3931")
ids = (pagamentos["id_contratacao"] + "/" + pagamentos["id"].astype(str)).tolist()
documentos = senado.contratacoes_pagamentos_documentos(id_pagamento=ids[:3])
```

- **Ata não entra em `id_contrato`.** O `id` de 10.000.000 em diante, em `senado.contratos`, é de ata e levanta `ValidationError`: tire essas linhas antes de pedir os aditivos.
- **Só seis contratos têm pagamentos na API** (visto em 24/12/2026): tabela vazia não quer dizer contrato sem pagamento. A API também não distingue contratação sem registros de id inexistente.
- Em alguns contratos, os aditivos saem repetidos, com `UserWarning`: `drop_duplicates()` antes de somar, e confira o contrato em outra fonte.

## Terceirizados e aprendizes

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.terceirizados()` | terceirizado | `id_contrato`, `situacao` (só com o contrato), `formato` |
| `senado.menores_aprendizes()` | menor aprendiz | `formato` |

O CPF vem mascarado. O `id` do terceirizado é o do item do contrato e se repete: não identifica a pessoa. Os aprendizes são menores de idade: não publique os nomes.

## Suprimento de fundos

Adiantamento a servidor para despesas que não esperam a contratação normal. Todas pedem `ano`, um por vez, desde 2013.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.supridos()` | servidor e ato de concessão | `ano` (obrigatório), `formato` |
| `senado.supridos_atos()` | ato de concessão, com os totais | `ano` (obrigatório), `formato` |
| `senado.supridos_empenhos()` | empenho do ato | `ano` (obrigatório), `formato` |
| `senado.supridos_transacoes()` | objeto comprado, de 2020 em diante | `ano` (obrigatório), `formato` |
| `senado.supridos_movimentacoes()` | subtipo de despesa, até 2019 | `ano` (obrigatório), `formato` |

```python
import raspe

senado = raspe.scraper("senado")
compras = senado.supridos_transacoes(ano=2025)
total = compras.drop_duplicates("id")["valor"].sum()   # o valor se repete em cada objeto da transação
```

- `codigo_ato_concessao` liga as tabelas. Nas movimentações, o `id` se repete entre os anos: `drop_duplicates(["ano", "id"])`.
- Em parte das movimentações, as colunas `subtipo_*` vêm trocadas pela API; o `valor` está certo. O total do ato é `valor_total_movimentacoes`, em `senado.supridos_atos`.
- O CPF do fornecedor pessoa física vem **sem máscara** (`inscricao`): tire-o antes de compartilhar.
