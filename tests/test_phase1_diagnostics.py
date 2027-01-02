import fnmatch
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.phase1_diagnostics import (
    PROTECTED_FILES,
    diagnose,
    inspect_sitemap,
    local_reference_exists,
)


def git(root, *args, check=True):
    result = subprocess.run(
        ["git", *args],
        cwd=root,
        check=False,
        capture_output=True,
        text=True,
    )
    if check and result.returncode:
        raise AssertionError(result.stderr)
    return result.stdout.strip()


def create_repo():
    temporary = tempfile.TemporaryDirectory()
    root = Path(temporary.name)
    git(root, "init", "-b", "main")
    git(root, "config", "user.name", "UPA-QRE test")
    git(root, "config", "user.email", "upa-qre-test@example.invalid")
    (root / "index.html").write_text(
        '<html lang="de"><head><title>Test</title></head><body>'
        '<a href="/style.css">CSS</a></body></html>',
        encoding="utf-8",
    )
    (root / "style.css").write_text("body { color: black; }", encoding="utf-8")
    (root / "en").mkdir()
    (root / "en" / "index.html").write_text("<html lang='en'></html>", encoding="utf-8")
    (root / "sitemap.xml").write_text(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        "<url><loc>https://unclp.github.io/</loc></url>"
        "<url><loc>https://unclp.github.io/en/</loc></url></urlset>",
        encoding="utf-8",
    )
    git(root, "add", ".")
    git(root, "commit", "-m", "baseline")
    return temporary, root, git(root, "rev-parse", "HEAD")


def commit_file(root, relative, content):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    git(root, "add", relative)
    git(root, "commit", "-m", f"change {relative}")
    return git(root, "rev-parse", "HEAD")


class Phase1DiagnosticsTests(unittest.TestCase):
    def test_root_relative_and_page_relative_local_references_resolve(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            html = root / "en" / "index.html"
            html.parent.mkdir()
            html.write_text("<html></html>", encoding="utf-8")
            (root / "style.css").write_text("", encoding="utf-8")
            (root / "en" / "local.css").write_text("", encoding="utf-8")
            self.assertTrue(local_reference_exists(root, html, "/style.css"))
            self.assertTrue(local_reference_exists(root, html, "../style.css"))
            self.assertTrue(local_reference_exists(root, html, "local.css"))

    def test_external_and_fragment_references_are_not_local_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            html = root / "index.html"
            html.write_text("<html></html>", encoding="utf-8")
            for reference in ("https://example.org/x", "#consulting", "mailto:test@example.org"):
                self.assertTrue(local_reference_exists(root, html, reference))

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

    def test_main_branch_with_explicit_base_passes(self):
        temporary, root, base = create_repo()
        with temporary:
            result = diagnose(root, base_sha=base, head_sha=base)
            self.assertEqual(result["execution_status"], "PASS")
            self.assertEqual(result["branch"], "main")

    def test_feature_branch_and_pr_base_head_context_pass(self):
        temporary, root, base = create_repo()
        with temporary:
            git(root, "switch", "-c", "feature/test")
            head = commit_file(root, "docs/change.md", "reviewed")
            result = diagnose(root, base_sha=base, head_sha=head)
            self.assertEqual(result["execution_status"], "PASS")
            self.assertEqual(result["checks"]["comparison_context"]["base_sha"], base)
            self.assertEqual(result["checks"]["comparison_context"]["head_sha"], head)

    def test_detached_head_is_supported(self):
        temporary, root, base = create_repo()
        with temporary:
            head = commit_file(root, "docs/change.md", "detached test")
            git(root, "checkout", "--detach", head)
            result = diagnose(root, base_sha=base, head_sha=head)
            self.assertEqual(result["execution_status"], "PASS")
            self.assertIsNone(result["branch"])

    def test_missing_history_is_blocked_not_reported_as_protected_change(self):
        temporary, root, _ = create_repo()
        with temporary:
            result = diagnose(root, base_sha="0" * 40)
            self.assertEqual(result["execution_status"], "BLOCKED")
            self.assertEqual(result["checks"]["protected_files"]["status"], "BLOCKED")
            self.assertEqual(result["checks"]["protected_files"]["changed"], [])

    def test_unrelated_histories_are_blocked(self):
        temporary, root, base = create_repo()
        with temporary:
            git(root, "checkout", "--orphan", "unrelated")
            git(root, "rm", "-r", "-f", ".")
            (root / "other.txt").write_text("separate history", encoding="utf-8")
            git(root, "add", "other.txt")
            git(root, "commit", "-m", "unrelated root")
            head = git(root, "rev-parse", "HEAD")
            result = diagnose(root, base_sha=base, head_sha=head)
            self.assertEqual(result["execution_status"], "BLOCKED")
            self.assertIn("no available merge-base", result["checks"]["comparison_context"]["error"])

    def test_irrelevant_file_change_does_not_conflict(self):
        temporary, root, base = create_repo()
        with temporary:
            head = commit_file(root, "docs/notes.md", "unrelated")
            result = diagnose(root, base_sha=base, head_sha=head)
            self.assertEqual(result["execution_status"], "PASS")
            self.assertEqual(result["checks"]["protected_files"]["changed"], [])

    def test_pr1_and_pr13_file_overlap_is_reported(self):
        work_orders = {
            "PR #1": ("index.html", "docs/SEO_GOVERNANCE_STANDARD.md"),
            "PR #13": (
                "index.html",
                "en/index.html",
                "fr/index.html",
                "nl/index.html",
                "traffic.js",
                ".github/workflows/upa-wta-001-browser.yml",
            ),
        }
        for name, files in work_orders.items():
            with self.subTest(work_order=name):
                temporary, root, base = create_repo()
                with temporary:
                    for relative in files:
                        commit_file(root, relative, f"change for {name}: {relative}")
                    head = git(root, "rev-parse", "HEAD")
                    result = diagnose(root, base_sha=base, head_sha=head)
                    self.assertEqual(result["execution_status"], "FAIL")
                    self.assertTrue(set(files).intersection(result["checks"]["protected_files"]["changed"]))

    def test_changed_protected_page_fails_closed(self):
        temporary, root, base = create_repo()
        with temporary:
            (root / "index.html").write_text("<html lang='de'>changed</html>", encoding="utf-8")
            result = diagnose(root, base_sha=base, head_sha=base)
            self.assertEqual(result["execution_status"], "FAIL")
            self.assertEqual(result["checks"]["protected_files"]["changed"], ["index.html"])

    def test_workflow_scope_excludes_pr1_and_pr13_but_includes_quality_changes(self):
        workflow = (Path(__file__).parents[1] / ".github" / "workflows" /
                    "upa-qre-001-quality.yml").read_text(encoding="utf-8")
        self.assertNotIn("\n  push:\n", workflow)
        block = workflow.split("  pull_request:", 1)[1].split("\njobs:", 1)[0]
        paths_block = block.split("    paths:", 1)[1]
        filters = [line.strip()[2:].strip("'\"") for line in paths_block.splitlines()
                   if line.strip().startswith("- ")]

        def selected(path):
            return any(fnmatch.fnmatchcase(path, pattern) for pattern in filters)

        self.assertTrue(selected("scripts/phase1_diagnostics.py"))
        self.assertTrue(selected("tests/test_phase1_diagnostics.py"))
        self.assertTrue(selected(".github/workflows/upa-qre-001-quality.yml"))
        self.assertFalse(selected("index.html"))
        self.assertFalse(selected("traffic.js"))
        self.assertFalse(selected(".github/workflows/upa-wta-001-browser.yml"))
        self.assertFalse(selected("docs/SEO_GOVERNANCE_STANDARD.md"))


if __name__ == "__main__":
    unittest.main()
