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
                self.assertFalse((self.project / "docs/ux-playbook/guide.html").exists())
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

    def test_connect_clean_and_repeat(self):
        flags = ("--instructions", "--update-known")
        self.install("both", *flags, "--check")
        self.assertEqual(list(self.project.iterdir()), [])
        self.install("both", *flags)
        self.assertIn("Pending 0", self.install("both", *flags, "--check"))
        self.install("both", *flags)
        for file, base in [("AGENTS.md", ".agents"), ("CLAUDE.md", ".claude")]:
            content = (self.project / file).read_text()
            self.assertEqual(content.count("ux-playbook:begin"), 1)
            path = base + "/skills/ux-playbook/SKILL.md"
            self.assertIn(path, content)
            self.assertTrue((self.project / path).is_file())

    def test_preserve_instructions(self):
        for file in ["AGENTS.md", "CLAUDE.md"]:
            (self.project / file).write_bytes(b"# Local\r\nDo not change")
        self.install("both")
        self.assertEqual((self.project / "CLAUDE.md").read_bytes(), b"# Local\r\nDo not change")
        self.install("both", "--instructions")
        for file in ["AGENTS.md", "CLAUDE.md"]:
            content = (self.project / file).read_bytes()
            self.assertTrue(content.startswith(b"# Local\r\nDo not change\r\n\r\n<!--"))
        self.assertIn("Pending 0", self.install("both", "--instructions", "--check"))

    def test_alternates(self):
        (self.project / ".claude").mkdir()
        for name in ["AGENTS.override.md", ".claude/CLAUDE.md"]:
            (self.project / name).write_text("# Local")
        self.install("both", "--instructions")
        for name in ["AGENTS.override.md", ".claude/CLAUDE.md"]:
            self.assertIn("ux-playbook:begin", (self.project / name).read_text())
        self.assertFalse((self.project / "CLAUDE.md").exists())
        self.assertFalse((self.project / "AGENTS.md").exists())

    def test_claude_preserves_agents_fallback(self):
        (self.project / "AGENTS.md").write_text("# Rules")
        self.install("claude", "--instructions")
        self.assertTrue((self.project / "CLAUDE.md").read_text().startswith("@AGENTS.md"))
        self.assertEqual((self.project / "AGENTS.md").read_text(), "# Rules")

    def test_marker_conflict_before_copy(self):
        (self.project / "CLAUDE.md").write_text("<!-- ux-playbook:begin -->\ncustom")
        self.install("both", "--instructions", ok=False)
        self.assertEqual(len(list(self.project.iterdir())), 1)

    def test_local_edits_protected(self):
        self.install("codex", "--instructions")
        target = self.project / "docs/ux-playbook/PROMPTS.md"
        target.write_text("local")
        self.install("both", "--instructions", "--update-known", ok=False)
        self.assertFalse((self.project / ".claude").exists())
        self.assertEqual(target.read_text(), "local")

    def test_linked_instructions(self):
        (self.project / "AGENTS.md").symlink_to(self.project.parent / "absent.md")
        self.install("codex", "--instructions", ok=False)
        self.assertFalse((self.project / "docs").exists())

    def test_install_prompt_matches_template(self):
        prompt = (SOURCE / "PROMPTS.md").read_text()
        readme = (SOURCE / "README.md").read_text()
        self.assertEqual(prompt.split("~~~text")[1].split("~~~")[0],
                         readme.split("~~~text")[1].split("~~~")[0])
        for text in [prompt, readme]:
            self.assertIn("--instructions --update-known --check", text)
            self.assertIn((SOURCE / "instructions.md").read_text().replace("{skills}", ".agents/skills"), text)

    def test_select_one_or_generic(self):
        self.install("generic", "--instructions", ok=False)
        self.install("generic")
        self.assertFalse((self.project / "AGENTS.md").exists())
        self.install("codex", "--instructions")
        self.assertTrue((self.project / "AGENTS.md").exists())
        self.assertFalse((self.project / "CLAUDE.md").exists())
        self.install("both", "--instructions")
        self.assertIn("Pending 0", self.install("both", "--instructions", "--check"))

    def test_modified_instruction_block(self):
        self.install("codex", "--instructions")
        target = self.project / "AGENTS.md"
        target.write_text(target.read_text().replace("decisions.md", "custom.md"))
        self.install("both", "--instructions", ok=False)
        self.assertIn("custom.md", target.read_text())
        self.assertFalse((self.project / "CLAUDE.md").exists())

    def test_optional_guide(self):
        target = self.project / "docs/ux-playbook/guide.html"
        self.install("both", "--instructions")
        flags = ("--instructions", "--with-guide")
        self.assertIn("Pending 1", self.install("both", *flags, "--check"))
        self.assertFalse(target.exists())
        self.install("both", *flags)
        self.assertEqual(target.read_bytes(), (SOURCE / "guide.html").read_bytes())
        target.write_text("my notes")
        self.assertIn("Pending 0", self.install("both", "--instructions", "--check"))
        self.install("both", "--instructions", "--update-known")
        self.install("both", *flags, "--update-known", ok=False)
        self.assertEqual(target.read_text(), "my notes")

    def test_dry_run_and_preservation_of_ui_policy(self):
        files = [self.project / name for name in ["AGENTS.md", "CLAUDE.md"]]
        original = "## 프로젝트\n\n## UX/UI\n공통 Button만 사용한다.\n".encode()
        for path in files:
            path.write_bytes(original)
        self.install("both")
        flags = ("--instructions", "--update-known")
        preview = self.install("both", *flags, "--check")
        self.assertEqual(preview.count("PLAN APPEND"), 2)
        self.assertIn("Pending 2", preview)
        self.assertTrue(all(p.read_bytes() == original for p in files))
        self.install("both", *flags)
        for path in files:
            self.assertTrue(path.read_bytes().startswith(original))
            self.assertEqual(path.read_text().count("<!-- ux-playbook:begin -->"), 1)
        self.assertIn("Pending 0", self.install("both", *flags, "--check"))

    def test_empty_dry_run_counts_files(self):
        result = self.install("both", "--instructions", "--update-known", "--check")
        n = result.count("PLAN ADD")
        self.assertIn("Pending " + str(n), result)
        self.assertNotIn("guide.html", result)
        self.assertFalse(list(self.project.iterdir()))
