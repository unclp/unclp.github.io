import tempfile
import subprocess
import unittest
from pathlib import Path

from scripts.phase1_diagnostics import (
    inspect_sitemap,
    local_reference_exists,
    resolve_git_context,
)


class Phase1DiagnosticsTests(unittest.TestCase):
    def test_explicit_base_and_head_resolve_detached_checkout(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=root, check=True)
            (root / "base.txt").write_text("base", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, check=True,
                                  capture_output=True, text=True).stdout.strip()
            (root / "head.txt").write_text("head", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "head"], cwd=root, check=True)
            head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, check=True,
                                  capture_output=True, text=True).stdout.strip()
            context = resolve_git_context(root, base, head)
            self.assertEqual(context["status"], "PASS")
            self.assertEqual(context["base_sha"], base)
            self.assertEqual(context["head_sha"], head)
            self.assertIn("head.txt", context["changed_files"])

    def test_local_reference_resolves_from_language_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            html = root / "en" / "index.html"
            html.parent.mkdir()
            html.write_text("<html></html>", encoding="utf-8")
            (root / "style.css").write_text("", encoding="utf-8")
            self.assertTrue(local_reference_exists(root, html, "../style.css"))

    def test_external_and_fragment_references_are_not_local_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            html = root / "index.html"
            html.write_text("<html></html>", encoding="utf-8")
            self.assertTrue(local_reference_exists(root, html, "https://example.org/x"))
            self.assertTrue(local_reference_exists(root, html, "#consulting"))
            self.assertTrue(local_reference_exists(root, html, "mailto:test@example.org"))

    def test_sitemap_accepts_existing_language_and_learning_targets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "en").mkdir()
            (root / "en" / "index.html").write_text("", encoding="utf-8")
            (root / "wissenskontrolle.html").write_text("", encoding="utf-8")
            (root / "sitemap.xml").write_text(
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                "<url><loc>https://unclp.github.io/en/</loc></url>"
                "<url><loc>https://unclp.github.io/wissenskontrolle.html</loc></url>"
                "</urlset>",
                encoding="utf-8",
            )
            self.assertEqual(inspect_sitemap(root), [])


if __name__ == "__main__":
    unittest.main()
