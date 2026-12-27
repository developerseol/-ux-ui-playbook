"""Run with python3 -m unittest discover -s tests."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]


class ProjectInstall(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "새 프로젝트"
        self.project.mkdir()

    def install(self, mode, *flags, ok=True):
        result = subprocess.run(
            [sys.executable, str(SOURCE / "install.py"), "--target", str(self.project),
             "--tool", mode, *flags], capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_modes(self):
        for mode, roots in [
            ("both", [".agents", ".claude"]), ("codex", [".agents"]),
            ("claude", [".claude"]), ("generic", ["docs/ux-playbook"])
        ]:
            with self.subTest(mode=mode):
                original = self.project
                self.project = original / mode
                self.project.mkdir()
                self.install(mode, "--check")
                self.assertFalse(list(self.project.iterdir()))
                self.install(mode)
                self.assertIn("Pending 0", self.install(mode, "--check"))
                self.assertIn("Added 0", self.install(mode))
                self.assertEqual(len(list(self.project.rglob("SKILL.md"))), len(roots) * 7)
                for root in roots:
                    skills = self.project / root / "skills"
                    self.assertEqual(len(list(skills.glob("*/SKILL.md"))), 7)
                    core = skills / "ux-playbook"
                    self.assertTrue((core / "decisions.md").is_file())
                    self.assertTrue((core / "field-tests.md").is_file())
                    self.assertEqual(len(list((core / "assets").glob("*.png"))), 4)
                self.assertTrue((self.project / "docs/ux-playbook/guide.html").is_file())
                self.project = original

    def test_existing_project(self):
        for path in ["AGENTS.md", "CLAUDE.md", ".claude/skills/ux-writing/SKILL.md"]:
            current = self.project / path
            current.parent.mkdir(parents=True, exist_ok=True)
            current.write_text("keep")
        self.install("both", ok=False)
        self.assertFalse((self.project / "docs").exists())
        self.assertFalse((self.project / ".agents").exists())
        self.assertEqual([p.read_text() for p in self.project.rglob("*.md")], ["keep"] * 3)

    def test_symlink(self):
        (self.project / ".agents").symlink_to(self.project.parent, target_is_directory=True)
        self.install("both", ok=False)
        self.assertFalse((self.project.parent / "skills").exists())
