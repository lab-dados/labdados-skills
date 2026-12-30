# Assuntos (Classificação Temática) do TJSP

Referência dos códigos de assunto usados pela Consulta de Julgados de 1º
Grau (`cjpg`) e pela Consulta de Jurisprudência (`cjsg`) do Tribunal de
Justiça do Estado de São Paulo.

## Metodologia desta coleta

- **Fonte**: árvore de assuntos exposta pelo endpoint
  `https://esaj.tjsp.jus.br/cjpg/assuntoTreeSelect.do`
  (o mesmo JSON/HTML usado pelo componente de busca avançada)
- **Data da coleta**: 2026-04-16
- **Total de nós extraídos**: 8.886
- **Arquivo JSON completo**: `references/assuntos-tjsp.json` (inclui
  código, label, profundidade hierárquica e `searchValue` com o caminho
  completo na árvore)
- **Lista atual**: `jus.scraper('tjsp').listar_assuntos(grau='1')` (ou `'2'`)
  devolve a árvore do portal como DataFrame, com `id`, `nome`, `id_pai`, `nivel`,
  `selecionavel` e `caminho`. Prefira-a ao JSON quando houver acesso à rede,
  porque a árvore muda.

O TJSP adota como base a **Tabela Processual Unificada do CNJ**
(Resolução CNJ 46/2007), com extensões próprias. Os códigos numéricos
aqui listados correspondem aos do TJSP — para outros tribunais, consulte
a tabela oficial do CNJ em https://www.cnj.jus.br.

## Ramos principais (raízes da árvore)

Total de nós por ramo. Apenas os nós **selectable** (marcados com `*`
na listagem abaixo) podem ser usados como filtro efetivo — os demais
são categorias pais (agrupadores).

| Ramo | Nós | Observação |
|---|---|---|
| DIREITO CIVIL | 374 | Contratos, família, sucessões, obrigações |
| DIREITO ADMINISTRATIVO E OUTRAS MATÉRIAS DE DIREITO PÚBLICO | 774 | Inclui servidor público, tributário municipal |
| DIREITO AMBIENTAL | 6 | Muito agregado — considerar outros ramos |
| DIREITO ASSISTENCIAL | 4 | BPC, assistência social |
| DIREITO DA CRIANÇA E DO ADOLESCENTE | 600 | ECA, ato infracional, socioeducativo, adoção |
| DIREITO DA SAÚDE | 46 | **Ramo específico para judicialização da saúde** |
| DIREITO DO CONSUMIDOR | 74 | CDC, serviços, produtos |
| DIREITO DO TRABALHO | 6 | Residual — TJSP não é competente |
| DIREITO ELEITORAL | 4 | Residual — Justiça Eleitoral é competente |
| DIREITO INTERNACIONAL | 58 | Homologação, cooperação |
| DIREITO MARÍTIMO | 23 | Transporte, seguros marítimos |
| DIREITO PENAL | 678 | Crimes tipificados no CP e leis extravagantes |
| DIREITO PENAL MILITAR | 306 | Justiça Militar Estadual |
| DIREITO PREVIDENCIÁRIO | 161 | RGPS e regimes próprios |
| DIREITO PROCESSUAL CIVIL E DO TRABALHO | 492 | Cumprimento, execução, recursos |
| DIREITO PROCESSUAL PENAL | 198 | Medidas cautelares, execução penal |
| DIREITO PROCESSUAL PENAL MILITAR | 19 | Residual |
| DIREITO TRIBUTÁRIO | 280 | IPTU, ITBI, ICMS estadual, taxas |
| REGISTROS PÚBLICOS | 57 | Notariais, cartoriais |
| ASSUNTOS ANTIGOS DO SAJ | 1.334 | **Legado** — evitar em estudos novos |
| ASSUNTOS ANTIGOS DO SIP | 3.236 | **Legado** — evitar em estudos novos |

**Atenção aos legados**: cerca de metade dos 8.886 nós são de tabelas
legadas ("SAJ" e "SIP") de pré-unificação. Ao replicar estudos recentes
(>2015), filtre para os ramos modernos. Ao replicar estudos antigos
(<2010), as tabelas antigas podem ser necessárias.

**Nota de qualidade**: a árvore do TJSP contém duplicatas e erros de
digitação na raiz (ex: "DIREITO A EDUCAÇÃO" e "DREITO A EDUCACAO" como
raízes distintas). Isso é inerente ao dado oficial — documentado aqui
para o pesquisador não se surpreender.

## DIREITO DA SAÚDE — listagem completa

Ramo mais útil para replicar estudos de judicialização da saúde
(Boarati et al. 2025; Ferraz 2020; Scheffer 2013; Trettel, Kozan &
Scheffer 2018). Estrutura hierárquica com sub-ramos "Pública" e
"Suplementar":

```
[  6683]   DIREITO DA SAÚDE
  [  7003] * Autorização para Interrupção de Gravidez (Aborto)
  [  6724] * Doação e transplante de órgãos, tecidos ou partes
  [  9287] * Doença Rara
  [  6723] * Genética / Células Tronco
  [  6719]   Mental                                       (agrupador)
    [  6720] * Internação compulsória
    [  6721] * Internação involuntária
    [  6722] * Internação voluntária
  [  6684]   Pública                                      (agrupador)
    [  6694] * Fornecimento de insumos
      [  6696] * Cadeira de rodas / cadeira de banho / cama hospitalar
      [  6695] * Curativos/Bandagem
      [  6697] * Fraldas
    [  6688] * Fornecimento de medicamentos
      [  6693] * Oncológico
      [  6689]   Registrado na ANVISA                     (agrupador)
        [  6691] * Não padronizado
        [  6690] * Padronizado
      [  6692] * Sem registro na ANVISA
    [  6685]   Internação/Transferência Hospitalar        (agrupador)
      [  6686] * Leito de enfermaria / leito oncológico
      [  6687] * Unidade de terapia intensiva (UTI) / unidade de cuidados intensivos (UCI)
    [  6704]   Sistema Único de Saúde (SUS)               (agrupador)
      [  6711] * Controle Social e Conselhos de Saúde
      [  6705] * Convênio médico com o SUS
      [  6706] * Financiamento do SUS
      [  6707] * Reajuste da tabela do SUS
      [  6708] * Repasse de verbas do SUS
      [  6709] * Ressarcimento do SUS
      [  6710] * Terceirização do SUS
    [  6925] * Tratamento Domiciliar (Home Care)
    [  6698]   Tratamento médico-hospitalar               (agrupador)
      [  6700]   Cirurgia                                 (agrupador)
        [  6701] * Eletiva
        [  6702] * Urgência
      [  6699] * Consulta
      [  6703] * Diálise/Hemodiálise
    [  6712] * Vigilância Sanitária e Epidemológica
  [  6713]   Suplementar                                  (agrupador)
    [  6714]   Planos de saúde                            (agrupador)
      [  6718] * Fornecimento de insumos
      [  6715] * Fornecimento de medicamentos
      [  6716] * Reajuste contratual
      [  6717] * Tratamento médico-hospitalar
    [  6926] * Tratamento Domiciliar (Home Care)
```

### IMPORTANTE: a busca por assunto no TJSP NÃO é hierárquica

**Erro comum** — passar o código-raiz `6683` para `cjpg(assunto=['6683'])`
esperando capturar todos os filhos. Isso **retorna zero resultados**. O
filtro de assunto do `cjpg`/`cjsg` do TJSP é por **valor exato** e aceita
apenas os nós marcados como `selectable=True` no `assuntos-tjsp.json`
(folhas e algumas sub-folhas). Nós com `selectable=False` são
agrupadores visuais da UI do eSAJ e não são aceitos como filtro.

No ramo DIREITO DA SAÚDE (46 nós), **36 são `selectable=True`** e 10 são
agrupadores. Para capturar "tudo do ramo", passe a lista completa dos 36
códigos selecionáveis no parâmetro `assunto`:

```python
import json
from pathlib import Path
import juscraper as jus

p = Path('<pasta desta skill>') / 'references' / 'assuntos-tjsp.json'
arvore = json.loads(p.read_text())

# Todos os códigos selectable do ramo Direito da Saúde
codigos_saude = [
    n['codigo']
    for n in arvore['DIREITO DA SAUDE']
    if n['selectable']
]
assert len(codigos_saude) == 36

scraper = jus.scraper('tjsp')
df = scraper.cjpg(
    assunto=codigos_saude,
    data_julgamento_inicio='01/01/2022',
    data_julgamento_fim='31/01/2022',
    paginas=range(1, 2),
)
# Retorna sentenças com qualquer um dos 36 assuntos folhas.
```

Para outros ramos, o mesmo padrão se aplica: filtre por `selectable=True`
na lista plana do ramo desejado no `assuntos-tjsp.json`.

## DIREITO DO CONSUMIDOR — principais assuntos (profundidade ≤ 2)

```
[  1156]   DIREITO DO CONSUMIDOR
  [  3717] * Cláusulas Abusivas
  [ 11554] * Combustíveis e derivados
  [  7771] * Contratos de Consumo
  [  5243]   Cursos Extracurriculares                  (agrupador)
  [ 11499] * Dever de Informação
  [  5204]   Direito Coletivo                          (agrupador)
  [ 11550] * Irregularidade no atendimento
  [ 11552] * Jogos / Sorteios / Promoções comerciais
  [ 11501] * Oferta e Publicidade
  [ 11500] * Práticas Abusivas
  [  6220] * Responsabilidade do Fornecedor
  [  8103] * Superendividamento
  [ 11551] * Vendas casadas
```

Para o detalhamento completo (incluindo sub-ramos de cada linha acima),
consulte `assuntos-tjsp.json`.

## Como usar na busca

### Via juscraper

`cjpg` e `cjsg` recebem os códigos em `assunto`: um código ou uma lista, em número
ou em texto. O plural `assuntos` saiu na 0.7.0 e levanta `TypeError`.

### Verificando volume antes de coletar

Sempre conte antes de rodar o corpus inteiro. `count_only=True` devolve o total
sem baixar as páginas:

```python
import juscraper as jus
s = jus.scraper('tjsp')
total = s.cjpg(
    assunto=['6715'],                      # Fornecimento de medicamentos - Suplementar (na Publica, 6688)
    data_julgamento_inicio='01/01/2022',
    data_julgamento_fim='31/01/2022',
    count_only=True,
)
print(f"{total} resultados")
```

### Combinando assunto com busca textual

Filtro primário por assunto + refinamento textual para conceitos
específicos que não têm código dedicado:

```python
# 1. Frame amostral via um ou mais códigos selectable
#    (ex: Suplementar, planos de saude: medicamentos, insumos, tratamento, home care)
filtros = dict(pesquisa='TEA OR autismo OR TDAH',   # o portal já filtra: menos páginas
               assunto=['6715', '6718', '6717', '6926'],
               data_julgamento_inicio='01/01/2022', data_julgamento_fim='31/12/2022')
print(s.cjpg(**filtros, count_only=True))           # conte antes
df = s.cjpg(**filtros, paginas=None, retomada='cjpg_suplementar_2022')

# 2. Conferência pós-coleta com regex no texto da decisão ('inteiro_teor' na main [unreleased])
df_filtro = df[df['decisao'].str.contains(r'\b(?:TEA|autismo|TDAH)\b',
                                          case=False, regex=True)]
```

## Acesso programático ao JSON completo

```python
import json
from pathlib import Path

p = Path('<pasta desta skill>') / 'references' / 'assuntos-tjsp.json'
assuntos = json.loads(p.read_text())

# Pesquisa de texto livre
import re
pat = re.compile(r'medicamento', re.IGNORECASE)
hits = [(ramo, item) for ramo, lista in assuntos.items()
        for item in lista if pat.search(item['label'])]
for ramo, item in hits[:20]:
    print(f"[{item['codigo']:>6}] {ramo} → {item['label']}")
```

## Limitações

1. Lista obtida em 2026-04-16 — o TJSP adiciona/remove assuntos
   periodicamente. Para pesquisa de longo prazo, registre a data da
   coleta no protocolo.
2. Alguns assuntos são "legados" (SAJ/SIP) e não são mais usados em
   distribuições novas; são mantidos para processos antigos.
3. A classificação é feita pelo(a) serventuário(a) no momento da
   distribuição e **pode estar incorreta** em casos individuais. Em
   estudos sistemáticos, isso introduz ruído aleatório — mas é
   metodologicamente mais robusto que busca textual, que introduz ruído
   **sistemático** (por variação de redação).
4. Outros tribunais (TJRJ, TJMG, TJPR etc.) têm suas próprias árvores,
   derivadas da Tabela CNJ mas com extensões locais. Este arquivo
   cobre apenas o TJSP. Para os outros tribunais eSAJ (TJAC, TJAL, TJAM,
   TJCE e TJMS), `listar_assuntos()` já devolve a árvore como DataFrame.

## Trabalho futuro (issues)

- Coletar equivalentes para TJRJ, TJMG, TJPR, TJRS e demais TJs
  suportados pelo juscraper.
- Padronizar a saída: mesmo schema JSON para todos.
