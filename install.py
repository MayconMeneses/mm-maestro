#!/usr/bin/env python3
"""Instala a mm-maestro em um projeto que já tem a mm-sentinela.

Uso:  python install.py "C:/caminho/do/projeto"
"""
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent


def main(argv):
    if len(argv) != 2 or not Path(argv[1]).is_dir():
        print('Uso: python install.py "caminho/do/projeto"')
        return 2
    claude = Path(argv[1]).resolve() / ".claude"
    needed = [claude / "skills" / "mm-sentinela" / "SKILL.md", claude / "agents" / "mm-seguranca.md"]
    needed.append(claude / "skills" / "mm-sentinela" / "references" / "11-como-atacam.md")
    if not all(path.is_file() for path in needed):
        print("Instale (ou atualize) a mm-sentinela primeiro. Nada foi alterado.")
        return 1
    skill = claude / "skills" / "mm-maestro"
    skill.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SOURCE / "SKILL.md", skill / "SKILL.md")
    for folder in ("references", "templates", "scripts"):
        shutil.copytree(SOURCE / folder, skill / folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(SOURCE / "agents", claude / "agents", dirs_exist_ok=True)
    print("mm-maestro instalada. Feche e abra o Claude Code e use: /mm-maestro seu pedido")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
