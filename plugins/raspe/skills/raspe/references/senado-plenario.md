# Senado: votações, sessões, vetos e notas taquigráficas

API de Dados Abertos do Senado. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`.

## Votações

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_votacoes()` | votação nominal no Plenário, com os votos em lista | `data_inicio` e `data_fim`, ou um de `id_senador`, `id_processo`, `codigo_sessao`, `codigo_materia`, `numero`, `ano`; `sigla_tipo` |
| `raspe.senado_votacoes_comissao()` | votação em comissão, com os votos em lista | um de `sigla_comissao`, `id_senador`, `materia`; `data_inicio`, `data_fim` |
| `raspe.senado_orientacoes()` | votação no Plenário, com a orientação das lideranças | `data_inicio` (obrigatória), `data_fim` |

```python
import pandas as pd
import raspe

df = raspe.senado_votacoes().raspar(data_inicio="2024-12-01", data_fim="2024-12-31")
votos = df.explode("votos", ignore_index=True)   # uma linha por voto, cada um um dicionário
votos = votos.join(pd.json_normalize(votos["votos"].tolist()).add_prefix("voto_"))

do_senador = raspe.senado_votacoes().raspar(id_senador=5672)   # só o voto dele, em toda a série
da_ccj = raspe.senado_votacoes_comissao().raspar(sigla_comissao="CCJ", data_inicio="2024-01-01")
da_pec = raspe.senado_votacoes_comissao().raspar(materia="PEC 45/2019")
```

- Só há votações nominais. Na secreta, vêm os totais, e o voto de cada senador é só `Votou`.
- As sessões do Congresso, quando vêm, têm `casa_sessao` igual a `CN`; as do Senado, `SF`.
- **`ano` é o da proposição votada**, e não o da votação: para as votações de um ano, use as datas.
- `id_processo` é o `id` de `raspe.senado_processos()`. As orientações começam em outubro de 2018.

## Sessões plenárias

O `codigo_sessao` das agendas é o `id_sessao` das tabelas por sessão.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_sessoes()` | sessão num dia, do Senado e do Congresso (desde dezembro de 2014) | `data_inicio` (obrigatória), `data_fim` |
| `raspe.senado_sessoes_congresso()` | sessão do Congresso num dia (desde maio de 2012) | `data_inicio` (obrigatória), `data_fim` |
| `raspe.senado_sessoes_proximas()` | sessão dos próximos 30 dias, do calendário iCal | nenhum |
| `raspe.senado_sessoes_pauta()` | item da pauta, com o resultado | `id_sessao` (obrigatório) |
| `raspe.senado_sessoes_detalhes()` | sessão, com pauta, oradores e usos da palavra em listas | `id_sessao` (obrigatório) |
| `raspe.senado_sessoes_resumo()` | sessão, com abertura, encerramento, partes e Mesa | `id_sessao` (obrigatório) |
| `raspe.senado_sessoes_realizadas()` | registro da sessão realizada | `id_sessao` (obrigatório) |
| `raspe.senado_sessoes_resultados()` | item apreciado | `data_inicio` (obrigatória), `data_fim` |
| `raspe.senado_sessoes_resultados_congresso()` | sessão do Congresso, com os itens em lista | `data_sessao` (obrigatória, valor ou lista) |
| `raspe.senado_legislaturas()` | legislatura em curso no dia, com as sessões legislativas | `data` (obrigatória) |

```python
import raspe

sessoes = raspe.senado_sessoes().raspar(data_inicio="2024-12-01", data_fim="2024-12-31")
pauta = raspe.senado_sessoes_pauta().raspar(id_sessao=sessoes["codigo_sessao"].unique().tolist())
```

- **Lacuna nos resultados.** `senado_sessoes_resultados` só traz a deliberação desde novembro de 2022: até 2018, o item vem sem ela, e de abril de 2017 a outubro de 2022 não vem nada, com `UserWarning`. Nesse intervalo, use `itens_resultado` de `senado_sessoes_pauta`.
- A sessão de mais de um dia repete os itens em cada dia: para contar deliberações, tire as repetidas por `codigo_sessao` e `codigo_item`.
- Sessão solene ou não deliberativa não tem pauta e sai sem linhas.
- O resultado do Congresso mudou de formato com os anos, não traz nada de abril de 2017 a 2019 e falta em parte dos dias de 2020 a 2022.
- O resumo e os detalhes trazem nome e login de servidores que registraram a sessão (o login é, em parte, o CPF): descarte essas colunas.

## Vetos presidenciais

O `codigo` do veto é o `id_veto` dos dispositivos, e o `codigo` do dispositivo, o `id_dispositivo` das votações.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_vetos()` | veto | `ano` ou `situacao` |
| `raspe.senado_vetos_dispositivos()` | dispositivo vetado, com a razão do veto e o resultado | `id_veto` ou `codigo_materia` |
| `raspe.senado_vetos_votacoes()` | dispositivo, com os votos da Câmara e do Senado em listas | `id_dispositivo` (obrigatório) |

```python
import raspe

vetos = raspe.senado_vetos().raspar(ano=2024)
dispositivos = raspe.senado_vetos_dispositivos().raspar(id_veto=vetos["codigo"].tolist())
tramitando = raspe.senado_vetos().raspar(situacao=["aposrcn", "antesrcn"])
```

- `situacao`: `"encerrados"`, `"aposrcn"` e `"antesrcn"` (em tramitação, posteriores e anteriores à Resolução 1/2013-CN).
- A série começa em 1994; o ano fora dela levanta `APIError`.
- O resultado está em `situacao` do dispositivo (`Mantido`, `Rejeitado`, `Não Apreciado`); o veto derrubado é o rejeitado.
- **Os votos não dizem a favor de quê.** `TipoVoto` traz só `Sim` ou `Não`, e a API não explica se o `Sim` mantém ou derruba o veto. Confira na cédula ou na ata da sessão antes de escrever quem votou contra.
- O item das listas de votos traz `NomeParlamentar`, `PartidoParlamentar`, `UfParlamentar` e `TipoVoto`, sem o código do parlamentar.
- O veto total tem um dispositivo só, sem código, e por isso não dá para pedir a votação nominal dele aqui.

## Notas taquigráficas e vídeos

De sessão plenária (`id_sessao`) ou de reunião de comissão (`id_reuniao`, o `codigo` de `raspe.senado_reunioes()`).

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_notas_taquigraficas()` | trecho de cerca de 4 minutos, com o texto e as falas em lista | `id_sessao` ou `id_reuniao` |
| `raspe.senado_videos()` | trecho de vídeo por fala, com os endereços do vídeo e do áudio | `id_sessao` ou `id_reuniao` |
| `raspe.senado_reunioes_notas()` | reunião, dizendo se tem notas | `id_reuniao` (obrigatório) |

O encontro sem notas ou sem vídeo sai sem linhas; o código que não existe levanta `APIError`. Para o texto de discursos um a um, veja `raspe.senado_discursos_texto()` em `references/senado-senadores.md`.
