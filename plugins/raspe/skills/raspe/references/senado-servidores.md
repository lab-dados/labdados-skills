# Senado: servidores, folha de pagamento e quadros

API de Dados Abertos Administrativos do Senado. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`. São dados nominais de pessoas físicas: leia lá a seção "Dados pessoais".

## Cadastro

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.servidores()` | registro de vínculo, atual ou passado, inclusive de parlamentar | `vinculo`, `situacao`, `cargo`, `lotacao`; ou `recorte`, sem os outros; `formato` |
| `senado.servidores_ativos()` | servidor ativo, com admissão, jornada e lotação | nenhum |
| `senado.servidores_aposentados()` | servidor aposentado | um de `vinculo`, `matricula_efetivo`, `matricula_comissionado` |
| `senado.servidores_cedidos_ao_senado()` | servidor de outro órgão no Senado | `grupo` (obrigatório) |
| `senado.servidores_cedidos_pelo_senado()` | servidor do Senado em outro órgão | nenhum |
| `senado.servidores_exonerados()` | exoneração, desde 2022 | nenhum |
| `senado.servidores_pensionistas()` | pensionista | `formato` |
| `senado.servidores_referencias()` | cargo ou lotação | `tabela` (obrigatória) |
| `senado.estagiarios()` | estagiário | nenhum |

```python
import raspe

senado = raspe.scraper("senado")
advogados = senado.servidores(situacao="ATIVO", vinculo="EFETIVO", cargo="ADVOGADO")
cargos = senado.servidores_referencias(tabela="cargos")
```

- `cargo` casa o nome inteiro, e `lotacao`, a sigla. Filtro que não acha nada sai vazio.
- `recorte`: `"ativos"`, `"inativos"` (os aposentados), `"efetivos"`, `"comissionados"` (estes dois incluem os desligados). Juntar um de situação e um de vínculo repete registros: tire por `sequencial`.
- `grupo`: `"cedidos/para-senado"`, `"cedidos/infraero-para-senado"` ou `"exercicio-provisorio"`.

## Folha e horas extras

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.remuneracoes()` | pessoa e tipo de folha no mês | `ano` e `mes` (obrigatórios), `grupo`, `formato` |
| `senado.horas_extras()` | servidor e mês de prestação, com os dias em lista | `ano` e `mes` (obrigatórios), `formato` |

```python
import raspe

senado = raspe.scraper("senado")
folha_do_mes = senado.remuneracoes(ano=2026, mes=11)
ano_inteiro = senado.remuneracoes(ano=2025, mes=list(range(1, 13)))
```

- As séries começam em janeiro de 2013. Só `mes` aceita lista.
- `remuneracao_liquida` não inclui diárias, auxílios nem vantagens indenizatórias, e uma pessoa pode ter mais de uma linha no mês: some por `sequencial` e mês antes de comparar.
- **A folha não diz a situação de cada pessoa.** Em novembro de 2026 tinha 10.652 pessoas, contra cerca de 6.600 servidores ativos no cadastro: não é só de ativos. Para uma média de ativos, cruze pelo nome com `senado.servidores_ativos()` e declare o denominador.
- O `sequencial` da folha não é o do cadastro: os dois só cruzam pelo nome. O das horas extras é o do cadastro.
- A API não entrega a remuneração dos pensionistas: o grupo deles devolve a folha dos servidores, com `UserWarning`.

## Quadros de pessoal e gestão

Situação do dia, sem filtro.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `senado.quantitativos_pessoal()` | grupo e padrão da carreira | `formato` |
| `senado.quantitativos_cargos_funcoes()` | nível de cargo em comissão ou função | `formato` |
| `senado.previsao_aposentadoria()` | mês em que se adquire o direito | nenhum |
| `senado.quadro_estabilidade()` | cargo, com estáveis e não estáveis | nenhum |
| `senado.diretores_coordenadores()` | setor, com titular e substituto | `formato` |
| `senado.quadro_cargos_efetivos()` | especialidade, com cargos ocupados e vagos | nenhum |
| `senado.quadro_cargos_efetivos_categorias()` | categoria, e o total geral na última linha | nenhum |
| `senado.quadro_funcoes_comissionadas()` | referência, com funções ocupadas e livres | nenhum |

- Em `senado.quantitativos_pessoal`, `vagos` e `total_ativo` são do `grupo` inteiro e se repetem em cada linha: não os some.
- Em `senado.quadro_cargos_efetivos_categorias`, tire a linha de `categoria` nula antes de somar.
