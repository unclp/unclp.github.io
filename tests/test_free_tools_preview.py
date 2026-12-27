"""Release guard for the unreleased Free Tools preview. Update only via approved release CR."""
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "free-tools/index.html"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        self.tags.append((tag, values))
        if "id" in values:
            self.ids.append(values["id"])


class FreeToolsPreview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding="utf-8")
        cls.parser = PageParser()
        cls.parser.feed(cls.html)

    def test_release_gate(self):
        robots = [a.get("content", "") for t, a in self.parser.tags if t == "meta" and a.get("name") == "robots"]
        self.assertEqual(robots, ["noindex,nofollow"])
        self.assertIn("Download noch nicht verfügbar", self.html)
        for tag, attrs in self.parser.tags:
            self.assertNotIn("download", attrs)
            if tag == "a":
                target = attrs.get("href", "")
                self.assertNotIn("/releases/download/", target)
                self.assertNotRegex(target.lower(), r"\.(xlsm|xlsx|zip|exe)(?:[?#]|$)")
        self.assertNotIn("free-tools/", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))

    def test_privacy_and_csp(self):
        csp = [a["content"] for t, a in self.parser.tags if t == "meta" and a.get("http-equiv") == "Content-Security-Policy"]
        self.assertEqual(len(csp), 1)
        self.assertIn("connect-src 'none'", csp[0])
        self.assertIn("form-action 'none'", csp[0])
        for tag, attrs in self.parser.tags:
            self.assertNotIn(tag, ("form", "iframe", "object", "embed"))
            self.assertFalse(any(k.startswith("on") for k in attrs))
            if tag in ("script", "link", "img"):
                if tag == "link" and attrs.get("rel") == "canonical":
                    continue
                target = attrs.get("src", attrs.get("href", ""))
                self.assertNotIn(urlparse(target).scheme, ("https", "http"))
        theme = (PAGE.parent / "theme.js").read_text(encoding="utf-8")
        self.assertNotRegex(theme, r"localStorage\.(setItem|removeItem)|fetch\(|sendBeacon\(")

    def test_structure_and_local_links(self):
        self.assertEqual(sum(t == "h1" for t, _ in self.parser.tags), 1)
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))
        self.assertTrue(any(t == "html" and a.get("lang") == "de" for t, a in self.parser.tags))
        for tag, attrs in self.parser.tags:
            if tag not in ("a", "link", "script", "img"):
                continue
            url = attrs.get("href", attrs.get("src", ""))
            parsed = urlparse(url)
            if parsed.scheme or not parsed.path:
                continue
            dest = (PAGE.parent / parsed.path).resolve()
            self.assertTrue(dest.is_relative_to(ROOT))
            self.assertTrue(dest.exists(), url)


if __name__ == "__main__":
    unittest.main()
