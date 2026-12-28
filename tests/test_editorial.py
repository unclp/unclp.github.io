import unittest
from test_phase1_diagnostics import create_repo, git
from scripts.editorial import ANCHOR, PAGES, PDF, compare_page
from scripts.phase1_diagnostics import diagnose
from scripts.quality_validator import validate

PROFILE = ('<details id="profil-3"><summary><strong>Profile</strong></summary>'
           '<div class="answer"><p>Old</p></div></details>')
BASE = '<html lang="de"><head><title>Test</title></head><body>' + PROFILE + '\n' + ANCHOR + '</details></body></html>'


def add_statement(path):
    link = ("" if path == "index.html" else "../") + PDF
    block = ('<details id="statement-of-purpose"><summary><strong>Heading</strong></summary>'
             '<div class="answer">' + '<p>Copy</p>' * 4 +
             f'<p><a hreflang="de" type="application/pdf" href="{link}">PDF</a></p></div></details>\n')
    return BASE.replace(ANCHOR, block + ANCHOR)


class EditorialTests(unittest.TestCase):
    def setUp(self):
        tmp, self.root, _ = create_repo()
        self.addCleanup(tmp.cleanup)
        for path in PAGES:
            self.write(path, BASE)
        self.base = self.commit()

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(content, encoding="utf-8")

    def commit(self):
        git(self.root, "add", ".")
        git(self.root, "commit", "-m", "fixture")
        return git(self.root, "rev-parse", "HEAD")

    def check(self, expected):
        for run in (diagnose, validate):
            report = run(self.root, base_sha=self.base, head_sha="HEAD")
            self.assertEqual(report["editorial_pages"], sorted(expected))
            if run is validate:
                conflict = any(f["id"] == "CONFLICT-001" for f in report["findings"])
            else:
                conflict = bool(report["checks"]["protected_files"]["changed"])
            self.assertEqual(conflict, not bool(expected))

    def test_profile_copy(self):
        self.write("index.html", BASE.replace("Old", "Überarbeitet"))
        self.check(["index.html"])

    def test_statement_with_all_locales_and_pdf(self):
        for path in PAGES:
            self.write(path, add_statement(path))
        self.check([])
        self.write(PDF, "%PDF-1.7\n%%EOF")
        self.commit()
        self.check(PAGES)
        self.write(PDF, "%PDF-1.7")
        self.check([])

    def test_partial_translation(self):
        self.write(PDF, "%PDF-1.7\n%%EOF")
        self.write("index.html", add_statement("index.html"))
        self.check([])

    def test_mixed_change(self):
        self.write("index.html", BASE.replace("Old", "New"))
        self.write("app.js", "// unrelated")
        self.check([])

    def test_attributes_metadata_and_structure_remain_protected(self):
        original = add_statement("index.html")
        for a, b in (("Test", "SEO"), ("Copy", "<script>1</script>"),
                     ("Old", "<img>"), ("<p>", '<p hidden>'),
                     (PDF, "other.pdf"), (ANCHOR, ANCHOR * 2),
                     ('id="profil-3"', 'id="other"')):
            with self.subTest(a=a):
                self.assertIsNone(compare_page("index.html", original, original.replace(a, b)))

    def test_copy_after_insertion(self):
        for path in PAGES:
            doc = add_statement(path)
            self.assertEqual(compare_page(path, doc, doc.replace("Copy", "New")), "copy")
