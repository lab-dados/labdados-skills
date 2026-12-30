# juscraper-builder

Skill para Claude Code que leva um tribunal brasileiro (inclusive tribunal de contas) do formulário de busca até um PR na biblioteca [juscraper](https://github.com/jtrecenti/juscraper). As regras de código, testes e documentação não estão copiadas aqui: a skill aponta para o repositório do juscraper, que vence quando os dois divergirem.

## Instalação

```
/plugin install juscraper-builder@labdados-skills
```

O plugin traz também a skill `juscraper-builder-captcha`, para formulários com captcha.

## Uso

Num clone do juscraper:

```
> Crie um raspador de jurisprudência para o TJXX.
> A página é: https://www.tjxx.jus.br/jurisprudencia/
```

## O que a skill faz

1. Verifica captcha e família de sistema (eSAJ, PJe, eproc) antes de tudo.
2. Mapeia todos os campos do formulário e pede confirmação antes de escrever código.
3. Mede o portal com poucos pedidos: requisição mínima, cabeçalhos, paginação e filtros.
4. Escreve o raspador e os testes a partir de um raspador atual do juscraper, usado como modelo.
5. Valida com os testes e os gates do próprio juscraper e abre o PR.

## Requisitos

Clone do juscraper com `uv sync --extra dev`. Para a engenharia reversa, qualquer navegador automatizado da sessão, ou só `curl`/`requests`.
