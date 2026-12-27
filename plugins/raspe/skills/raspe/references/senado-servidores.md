# Senado: servidores, folha de pagamento e quadros

API de Dados Abertos Administrativos do Senado. Regras comuns, parâmetros e colunas de cada tabela: `references/dados-abertos.md`. São dados nominais de pessoas físicas: leia lá a seção "Dados pessoais".

## Cadastro

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_servidores()` | registro de vínculo, atual ou passado, inclusive de parlamentar | `vinculo`, `situacao`, `cargo`, `lotacao`; ou `recorte`, sem os outros; `formato` |
| `raspe.senado_servidores_ativos()` | servidor ativo, com admissão, jornada e lotação | nenhum |
| `raspe.senado_servidores_aposentados()` | servidor aposentado | um de `vinculo`, `matricula_efetivo`, `matricula_comissionado` |
| `raspe.senado_servidores_cedidos_ao_senado()` | servidor de outro órgão no Senado | `grupo` (obrigatório) |
| `raspe.senado_servidores_cedidos_pelo_senado()` | servidor do Senado em outro órgão | nenhum |
| `raspe.senado_servidores_exonerados()` | exoneração, desde 2022 | nenhum |
| `raspe.senado_servidores_pensionistas()` | pensionista | `formato` |
| `raspe.senado_servidores_referencias()` | cargo ou lotação | `tabela` (obrigatória) |
| `raspe.senado_estagiarios()` | estagiário | nenhum |

```python
import raspe

advogados = raspe.senado_servidores().raspar(situacao="ATIVO", vinculo="EFETIVO", cargo="ADVOGADO")
cargos = raspe.senado_servidores_referencias().raspar(tabela="cargos")
```

- `cargo` casa o nome inteiro, e `lotacao`, a sigla. Filtro que não acha nada sai vazio.
- `recorte`: `"ativos"`, `"inativos"` (os aposentados), `"efetivos"`, `"comissionados"` (estes dois incluem os desligados). Juntar um de situação e um de vínculo repete registros: tire por `sequencial`.
- `grupo`: `"cedidos/para-senado"`, `"cedidos/infraero-para-senado"` ou `"exercicio-provisorio"`.

## Folha e horas extras

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_remuneracoes()` | pessoa e tipo de folha no mês | `ano` e `mes` (obrigatórios), `grupo`, `formato` |
| `raspe.senado_horas_extras()` | servidor e mês de prestação, com os dias em lista | `ano` e `mes` (obrigatórios), `formato` |

```python
import raspe

folha = raspe.senado_remuneracoes().raspar(ano=2026, mes=11)
ano_inteiro = raspe.senado_remuneracoes().raspar(ano=2025, mes=list(range(1, 13)))
```

- As séries começam em janeiro de 2013. Só `mes` aceita lista.
- `remuneracao_liquida` não inclui diárias, auxílios nem vantagens indenizatórias, e uma pessoa pode ter mais de uma linha no mês: some por `sequencial` e mês antes de comparar.
- **A folha não diz a situação de cada pessoa.** Em novembro de 2026 tinha 10.652 pessoas, contra cerca de 6.600 servidores ativos no cadastro: não é só de ativos. Para uma média de ativos, cruze pelo nome com `raspe.senado_servidores_ativos()` e declare o denominador.
- O `sequencial` da folha não é o do cadastro: os dois só cruzam pelo nome. O das horas extras é o do cadastro.
- A API não entrega a remuneração dos pensionistas: o grupo deles devolve a folha dos servidores, com `UserWarning`.

## Quadros de pessoal e gestão

Situação do dia, sem filtro.

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_quantitativos_pessoal()` | grupo e padrão da carreira | `formato` |
| `raspe.senado_quantitativos_cargos_funcoes()` | nível de cargo em comissão ou função | `formato` |
| `raspe.senado_previsao_aposentadoria()` | mês em que se adquire o direito | nenhum |
| `raspe.senado_quadro_estabilidade()` | cargo, com estáveis e não estáveis | nenhum |
| `raspe.senado_diretores_coordenadores()` | setor, com titular e substituto | `formato` |
| `raspe.senado_quadro_cargos_efetivos()` | especialidade, com cargos ocupados e vagos | nenhum |
| `raspe.senado_quadro_cargos_efetivos_categorias()` | categoria, e o total geral na última linha | nenhum |
| `raspe.senado_quadro_funcoes_comissionadas()` | referência, com funções ocupadas e livres | nenhum |

- Em `senado_quantitativos_pessoal`, `vagos` e `total_ativo` são do `grupo` inteiro e se repetem em cada linha: não os some.
- Em `senado_quadro_cargos_efetivos_categorias`, tire a linha de `categoria` nula antes de somar.
