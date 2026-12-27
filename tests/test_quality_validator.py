import tempfile
import unittest
from pathlib import Path

from scripts.quality_validator import validate, validate_html, validate_static


class QualityValidatorTests(unittest.TestCase):
    def test_required_html_checks_do_not_modify_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative in ("index.html", "en/index.html", "fr/index.html", "nl/index.html",
                             "ki-expedition.html", "wissenskontrolle.html"):
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('<html lang="en"><head><title>Test</title></head><body><img src="x.png" alt="X"></body></html>',
                                encoding="utf-8")
            (root / "style.css").write_text("@media (prefers-reduced-motion: reduce) {}", encoding="utf-8")
            (root / "winter.css").write_text("", encoding="utf-8")
            findings = validate_html(root)
            self.assertFalse(any(item["id"].startswith("HTML-") for item in findings))

    def test_external_script_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative in ("index.html", "en/index.html", "fr/index.html", "nl/index.html",
                             "ki-expedition.html", "wissenskontrolle.html"):
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('<html lang="en"><head><title>Test</title><script src="https://example.org/x.js"></script></head><body></body></html>',
                                encoding="utf-8")
            findings = validate_html(root)
            self.assertTrue(any(item["id"] == "PRIV-001" for item in findings))

    def test_tracking_signature_is_reported_without_network_request(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "app.js").write_text("const gtag = true;", encoding="utf-8")
            findings = validate_static(root)
            self.assertTrue(any(item["id"] == "PRIV-002" for item in findings))

    def test_documented_synthetic_tracking_marker_is_not_treated_as_live_code(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs" / "test-report.md").write_text(
                "Synthetic fixture: gtag should be detected in JavaScript only.",
                encoding="utf-8",
            )
            findings = validate_static(root)
            self.assertFalse(any(item["id"] == "PRIV-002" for item in findings))

    def test_missing_git_baseline_is_blocked_explicitly(self):
        with tempfile.TemporaryDirectory() as directory:
            report = validate(Path(directory), base_sha="0" * 40)
            self.assertEqual(report["execution_status"], "BLOCKED")
            baseline = next(item for item in report["findings"] if item["id"] == "REPO-BASE-001")
            self.assertEqual(baseline["status"], "BLOCKED")


if __name__ == "__main__":
    unittest.main()
