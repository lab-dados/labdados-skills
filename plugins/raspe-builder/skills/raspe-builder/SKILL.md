---
name: raspe-builder
description: "Usar quando pedirem fonte nova na biblioteca raspe, engenharia reversa de site governamental, de agência reguladora ou de imprensa para virar raspador do raspe, ou coleta recorrente de fonte que não é tribunal e publica listas ou arquivos para baixar. Não confundir com raspe (usar fontes existentes) nem com juscraper-builder (tribunais, inclusive de contas)."
---

# Raspe Builder

Esta skill leva uma fonte do site até um PR na biblioteca [`raspe`](https://github.com/bdcdo/raspe), como um método do objeto do órgão, `raspe.scraper("<orgao>").<coleta>(...)`, que devolve um DataFrame. As regras moram no repositório do raspe e não são copiadas aqui. Onde a skill e o repositório divergirem, vale o repositório; avise o usuário para que a skill seja corrigida.

## O que entra no raspe

- **Toda fonte que não é tribunal**, também quando o site só publica uma lista ou arquivos para baixar. Tribunal, inclusive de contas, vai para o juscraper: pare e use a skill `juscraper-builder`. Só o que não couber em nenhuma das duas bibliotecas ganha programa próprio (`raspador-builder`).
- **Fonte que publica os dados em arquivos** (CSV, ZIP, dump): se o que a pesquisa pede está neles, eles vêm antes da raspagem da busca, e o raspador baixa tudo uma vez, guarda num cache local e, nas chamadas seguintes, baixa só o que é novo ou mudou no portal. Antes de desenhar o cache, veja no código e nos PRs abertos do raspe e do juscraper se já há um raspador que faça isso; se não houver, apresente o desenho ao usuário. A regra está em "Que fontes entram", no `CONTRIBUTING.md`.

## Pré-requisitos

1. **Clone do raspe**, chamado aqui de `<RASPE_REPO>`: o diretório atual ou o irmão `../raspe`. Confirme o caminho com o usuário; se não achar, pergunte. Instale como manda o `CLAUDE.md` de lá, seção "Desenvolvimento". Fonte com navegador precisa também de `python -m playwright install chromium`, para a captura e a chamada real; só os testes offline o dispensam.
2. **Clone do `labdados-skills`**, chamado de `<MARKETPLACE_ROOT>`, para a Etapa 6: o diretório atual ou o irmão do clone do raspe.
3. **Playwright MCP** ou outro navegador automatizado da sessão, para a engenharia reversa.
4. **PR aberto ou branch de outra pessoa** sobre a fonte: se houver, parta dali, com crédito.

Leia o `CLAUDE.md` do raspe inteiro e o modelo do caminho escolhido na Etapa 1, com schema, testes e captura:

| Caminho | Modelo em `<RASPE_REPO>` |
|---|---|
| Tabela das APIs de Dados Abertos da Câmara ou do Senado | `CONTRIBUTING.md`, "Como acrescentar uma tabela": siga aquele roteiro no lugar das Etapas 2 a 5 |
| HTTP com HTML | `src/raspe/scrapers/ipea.py` (enxuto) e `src/raspe/scrapers/capes.py` (muitos campos) |
| HTTP com JSON | `src/raspe/scrapers/nyt.py` |
| Arquivos para baixar | `src/raspe/scrapers/camara_arquivos.py` (só o download: ele não tem cache entre chamadas, e a falta de schema de saída é exceção dele, que a fonte nova não repete) |
| Navegador | `src/raspe/scrapers/saudelegis.py` e `src/raspe/scrapers/datalegis.py` |

As bases estão em `src/raspe/base_scraper.py`, `src/raspe/html_scraper.py`, `src/raspe/playwright_scraper.py` e `src/raspe/abstract_scraper.py`. Leia as docstrings antes de escrever: sessão, pausa, novas tentativas, paginação, leitura das páginas e avisos já estão prontos.

## Etapa 1. Reconhecimento e escolha do caminho

Abra o site e anote a natureza do dado, os campos de busca e os sinais de bloqueio. Decida também de que órgão é a coleta e o nome do método, pelas regras de "Uma coleta nova num órgão", no `CLAUDE.md` do raspe: o órgão é o que publica os dados, e não o sistema em que estão, e, se ele já tem módulo em `src/raspe/orgaos/`, a coleta entra ali. Depois escolha o caminho, nesta ordem de preferência:

1. arquivos publicados ou API documentada;
2. endpoint JSON que a própria página usa;
3. HTML devolvido pelo servidor;
4. navegador, só se nada disso responder a `requests` com cabeçalhos de navegador e os cookies de um GET inicial. Escreva a justificativa.

**Captcha** (e não só o desafio passivo do Cloudflare): informe o usuário e pare. O raspe não resolve captcha.

Apresente ao usuário **todos** os campos de busca, o caminho escolhido, o nome da coleta (`<orgao>.<coleta>()`) e o que propõe deixar de fora, e espere a confirmação.

## Etapa 2. Captura das requisições

Siga `references/engenharia-reversa.md`. Planeje para gastar poucos pedidos: guarde cada resposta em arquivo, numa pasta temporária, e analise dali.

**Confira a paginação com `requests` antes de escrever o raspador.** A URL que o navegador mostra na página 2 não prova que o servidor respeite o parâmetro: há site que o ignora e devolve sempre a página 1. Peça as páginas 1 e 2 e compare o primeiro registro. Veja também a maior página que o portal serve com folga, de onde vem o total e se há teto de resultados.

O número enviado ao portal é `página * query_page_multiplier + query_page_increment`, com a primeira página valendo 1:

| Parâmetro nas páginas 1, 2, 3 | `query_page_multiplier` | `query_page_increment` |
|---|---|---|
| 1, 2, 3 | 1 | 0 |
| 0, 1, 2 (NYT) | 1 | -1 |
| 0, 10, 20 (Presidência) | 10 | -10 |
| 1, 26, 51 (Folha) | 25 | -24 |

## Etapa 3. Código

Siga "Estrutura de Scrapers" do `CLAUDE.md` do raspe e a forma do modelo. São quatro lugares, em que `<fonte>` é o nome interno do raspador: `<orgao>_<coleta>`, ou só `<orgao>` na coleta principal dele.

1. `src/raspe/schemas/<fonte>.py`, com `Input<Fonte>` (mixins de `src/raspe/schemas/base.py`) e `Output<Fonte>`, exportados em `src/raspe/schemas/__init__.py`. Os `examples` da saída saem dos samples.
2. `src/raspe/scrapers/<fonte>.py`, com a classe `Scraper<Fonte>`, reexportada em `src/raspe/scrapers/__init__.py`.
3. O método da coleta em `src/raspe/orgaos/<orgao>.py`, com `@coleta(scrapers.Scraper<Fonte>)`, sem corpo e só com a docstring, que traz um exemplo. A assinatura e as seções `Args` e `Returns` saem do `Input<Fonte>`: não as escreva. Órgão novo é um arquivo novo, com uma única subclasse de `Orgao`; o nome do módulo é o que `raspe.scraper()` recebe. Não edite `src/raspe/__init__.py` nem `src/raspe/scraper_manager.py`: não há registro central. O que o construtor do raspador aceita além de `debug` já vale como opção de `raspe.scraper()`. Modelos: `src/raspe/orgaos/ipea.py` (uma coleta) e `src/raspe/orgaos/receita.py` (várias).
4. O registro da Etapa 4.

O que costuma escapar:

- O parâmetro de busca por texto, onde a fonte tem uma, é sempre `pesquisa`; o nome que o site usa fica só no `_set_query_base`.
- O número de páginas sai de `self._paginas_para`, que também avisa do teto de resultados da fonte.
- O erro de leitura da página sobe. Só o item que falha é pulado, e o erro dele vai para `self._conferir_itens`.
- Mensagem de erro ou aviso cita a coleta com `self._metodo`, que dá o nome público (`camara.votos()`), e não o da classe.
- As páginas são gravadas em UTF-8, qualquer que seja o encoding do site. Se o acento já sai quebrado no arquivo, corrija o `r.encoding` num `_set_r` sobrescrito.
- `sleep_time` tem padrão na base. Aumente se o portal exigir; para diminuir, só com medição ou limite publicado pela fonte, anotados no código.
- Com navegador, o método de paginação só devolve `True` depois de ver algo que existe apenas na página nova. Sem essa espera, a página anterior é gravada de novo.
- Com navegador, o construtor recebe `max_paginas` e o repassa à base, como em `src/raspe/scrapers/saudelegis.py`: é a única forma de o usuário limitar a coleta.

## Etapa 4. Testes

Siga a "Checklist obrigatória ao adicionar um novo scraper" do `CLAUDE.md` do raspe e `tests/fixtures/capture/README.md`. Modelos: `tests/ipea/test_raspar_contract.py` (HTTP) e, com navegador, `tests/saudelegis/test_raspar_contract.py`, que usa a página falsa de `navegador_falso`, em `tests/_helpers.py`.

- Os samples de `samples/raspar/` saem do script `tests/fixtures/capture/<fonte>.py`, e não do `outerHTML` do navegador, que não é a resposta que o raspador recebe.
- Fonte com navegador tem também `test_config.py` e `samples/parse/`, como em `tests/saudelegis/`.
- No contrato com várias páginas, use `OrderedRegistry`: com o registro padrão, o pedido com parâmetro errado cai na resposta seguinte, e o matcher não verifica nada.
- Registre o raspador na tupla `REGISTROS` de `tests/<fonte>/registro.py`, com o `Registro` de `tests/schemas/registro.py` (modelo: `tests/ipea/registro.py`). A suíte de `tests/schemas/` acha o arquivo sozinha, e `tests/test_orgaos.py` confere o método sem que se edite o teste. Se o `_parse_page` pula item com erro, registre-o também em `ITENS`, de `tests/test_parse_page_erros.py`.

## Etapa 5. Validação e PR

```bash
cd <RASPE_REPO>
python -m raspe.schemas.documentacao                                                  # regera docs/colunas.md
pytest tests/<fonte>/ tests/schemas/ tests/test_orgaos.py tests/test_parse_page_erros.py --no-cov
pre-commit run --all-files                                                            # inclui a suíte inteira, com o piso de cobertura
```

Com o ok do usuário, faça uma chamada real de uma página e compare a contagem com o total que o site mostra: `orgao.<coleta>(..., paginas=range(1, 2))` em HTTP; com navegador, que não aceita `paginas`, crie o objeto com `raspe.scraper("<orgao>", max_paginas=1)` (o aviso de resultado incompleto é esperado). Acrescente a fonte ao README e ao CHANGELOG e abra o PR.

## Etapa 6. Sincronizar a skill `raspe`

Siga `references/raspe-skill-sync.md`: a skill de uso só conhece a fonte nova depois disso. É um PR separado, no `<MARKETPLACE_ROOT>`, que só passa no CI depois do merge do PR do raspe.
