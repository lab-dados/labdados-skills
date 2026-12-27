# Câmara: deputados, despesas, discursos, partidos, liderança e frentes

API de Dados Abertos da Câmara. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Deputados e cota parlamentar

O `id` de `raspe.camara_deputados()` é o `id_deputado` das demais.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_deputados()` | deputado, legislatura e partido | `id_legislatura`, `data_inicio`, `data_fim`, `sigla_uf`, `sigla_partido`, `sigla_sexo`, `nome` |
| `raspe.camara_deputados_detalhes()` | deputado, com dados pessoais (inclusive CPF) e último status | `id_deputado` (obrigatório) |
| `raspe.camara_despesas()` | despesa da cota parlamentar (CEAP) | `id_deputado` com `ano` ou `id_legislatura`; `mes`, `cnpj_cpf_fornecedor` |
| `raspe.camara_deputados_orgaos()` | participação do deputado num órgão | `id_deputado` com `data_inicio`; `data_fim` |
| `raspe.camara_deputados_frentes()` | frente parlamentar do deputado | `id_deputado` (obrigatório) |
| `raspe.camara_deputados_historico()` | mudança no exercício do mandato | `id_deputado` (obrigatório) |
| `raspe.camara_deputados_mandatos_externos()` | outro cargo eletivo | `id_deputado` (obrigatório) |
| `raspe.camara_deputados_ocupacoes()` | emprego ou atividade declarada | `id_deputado` (obrigatório) |
| `raspe.camara_deputados_profissoes()` | profissão declarada | `id_deputado` (obrigatório) |
| `raspe.camara_discursos()` | discurso, com transcrição, resumo e palavras-chave | `id_deputado` com `data_inicio`; `data_fim` |

```python
import raspe

paraibanos = raspe.camara_deputados().raspar(id_legislatura=57, sigla_uf="PB")
ids = paraibanos["id"].unique().tolist()   # quem trocou de partido aparece uma vez por sigla
despesas = raspe.camara_despesas().raspar(id_deputado=ids, ano=2024)
discursos = raspe.camara_discursos().raspar(id_deputado=ids[0], data_inicio="2023-02-01")
```

- Sem `id_legislatura` nem datas, `camara_deputados` lista só quem está em exercício hoje.
- **Sinal do reembolso em `camara_despesas`.** `valor_liquido`, o valor reembolsado, vem com o sinal trocado, menos nas `PASSAGEM AÉREA - SIGEPA`. Isso foi visto em 2025; em outro ano, confira o sinal por `tipo_despesa` antes de somar. O reembolso é `-valor_liquido`, e `valor_liquido` nas SIGEPA. `valor_documento` menos `valor_glosa` erra os reembolsos parciais.
- **Cota de todos os deputados num ano**: `raspe.camara_arquivos()` com `arquivo="cotas"`, num pedido só, em vez de uma consulta por deputado. O arquivo tem outra regra de sinal e, em 2025, não trazia dois tipos de despesa: não misture as duas fontes numa mesma soma (`references/camara-arquivos.md`).
- **Discursos não têm filtro de legislatura.** A legislatura N vai de 1º de fevereiro de `1795 + 4 * N` a 31 de janeiro, quatro anos depois (a 57ª, de `2023-02-01` a `2027-01-31`). `url_audio`, `url_video` e `data_hora_fim` vêm sempre nulos.

## Partidos e blocos

O `id` de `raspe.camara_partidos()` é o `id_partido` das demais; o de `raspe.camara_blocos()`, o `id_bloco`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_partidos()` | partido | `sigla`, `id_legislatura`, `data_inicio`, `data_fim` |
| `raspe.camara_partidos_detalhes()` | partido, com a situação e o líder | `id_partido` (obrigatório) |
| `raspe.camara_partidos_membros()` | deputado do partido hoje | `id_partido` (obrigatório) |
| `raspe.camara_partidos_lideres()` | líder ou vice-líder na legislatura atual | `id_partido` (obrigatório) |
| `raspe.camara_blocos()` | bloco ou federação | `id_legislatura` ou `id_bloco` |
| `raspe.camara_blocos_partidos()` | partido de um bloco em vigor | `id_bloco` (obrigatório) |

- Sem filtro, `camara_partidos` traz só os partidos com deputados em exercício hoje, e `camara_blocos`, só os blocos em vigor.
- `camara_partidos_membros` não tem histórico. Para quem passou pelo partido numa legislatura: `raspe.camara_deputados().raspar(id_legislatura=56, sigla_partido="PT")`.
- Em `camara_blocos_partidos`, `id` e `uri` são do bloco ou da federação pela qual o partido entra, e não do partido.

## Legislaturas, líderes e Mesa

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_legislaturas()` | legislatura, com início e fim | `data` (a legislatura em curso no dia) ou `id_legislatura` |
| `raspe.camara_lideres()` | líder, vice-líder ou representante, por cargo e período | `id_legislatura` (obrigatório) |
| `raspe.camara_mesa()` | deputado da Mesa Diretora, por cargo e período | `id_legislatura` (obrigatório) |

Líderes e Mesa só existem da 52ª legislatura (2003) em diante.

## Frentes parlamentares e grupos interparlamentares

O `id` da lista é o `id_frente` ou o `id_grupo` das demais.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_frentes()` | frente, da 52ª legislatura em diante | `id_legislatura` |
| `raspe.camara_frentes_detalhes()` | frente, com o coordenador e o contato | `id_frente` (obrigatório) |
| `raspe.camara_frentes_membros()` | deputado da frente | `id_frente` (obrigatório) |
| `raspe.camara_grupos()` | grupo de cooperação com parlamento de outro país | nenhum |
| `raspe.camara_grupos_detalhes()` | grupo, com o ofício da última mudança | `id_grupo` (obrigatório) |
| `raspe.camara_grupos_historico()` | mudança de estado do grupo | `id_grupo` (obrigatório) |
| `raspe.camara_grupos_membros()` | parlamentar do grupo, por cargo e período | `id_grupo` com `data_inicio`; `data_fim` |
