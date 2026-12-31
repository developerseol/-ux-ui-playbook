import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Comparison(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name)
        sample = (ROOT / "examples/compare.md").read_text(encoding="utf-8")
        self.row = json.loads(sample.split("~~~json")[1].split("~~~")[0])[0]
        self.row["before"] = self.row["after"] = "sample.png"
        self.png = ROOT / "skills/ux-playbook/assets/mobile.png"
        (self.path / "sample.png").write_bytes(self.png.read_bytes())
        self.output = self.path / "out.html"

    def generate(self, ok=True):
        source = self.path / "cases.json"
        source.write_text(json.dumps([self.row]), encoding="utf-8")
        result = subprocess.run([sys.executable, str(ROOT / "examples/compare.py"), source,
                                 self.output], capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)

    def test_only_report_fields_embedded(self):
        self.row.update(notes={"internal": "private-marker"}, code="view.tsx 10")
        self.generate()
        page = self.output.read_text(encoding="utf-8")
        self.assertNotIn("private-marker", page)
        self.assertIn("view.tsx 10", page)
        self.output.unlink()
        self.row.update(before=None, after=None, capture=None)
        self.generate()
        self.assertNotIn("private-marker", self.output.read_text(encoding="utf-8"))

    def test_stale_and_html(self):
        self.row.update(title="</script><script>alert(1)", capture="older", status="통과")
        self.generate()
        html = self.output.read_text(encoding="utf-8")
        self.assertNotIn("</script><script>", html)
        self.assertIn('"status": "통과"', html)
        self.assertIn('"capture": "older"', html)
        self.assertEqual(html.count("data:image/png;base64,"), 1)
        self.generate(False)
        self.assertEqual(self.output.read_text(encoding="utf-8"), html)

    def test_external_file(self):
        self.row["before"] = str(self.png)
        self.generate(False)
        self.assertFalse(self.output.exists())

    def test_missing_capture(self):
        del self.row["after"]
        self.generate(False)

    def test_untested_without_images(self):
        self.row["status"] = "미실행"
        del self.row["before"], self.row["after"]
        self.generate()
