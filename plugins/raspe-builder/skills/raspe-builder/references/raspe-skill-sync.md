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
├── SKILL.md                             # 3 tabelas + frontmatter description
└── references/
    ├── fontes.md                        # 4 matrizes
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

Crie no padrão dos arquivos existentes. Os outros references por fonte
(`presidencia.md`, `ipea.md`, `folha.md`, etc.) seguem este esqueleto:

```markdown
# {Nome longo da fonte} — `raspe.{fonte}()`

Resumo curto: o que o site cobre, motivo de existir essa fonte no raspe.

## Assinatura

```python
raspe.{fonte}().raspar(
    pesquisa: str | list[str],         # str nas fontes com Playwright
    paginas: range | None = None,      # só fontes HTTP
    {outros parametros opcionais}: {tipo} = {default},
) -> pd.DataFrame
```

## Parâmetros

- `pesquisa` (obrigatório): {descrição}.
- `paginas` (opcional): {descrição padrão, 1-based, default None}.
- `{outro}`: {descrição}.

## Colunas retornadas

<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->
<!-- colunas-raspe:tabela:fim -->

## Exemplos

### Busca simples

```python
import raspe
df = raspe.{fonte}().raspar(pesquisa="meio ambiente", paginas=range(1, 4))
print(df.shape)
```

### {Outro caso útil}

```python
df = raspe.{fonte}().raspar(...)
```

## Limites e quirks

- {Limite específico, se houver}
- {Quirk de paginação ou encoding, se houver}
- {Recomendação de horário / divisão por data, se aplicável}

## Erros comuns

- `ValidationError: ...` quando ...
- `APIError: ...` quando ...

## Recomendação para dataframeit

`text_column = "{coluna_recomendada}"`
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

Use as references existentes (`references/presidencia.md` etc.) como
modelo de tom, formato e profundidade.

## 4. Versões e CHANGELOG

Siga "Editing conventions" do `CLAUDE.md` do marketplace: a versão do plugin
`raspe` e a do marketplace sobem no mesmo PR, com entrada no `CHANGELOG.md`.

## Checklist do sync

- [ ] Linha adicionada em `SKILL.md` → tabela "Roteamento de decisão"
- [ ] Linha adicionada em `SKILL.md` → tabela "Vocabulário do pesquisador"
- [ ] Linha adicionada em `SKILL.md` → tabela "Arquivos de referência"
- [ ] `description` do `SKILL.md` cobre a fonte nova
- [ ] Versões e `CHANGELOG.md` atualizados
- [ ] Linha adicionada em `references/fontes.md` → matriz geral
- [ ] `python scripts/colunas_raspe.py <raspe>/docs/colunas.md` rodado (tabela da fonte e matriz de colunas da `fontes.md`)
- [ ] Linha adicionada em `references/fontes.md` → limites
- [ ] Parágrafo em `references/fontes.md` → cobertura e volume típico
- [ ] Linha adicionada em `references/fontes.md` → text_column para dataframeit
- [ ] Arquivo novo `references/<fonte>.md` criado no padrão dos demais

Após o sync, gere um commit dedicado:
`docs(raspe): adiciona referência da fonte <fonte>` (separado do PR no
repo raspe).
