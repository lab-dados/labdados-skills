# juscraper-builder-captcha

Skill para Claude Code que decide o que fazer quando o formulário de um tribunal tem captcha e o raspador vai para a biblioteca [juscraper](https://github.com/jtrecenti/juscraper). É um desvio da skill `juscraper-builder`, que mora ao lado no mesmo plugin.

Vem com o plugin `juscraper-builder`. Instalar esta pasta sozinha não funciona, porque ela lê `../juscraper-builder/`.

## O que a skill faz

1. Classifica o captcha: de imagem, de widget (reCAPTCHA, hCaptcha, Turnstile) ou bloqueio sem captcha, que volta para a `juscraper-builder`.
2. Testa sempre se o servidor confere o captcha; se não confere, segue como tribunal sem captcha.
3. Imagem conferida: leitura pelo `txtcaptcha`, do extra `captcha` do juscraper.
4. Widget conferido: se um Chrome comum recebe o token sem desafio, o raspador o gera ali; se pede a ação de uma pessoa, a skill para e registra o caso.
