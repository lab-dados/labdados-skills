# Tabelas de Dados Abertos da Câmara e do Senado

Leia antes de usar qualquer coleta de `camara` ou `senado` que esteja numa das references de área (`camara-*.md`, `senado-*.md`) ou as tabelas de detalhe de `camara_proposicoes.md` e `senado_processos.md`. As regras daqui valem para todas; cada reference de área diz só o que é próprio dela.

## Como as tabelas funcionam

- **Um método por tabela da API.** A lista (`camara.votacoes()`) dá os ids, e as tabelas de detalhe (`camara.votos()`) os recebem. O id da lista costuma estar na coluna `id` ou `codigo`, e o parâmetro da outra tabela diz de quem ele é (`id_votacao`, `id_deputado`, `id_senador`).
- **O id aceita um valor ou uma lista**, com uma consulta por item. O id pedido volta como coluna de mesmo nome e diz de onde veio cada linha. Mil ids são mil consultas (a 0,5 s cada, uns 10 minutos): filtre a lista antes, e veja se `camara.arquivos()` já traz o ano inteiro num pedido. A exceção são `camara.votos`, `camara.orientacoes`, `camara.proposicoes_autores` e `camara.proposicoes_temas`: com 20 ids ou mais, o raspe lê os arquivos anuais da Câmara (até 110 MB por ano), com o mesmo resultado, e só pede à API o que falta neles.
- **Não há `pesquisa`, `termo_busca` nem `paginas`** (exceções: `pesquisa` em `camara.proposicoes`, `senado.processos` e `senado.termos`; `paginas` nas duas primeiras). A tabela vem inteira; o volume se controla pelos filtros.
- **Datas** em `data_inicio` e `data_fim`, nos formatos `YYYY-MM-DD`, `DD/MM/YYYY` ou `YYYYMMDD`, com as duas pontas incluídas. Quando a API limita o período de cada consulta, o raspe o divide em janelas e junta o resultado. Sem `data_fim`, a busca vai até hoje.
- **Quando a API cortaria o resultado em silêncio, o raspe exige o filtro.** Falta de data ou id obrigatório, filtro que a rota não aceita e combinação inválida levantam `ValidationError` antes de qualquer pedido, e a mensagem diz o que falta.
- **Lista vazia** de ids devolve DataFrame vazio, com as colunas.
- **Id inexistente** sai sem linhas em parte das tabelas e levanta `APIError` nas outras. Numa lista, o item que falha fica de fora com `UserWarning`, e os demais voltam: repasse o aviso ao usuário.
- **Os valores vêm como a API os escreve**: datas ora em AAAA-MM-DD, ora em DD/MM/AAAA, e `"Sim"`/`"Não"` ou `"S"`/`"N"` em texto. Confira uma linha antes de converter.
- **Colunas de listas.** Coleções dentro do registro (votos, membros, documentos) ficam numa coluna de listas de objetos: `df.explode("votos")` e depois `pd.json_normalize`.

## Parâmetros e colunas de uma tabela

As references de área não repetem as colunas. O pacote instalado as descreve, sem fazer pedido nenhum:

```python
import raspe

camara = raspe.scraper("camara")
help(camara.deputados_despesas)   # os parâmetros, com a descrição, e um exemplo

raspador = camara.deputados_despesas.raspador   # sem parênteses: nada é coletado
for nome, campo in raspador.schema_entrada.model_fields.items():   # os parâmetros, um a um
    print(nome, "(obrigatório)" if campo.is_required() else "", "-", campo.description)
    # campo.annotation traz os valores aceitos, quando são uma lista fechada
for nome, campo in raspador.schema_saida.model_fields.items():     # colunas do DataFrame
    print(nome, "-", campo.description)
```

Alguns parâmetros marcados como opcionais são exigidos em conjunto (`ano` ou `id_legislatura`, por exemplo): a reference da área diz quais, e o `ValidationError` também. Para ler todas as tabelas de uma vez, gere o documento de colunas da versão instalada ou abra o da versão mais nova, em <https://github.com/bdcdo/raspe/blob/main/docs/colunas.md>:

```bash
python -m raspe.schemas.documentacao --saida colunas.md
```

Só `camara.arquivos()` não tem schema de saída: as colunas são as do arquivo baixado.

## Listar todas as coletas

O raspe ganha tabelas novas com frequência. Se a que você procura não está na reference da área, veja o que a versão instalada tem:

```python
import raspe

senado = raspe.scraper("senado")
for nome in senado.coletas():
    print(nome, "-", getattr(senado, nome).__doc__.splitlines()[0])
```

## Dados pessoais

Várias destas tabelas trazem dado de pessoa física, como a API o publica: CPF (`camara.deputados_detalhes`, fornecedor pessoa física em `camara.deputados_despesas`, no arquivo `cotas` da Câmara e no suprimento de fundos do Senado), remuneração nominal, nascimento, contato. Colete só o que a pesquisa usa, não republique a base bruta e, ao gerar arquivo para compartilhar, tire ou pseudonimize essas colunas. Avise o usuário quando a tabela pedida as tiver.
