# Senado: normas federais, emendas ao orçamento e listas de referência

API de Dados Abertos do Senado. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Normas federais

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_normas()` | norma federal | `ano`, `numero` ou `data` (assinatura), um deles obrigatório; `tipo` |
| `raspe.senado_normas_detalhes()` | norma, com publicações, normas que altera e que a alteram, e indexação | um de `codigo`, `urn`, `identificacao` |
| `raspe.senado_termos()` | termo do catálogo que indexa as normas | `pesquisa`, `tipo` |

```python
import pandas as pd
import raspe

leis = raspe.senado_normas().raspar(tipo="LEI", ano=2024)
detalhe = raspe.senado_normas_detalhes().raspar(identificacao="LEI/14133/2021")
posteriores = pd.json_normalize(detalhe["vides"].iloc[0])
alteraram = posteriores[posteriores["comentario"].str.contains("Alteração")]
```

- **Quando usar no lugar de `raspe.senado()` ou `raspe.presidencia()`**: para listar todas as normas de um tipo e ano, ou para saber o que alterou uma lei. Para buscar por assunto, use aquelas: aqui não há busca por texto.
- `tipo` é a sigla (`LEI`, `DEC`, `MPV`, `LCP`, `DLG`). Tipo ou norma inexistente sai vazio, sem erro.
- O `id` da pesquisa é o `codigo` do detalhe. A norma sem número vai por tipo, dia e sequencial (`AILEI/20240715/0`).
- No detalhe, `vides` são as normas posteriores, `edivs` as anteriores e `disps` os dispositivos citados. **`vides` não é só alteração**: mistura regulamentação, veto e mera correlação. Separe pelo campo `comentario` de cada item (`Declaração de Alteração Permanente`, `Declaração de Legislação Correlata`...).
- `senado_termos` casa a palavra inteira (`saude` acha SAUDE PUBLICA; `sau`, nada).

## Emendas ao orçamento (LOA, LDO, PPA)

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_orcamento_lotes()` | lote de emendas, por autor e projeto | nenhum |
| `raspe.senado_orcamento_oficios()` | ofício de apoio, com as emendas em lista | `protocolo` ou `codigo` (este só para o ofício sem protocolo) |

As duas vêm inteiras sem filtro (8,6 MB nos ofícios). Algumas emendas trazem um CPF em `cnpjFavorecido`. As emendas a projetos de lei são outra coisa: `raspe.senado_emendas()`, em `references/senado_processos.md`.

## Listas de referência

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_referencias()` | tipo, sigla, classe ou código da lista | `tabela` (obrigatória, valor ou lista) |

```python
import raspe

siglas = raspe.senado_referencias().raspar(tabela="processo/siglas")
legislaturas = raspe.senado_referencias().raspar(tabela="plenario/lista/legislaturas")
```

`tabela` é o caminho da lista na API (`processo/siglas`, `composicao/lista/partidos`, `comissao/lista/tiposColegiado`, `legislacao/tiposNorma`). Para ver todas: `raspe.senado_referencias().schema_entrada.model_fields["tabela"].annotation`. O código está em `id` nas listas de `processo/` e em `codigo` nas demais; a coluna que a lista não traz fica vazia.
