# Engenharia reversa de uma busca

Protocolo da Etapa 2 da `raspe-builder`, para qualquer navegador automatizado da
sessão que mostre o tráfego de rede.

## Sequência

1. Abra a página da busca e mapeie formulário, campos e botões.
2. Preencha um termo genérico, envie e espere o resultado aparecer.
3. Liste as requisições e guarde a principal: URL, método, cabeçalhos e corpo.
4. Vá à página 2 e guarde a requisição dela.
5. Repita as duas com `requests` e grave as respostas: é delas que sai o parser.
   Só no caminho com navegador, grave o `document.documentElement.outerHTML`,
   que vira `tests/<fonte>/samples/parse/typical.html` (mais um `no_results.html`).

## Qual é a requisição principal

Descarte CSS, JavaScript, imagens, fontes e domínios de analytics. A principal
leva os valores que você digitou, na URL ou no corpo. `fetch` ou `xhr` com
resposta `application/json` indica o caminho JSON; `document` com `text/html`,
o caminho HTML.

## Paginação

O parâmetro que muda entre as páginas 1 e 2 (`page`, `pagina`, `offset`, `sr`…)
vai em `query_page_name`; a tabela da Etapa 2 do `SKILL.md` diz como traduzir os
valores. Cursor ou token de página não é numérico, e o `BaseScraper` não o
pagina sozinho: procure na base e nas fontes atuais um caso parecido e, se não
houver, leve a questão ao usuário.

## Funciona no navegador e falha com `requests`

- **Cabeçalhos.** A sessão do raspe já manda um User-Agent de navegador
  (`start_session`, em `src/raspe/utils.py`). Acrescente no `__init__` da
  subclasse só os cabeçalhos sem os quais o portal não responde, a começar por
  `Referer`, `Origin`, `Accept` e `Sec-Fetch-*`. Não copie o `Accept-Encoding`:
  sem o `brotli` instalado, a resposta em `br` volta ilegível, e
  `tests/test_accept_encoding.py` reprova.
- **Sessão.** Cookies e token CSRF costumam vir de um GET inicial na página do
  formulário. `Cookie`, `Authorization` e `X-CSRF-Token` mudam a cada sessão: não
  cole os valores do navegador.
- **Corpo.** Em POST, confira se é formulário ou JSON.
- **Status.** 403 com página de desafio ("Just a moment...") é Cloudflare; 429 é
  limite de pedidos: espere. HTTP 200 com outro HTML costuma ser falta de cookie.

Justificam o navegador no raspador final: Cloudflare que recusa tudo isso, token
gerado por JavaScript que não se reproduz com `requests`, ou conteúdo montado na
página sem nenhuma requisição que o traga.
