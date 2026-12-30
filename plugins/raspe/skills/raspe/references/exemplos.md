# Exemplos ponta a ponta — raspe

Três workflows realistas. Cada um mostra **instalação → coleta → filtro/transformação → export**. Adapte termos e páginas conforme o pedido do usuário.

## Exemplo 1 — Legislação federal sobre um tema (Presidência + Câmara + Senado)

**Objetivo**: levantar a legislação já publicada sobre "reforma tributária" nas buscas da Presidência, da Câmara e do Senado, consolidar num DataFrame único e salvar em parquet. Projetos de lei e demais proposições saem de `camara.proposicoes()` e `senado.processos()`, não destas três fontes.

```python
import pandas as pd
import raspe

presidencia = raspe.scraper("presidencia")
camara = raspe.scraper("camara")
senado = raspe.scraper("senado")

termo = "reforma tributária"

# Coleta em cada fonte — começamos com range pequeno para ver o volume
df_pres = presidencia.legislacao(pesquisa=termo, paginas=range(1, 4))
df_cam  = camara.legislacao(pesquisa=termo, paginas=range(1, 4))
df_sen  = senado.legislacao(pesquisa=termo, paginas=range(1, 4))

# Uniformiza os nomes: as três passam a ter titulo, link e ementa
df_pres = df_pres.rename(columns={"nome": "titulo", "descricao": "ementa"})
df_sen  = df_sen.rename(columns={"link_norma": "link"})

# Adiciona coluna indicando a fonte
df_pres["fonte"] = "presidencia"
df_cam["fonte"]  = "camara"
df_sen["fonte"]  = "senado"

# Concatena (pandas preenche com NaN campos que só existem em uma das fontes)
df = pd.concat([df_pres, df_cam, df_sen], ignore_index=True)

# Snapshot da data da coleta (reprodutibilidade)
df["data_coleta"] = pd.Timestamp.today().isoformat()

# Salva
df.to_parquet("legislacao_reforma_tributaria.parquet")
print(df.groupby("fonte").size())
```

**Saída esperada**: dezenas a centenas de linhas por fonte. A coluna `termo_busca` fica preenchida com "reforma tributária" em todas.

**Próximo passo com `dataframeit-skill`**: rodar um classificador que extraia (`tema_especifico`, `tipo_norma`, `ano_provavel`) a partir de `ementa`.

## Exemplo 2 — Atos da ANVISA sobre dispositivo médico (Playwright + filtro por situação)

**Objetivo**: coletar atos normativos vigentes da ANVISA sobre "dispositivo médico", separar revogados de vigentes e salvar em Excel.

```python
import pandas as pd
import raspe

# IMPORTANTE: ANVISA requer o extra [browser]. Se faltar:
#   pip install "raspe[browser] @ git+https://github.com/bdcdo/raspe.git"
#   python -m playwright install chromium

# Coleta de teste com 3 páginas. As fontes Playwright não aceitam `paginas`;
# o volume é limitado pela opção `max_paginas` (padrão 100 na ANVISA), e o
# UserWarning de resultado incompleto é esperado aqui.
# Cada página Playwright leva ~20s.
anvisa = raspe.scraper("anvisa", max_paginas=3)
df = anvisa.normas(pesquisa="dispositivo médico")

print(f"Total coletado: {len(df)}")
print(df["situacao"].value_counts(dropna=False))

# Separa os revogados do resto. A coluna 'situacao' traz o rótulo do portal,
# que varia ('Vigente', 'Vigente com Alterações', 'Revogado', 'Revogado
# Tacitamente'...): confira os valores no value_counts acima antes de filtrar.
revogado = df["situacao"].str.startswith("Revogado", na=False)
vigentes = df[~revogado].copy()
revogados = df[revogado].copy()

# Export
with pd.ExcelWriter("anvisa_dispositivo_medico.xlsx") as w:
    vigentes.to_excel(w, sheet_name="vigentes", index=False)
    revogados.to_excel(w, sheet_name="revogados", index=False)

print(f"Vigentes: {len(vigentes)} | Revogados: {len(revogados)}")
```

**Saída esperada**: coleta ~30-60 registros nas 3 primeiras páginas. O `UserWarning` do teste diz quantas páginas a busca tem. Se o usuário pedir a coleção completa, combine com ele antes, por esse total (15 a 30 s por página), e passe-o em `max_paginas` se for maior que 100: uma nova coleta recomeça da página 1.

**Alerta**: se aparecer `DriverNotInstalledError` ou `BrowserError: Timeout`, consulte `references/playwright.md`.

## Exemplo 3 — Cobertura midiática (Folha + NYT) com `dataframeit` depois

**Objetivo**: comparar como Folha e NYT cobriram "reforma tributária" em 2024, extrair temas com um LLM e exportar em Excel.

```python
import os
import pandas as pd
import raspe

folha = raspe.scraper("folha")

# NYT precisa de API key — obtenha em developer.nytimes.com/get-started
os.environ.setdefault("NYT_API_KEY", "sua-chave-aqui")

nyt = raspe.scraper("nyt")  # depois da chave: sem ela, levanta APIKeyError

termo_pt = "reforma tributária"
termo_en = "Brazil tax reform"

# Coleta
df_folha = folha.noticias(
    pesquisa=termo_pt,
    site="online",
    data_inicio="2024-01-01",
    data_fim="2024-12-31",
    paginas=range(1, 6),  # 5 páginas x 25 = até 125 matérias
)

df_nyt = nyt.noticias(
    pesquisa=termo_en,
    data_inicio="2024-01-01",
    data_fim="2024-12-31",
    paginas=range(1, 6),  # 5 páginas x 10 = até 50 artigos (NYT é mais lento por rate limit)
)

# Normaliza colunas
df_folha = df_folha.rename(columns={"link": "url", "resumo": "snippet"})
df_folha["veiculo"] = "Folha"

df_nyt = df_nyt[["titulo", "url", "data_publicacao", "resumo"]].rename(
    columns={"data_publicacao": "data", "resumo": "snippet"}
)
df_nyt["veiculo"] = "NYT"

df = pd.concat([df_folha, df_nyt], ignore_index=True)
df["data_coleta"] = pd.Timestamp.today().isoformat()
df.to_excel("cobertura_reforma_tributaria_2024.xlsx", index=False)
print(df.groupby("veiculo").size())
```

**Saída esperada**: ~50 matérias da Folha, ~50 do NYT. A coleta da Folha leva ~1 min; a do NYT leva ~6 min (5 req/min x 5 páginas).

**Próximo passo com `dataframeit-skill`**: classificar cada matéria em (`enfoque`, `stakeholder_principal`, `tom`). Passe `text_column="snippet"` explicitamente — o default de `dataframeit` usa a primeira coluna, que aqui é `titulo` e pode ser curta demais para classificação.

```python
# Pseudo-código — veja dataframeit-skill para detalhes
from dataframeit import dataframeit
from pydantic import BaseModel, Field
from typing import Literal

class Classificacao(BaseModel):
    enfoque: Literal["econômico", "político", "jurídico", "social"]
    tom: Literal["positivo", "neutro", "negativo", "ambíguo"] = Field(...)

df_enriquecido = dataframeit(
    df,
    Classificacao,
    "Leia a matéria abaixo e classifique.\n\nTítulo: {titulo}\nResumo: {snippet}",
    text_column="snippet",
)
```

## Padrão recorrente: snapshot da coleta

Em todos os exemplos, vale adicionar `data_coleta`:

```python
df["data_coleta"] = pd.Timestamp.today().isoformat()
```

Sites mudam conteúdo e layout ao longo do tempo. Registrar quando a coleta aconteceu é essencial para reprodutibilidade em pesquisa.
