# Sincronização com a skill `raspe` do marketplace

Após criar uma fonte nova no repo `raspe` e validar que os testes
passam, atualize a skill `raspe` deste marketplace (em
`<MARKETPLACE_ROOT>/plugins/raspe/skills/raspe/`, onde
`<MARKETPLACE_ROOT>` é o clone local de `lab-dados/labdados-skills`,
achado nos Pré-requisitos do `SKILL.md`)
para que ela ensine usuários a usar a fonte nova.

Sem essa sincronização, a biblioteca tem a fonte mas a skill que
documenta a biblioteca não — quem rodar `/plugin install raspe@labdados-skills`
não vai descobrir a nova fonte.

## Arquivos a editar

```
plugins/raspe/skills/raspe/
├── SKILL.md                             # tabelas e description
└── references/
    ├── fontes.md                        # matrizes
    └── <fonte>.md                       # NOVO — assinatura, colunas, exemplos
```

## 1. `plugins/raspe/skills/raspe/SKILL.md`

Três tabelas + a `description` do frontmatter.

### Tabela "Roteamento de decisão"

Adicione uma linha:

```
| Quero {descrição curta do dado} | `raspe.{fonte}()` | {Tecnologia} | `{parametro-chave}` | {Autenticação} |
```

Onde:
- **Tecnologia**: `HTTP`, `HTTP (JSON)`, `Playwright`, ou
  `Playwright + stealth`.
- **Parametro-chave**: `pesquisa`, o kwarg de busca de toda fonte com
  schema.
- **Autenticação**: `nenhuma`, `API key`, ou similar.

Mantenha a ordem aproximada da tabela (legislação → órgãos → imprensa →
playwright).

### Tabela "Vocabulário do pesquisador → factory"

Adicione termos informais que o usuário pode usar para se referir à
fonte nova:

```
| "{termo informal 1}", "{termo informal 2}", ... | `{fonte}` |
```

Exemplo, se a fonte nova for Tesouro Nacional:
`| "dívida pública", "títulos do tesouro", "tesouro nacional" | tesouro |`

### Frontmatter `description`

A `description` diz só quando usar a skill, porque custa contexto em toda
sessão (`CLAUDE.md` do marketplace, "How skills work"). Se nenhum gatilho
atual cobre a fonte nova, acrescente o nome dela ou o tipo de dado. O limite
da especificação é de 1024 caracteres.

### Tabela "Arquivos de referência"

No final do `SKILL.md`, há uma tabela mapeando arquivos em
`references/`. Adicione:

```
| `references/{fonte}.md` | Antes de chamar `raspe.{fonte}()`. |
```

## 2. `plugins/raspe/skills/raspe/references/fontes.md`

Matrizes para atualizar, na ordem em que aparecem no arquivo (a de colunas é gerada):

### Matriz geral

```
| {Fonte} | `raspe.{fonte}()` | {URL oficial} | {Tecnologia} | {Auth} | `{parametro-chave}` |
```

### Colunas retornadas

Não edite: a matriz fica entre marcadores `colunas-raspe:matriz` e sai
do `docs/colunas.md` do raspe pelo script do fim do item 3.

### Limites de coleta

```
| `{fonte}` | {limite explícito} | {observação} |
```

Se não há limite documentado, registre `nenhum explicito`.

### Cobertura e volume típico

Texto livre na seção do mesmo nome. Adicione um parágrafo curto sobre o
que a fonte cobre (período histórico, tipo de documento, escopo).

### Nomes de coluna em dataframeit / análise textual

```
| `{fonte}` | `{coluna_recomendada}` |
```

Recomende a coluna com texto significativo (ementa, descrição, resumo).
Para fontes só de metadados, recomende `titulo` com nota explicando que
não há abstract.

### Combinação com outras fontes

Se a fonte nova se combina naturalmente com alguma já existente (ex:
agência reguladora setorial que dialoga com SaudeLegis), adicione na
seção "Quando combinar fontes".

## 3. `plugins/raspe/skills/raspe/references/<fonte>.md`

Copie a estrutura de `references/ipea.md` (HTTP) ou `references/saudelegis.md`
(navegador), da skill `raspe`: assinatura, parâmetros, colunas, exemplos,
limites, erros comuns e `text_column` recomendada. As colunas ficam entre estes
marcadores:

```markdown
<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->
<!-- colunas-raspe:tabela:fim -->
```

Deixe os dois marcadores vazios e, em `<MARKETPLACE_ROOT>`, preencha a
tabela da fonte e a matriz da `fontes.md` com o `docs/colunas.md`
regerado na Etapa 5 do `SKILL.md`. O script reescreve os blocos
de todas as fontes: com a branch do raspe atrasada em relação à `main`,
ele desfaria mudanças de outras fontes, então atualize a branch antes de
regerar o documento.

```bash
python scripts/colunas_raspe.py <raspe>/docs/colunas.md   # <raspe>: o clone do raspe
```

O script copia a seção do documento cujo título traz `raspe.{fonte}()`;
fontes com o mesmo schema dividem a seção, como `raspe.ans()` e
`raspe.anvisa()`. Descrição errada se corrige no `Output{Fonte}` do
raspe, regerando o documento, e não na cópia. O workflow
`colunas-raspe` confere os blocos contra a `main` do raspe, então este
PR só passa depois que o PR da fonte for mergeado lá.

## 4. Versões e CHANGELOG

Siga "Editing conventions" do `CLAUDE.md` do marketplace: a versão do plugin
`raspe` e a do marketplace sobem no mesmo PR, com entrada no `CHANGELOG.md`.

Após o sync, gere um commit dedicado:
`docs(raspe): adiciona referência da fonte <fonte>` (separado do PR no
repo raspe).
