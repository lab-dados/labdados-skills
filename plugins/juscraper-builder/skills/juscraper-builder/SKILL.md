---
name: juscraper-builder
description: "Usar quando pedirem raspador novo no juscraper para tribunal (inclusive tribunal de contas) ou agregador, cjsg, cjpg, cpopg ou cposg num tribunal, ou engenharia reversa de página de consulta de tribunal para virar código. Não confundir com juscraper-builder-captcha (formulário com captcha), juscraper (só usar a biblioteca) nem raspe-builder (fonte que não é tribunal)."
---

# Juscraper Builder

Esta skill é o fluxo de trabalho para levar um tribunal do formulário no navegador até um PR no juscraper. As regras moram no repositório `jtrecenti/juscraper` e não são copiadas aqui: cada etapa aponta a fonte. Onde a skill e o repositório divergirem, vale o repositório; avise o usuário para que a skill seja corrigida.

## O que entra no juscraper

- **Todo tribunal**, inclusive os tribunais de contas, e os agregadores de dados de tribunais. As demais fontes vão para o raspe (skill `raspe-builder`), e só o que não couber em nenhuma das duas bibliotecas ganha programa próprio (`raspador-builder`).
- **Tribunal que publica os dados em arquivos** (dump, CSV, ZIP) também entra. Se o que a pesquisa pede está nesses arquivos, eles vêm antes da raspagem da busca, e o raspador baixa tudo uma vez, guarda num cache local e, nas chamadas seguintes, baixa só o que é novo ou mudou no portal. Antes de desenhar o cache, veja no código e nos PRs abertos se já há um raspador que faça isso; se não houver, apresente o desenho ao usuário.

## Princípio

O navegador serve para entender o site. O raspador final pede por HTTP, na sessão do `HTTPScraper`. O juscraper só abre navegador para obter um cookie ou um token que depois segue nos pedidos HTTP, em dois módulos do núcleo: `src/juscraper/core/waf.py` (desafio JavaScript do AWS WAF) e `src/juscraper/core/token_no_navegador.py` (captcha que um Chrome comum entrega sem desafio; ver a skill `juscraper-builder-captcha`). Usar um deles num tribunal novo depende de mostrar ao usuário que não há alternativa e ter o ok dele.

## Etapa 0. Preparação

1. Trabalhe num clone do juscraper, em worktree com branch de feature (`CLAUDE.md`, "Worktree e GitHub"), com `uv sync --extra dev`.
2. Procure issue, PR aberto ou branch de outra pessoa sobre o tribunal. Se houver, parta dali, com crédito.
3. Veja se o tribunal já foi estudado: `_SEM_RASPADOR` em `src/juscraper/__init__.py`, `docs/captcha/` e "Portais bloqueados" em `docs/setup.md`.
4. Leia `CLAUDE.md` e `CONTRIBUTING.md` inteiros e, em `docs/api-conventions.md`, "Nomes padronizados dos parâmetros".
5. Leia o modelo inteiro, com testes e captura. O código atual vence qualquer resumo:
   - `src/juscraper/courts/tjdft/`, `tests/tjdft/` e `tests/fixtures/capture/tjdft.py`: o menor, sobre `CjsgScraper`, com backend JSON;
   - `src/juscraper/courts/tjro/` e `tests/tjro/`: listas de opções do portal, divisão da busca por data e portal que exige cabeçalhos de navegador.

## Etapa 1. Reconhecimento do site

**1.1 Captcha primeiro.** Antes de mapear campos, veja se o formulário ou a resposta da busca traz captcha. Havendo, siga a skill `juscraper-builder-captcha`, que começa testando se o servidor de fato o confere. Bloqueio sem captcha (AWS WAF, Akamai, F5) fica aqui: o que já funcionou contra cada um está em "CAPTCHAs por fonte", em `docs/setup.md`.

**1.2 Família.** Se o sistema já tem família, o tribunal novo é uma subclasse dela, e não um raspador do zero:

| Sinal no site | Família |
|---|---|
| eSAJ (`esaj.` na URL, `cjsg/resultadoCompleta.do`) | `src/juscraper/courts/_esaj/` |
| PJe, consulta pública em HTML (`ConsultaPublica/listView.seam`) | `src/juscraper/courts/_trf/` |
| PJe, consulta pública pela API JSON `/v1` | `src/juscraper/courts/_pje_api/` |
| eproc, inteiro teor (`download_inteiro_teor`) | `src/juscraper/courts/_eproc/inteiro_teor.py` |
| Busca de jurisprudência de sistema próprio | base `CjsgScraper`, em `src/juscraper/courts/_cjsg.py` |

**1.3 Ferramenta.** Use o navegador automatizado que a sessão oferecer e leia as requisições `fetch`, `xhr` e `document` de uma busca. Sem navegador, baixe a página e leia o `<form>`, os campos ocultos e o JavaScript que monta a requisição; em SPA, procure no bundle a URL da API e o formato do corpo.

**1.4 Mapear TODOS os campos do formulário**, não só os óbvios. Para cada um:

- rótulo na tela e nome do campo no corpo da requisição;
- tipo (texto, data, dropdown, checkbox, aba, base de pesquisa) e valores possíveis, e se o servidor recebe o ID ou o texto da opção;
- campos ocultos e o que o JavaScript faz antes do envio. No TRF3, o servidor ignora o ID do dropdown e pesquisa o texto que o JavaScript copia para campos ocultos;
- campos que só existem numa aba ou base, e combinações que o formulário recusa;
- o nome canônico no juscraper, por `docs/api-conventions.md` e as bases em `src/juscraper/schemas/`.

**1.5 Confirmação do usuário (obrigatória).** Apresente a lista completa e espere a confirmação antes da captura e do código. Diga o que propõe deixar de fora e por quê: filtro fora do schema é recusado, e o esquecido aqui só aparece quando alguém precisar dele.

```
Campos de busca do {TRIBUNAL} ({URL}):

| Tela              | Campo no corpo         | Tipo     | Nome no juscraper          | Observação             |
|-------------------|------------------------|----------|----------------------------|------------------------|
| Pesquisa livre    | texto                  | texto    | pesquisa                   |                        |
| Julgamento de/até | dtIni / dtFim          | data     | data_julgamento_inicio/fim | DD/MM/AAAA             |
| Órgão julgador    | orgao (texto da opção) | dropdown | orgao_julgador             | 42 opções; ID ignorado |

Fora do escopo proposto: {campo}, porque {motivo}.
Confirma o mapeamento?
```

## Etapa 2. Medição do portal

Planeje a sondagem para gastar poucos pedidos: junte as perguntas numa busca só, guarde cada resposta em arquivo e analise dali. O que medir:

1. **Requisição mínima**: URL, método, corpo, e se é preciso um GET prévio (cookie de sessão, token CSRF, passo que grava estado no servidor).
2. **Cabeçalhos: meça, não chute.** Comece com o User-Agent padrão do `HTTPScraper`. Só se ele falhar, procure o conjunto mínimo de cabeçalhos de navegador que faz o portal responder. O que foi medido vira comentário no código, com a data.
3. **Paginação**: a página 2 diferente da 1, de onde vem o total, se há teto de resultados e a maior página que o portal serve com folga (`CONTRIBUTING.md`, "Pedidos aos portais").
4. **Filtros**: cada filtro mapeado, ao menos uma vez, para saber se o servidor o aplica. Os que recebem o nome de uma opção têm regra própria (`CONTRIBUTING.md`, "Filtro pelo nome da opção").
5. **Resultado incompleto sem erro**: se o portal corta, troca ou ignora algo sem avisar, o caso entra em `docs/condutas-dos-sistemas.md`.

## Etapa 3. Código e testes

Parta da estrutura do modelo lido na Etapa 0. Onde está cada regra:

| Assunto | Fonte |
|---|---|
| Regras de todo PR, testes, lint e supressões | `CONTRIBUTING.md` |
| Em que camada fica cada módulo | `CLAUDE.md`, "Camadas de arquitetura"; `tests/test_grafo_de_camadas.py` |
| Construtor, `cjsg_download`, `cjsg_parse`, `retomada`, catálogos | `src/juscraper/courts/_cjsg.py` |
| Sessão, timeout, novas tentativas (`RequestPolicy`, `perfis_http`) | `src/juscraper/core/http.py` |
| Nomes de parâmetros, datas, `paginas`, `tamanho_pagina` | `docs/api-conventions.md` |
| Datas e texto na saída | `CONTRIBUTING.md`, "Datas na saída" e "Texto na saída"; `src/juscraper/core/tabelas.py` |
| Bloqueio anti-bot e inteiro teor | `CONTRIBUTING.md`, "Bloqueio anti-bot" e "Download do inteiro teor" |
| Registro do raspador | `_SCRAPERS` e as sobrecargas de `scraper` em `src/juscraper/__init__.py` |
| Registro dos schemas nos testes | `tests/schemas/_registro.py` |
| Samples, só pelo script de captura | `tests/fixtures/capture/`; `CONTRIBUTING.md`, regra 1 |

O que os gates não pegam, e fica com você:

- O contrato de filtros manda **todos** os filtros da Etapa 1 numa chamada e confere contra um corpo literal, com os nomes do portal. Esperado montado pelo mesmo código da produção não pega filtro que ele deixou de mapear.
- Combinação que o formulário recusa vira erro claro antes do primeiro pedido.
- Raspador novo não cria alias: alias só existe para nome que já foi público.

## Etapa 4. Validação

Registre o raspador cedo e rode os gates do repositório, que dizem o que falta (schemas, documentação, sobrecargas, cobertura, áreas de mutação):

```bash
uv run pytest -n 4 tests/<xx> tests/schemas tests/test_*.py tests/core tests/utils
git diff --name-only | xargs uv run pre-commit run --files    # arquivo novo: `git add -N` antes
uv run pytest tests/<xx> -m integration                       # de IP residencial no Brasil
```

Confira à mão: cada campo confirmado na Etapa 1 virou filtro ou foi excluído com motivo; a soma das páginas bate com o total do portal.

Diagnóstico rápido: 403 ou conexão pendurada aponta para cabeçalhos, cookie de sessão ou TLS (o extra `tls`, em "Extras opcionais" de `docs/setup.md`); `ConnectionError` do `responses` no contrato quer dizer que o corpo enviado não bateu com o esperado; tabela vazia com HTTP 200 costuma ser seletor, chave JSON, encoding ou bloqueio disfarçado de busca vazia.

## Etapa 5. Documentação e PR

A página do tribunal, a referência e a tabela de filtros são geradas do código (`CONTRIBUTING.md`, "Site"): não as edite. Escreva o notebook `docs/notebooks/<xx>.ipynb`, no molde do modelo, e a entrada do CHANGELOG (`CONTRIBUTING.md`, "Changelog"). Abra o PR pela branch de feature.

## Quando parar

Se o site não responde por HTTP nem com cabeçalhos de navegador, TLS de navegador ou cookie de WAF, pare e apresente as opções: fonte alternativa (DataJud, JusBR, PDPJ, arquivos publicados pelo tribunal) ou registrar o tribunal como não suportado. Respeite o `robots.txt` e o ritmo do portal.
