import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENTS = sorted((ROOT / "agents").glob("*.md"))
READ_ONLY = {"mm-arquiteto", "mm-revisor", "mm-guardiao-dados", "mm-var", "mm-desempenho", "mm-ia", "mm-incidentes"}


def frontmatter(path):
    block = path.read_text(encoding="utf-8").split("---")[1]
    return dict(line.split(": ", 1) for line in block.strip().splitlines())


class Team(unittest.TestCase):
    def test_size_and_names(self):
        self.assertEqual(len(AGENTS), 19)
        for path in AGENTS:
            meta = frontmatter(path)
            self.assertEqual(meta["name"], path.stem)
            self.assertTrue(meta["description"])
            self.assertNotIn("Agent", meta["tools"])

    def test_reviewers_cannot_edit(self):
        for path in AGENTS:
            if path.stem in READ_ONLY:
                tools = frontmatter(path)["tools"]
                self.assertNotIn("Edit", tools, path.stem)
                self.assertNotIn("Write", tools, path.stem)

    def test_every_mentioned_agent_exists(self):
        known = {p.stem for p in AGENTS} | {"mm-seguranca", "mm-sentinela", "mm-maestro"}
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"\bmm-[a-z]+(?:-[a-z]+)*", text)) - known, set())

    def test_refuses_without_sentinela(self):
        with tempfile.TemporaryDirectory() as project:
            result = subprocess.run([sys.executable, str(ROOT / "install.py"), project], capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(Path(project, ".claude").exists())

    def test_installs_after_sentinela(self):
        with tempfile.TemporaryDirectory() as project:
            claude = Path(project, ".claude")
            (claude / "skills" / "mm-sentinela").mkdir(parents=True)
            (claude / "skills" / "mm-sentinela" / "SKILL.md").write_text("x")
            (claude / "agents").mkdir()
            (claude / "agents" / "mm-seguranca.md").write_text("x")
            result = subprocess.run([sys.executable, str(ROOT / "install.py"), project], capture_output=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(len(list((claude / "agents").glob("mm-*.md"))), 20)


if __name__ == "__main__":
    unittest.main()
