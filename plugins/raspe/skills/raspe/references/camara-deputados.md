# Câmara: deputados, despesas, discursos, partidos, liderança e frentes

API de Dados Abertos da Câmara. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Deputados e cota parlamentar

O `id` de `camara.deputados()` é o `id_deputado` das demais.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `camara.deputados()` | deputado, legislatura e partido | `id_legislatura`, `data_inicio`, `data_fim`, `sigla_uf`, `sigla_partido`, `sigla_sexo`, `nome` |
| `camara.deputados_detalhes()` | deputado, com dados pessoais (inclusive CPF) e último status | `id_deputado` (obrigatório) |
| `camara.deputados_despesas()` | despesa da cota parlamentar (CEAP) | `id_deputado` com `ano` ou `id_legislatura`; `mes`, `cnpj_cpf_fornecedor` |
| `camara.deputados_orgaos()` | participação do deputado num órgão | `id_deputado` com `data_inicio`; `data_fim` |
| `camara.deputados_frentes()` | frente parlamentar do deputado | `id_deputado` (obrigatório) |
| `camara.deputados_historico()` | mudança no exercício do mandato | `id_deputado` (obrigatório) |
| `camara.deputados_mandatos_externos()` | outro cargo eletivo | `id_deputado` (obrigatório) |
| `camara.deputados_ocupacoes()` | emprego ou atividade declarada | `id_deputado` (obrigatório) |
| `camara.deputados_profissoes()` | profissão declarada | `id_deputado` (obrigatório) |
| `camara.discursos()` | discurso, com transcrição, resumo e palavras-chave | `id_deputado` com `data_inicio`; `data_fim` |

```python
import raspe

camara = raspe.scraper("camara")
paraibanos = camara.deputados(id_legislatura=57, sigla_uf="PB")
ids = paraibanos["id"].unique().tolist()   # quem trocou de partido aparece uma vez por sigla
despesas = camara.deputados_despesas(id_deputado=ids, ano=2024)
discursos = camara.discursos(id_deputado=ids[0], data_inicio="2023-02-01")
```

- Sem `id_legislatura` nem datas, `camara.deputados` lista só quem está em exercício hoje.
- **Sinal do reembolso em `camara.deputados_despesas`.** `valor_liquido`, o valor reembolsado, vem com o sinal trocado, menos nas `PASSAGEM AÉREA - SIGEPA`. Isso foi visto em 2025; em outro ano, confira o sinal por `tipo_despesa` antes de somar. O reembolso é `-valor_liquido`, e `valor_liquido` nas SIGEPA. `valor_documento` menos `valor_glosa` erra os reembolsos parciais.
- **Cota de todos os deputados num ano**: `camara.arquivos()` com `arquivo="cotas"`, num pedido só, em vez de uma consulta por deputado. O arquivo tem outra regra de sinal e, em 2025, não trazia dois tipos de despesa: não misture as duas fontes numa mesma soma (`references/camara-arquivos.md`).
- **Discursos não têm filtro de legislatura.** A legislatura N vai de 1º de fevereiro de `1795 + 4 * N` a 31 de janeiro, quatro anos depois (a 57ª, de `2023-02-01` a `2027-01-31`). `url_audio`, `url_video` e `data_hora_fim` vêm sempre nulos.

## Partidos e blocos

O `id` de `camara.partidos()` é o `id_partido` das demais; o de `camara.blocos()`, o `id_bloco`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `camara.partidos()` | partido | `sigla`, `id_legislatura`, `data_inicio`, `data_fim` |
| `camara.partidos_detalhes()` | partido, com a situação e o líder | `id_partido` (obrigatório) |
| `camara.partidos_membros()` | deputado do partido hoje | `id_partido` (obrigatório) |
| `camara.partidos_lideres()` | líder ou vice-líder na legislatura atual | `id_partido` (obrigatório) |
| `camara.blocos()` | bloco ou federação | `id_legislatura` ou `id_bloco` |
| `camara.blocos_partidos()` | partido de um bloco em vigor | `id_bloco` (obrigatório) |

- Sem filtro, `camara.partidos` traz só os partidos com deputados em exercício hoje, e `camara.blocos`, só os blocos em vigor.
- `camara.partidos_membros` não tem histórico. Para quem passou pelo partido numa legislatura: `camara.deputados(id_legislatura=56, sigla_partido="PT")`.
- Em `camara.blocos_partidos`, `id` e `uri` são do bloco ou da federação pela qual o partido entra, e não do partido.

## Legislaturas, líderes e Mesa

| Comando | Uma linha por | Filtros |
|---|---|---|
| `camara.legislaturas()` | legislatura, com início e fim | `data` (a legislatura em curso no dia) ou `id_legislatura` |
| `camara.lideres()` | líder, vice-líder ou representante, por cargo e período | `id_legislatura` (obrigatório) |
| `camara.mesa()` | deputado da Mesa Diretora, por cargo e período | `id_legislatura` (obrigatório) |

Líderes e Mesa só existem da 52ª legislatura (2003) em diante.

## Frentes parlamentares e grupos interparlamentares

O `id` da lista é o `id_frente` ou o `id_grupo` das demais.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `camara.frentes()` | frente, da 52ª legislatura em diante | `id_legislatura` |
| `camara.frentes_detalhes()` | frente, com o coordenador e o contato | `id_frente` (obrigatório) |
| `camara.frentes_membros()` | deputado da frente | `id_frente` (obrigatório) |
| `camara.grupos()` | grupo de cooperação com parlamento de outro país | nenhum |
| `camara.grupos_detalhes()` | grupo, com o ofício da última mudança | `id_grupo` (obrigatório) |
| `camara.grupos_historico()` | mudança de estado do grupo | `id_grupo` (obrigatório) |
| `camara.grupos_membros()` | parlamentar do grupo, por cargo e período | `id_grupo` com `data_inicio`; `data_fim` |
