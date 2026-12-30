"""Confere a skill raspe contra o pacote raspe e copia para ela as tabelas de colunas.

Uso, na raiz deste repositorio, com um checkout do raspe em ``../raspe``::

    uv run --no-project --with-editable ../raspe python scripts/colunas_raspe.py           # reescreve as tabelas
    uv run --no-project --with-editable ../raspe python scripts/colunas_raspe.py --check   # so confere

O script importa o raspe instalado, sem fazer pedido a portal nenhum, e sai com 1 se:

- o raspe tem coleta que a skill nao deixa achar. Basta citar ``<orgao>.<metodo>()``; a tabela nova de uma
  familia ja citada (``senado.sessoes_x()``, com ``senado.sessoes()`` na skill) passa, porque a
  ``references/dados-abertos.md`` ensina a listar as coletas no pacote. Sai so um aviso;
- a skill cita orgao, coleta, parametro (na chamada ou na ultima coluna das tabelas de comandos) ou coluna de
  ``text_column`` que nao existe no raspe, ou chama ``raspe.<nome>()`` que o pacote nao exporta;
- uma reference nao e citada na ``SKILL.md``;
- a reference de uma coleta com schema de saida nao tem a tabela de colunas, ou a tem desatualizada. A coleta
  e a do titulo do arquivo (``# camara.legislacao()``). As references de area nao tem tabela: apontam para o
  que o pacote expoe.

O workflow ``.github/workflows/colunas-raspe.yml`` roda o ``--check`` contra a ``main`` do raspe em todo PR
que toca a skill e uma vez por semana.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from itertools import dropwhile, takewhile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SKILL = RAIZ / "plugins" / "raspe" / "skills" / "raspe"

INICIO = (
    "<!-- colunas-raspe:tabela:inicio (gerado por scripts/colunas_raspe.py do docs/colunas.md do raspe;"
    " nao editar a mao) -->"
)
FIM = "<!-- colunas-raspe:tabela:fim -->"
TITULO_TEXT_COLUMN = "## Nomes de coluna em dataframeit"

_EXPORTADA = re.compile(r"\braspe\.(\w+)\(")
_OBJETO = re.compile(r"\braspe\.scraper\(\s*[\"'](\w+)[\"'](?:[^()]|\([^()]*\))*\)")
_VARIAVEL = re.compile(r"^(\w+) = raspe\.scraper\(\s*[\"'](\w+)[\"']", re.MULTILINE)
# `orgao.metodo` seguido de parentese, de crase ou de `.raspador`; ficam de fora caminho, endereco e atributo interno.
_COLETA = re.compile(r"(?<![\w./])(\w+)\.([a-z]\w*)(?=\(|`|\.raspador\b)")
_TITULO = re.compile(r"^# (\w+\.\w+)\(\)$", re.MULTILINE)
_SECAO = re.compile(r"`(\w+\.\w+)\(\)`")
# Na conferencia dos parametros, a chamada de uma coleta vai como `<orgao.metodo>(...)`.
_CHAMADA = re.compile(r"<(\w+\.\w+)>(\([^()]*\))")
_TEXTO = re.compile(r"\"[^\"\n]*\"|'[^'\n]*'")
_COMENTARIO = re.compile(r"#[^\n]*")
_AGRUPADO = re.compile(r"(?<!>)\([^()]*\)|\[[^][()]*\]|\{[^{}()]*\}")
_PARAMETRO = re.compile(r"[(,]\s*(\w+)\s*[=:]")
# Linha de tabela cuja primeira celula e o comando e a ultima, os parametros: `nome` ou `nome: tipo = padrao`.
_LINHA_DE_COMANDO = re.compile(r"^\| `(\w+\.\w+)\([^)]*\)` \|.*(?<!\\)\|((?:\\\||[^|\n])*)\|$", re.MULTILINE)
_PARAMETRO_NA_TABELA = re.compile(r"`(\w+)(?::[^`]*)?`")


@dataclass
class Fonte:
    """O que o raspe expoe de uma coleta; sem ``colunas`` nem ``tabela`` na que nao tem schema de saida."""

    parametros: set[str]
    colunas: list[str] = field(default_factory=list)
    tabela: list[str] = field(default_factory=list)


def _primeira_tabela(texto: str) -> list[str]:
    """Linhas da primeira tabela Markdown de ``texto`` (lista vazia se nao houver)."""
    linhas = dropwhile(lambda linha: not linha.startswith("|"), texto.splitlines())
    return list(takewhile(lambda linha: linha.startswith("|"), linhas))


def ler_tabelas(documento: str) -> dict[str, list[str]]:
    """Tabela de cada coleta do documento de colunas do raspe; a secao de duas coletas vale para as duas."""
    tabelas = {}
    for secao in re.split(r"^## ", documento, flags=re.MULTILINE)[1:]:
        titulo, _, corpo = secao.partition("\n")
        tabelas.update(dict.fromkeys(_SECAO.findall(titulo), _primeira_tabela(corpo)))
    return tabelas


def ler_raspe() -> tuple[dict[str, Fonte], set[str]]:
    """As coletas do raspe instalado, como `camara.votos`, e os nomes publicos do pacote."""
    import raspe
    from raspe.schemas import documentacao

    tabelas = ler_tabelas(documentacao.gerar_documento_colunas())
    fontes = {
        nome: Fonte(
            parametros=set(classe.schema_entrada.model_fields),
            colunas=classe.schema_saida.colunas() if classe.schema_saida else [],
            tabela=tabelas.get(nome, []),
        )
        for classe, nomes in documentacao.metodos_por_raspador().items()
        for nome in nomes
    }
    return fontes, set(raspe.__all__)


def pelo_orgao(texto: str) -> str:
    """Poe o nome do orgao no lugar de ``raspe.scraper("<orgao>", ...)`` e da variavel que o guarda no texto."""
    for variavel, orgao in _VARIAVEL.findall(texto):
        texto = re.sub(rf"(?<![\w./]){variavel}(?=\.\w+\()", orgao, texto)
    return _OBJETO.sub(r"\1", texto)


def parametros_citados(texto: str, orgaos: set[str]) -> list[tuple[str, set[str]]]:
    """Coleta e parametros de cada ``<orgao>.<metodo>(...)`` e de cada linha das tabelas de comandos.

    O texto ja passou por :func:`pelo_orgao`.
    """
    citados = [
        (fonte, set(_PARAMETRO_NA_TABELA.findall(celula))) for fonte, celula in _LINHA_DE_COMANDO.findall(texto)
    ]
    texto = _COMENTARIO.sub("", _TEXTO.sub("0", texto))
    texto = _COLETA.sub(lambda m: f"<{m[0]}>" if m[1] in orgaos else m[0], texto)
    # Esvazia, de dentro para fora, o que esta entre parenteses, colchetes e chaves, menos os argumentos das coletas.
    trocas = 1
    while trocas:
        texto, trocas = _AGRUPADO.subn("", texto)
    return citados + [(coleta, set(_PARAMETRO.findall(argumentos))) for coleta, argumentos in _CHAMADA.findall(texto)]


def _se_acha(fonte: str, citadas: set[str]) -> bool:
    """Diz se a skill leva a coleta: citada, ou de uma familia (``orgao.assunto``) citada."""
    return fonte in citadas or any(fonte.startswith(f"{citada}_") for citada in citadas)


def conferir_citacoes(fontes: dict[str, Fonte], publicos: set[str]) -> list[str]:
    """Erros de cobertura e de nome inexistente nos textos da skill."""
    textos = {caminho.relative_to(SKILL): caminho.read_text(encoding="utf-8") for caminho in SKILL.rglob("*.md")}
    entrada = textos[Path("SKILL.md")]
    orgaos = {fonte.split(".")[0] for fonte in fontes}
    erros, citadas = [], set()
    for caminho, texto in sorted(textos.items()):
        if caminho.name != "SKILL.md" and caminho.as_posix() not in entrada:
            erros.append(f"{caminho}: a SKILL.md nao cita esta reference")
        exportadas = set(_EXPORTADA.findall(texto))
        erros += [f"{caminho}: `raspe.{nome}()` nao existe no raspe" for nome in sorted(exportadas - publicos)]
        pedidos = set(_OBJETO.findall(texto))
        erros += [f"{caminho}: o raspe nao tem o orgao {nome!r}" for nome in sorted(pedidos - orgaos)]
        texto = pelo_orgao(texto)
        nomes = {
            f"{orgao}.{metodo}"
            for orgao, metodo in _COLETA.findall(texto)
            if orgao in orgaos and metodo != "coletas"  # o metodo que lista as coletas
        }
        citadas |= nomes
        erros += [f"{caminho}: `{nome}()` nao existe no raspe" for nome in sorted(nomes - set(fontes))]
        for fonte, parametros in parametros_citados(texto, orgaos):
            if fonte in fontes and (fora := sorted(parametros - fontes[fonte].parametros)):
                erros.append(f"{caminho}: `{fonte}()` nao aceita {', '.join(fora)}")
    for fonte in sorted(fontes.keys() - citadas):
        if _se_acha(fonte, citadas):
            print(f"aviso: a skill cita a familia de `{fonte}()`, mas nao a propria tabela")
    erros += [
        f"nada na skill leva a `{fonte}()`: cite-a na reference da area (veja a raspe-skill-sync.md da "
        "raspe-builder)"
        for fonte in sorted(fontes)
        if not _se_acha(fonte, citadas)
    ]
    return erros


def conferir_text_column(fontes: dict[str, Fonte]) -> list[str]:
    """Erros da tabela de ``text_column`` da ``fontes.md``: coleta ou coluna que nao existe."""
    _, _, secao = (SKILL / "references" / "fontes.md").read_text(encoding="utf-8").partition(TITULO_TEXT_COLUMN)
    tabela = _primeira_tabela(secao.split("\n## ")[0])
    if not tabela:
        return [f"references/fontes.md: falta a tabela de text_column (secao {TITULO_TEXT_COLUMN!r})"]
    erros = []
    for linha in tabela[2:]:
        fonte, *colunas = re.findall(r"`([\w.]+)`", linha)
        if fonte not in fontes:
            erros.append(f"references/fontes.md: text_column cita a coleta {fonte!r}, que nao existe no raspe")
            continue
        erros += [
            f"references/fontes.md: text_column de {fonte!r} cita `{coluna}`, que nao e coluna dela"
            for coluna in colunas
            if coluna not in fontes[fonte].colunas
        ]
    return erros


def atualizar_tabelas(fontes: dict[str, Fonte], gravar: bool) -> list[str]:
    """Poe a tabela entre os marcadores da reference de cada coleta, ou so aponta a diferenca."""
    erros = []
    for caminho in sorted((SKILL / "references").glob("*.md")):
        texto = caminho.read_text(encoding="utf-8")
        titulo = _TITULO.match(texto)
        fonte = fontes.get(titulo[1]) if titulo else None
        if "colunas-raspe:" not in texto and not (fonte and fonte.tabela):
            continue
        nome = caminho.relative_to(SKILL)
        if texto.count(INICIO) != 1 or texto.count(FIM) != 1:
            erros.append(f"{nome}: os marcadores da tabela de colunas devem aparecer uma vez cada")
            continue
        if fonte is None or not fonte.tabela:
            erros.append(f"{nome}: tem tabela de colunas, mas o titulo nao e o de uma coleta com colunas no raspe")
            continue
        antes, resto = texto.split(INICIO)
        novo = antes + "\n".join([INICIO, "", *fonte.tabela, "", FIM]) + resto.split(FIM)[1]
        if novo != texto and gravar:
            caminho.write_text(novo, encoding="utf-8")
        elif novo != texto:
            erros.append(f"{nome}: tabela de colunas desatualizada; rode o script sem --check")
    return erros


def main(argumentos: list[str] | None = None) -> int:
    """Atualiza as tabelas (ou so as confere, com ``--check``) e confere o texto escrito a mao."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="nao grava; sai com 1 se algo divergir")
    opcoes = parser.parse_args(argumentos)
    fontes, publicos = ler_raspe()
    erros = atualizar_tabelas(fontes, gravar=not opcoes.check)
    erros += conferir_citacoes(fontes, publicos) + conferir_text_column(fontes)
    if erros:
        sys.stderr.write("\n".join(erros) + "\n")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
