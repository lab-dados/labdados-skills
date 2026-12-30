# Versao da skill vs versao do juscraper

Este arquivo registra ate que versao da biblioteca `juscraper` a skill esta alinhada e como ler as tags de status que aparecem ao longo das references.

## Alinhamento atual

A skill **v1.6.0** esta alinhada com o `juscraper` **0.7.0** (PyPI, 2026-12-22) e com a `main` no snapshot `10b83fe` (2026-12-30). O texto, os exemplos e os nomes de parametro e de coluna sao os da 0.7.0; o que so existe na `main` aparece com a tag `[unreleased]` (`grep -rn 'unreleased\]' SKILL.md references` lista todos).

A 0.6.0 (2026-11-30) e a 0.7.0 tem muitas quebras de compatibilidade: os nomes antigos de parametro que a 0.5.0 aceitava com aviso levantam `TypeError`, os extras `[tjmg]`, `[waf]`, `[stf]` e `[govbr]` mudaram de nome, `auth_firefox()` saiu, e os scrapers do TJAP e do TJGO sairam (o do TJGO voltou na `main`). Codigo escrito para a 0.5.0 ou anterior: ver `api.md` §"Codigo escrito para versoes antigas". O guia de migracao completo e o `docs/api-conventions.md` do repositorio.

A cobertura (a matriz de tribunais, os metodos dos agregadores e a lista "Quem tem cada metodo" da `SKILL.md`) e gerada do codigo da `main` do juscraper por `scripts/cobertura_juscraper.py` e conferida no CI (`.github/workflows/juscraper-cobertura.yml`). Ela inclui o que ainda nao saiu no PyPI: a tabela "O que so existe na `main`" de `tribunais.md` separa os dois.

Para confirmar a versao instalada no ambiente do usuario: `python -c "import juscraper; print(juscraper.__version__)"`.

## Tabela de bumps

| Skill | juscraper release | Snapshot de referencia | Principais inclusoes |
|---|---|---|---|
| 1.6.0 | 0.7.0 (2026-12-22) + `main` | tag `v0.7.0` e `10b83fe` (main) | Skill inteira revista para a 0.7.0, com parametros, colunas, extras e excecoes conferidos no codigo das duas versoes, sem pedido aos portais. Da 0.6.0: STM e TSE, `cjpg` do TJMS, `cposg` do TRF3, downloads de acordaos e sentencas do eSAJ, `buscar_em`, divisao por data nos portais com teto. Da 0.7.0: `retomada=` no lugar de `checkpoint_dir`/`resume`, `cpopg` de TJAC/TJAL/TJAM/TJCE, `cposg` do TRF1, processos, sessoes e pautas do STM, `fonte="eproc"` no TJSP, extras `navegador`/`tls`/`captcha`, fim dos aliases, saida de TJAP e TJGO. `[unreleased]`: TRF2, TRF4, TJGO de volta, busca do TSE, agregador CNJ, `cpopg` do TJMS, `cposg` de todo o eSAJ, `vinculos`, `jus.cjsg` e as demais funcoes de varios tribunais, metodos novos do STF, `count_only` em toda busca, nomes de coluna unificados |
| 1.5.7 | 0.5.0 (2026-10-21) + `main` | `38ccf44` (main) | Sem mudanca de cobertura (o `src/` e o mesmo do `2fcfaf2`). STM e TSE entram nos trechos escritos a mao que paravam no STF: a tabela "scrapers diretos vs agregadores" e as linhas de `cjsg` da `SKILL.md`, a lista de siglas, os construtores e a disponibilidade do `cjsg` na `references/api.md`, o alias do Datajud na `references/agregadores.md` e o `grep` de siglas da secao "Verificacao" abaixo, que tambem nao citava `falcao`. |
| 1.5.6 | 0.5.0 (2026-10-21) + `main` | `2fcfaf2` (main) | Cobertura regenerada: scrapers novos do STM (`cjsg`) e do TSE (`baixar_inteiro_teor`/`baixar_inteiros_teores` e catalogos, sem busca), `cjpg` e `baixar_sentenca`/`baixar_sentencas` no TJMS, todos `[unreleased]` |
| 1.5.5 | 0.5.0 (2026-10-21) + `main` | wheel do PyPI, tag `v0.5.0` e `30eb73c` (main) | Cobertura regenerada: `cposg` do TRF3 e `baixar_acordao`/`baixar_acordaos` em TJCE e TJMS, `[unreleased]`. Resto da 0.5.0 revisto: JusBR e PDPJ com o mesmo token, carregado de `PDPJ_JWT` ou do cache do `auth_govbr()` (extra `govbr`); `motivo_falha` por linha; `politica=` em JusBR, PDPJ, Datajud e TRF3; `numero_processo` no ComunicaCNJ; `with_text`/`with_binary` keyword-only no PDPJ. Corrigidas a afirmacao de que JusBR e PDPJ usam tokens distintos e a de que o PDPJ aceita token vencido |
| 1.5.4 | 0.5.0 (2026-10-21) + `main` | `3bf8205` (main), nao reconferido | Instalacao sugere o uv, com o pip como alternativa; cobertura sem mudanca |
| 1.5.3 | 0.5.0 (2026-10-21) + `main` | `3bf8205` (main) | `description` no padrao "Usar quando", com "Nao confundir com juscraper-builder" no lugar de "usar a juscraper-builder"; cobertura sem mudanca |
| 1.5.2 | 0.5.0 (2026-10-21) + `main` | `a2a3421` (main) | STF com coleta integral acima de 10.000 registros e `checkpoint_dir`/`resume` passa a `[v0.5.0+]` (o snapshot `5ebde28` ja esta na 0.5.0) |
| 1.5.1 | 0.5.0 (2026-10-21) + `main` | `a2a3421` (main) | `cposg` do TJSP devolve DataFrame, vazio no 0.5.0 (corrigido na `main`, `[unreleased]`); limites do `cpopg` no 0.5.0 reunidos em `references/tjsp.md`; `method='api'` deixa de ser oferecido |
| 1.5.0 | 0.5.0 (2026-10-21) + `main` | nao registrado | Nova `references/decisoes-e-processos.md`: juntar `cjpg`/`cjsg` aos metadados do `cpopg` pelo CNJ, conferido ao vivo no 0.5.0; correcoes do `cpopg` so na `main` (#473, #476) com `[unreleased]` |
| 1.4.2 | 0.5.0 (2026-10-21), so cobertura | `1b657e7` (main) | Cobertura regenerada: `baixar_acordao`/`baixar_acordaos` em TJAC/TJSP e `baixar_sentenca`/`baixar_sentencas` em TJSP, `[unreleased]` |
| 1.4.1 | como a 1.4.0 | como a 1.4.0 | So a `description` da skill, sem mudanca de alinhamento |
| 1.4.0 | 0.5.0 (2026-10-21), so cobertura | `main` | Cobertura gerada do codigo e travada no CI. Da 0.5.0: TJMG `cposg`, TJPE `cpopg`, TRF3 `cjsg`, agregador Falcao; PDPJ recusa token vencido |
| 1.3.1 | 0.4.0 (2026-09-15) + `main` | `5ebde28` (main) | Correcao: `comarca`, `tipo_decisao` e `count_only` valem para toda a familia eSAJ, e nao so para o TJSP |
| 1.3.0 | 0.4.0 (2026-09-15) + `main` | `5ebde28` (main) | Primeira publicacao depois da 1.1.0 (a 1.2.0 ficou so em branch, nunca publicada, e foi fundida aqui). Da 0.4.0: +TRF1/TRF3/TRF5/TRF6 (`cpopg`; TRF6 via eproc/`txtcaptcha`), `download_pecas`/`diretorio` em TRF1/TRF3/TRF5, +PDPJ, +STF (`listar_decisoes`/`contar_decisoes`, extra `stf`); `count_only=True` em eSAJ/TJSP; `listar_classes`/`listar_assuntos`/`listar_orgaos`/`listar_varas`; migracao para `HTTPScraper` + `RetryExhaustedError`; singulares `classe`/`assunto`/`vara`; JusBR com `auth(exp)`, coluna `processo` e validacao em `download_documents`; excecoes anti-bot (`BotChallengeBlockedError`, `TJAPSecurityCheckError`); `pyarrow` fora das dependencias base; contrato de `paginas` validado antes do HTTP; Datajud respeita `range(3, 6)`. `[unreleased]`: STF com `checkpoint_dir`/`resume` e coleta integral acima de 10.000 registros |
| 1.1.0 | 0.3.0 (2026-05-03) + `main` | `6c5703d` (2026-05-13) | Na skill: +TJGO, +TJMG, +TJRJ (na biblioteca desde a 0.2.1). Da 0.3.0: extra `[tjmg]` (`[v0.3.0+, requer extra tjmg]`), +ComunicaCNJ; `tamanho_pagina` canonico; pydantic `extra="forbid"` nos endpoints wired; auto-chunk eSAJ. Da `main` em `6c5703d`, publicados so na 0.4.0: +TRF1/TRF3/TRF5, +PDPJ, migracao para `HTTPScraper` + `RetryExhaustedError`, singulares `classe`/`assunto`/`vara` (TJSP `cjpg`, TJBA, Datajud) |
| 1.0.0 | ~0.1.x — 0.2.x | — | 22 tribunais estaduais (TJSP, TJRS, TJPR, TJDFT, TJBA, TJCE, TJES, TJMT, TJPA, TJPB, TJPE, TJPI, TJRN, TJRO, TJRR, TJSC, TJTO, TJAC, TJAL, TJAM, TJAP, TJMS) + Datajud + JusBR |

## Vocabulario de tags

Ao longo das references, recursos novos ganham tags inline:

| Tag | Significado | Acao para o usuario |
|---|---|---|
| (sem tag) | Vale na 0.7.0; em versoes anteriores, pode nao existir ou ter outro nome | `pip install -U juscraper` resolve |
| `[v0.3.0+]` | Adicionado na v0.3.0 (estavel no PyPI hoje) | `pip install juscraper>=0.3.0` |
| `[v0.4.0+]` | Adicionado na v0.4.0 (PyPI, 2026-09-15) | `pip install -U 'juscraper>=0.4.0'` |
| `[v0.5.0+]` | Adicionado na v0.5.0 (PyPI, 2026-10-21) | `pip install -U 'juscraper>=0.5.0'` |
| `[v0.6.0+]` | Adicionado na v0.6.0 (PyPI, 2026-11-30) | `pip install -U 'juscraper>=0.6.0'` |
| `[v0.7.0+]` | Adicionado na v0.7.0 (PyPI, 2026-12-22) | `pip install -U 'juscraper>=0.7.0'` |
| `[unreleased]` | So na `main` do repositorio, posterior a ultima release do PyPI (ver §Alinhamento atual) | `pip install "git+https://github.com/jtrecenti/juscraper.git"` (com extra: `pip install "juscraper[navegador] @ git+https://github.com/jtrecenti/juscraper.git"`) |

A versao numa tag diz quando o recurso entrou, e nao que a forma de usar e a daquela versao: os exemplos seguem a 0.7.0. O extra que um recurso pede vem escrito ao lado (ver `api.md` §Instalacao).

Quando aparecer nova release oficial, atualizar a tabela acima com nova linha de bump.

## Procedimento para os proximos bumps

Quando aparecer uma nova release no PyPI ou um delta relevante na `main`, atualizar esta skill seguindo os passos abaixo. O objetivo e manter o alinhamento rastreavel e reproduzivel.

### 1. Levantar o estado atual da biblioteca

```bash
# Ultimas versoes publicadas
pip index versions juscraper

# Ou, com mais detalhes incluindo data de publicacao:
curl -s https://pypi.org/pypi/juscraper/json | python3 -c "
import sys, json
d = json.load(sys.stdin)
print('latest:', d['info']['version'])
for v, files in sorted(d['releases'].items())[-5:]:
    if files:
        print(v, '->', files[0]['upload_time'])
"
```

### 2. Identificar o que mudou desde o ultimo alinhamento

```bash
cd juscraper   # clone local do repositorio
git fetch --tags origin
git log --oneline v<ultima-tag>..HEAD   # delta da main
git log --oneline v<penultima>..v<ultima>   # delta da release passada
```

E ler a secao `[Unreleased]` do `CHANGELOG.md` do repositorio, que e a fonte canonica.

### 3. Atualizar arquivos da skill

Em ordem de menor para maior risco:

1. `references/versao.md` (este arquivo) — adicionar nova linha na tabela de bumps com a versao nova da skill e o que entrou.
2. `references/tribunais.md` — adicionar novos tribunais a matriz, atualizar parametros canonicos, gotchas.
3. `references/api.md` — atualizar lista de siglas do factory, construtores, extras, a tabela de nomes removidos e a de colunas que mudam na `main`.
4. `references/agregadores.md` — se houver agregador novo ou metodo novo em agregador existente.
5. `references/tjsp.md` — se houver especificidade nova do TJSP.
6. `SKILL.md` — atualizar a nota de versao no topo, frontmatter `description` se mudou a contagem de tribunais/agregadores, secao de roteamento e tratamento de erros.
7. `references/varios-tribunais.md`, `references/decisoes-e-processos.md` e `references/assuntos-tjsp.md` — rodar `grep -rn 'unreleased\]' SKILL.md references` e rever cada nota: o que saiu na release perde a marca ou vira `[vX.Y.Z+]`.
8. `.claude-plugin/marketplace.json` — bump da `version` da skill e atualizar a `description`.

### 4. Verificacao

Conferir no codigo das duas versoes (tag da release e `main`), e nao so no CHANGELOG, cada metodo, parametro, extra e excecao que a skill cita.

```bash
# Conferir que toda sigla mencionada na skill bate com o factory real:
python3 -c "
import juscraper
print(sorted(getattr(juscraper, '_SCRAPERS', {}).keys()))
"
grep -hoE "'(tj[a-z]+|trf[0-9]+|stf|stm|tse|datajud|jusbr|pdpj|comunica_cnj|cnj|falcao)'" \
  plugins/juscraper/skills/juscraper/SKILL.md \
  plugins/juscraper/skills/juscraper/references/*.md | sort -u
# Diff manual entre as duas saidas
```

## Decisoes de escopo registradas

- A skill cobre a ultima release publicada do `juscraper` (hoje a 0.7.0); o default e `pip install -U juscraper` ou `uv add -U juscraper`. O que so existe na `main` entra com `[unreleased]` e instalacao via `git+https://github.com/jtrecenti/juscraper.git`; ao sair nova release, essas tags viram `[v0.X.0+]`.
- TRF1/TRF3/TRF5/TRF6, PDPJ e STF sao `[v0.4.0+]`; STM e TSE, `[v0.6.0+]`; TRF2, TRF4 e o agregador CNJ, `[unreleased]`. O TJAP saiu na 0.7.0; o TJGO tambem saiu nela e voltou na `main`.
- A arvore de assuntos do TJSP (`references/assuntos-tjsp.json`) foi coletada em 2026-04-16 e nao precisa ser re-coletada a cada bump da skill — a Tabela Processual Unificada do CNJ muda lentamente. Re-coletar so quando aparecer divergencia reportada por usuario ou pesquisa que use codigo desconhecido.
