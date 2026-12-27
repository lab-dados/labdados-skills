# Câmara: arquivos anuais e tabelas de referência

## `raspe.camara_arquivos()`

Baixa num pedido só um dos arquivos de dados abertos da Câmara (<https://dadosabertos.camara.leg.br/swagger/arquivos.html>). É o caminho para séries longas e para "todos os X de um ano", que pela API exigem uma consulta por item.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_arquivos()` | linha do arquivo | `arquivo` (obrigatório); `ano` ou `legislatura`, conforme o arquivo |

```python
import pandas as pd
import raspe

arquivos = raspe.camara_arquivos(debug=False)   # debug=True (padrão) guarda o CSV em disco
votos = arquivos.raspar(arquivo="votacoesVotos", ano=2024)
cota = arquivos.raspar(arquivo="cotas", ano=2024)   # cota parlamentar de todos os deputados
proposicoes = pd.concat([arquivos.raspar(arquivo="proposicoes", ano=ano) for ano in (2023, 2024)])
membros = arquivos.raspar(arquivo="orgaosDeputados", legislatura=57)
deputados = arquivos.raspar(arquivo="deputados")
```

- **Por ano** (um por chamada): `cotas`, `eventos`, `eventosOrgaos`, `eventosPresencaDeputados`, `eventosRequerimentos`, `licitacoes`, `licitacoesContratos`, `licitacoesItens`, `licitacoesPedidos`, `licitacoesPropostas`, `proposicoes`, `proposicoesAutores`, `proposicoesTemas`, `votacoes`, `votacoesObjetos`, `votacoesOrientacoes`, `votacoesProposicoes`, `votacoesVotos`.
- **Por legislatura**: `orgaosDeputados`.
- **Únicos**: `deputados`, `deputadosOcupacoes`, `deputadosProfissoes`, `frentes`, `frentesDeputados`, `funcionarios`, `grupos`, `gruposHistorico`, `gruposMembros`, `legislaturas`, `legislaturasMesas`, `orgaos`, `tecadCategorias`, `tecadTermos`.

A lista da versão instalada está em `raspe.schemas.camara_arquivos.ARQUIVOS`.

- **Sem schema de saída.** As colunas são as do cabeçalho do arquivo em snake_case (`deputado_.siglaUf` vira `deputado_sigla_uf`), todas em **texto**: converta com `pd.to_numeric` e `pd.to_datetime`. A primeira é `ano_arquivo` ou `legislatura_arquivo`, inteiro. Olhe `df.columns` antes de escrever o filtro. Em `votacoesVotos`: `id_votacao`, `data_hora_voto`, `voto`, `deputado_id`, `deputado_nome`, `deputado_sigla_partido`, `deputado_sigla_uf`.
- **Ano sem arquivo** levanta `ScraperError`. Cada arquivo começa num ano: `votacoes` e `proposicoes` têm 1990, `votacoesVotos` não.
- **Tamanho**: os maiores passam de 50 MB.
- **Cota (`cotas`)**: `vlr_liquido`, o valor reembolsado, vem negativo, menos nas `PASSAGEM AÉREA - RPA` (visto em 2025; em outro ano, confira por tipo): o reembolso é `-vlr_liquido`, e `vlr_liquido` nas RPA. O arquivo de 2025 não traz dois tipos que `raspe.camara_despesas()` traz: `PASSAGEM AÉREA - SIGEPA` e `COMPLEMENTAÇÃO DO AUXÍLIO-MORADIA`. `txt_cnpjcpf` traz o CPF do fornecedor pessoa física.

## `raspe.camara_referencias()`

Códigos e siglas aceitos nos filtros das demais tabelas da Câmara. Regras comuns em `references/dados-abertos.md`.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.camara_referencias()` | código da lista | `tabela` (obrigatória, valor ou lista) |

```python
import raspe

tipos = raspe.camara_referencias().raspar(tabela="eventos/codTipoEvento")
varias = raspe.camara_referencias().raspar(tabela=["orgaos/codTipoOrgao", "proposicoes/codTema"])
```

As tabelas: `deputados/codSituacao`, `deputados/codTipoProfissao`, `deputados/siglaUF`, `deputados/tipoDespesa`, `eventos/codSituacaoEvento`, `eventos/codTipoEvento`, `orgaos/codSituacao`, `orgaos/codTipoOrgao`, `proposicoes/codSituacao`, `proposicoes/codTema`, `proposicoes/codTipoAutor`, `proposicoes/codTipoTramitacao` e `proposicoes/siglaTipo`. A área sozinha (`"eventos"`) traz as listas dela, com o nome de cada uma na coluna `lista`. A lista da versão instalada: `raspe.camara_referencias().schema_entrada.model_fields["tabela"].annotation`.
