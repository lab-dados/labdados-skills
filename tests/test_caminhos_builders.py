from pathlib import Path

import pytest
from caminhos_builders import citados, com_pastas, faltando

RAIZ = Path(__file__).resolve().parents[1]


def test_citados_le_caminho_entre_crases_e_pula_marcador():
    texto = "`src/a/b.py`, `tests/x/`, `<RASPE_REPO>/docs/c.md`, `CLAUDE.md`, `src/d.py::funcao`, `tests/<xx>/a.py`, src/solto.py, `a/b.py`"
    assert citados(texto) == {"src/a/b.py", "tests/x", "docs/c.md", "CLAUDE.md", "src/d.py"}


def test_faltando_aponta_arquivo_e_caminho(tmp_path):
    (tmp_path / "SKILL.md").write_text("`src/a/b.py` `src/a/` `src/a/sumiu.py`", encoding="utf-8")
    assert faltando(tmp_path, com_pastas(["src/a/b.py"])) == ["SKILL.md: src/a/sumiu.py"]


@pytest.mark.parametrize("plugin", ["juscraper-builder", "raspe-builder"])
def test_as_skills_citam_caminhos(plugin):
    """Sem caminho reconhecido, a conferência do workflow passaria sem conferir nada."""
    assert any(citados(md.read_text(encoding="utf-8")) for md in (RAIZ / "plugins" / plugin).rglob("SKILL.md"))
