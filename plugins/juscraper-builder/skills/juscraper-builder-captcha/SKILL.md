---
name: juscraper-builder-captcha
description: "Usar quando o raspador de tribunal para o juscraper esbarrar em captcha (imagem, reCAPTCHA, hCaptcha, Turnstile, \"não sou um robô\"), num tribunal novo ou num raspador existente que passou a receber captcha. Não confundir com a juscraper-builder (formulário sem captcha) nem com desafio JavaScript de WAF sem captcha (STF, TJPE)."
---

# Juscraper Builder (desvio de captcha)

Esta skill cobre só a decisão sobre o captcha, na Etapa 1.1 da `juscraper-builder`, e devolve o fluxo para lá. Leia antes `../juscraper-builder/SKILL.md` (as duas vêm no mesmo plugin). Onde esta skill e o repositório do juscraper divergirem, vale o repositório.

Comece por "CAPTCHAs por fonte" e "CAPTCHA num Chrome comum", em `docs/setup.md` do juscraper: o portal pode já ter sido testado, e ali está o que passou e o que não passou em cada um.

## C1. Classificar

- **De imagem**: `<img>` com caracteres distorcidos e um campo para digitá-los.
- **De widget**: reCAPTCHA, hCaptcha, Cloudflare Turnstile e parecidos. Aparece como script de `google.com/recaptcha`, `hcaptcha.com` ou `challenges.cloudflare.com`, ou como div `.g-recaptcha`, `.h-captcha`, `.cf-turnstile`.
- **Bloqueio sem captcha** (página de desafio JavaScript, cabeçalho `x-amzn-waf-action`, 403 do bot manager): não é caso desta skill. Volte à Etapa 1.1 da `juscraper-builder`.

## C2. Testar sem resolver (sempre)

Reproduza a busca por HTTP, sem navegador: sem o campo do captcha, com ele vazio e com um valor qualquer. A linha de base é uma busca com o captcha preenchido pelo usuário, no navegador dele, que entrega a resposta (HTML ou HAR). Nenhum agente resolve captcha.

Repita na página 2 e em cada endpoint que o raspador vai usar: há site que só confere em algumas rotas, e há validação que expira no meio da paginação (TJMG).

- **Mesma resposta**: o captcha é enfeite. Volte à `juscraper-builder`, mande o campo como o servidor aceita e diga na docstring que ele não é conferido, com a data do teste. Precedente: TJRJ. Refaça o teste quando a busca falhar, porque o portal pode passar a conferir.
- **Resposta de erro**: o captcha é conferido. Siga para C3 (imagem) ou C4 (widget).

Guarde as respostas: são a evidência do PR.

## C3. Imagem conferida

O juscraper lê a imagem com o `txtcaptcha`, do extra `captcha`, por `decifrar_captcha`, em `src/juscraper/core/captcha.py`. Não chame o `txtcaptcha` direto. Use como modelo `src/juscraper/courts/tjmg/`, e nos testes a fixture `txtcaptcha_falso`: o contrato nunca roda o modelo de verdade.

Ao vivo (`uv sync --extra dev --extra captcha`), meça quantas leituras acertam. Se quase todas falharem, avise o usuário antes de seguir.

## C4. Widget conferido

O que decide é se um Chrome comum, aberto fora de automação, recebe o token **sem clique, arrasto nem desafio de imagens**.

- **Recebe**: o raspador gera o token por `src/juscraper/core/token_no_navegador.py` e faz a busca por HTTP. Mostre a medição ao usuário e, com o ok dele, siga a lista de "Token gerado no navegador", no `CONTRIBUTING.md`.
- **Pede a ação de uma pessoa**: pare. Não automatize o clique, não use serviço pago de resolução e não gere raspador parcial. Avise o usuário com o tipo, a URL e a evidência do C2, e registre o caso em `docs/captcha/<xx>_captcha.md` (modelo: `docs/captcha/tjap_captcha.md`) e na tabela de `docs/setup.md`. Se nenhum método do tribunal funciona sem o captcha, ele entra também em `_SEM_RASPADOR`, em `src/juscraper/__init__.py`, que tira o tribunal inteiro do `jus.scraper`. Se os outros métodos funcionam, só o método bloqueado levanta erro, com a explicação.

## De volta ao fluxo

Decidido o captcha, volte à Etapa 1.2 da `juscraper-builder`. O mapeamento de todos os campos e a confirmação do usuário continuam obrigatórios. O campo do captcha entra no corpo do pedido, e não no schema.
