# labdados-skills

Marketplace de skills do [Claude Code](https://claude.com/claude-code) mantido
pelo [lab-dados](https://github.com/lab-dados), voltado a pesquisa empirica
em direito no Brasil. Agrupa ferramentas para **coleta de dados judiciais**,
**enriquecimento de DataFrames com LLMs**, **busca de literatura academica**,
**construcao de scrapers** e **producao de videos explicativos**.

> As skills **institucionais** do LabDados (gestao semanal do projeto, atas de
> reuniao, relatorios em docx via Quarto e prestacao de contas para a diretoria)
> ficam no marketplace interno privado
> [`lab-dados/labdados-skills-interno`](https://github.com/lab-dados/labdados-skills-interno),
> acessivel a membros da org.

## Instalacao

Dentro do Claude Code, rode **um comando por vez**, esperando cada um terminar antes do próximo. Colar os comandos juntos faz o Claude Code ler tudo como um argumento só e a instalação falha.

Primeiro, adicione o marketplace:

```
/plugin marketplace add https://github.com/lab-dados/labdados-skills.git
```

Depois, instale só os plugins que for usar, um comando de cada vez:

| Plugin | Comando |
|--------|---------|
| juscraper | `/plugin install juscraper@labdados-skills` |
| dataframeit | `/plugin install dataframeit@labdados-skills` |
| openalex | `/plugin install openalex@labdados-skills` |
| raspe | `/plugin install raspe@labdados-skills` |
| juscraper-builder | `/plugin install juscraper-builder@labdados-skills` |
| raspe-builder | `/plugin install raspe-builder@labdados-skills` |
| raspador-builder | `/plugin install raspador-builder@labdados-skills` |
| explainer-video | `/plugin install explainer-video@labdados-skills` |

### Se a instalação falhar

Se a mensagem de erro cita um diretório com nome parecido com `lab-dados-labdados-skills--plugin-install-juscraper`, os comandos foram colados juntos. Se cita `Host key verification failed`, o Claude Code tentou clonar por SSH, que exige chave configurada no GitHub; a URL `https://` acima não depende disso. Nos dois casos, remova o marketplace quebrado, se ele chegou a ser registrado, e repita os passos acima um comando por vez:

```
/plugin marketplace remove labdados-skills
```

Atualizacoes sao distribuidas ao subir a versao em `marketplace.json` — rode
`/plugin marketplace update` para puxar.

## Usar no claude.ai, sem o Claude Code

Cada skill tem um zip pronto na última release. Baixe o zip da skill e envie o
arquivo, sem descompactar, na seção de Skills das configurações do claude.ai. A
execução de código precisa estar ativada; as skills que raspam sites ou instalam
bibliotecas Python também dependem do acesso à rede liberado nessas configurações.
A `juscraper-builder` e a `raspe-builder` foram feitas para o Claude Code: geram código
num checkout local do juscraper ou do raspe.
A `juscraper-builder-captcha` não tem zip, porque depende de arquivos da `juscraper-builder`.

| Skill | Zip |
|-------|-----|
| juscraper | [juscraper.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/juscraper.zip) |
| dataframeit | [dataframeit.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/dataframeit.zip) |
| openalex | [openalex.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/openalex.zip) |
| raspe | [raspe.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/raspe.zip) |
| juscraper-builder | [juscraper-builder.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/juscraper-builder.zip) |
| raspe-builder | [raspe-builder.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/raspe-builder.zip) |
| raspador-builder | [raspador-builder.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/raspador-builder.zip) |
| explainer-video | [explainer-video.zip](https://github.com/lab-dados/labdados-skills/releases/latest/download/explainer-video.zip) |

Os zips saem do workflow `release-skills`, a cada tag `v*` empurrada.

## Skills disponiveis

| Skill | O que faz | Trigger tipico |
|-------|-----------|----------------|
| [juscraper](plugins/juscraper/skills/juscraper/SKILL.md) | Raspa dados judiciais brasileiros (24 tribunais estaduais + 6 TRFs + STF, STM e TSE + Datajud, JusBR, ComunicaCNJ, PDPJ, Falcao e CNJ) | Tribunal brasileiro, numero CNJ, acordao, jurisprudencia, STF, cjpg por CNJ |
| [dataframeit](plugins/dataframeit/skills/dataframeit/SKILL.md) | Enriquece DataFrames com LLMs — extracao estruturada via Pydantic | LLM, enriquecer dados, extrair informacao estruturada, DataFrame |
| [openalex](plugins/openalex/skills/openalex/SKILL.md) | Busca e baixa artigos academicos do OpenAlex | OpenAlex citado pelo nome: revisao sistematica, bibliometria, artigos, PDF |
| [raspe](plugins/raspe/skills/raspe/SKILL.md) | Raspa dados de fontes oficiais brasileiras (Presidencia, Camara, Senado, Receita Federal, CARF, Banco Central, IBAMA, Corte Interamericana, IPEA, CAPES, CFM, ANS, ANVISA, SaudeLegis) e imprensa (Folha, NYT) | Legislacao federal, votacoes, deputados e senadores, cota parlamentar, servidores e contratos do Senado, normas da Receita, ANVISA e ANS, acordaos do CARF e das DRJ, casos da Corte Interamericana, taxas de juros por banco, autos de infracao do IBAMA, materias de jornal |
| [juscraper-builder](plugins/juscraper-builder/skills/juscraper-builder/SKILL.md) | Leva um tribunal brasileiro, inclusive tribunal de contas, do formulario de busca ate um PR no juscraper | Criar raspador de tribunal, implementar cjsg/cjpg/cpopg/cposg |
| [juscraper-builder-captcha](plugins/juscraper-builder/skills/juscraper-builder-captcha/SKILL.md) | Decide o que fazer com o captcha de um tribunal: enfeite, imagem (`txtcaptcha`), token num Chrome comum ou parar | Tribunal com captcha, reCAPTCHA detectado na pagina |
| [raspe-builder](plugins/raspe-builder/skills/raspe-builder/SKILL.md) | Leva uma fonte que nao e tribunal ate um PR no raspe (API, HTML, arquivos para baixar ou navegador) e sincroniza a skill `raspe` | Adicionar fonte ao raspe, raspar site governamental ou de imprensa, coletar listas ou arquivos publicados |
| [raspador-builder](plugins/raspador-builder/skills/raspador-builder/SKILL.md) | Constroi do zero um programa Python autonomo (requests + pandas) que coleta os dados de qualquer site e salva em CSV: confere robots.txt e termos, procura a API antes de raspar o HTML, espera entre pedidos e testa a contagem contra o total do site | Programa que colete todos os resultados de uma busca, raspar um site que nao cabe no juscraper nem no raspe, salvar em CSV |
| [explainer-video](plugins/explainer-video/skills/explainer-video/SKILL.md) | Gera video explicativo curto de uma ferramenta web (gravacao Playwright + narracao TTS), com upload opcional no YouTube | Video explicativo, demo em video, screencast, tutorial em video, video walkthrough |

## Pre-requisitos por skill

Recomendamos o [uv](https://docs.astral.sh/uv/) para instalar os pacotes Python: os comandos `pip install`
abaixo valem trocando `pip install` por `uv add` (num projeto com `pyproject.toml`) ou por `uv pip install`
(num ambiente criado com `uv venv`), e o `python -m playwright install chromium` vira
`uv run python -m playwright install chromium`.

### juscraper

- Python >= 3.11
- `pip install -U juscraper` (ou `uv add juscraper`); a skill esta alinhada a v0.7.0 e a `main` (ver `references/versao.md` da skill)
- Para TJMG e TRF6 (captcha): `pip install 'juscraper[captcha]'`
- Para TRF3 `cpopg`/`cposg` e TRF1 `cposg`: `pip install 'juscraper[tls]'`
- Para STF, so se o portal desafiar a busca: `pip install 'juscraper[navegador]'` e `playwright install chromium` (ou um cookie `waf_token` ja obtido)
- Para salvar em parquet: `pip install pyarrow`, que saiu das dependencias base na v0.4.0
- Recursos marcados `[unreleased]` na skill: `pip install "git+https://github.com/jtrecenti/juscraper.git"`
- Para Datajud: API key do CNJ (opcional — existe chave publica default)
- Para JusBR e PDPJ: o mesmo token JWT do SSO do PJe, via login gov.br (`auth_govbr()`, que pede `pip install 'juscraper[navegador]'`, a variavel `PDPJ_JWT` ou `auth(token)`)

### dataframeit

- Python >= 3.10
- `pip install dataframeit[openai]`, o provedor padrao (ou outro extra: `[google]`, `[anthropic]`, `[groq]`, `[claude-code]`, `[codex]`; `[polars]` e `[excel]` para polars e `.xlsx`)
- Cohere e Mistral nao tem extra: `pip install dataframeit langchain-cohere` ou `langchain-mistralai`
- API key do provedor LLM escolhido (OpenAI, Google, Anthropic, Groq, Cohere, Mistral), ou login local do Claude Code (`provider='claude_code'`), ou login do Codex CLI (`provider='codex'`, experimental)
- Para busca web: `pip install dataframeit[openai,search]` (Tavily) + `TAVILY_API_KEY`, ou `dataframeit[openai,search-exa]` (Exa) + `EXA_API_KEY`

### openalex

- API key do OpenAlex (gratis, https://openalex.org/settings/api)
- CLI `openalex-official` (apenas para downloads em massa; instalar do GitHub, `uv tool install git+https://github.com/ourresearch/openalex-official`, ate a 0.3.4 sair no PyPI)

### raspe

- Python >= 3.11
- `pip install git+https://github.com/bdcdo/raspe.git`
- Para ANS/ANVISA/SaudeLegis (Playwright): `pip install "raspe[browser] @ git+https://github.com/bdcdo/raspe.git"` + `python -m playwright install chromium`
- Para NYT: API key gratuita em <https://developer.nytimes.com/get-started> (variavel `NYT_API_KEY`)

### juscraper-builder

- Clone do juscraper com ambiente de desenvolvimento (`uv sync --extra dev`)
- `juscraper-builder`: nenhum navegador obrigatorio; a engenharia reversa usa o navegador automatizado que a sessao tiver (Playwright MCP, Claude in Chrome, navegador do app) ou `curl`/`requests` lendo o HTML e o JavaScript do formulario
- `juscraper-builder-captcha`: os mesmos da `juscraper-builder`, que ela usa; para captcha de imagem, o extra `captcha` do juscraper; para captcha com token, o Chrome instalado
- Python conforme o `pyproject.toml` do juscraper

### raspe-builder

- Playwright MCP ou outro navegador automatizado da sessao (para engenharia reversa)
- Repositorio `bdcdo/raspe` clonado localmente em qualquer caminho — a
  skill usa o diretorio atual ou o clone irmao `../raspe` e, se nao
  achar nenhum, pergunta o caminho
- `uv pip install -e ".[all]"` no repo raspe; para fonte com navegador, tambem `python -m playwright install chromium`
- A skill gera codigo dentro do repo raspe (raspador, metodo do orgao, testes offline com `responses`)
  e tambem atualiza a skill `raspe` deste marketplace com a nova fonte, num clone do
  `labdados-skills`: o diretorio atual ou o irmao `labdados-skills` do clone do raspe e, se
  nao achar nenhum, pergunta o caminho

### raspador-builder

- Python >= 3.9 com `requests` e `pandas` (e `beautifulsoup4` quando o site so oferece HTML);
  o programa gerado declara as dependencias no bloco `# /// script`, e `uv run` as instala sozinho
- Nao exige repositorio clonado nem biblioteca de raspagem
- Opcional: Playwright MCP, para olhar os pedidos que a pagina faz (como a aba Rede do navegador);
  sem ele, a skill le o HTML e os scripts da pagina com `requests`
- No Codex: copiar a pasta `plugins/raspador-builder/skills/raspador-builder` para
  `.agents/skills/` do projeto ou para `~/.codex/skills/`

### explainer-video

- Python >= 3.10
- `pip install playwright edge-tts` + `python -m playwright install chromium`
- `ffmpeg` no PATH (sincronizacao de audio + video)
- Opcional (TTS de qualidade superior): `ELEVENLABS_API_KEY` ou `OPENAI_API_KEY`
- Opcional (upload no YouTube): OAuth client do Google Cloud + `pip install google-api-python-client google-auth-oauthlib` + variavel `YT_CLIENT_SECRET_PATH` apontando para o `client_secret.json` (ver `references/youtube.md`)

## Skills institucionais (marketplace interno)

As skills `scrum-master`, `ata-reuniao`, `relatorio` e
`relatorio-atividades-labdados` sao especificas do LabDados e foram movidas para o
marketplace interno privado
[`lab-dados/labdados-skills-interno`](https://github.com/lab-dados/labdados-skills-interno).
Membros da org instalam com:

```
/plugin marketplace add lab-dados/labdados-skills-interno
```

## Atualizacoes

Este marketplace usa [semantic versioning](https://semver.org/). O numero
`version` em `.claude-plugin/marketplace.json` e incrementado a cada mudanca
publicada. O Claude Code detecta o novo numero e re-clona o plugin localmente.

Para forcar atualizacao manual:

```
/plugin marketplace update labdados-skills
```

## Contribuir

Issues e pull requests bem-vindos em
<https://github.com/lab-dados/labdados-skills/issues>.

## Licenca

MIT — ver [LICENSE](LICENSE).
