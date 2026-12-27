"""Testa a conferencia da skill raspe sem rede e sem o raspe instalado.

`ler_raspe` e trocada por um raspe de mentira. A conferencia contra o raspe de verdade
e o passo `--check` do workflow `colunas-raspe`.
"""

import colunas_raspe
import pytest

DOCUMENTO = """# Colunas devolvidas por `raspar()`

Texto de abertura que cita `raspe.folha()` sem tabela nenhuma.

## `raspe.ans()` e `raspe.anvisa()`

| Coluna | Tipo |
| --- | --- |
| `url` | texto |

## `raspe.cfm()`

| Coluna | Tipo |
| --- | --- |
| `ementa` | texto |
| `termo_busca` | texto |

Valores de `ementa`:

| Valor |
| --- |
| Outro |
"""

SKILL_MD = "`references/cfm.md`, `references/fontes.md` e `references/senado.md`\n"
CFM_MD = f"""```python
raspe.cfm().raspar(
    pesquisa: str | list[str] = "",  # um termo, uma lista = varios
    ano: int | None = None,
) -> pd.DataFrame
```

{colunas_raspe.INICIO}
{colunas_raspe.FIM}

`raspe.cfm(debug=False).raspar(pesquisa="a, b=c (d)", ano=max(1, int("2")))`

atalho = raspe.cfm(debug=False)
atalho.raspar(ano=2024)
"""
FONTES_MD = """## Nomes de coluna em dataframeit / analise

| Fonte | `text_column` |
|---|---|
| `cfm` | `ementa` (fallback: `termo_busca`) |

## Outra secao
"""
SENADO_MD = """| `raspe.senado_sessoes(debug=...)` | `debug` | `data_inicio: str \\| None = None` |

| Comando | Uma linha por | Filtros |
|---|---|---|
| `raspe.senado_sessoes()` | sessao | `data_inicio` (obrigatoria, como `"2024-01-01"`) |

`raspe.expand()` e utilitario, e nao fonte.
"""


@pytest.fixture
def fontes():
    tabelas = colunas_raspe.ler_tabelas(DOCUMENTO)
    return {
        "cfm": colunas_raspe.Fonte({"pesquisa", "ano"}, ["ementa", "termo_busca"], tabelas["cfm"]),
        "senado_sessoes": colunas_raspe.Fonte({"data_inicio"}),
    }


@pytest.fixture
def skill(tmp_path, monkeypatch, fontes):
    """Skill em dia com o raspe de mentira, menos a tabela da cfm.md, ainda por gerar."""
    (tmp_path / "references").mkdir()
    (tmp_path / "SKILL.md").write_text(SKILL_MD, encoding="utf-8")
    for nome, texto in (("cfm", CFM_MD), ("fontes", FONTES_MD), ("senado", SENADO_MD)):
        (tmp_path / "references" / f"{nome}.md").write_text(texto, encoding="utf-8")
    monkeypatch.setattr(colunas_raspe, "SKILL", tmp_path)
    monkeypatch.setattr(colunas_raspe, "ler_raspe", lambda: (fontes, {*fontes, "expand"}))
    return tmp_path


def trocar(skill, nome, de, para):
    """Troca um trecho de um arquivo da skill de teste, que precisa existir."""
    caminho = skill / nome
    texto = caminho.read_text(encoding="utf-8")
    assert de in texto
    caminho.write_text(texto.replace(de, para), encoding="utf-8")


def test_ler_tabelas_divide_a_secao_e_pega_so_a_primeira_tabela():
    tabelas = colunas_raspe.ler_tabelas(DOCUMENTO)
    assert list(tabelas) == ["ans", "anvisa", "cfm"]
    assert tabelas["ans"] == tabelas["anvisa"]
    assert tabelas["cfm"][-1] == "| `termo_busca` | texto |"


def test_check_acusa_a_tabela_velha_sem_gravar_e_o_script_a_grava(skill, capsys):
    assert colunas_raspe.main(["--check"]) == 1
    assert "cfm.md: tabela de colunas desatualizada" in capsys.readouterr().err
    assert (skill / "references/cfm.md").read_text(encoding="utf-8") == CFM_MD

    assert colunas_raspe.main([]) == 0
    assert "| `ementa` | texto |" in (skill / "references/cfm.md").read_text(encoding="utf-8")
    assert colunas_raspe.main(["--check"]) == 0


def test_tabela_nova_de_familia_citada_passa_com_aviso(skill, fontes, capsys):
    fontes["senado_sessoes_pauta"] = colunas_raspe.Fonte({"id_sessao"})
    assert colunas_raspe.main([]) == 0
    assert "raspe.senado_sessoes_pauta()" in capsys.readouterr().out


# `cfm_pareceres`: fonte de uma palavra so, como `cfm` ou `senado`, nao cobre a familia.
@pytest.mark.parametrize("nova", ["senado_vetos", "carf", "cfm_pareceres"])
def test_fonte_de_area_nova_reprova(skill, fontes, capsys, nova):
    fontes[nova] = colunas_raspe.Fonte(set())
    assert colunas_raspe.main([]) == 1
    assert f"nada na skill leva a `raspe.{nova}()`" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("nome", "de", "para", "erro"),
    [
        ("references/senado.md", "raspe.expand()", "raspe.sumiu()", "`raspe.sumiu()` nao existe"),
        ("references/senado.md", "`data_inicio`", "`inicio`", "`raspe.senado_sessoes()` nao aceita inicio"),
        ("references/senado.md", "`data_inicio: str", "`dia: str", "`raspe.senado_sessoes()` nao aceita dia"),
        ("references/cfm.md", "    ano: int", "    exercicio: int", "`raspe.cfm()` nao aceita exercicio"),
        ("references/cfm.md", 'ano=max(1, int("2"))', "uf=1", "`raspe.cfm()` nao aceita uf"),
        ("references/fontes.md", "`ementa`", "`resumo`", "text_column de 'cfm' cita `resumo`"),
        ("references/fontes.md", "| `cfm`", "| `crm`", "cita a fonte 'crm'"),
        ("references/fontes.md", "## Nomes de coluna", "## Colunas", "falta a tabela de text_column"),
        ("SKILL.md", "`references/senado.md`", "", "senado.md: a SKILL.md nao cita esta reference"),
        ("references/cfm.md", colunas_raspe.FIM, "", "os marcadores"),
        ("references/cfm.md", f"{colunas_raspe.INICIO}\n{colunas_raspe.FIM}", "", "os marcadores"),
        ("references/cfm.md", "atalho.raspar(ano", "atalho.raspar(exercicio", "`raspe.cfm()` nao aceita exercicio"),
        ("references/senado.md", "`raspe.expand()`", f"{colunas_raspe.INICIO}\n{colunas_raspe.FIM}", "nao tem colunas"),
    ],
)
def test_texto_que_diverge_do_raspe_reprova(skill, capsys, nome, de, para, erro):
    trocar(skill, nome, de, para)
    assert colunas_raspe.main([]) == 1
    erros = capsys.readouterr().err.splitlines()
    assert len(erros) == 1 and erro in erros[0]
