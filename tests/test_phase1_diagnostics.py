import tempfile
import unittest
from pathlib import Path

from scripts.phase1_diagnostics import (
    inspect_sitemap,
    local_reference_exists,
)


class Phase1DiagnosticsTests(unittest.TestCase):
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
