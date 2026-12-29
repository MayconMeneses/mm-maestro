import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENTS = sorted((ROOT / "agents").glob("*.md"))
READ_ONLY = {"mm-arquiteto", "mm-revisor", "mm-guardiao-dados", "mm-var", "mm-desempenho", "mm-ia", "mm-incidentes",
             "mm-analista-de-requisitos", "mm-modelador-de-ameacas", "mm-acessibilidade", "mm-aceite",
             "mm-pesquisador", "mm-advogado-do-diabo"}


def frontmatter(path):
    block = path.read_text(encoding="utf-8").split("---")[1]
    return dict(line.split(": ", 1) for line in block.strip().splitlines())


class Team(unittest.TestCase):
    def test_frontmatter_is_valid_yaml(self):
        for path in AGENTS:
            for line in path.read_text(encoding="utf-8").split("---")[1].strip().splitlines():
                value = line.split(": ", 1)[1]
                self.assertTrue(value.startswith('"') or ": " not in value, "%s: %s" % (path.stem, line))

    def test_size_and_names(self):
        self.assertEqual(len(AGENTS), 27)
        for path in AGENTS:
            meta = frontmatter(path)
            self.assertEqual(meta["name"], path.stem)
            self.assertTrue(meta["description"])
            self.assertNotIn("Agent", meta["tools"])
            self.assertTrue(meta["maxTurns"].isdigit())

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
            (claude / "skills" / "mm-sentinela" / "references").mkdir()
            (claude / "skills" / "mm-sentinela" / "references" / "11-como-atacam.md").write_text("x")
            (claude / "agents" / "mm-seguranca.md").write_text("x")
            result = subprocess.run([sys.executable, str(ROOT / "install.py"), project], capture_output=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(len(list((claude / "agents").glob("mm-*.md"))), 28)
            self.assertTrue((claude / "skills" / "mm-maestro" / "scripts" / "antitrapaca.py").is_file())


class AntiCheat(unittest.TestCase):
    def test_reports_weakened_tests(self):
        script = str(ROOT / "scripts" / "antitrapaca.py")
        with tempfile.TemporaryDirectory() as repo:
            def git(*args):
                return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=repo,
                                      check=True, capture_output=True, text=True).stdout.strip()

            def run(base):
                return subprocess.run([sys.executable, script, base], cwd=repo, capture_output=True)

            git("init", "-q")
            tests = Path(repo, "tests")
            tests.mkdir()
            (tests / "test_a.py").write_text("assert 1\nassert 2\n")
            (tests / "test_b.py").write_text("assert 1\n")
            git("add", ".")
            git("commit", "-qm", "base")
            base = git("rev-parse", "HEAD")
            self.assertEqual(run(base).returncode, 0)
            (tests / "test_a.py").write_text("assert 1\n")
            (tests / "test_b.py").unlink()
            Path(repo, "ci.sh").write_text("npm test || true\n")
            result = run(base)
            self.assertEqual(result.returncode, 1)
            for name in (b"test_a.py", b"test_b.py", b"ci.sh"):
                self.assertIn(name, result.stdout)
            self.assertEqual(run("nao-existe").returncode, 2)


if __name__ == "__main__":
    unittest.main()
