#!/usr/bin/env python3
"""Confere se os caminhos citados na juscraper-builder e na raspe-builder existem nas bibliotecas.

Uso: python scripts/caminhos_builders.py <clone do juscraper> <clone do raspe>

Lê a lista de arquivos do HEAD de cada clone (``git ls-tree``), sem precisar dos arquivos em disco:
basta ``git clone --depth 1 --filter=blob:none --no-checkout``. Confere só caminho entre crases, a
partir da raiz da biblioteca; o que tem marcador (``<xx>``) fica de fora.
"""

import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO = re.compile(r"`((?:src|tests|docs|scripts)/[^`\s<>{}*:]+|(?:CLAUDE|CONTRIBUTING)\.md)(?:::\w+)?`")


def citados(texto: str) -> set[str]:
    return {caminho.rstrip("/") for caminho in CAMINHO.findall(texto)}


def versionados(clone: str) -> set[str]:
    """Os arquivos e as pastas (``-t``) do HEAD do clone."""
    saida = subprocess.run(
        ["git", "-C", clone, "ls-tree", "-r", "-t", "--name-only", "HEAD"], check=True, capture_output=True, text=True
    ).stdout
    return set(saida.splitlines())


def faltando(plugin: Path, existentes: set[str]) -> list[str]:
    """``arquivo: caminho`` de cada caminho citado que não existe na biblioteca."""
    return [
        f"{md.relative_to(plugin)}: {caminho}"
        for md in sorted(plugin.rglob("*.md"))
        for caminho in sorted(citados(md.read_text(encoding="utf-8")) - existentes)
    ]


def main(juscraper: str, raspe: str) -> int:
    erros = [
        f"{plugin}/{erro}"
        for plugin, clone in (("juscraper-builder", juscraper), ("raspe-builder", raspe))
        for erro in faltando(RAIZ / "plugins" / plugin, versionados(clone))
    ]
    print("\n".join(["Caminhos que não existem mais na biblioteca:", *erros]) if erros else "Todos os caminhos existem.")
    return int(bool(erros))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
