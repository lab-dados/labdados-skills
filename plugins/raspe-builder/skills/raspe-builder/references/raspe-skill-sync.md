# Sincronização com a skill `raspe` do marketplace

Depois do PR da fonte no repo `raspe`, atualize a skill `raspe` deste marketplace, em `<MARKETPLACE_ROOT>/plugins/raspe/skills/raspe/` (`<MARKETPLACE_ROOT>` é o clone local de `lab-dados/labdados-skills`, achado nos Pré-requisitos do `SKILL.md`). Sem isso, a biblioteca tem a fonte, mas quem instala a skill não a descobre.

O que a skill precisa dizer é **como achar a fonte certa, como chamá-la e o que nela engana**. Parâmetros e colunas o pacote instalado já descreve (`schema_entrada` e `schema_saida`), e a skill ensina a lê-los em `references/dados-abertos.md`: não os copie à mão.

## Qual é o caso

| A fonte nova é... | O que fazer |
|---|---|
| Tabela de Dados Abertos da Câmara ou do Senado, de área que a skill já cobre | Uma linha na tabela da reference da área (item 1) |
| Tabela de Dados Abertos de área nova | Reference nova de área e roteamento (itens 1 e 3) |
| Fonte com site próprio (agência, órgão, jornal) | Reference própria, roteamento e `fontes.md` (itens 2, 3 e 4) |

O script do item 5 aceita sem texto novo, só com um aviso, a tabela de família já citada (`raspe.senado_sessoes_x()`, com `raspe.senado_sessoes()` na skill). Mesmo assim, acrescente a linha: é ela que diz ao agente que a tabela existe.

## 1. Linha na reference da área

As de área são `references/camara-*.md` e `references/senado-*.md`. As tabelas de detalhe de proposições e de processos ficam em `camara_proposicoes.md` e `senado_processos.md`, e as da Receita, em `receita.md`.

```
| `raspe.{fonte}()` | {o que é cada linha} | `{filtro}` (obrigatório), `{filtro}` |
```

- Na coluna de filtros, só nome de parâmetro vai sozinho entre crases: o script confere cada um. Valor vai com aspas (`"VIGENTE"`).
- Abaixo da tabela, só o que engana: período que a API corta, série com lacuna, sinal trocado, id que se repete, dado pessoal. O que o `ValidationError` já diz não precisa de texto.

## 2. Reference própria: `references/<fonte>.md`

Copie a estrutura de `references/ipea.md` (HTTP) ou `references/saudelegis.md` (navegador): escopo, assinatura, colunas, parâmetros, gotchas, exemplo e `text_column` recomendada. As colunas ficam entre estes marcadores, vazios, que o script preenche:

```markdown
<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe; nao editar a mao) -->
<!-- colunas-raspe:tabela:fim -->
```

O nome do arquivo é o da fábrica. Descrição errada se corrige no `Output{Fonte}` do raspe, e não na cópia.

## 3. `SKILL.md`

- **"Roteamento de decisão"**: uma linha na tabela de busca por termo ou na de Dados Abertos, conforme a fonte.
- **"Vocabulário do pesquisador → factory"**: os termos informais com que o usuário pede o dado. Exemplo, se a fonte nova for o Tesouro Nacional: `| "dívida pública", "títulos do tesouro" | tesouro |`.
- **"Arquivos de referência"**: toda reference precisa ser citada pelo nome na `SKILL.md`, e o script confere.
- **`description` do frontmatter**: diz só quando usar a skill, porque custa contexto em toda sessão (`CLAUDE.md` do marketplace, "How skills work"). Se nenhum gatilho atual cobre a fonte, acrescente o nome dela ou o tipo de dado. O limite da especificação é de 1024 caracteres.

## 4. `references/fontes.md`

Só para o que ajuda a escolher entre fontes: linha na "Matriz geral", limite em "Limites de coleta" (se não houver, `nenhum explícito`), cobertura em "Cobertura e volume típico", a coluna de texto em "Nomes de coluna em dataframeit" (ementa, descrição, resumo; o script confere se ela existe) e, se a fonte combina com outra, "Quando combinar fontes". Assinatura de fonte com busca por termo entra também na tabela de `references/api.md`.

## 5. Conferir

Em `<MARKETPLACE_ROOT>`, com o clone do raspe (`<raspe>`) na branch da fonte e atualizado com a `main`, senão o script desfaz mudanças de outras fontes:

```bash
uv run --no-project --python 3.12 --with-editable <raspe> python scripts/colunas_raspe.py           # preenche as tabelas
uv run --no-project --python 3.12 --with-editable <raspe> python scripts/colunas_raspe.py --check   # so confere
```

O script importa o raspe, sem fazer pedido a portal, e acusa fonte que a skill não deixa achar, nome de fonte, parâmetro ou `text_column` que não existe, reference não citada e tabela velha. O workflow `colunas-raspe` roda o `--check` contra a `main` do raspe: este PR só passa depois do merge do PR da fonte.

Rode também os exemplos novos uma vez, com o menor número de pedidos ao portal.

## 6. Versões e CHANGELOG

Siga "Editing conventions" do `CLAUDE.md` do marketplace: a versão do plugin `raspe` e a do marketplace sobem no mesmo PR, com entrada no `CHANGELOG.md`. Commit dedicado, separado do PR no repo raspe: `docs(raspe): adiciona a fonte <fonte>`.
