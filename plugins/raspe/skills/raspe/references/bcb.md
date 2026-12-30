# Taxas de juros do Banco Central

A taxa média de juros que cada instituição financeira cobrou em cada modalidade de crédito, pela API oficial de dados abertos do Banco Central. HTTP, sem autenticação, sem busca por termo e sem `paginas`: os filtros controlam o volume.

| Comando | O que traz | Filtros |
|---|---|---|
| `bcb.juros_modalidades()` | As modalidades com taxa publicada e os códigos delas | `tipo_modalidade` (`"D"` diárias, `"M"` mensais), `codigo_segmento` |
| `bcb.juros_periodos()` | As janelas de cinco dias úteis e os meses publicados | `tipo_modalidade`, `data_inicio`, `data_fim` |
| `bcb.juros_diarios()` | Taxa por instituição, modalidade e janela de cinco dias úteis, desde 2012 | `codigo_modalidade`, `codigo_segmento` (`"1"` pessoa física, `"2"` pessoa jurídica), `cnpj8`, `instituicao_financeira`, `data_inicio`, `data_fim` |
| `bcb.juros_mensais()` | Taxa mensal do financiamento imobiliário, que não tem taxa diária | `modalidade` (o nome, e não o código), `cnpj8`, `instituicao_financeira`, `data_inicio`, `data_fim` |

Comece pelos códigos das modalidades. As colunas saem de `help(bcb.juros_diarios)`.

```python
import raspe

bcb = raspe.scraper("bcb")
modalidades = bcb.juros_modalidades(tipo_modalidade="D")

# Rotativo do cartão de crédito no Digio e no Banco do Brasil
df = bcb.juros_diarios(
    codigo_modalidade="204101",
    cnpj8=["27098060", "00000000"],
    data_inicio="2024-01-01",
    data_fim="2024-12-31",
)
```

## Gotchas

- **Não há média de mercado.** As tabelas trazem a taxa média de cada instituição, sem o volume de crédito: a média simples entre elas não é a taxa média de mercado da modalidade, que o Banco Central publica à parte e o raspe não coleta. Avise o usuário, sobretudo se for comparar com juros de contrato.
- **As janelas se sobrepõem.** Há uma para cada dia útil, e cada uma cobre cinco. Para uma série sem sobreposição, baixe o período inteiro numa chamada e fique, no DataFrame, com uma janela a cada cinco (`inicio_periodo`).
- **O período filtra o primeiro dia da janela.** Em `bcb.juros_mensais()`, os meses das duas datas entram inteiros. Em `bcb.juros_periodos()`, o mês conta pelo dia 1 e fica de fora se `data_inicio` cair no meio dele.
- **`bcb.juros_diarios()` exige a modalidade, a instituição ou `data_inicio`**, porque a base tem milhões de linhas. Um trimestre com todas as modalidades tem cerca de 48 mil.
- **O nome da instituição é o atual, também nas taxas antigas.** Prefira `cnpj8`, os 8 primeiros dígitos do CNPJ, com os zeros à esquerda. Na busca pelo nome, os acentos contam: `"ITAÚ"` não acha `BCO ITAUCARD`.
- **Lista vai numa consulta só**, e não numa por item. Com muitos itens (cerca de 200 CNPJs ou 100 nomes), ela sai em partes, e a ordem de data vale só dentro de cada parte.
