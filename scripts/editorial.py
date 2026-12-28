"""Recognize narrow, reviewable copy changes. Never grant release authority."""
import re
import subprocess
from pathlib import Path

PAGES = ("index.html", "en/index.html", "fr/index.html", "nl/index.html")
PDF = "publikationen/statement-of-purpose-de.pdf"
ANCHOR = '<details id="portfolio">'
TEXT = r"[^<>\x00-\x1f]+"
PROFILE = re.compile(
    r'<details id="profil-3"><summary><strong>' + TEXT +
    r'</strong></summary><div class="answer">(?:<p>' + TEXT + r'</p>)+</div></details>'
)


def statement(path):
    link = ("" if path == "index.html" else "../") + PDF
    return re.compile(
        r'<details id="statement-of-purpose"><summary><strong>' + TEXT +
        r'</strong></summary><div class="answer">(?:<p>' + TEXT + r'</p>){4}'
        r'<p><a hreflang="de" type="application/pdf" href="' + re.escape(link) +
        r'">' + TEXT + r'</a></p></div></details>\n'
    )


def compare_page(path, before, after):
    """Match complete blocks, never normalize or reserialize the rest of the page."""
    pattern = statement(path)
    inserting = 'id="statement-of-purpose"' not in before
    for old, doc in ((True, before), (False, after)):
        if doc.count(ANCHOR) != 1 or doc.count('id="profil-3"') != 1:
            return None
        if not PROFILE.search(doc):
            return None
        if inserting and (old or 'id="statement-of-purpose"' not in doc):
            continue
        match = pattern.search(doc)
        if doc.count('id="statement-of-purpose"') != 1 or not match:
            return None
        if not doc.startswith(ANCHOR, match.end()):
            return None
    if inserting and 'id="statement-of-purpose"' in after:
        if pattern.sub("", after) == before:
            return "insert-statement"

    def skeleton(doc):
        def mask(block):
            return re.sub(r"(?<=>)[^<>]+(?=<)", "#", block.group())
        return PROFILE.sub(mask, pattern.sub(mask, doc))

    if skeleton(before) == skeleton(after) and before != after:
        return "copy"
    return None


def editorial_pages(root, context):
    """Only isolated content PRs qualify. Unknown Git states stay protected."""
    changed = set(context["changed_files"])
    pages = changed.intersection(PAGES)
    if (context["status"] != "PASS" or not pages or
            changed - pages - {PDF} or not context.get("merge_base")):
        return []
    base = context["merge_base"]
    kinds = set()
    try:
        for path in sorted(changed):
            file = Path(root) / path
            if (not file.is_file() or file.is_symlink() or file.parent.is_symlink()
                    or file.stat().st_mode & 0o111):
                return []
            if path == PDF:
                continue
            original = subprocess.check_output(
                ["git", "show", f"{base}:{path}"], cwd=root
            ).decode("utf-8")
            current = file.read_bytes().decode("utf-8")
            kinds.add(compare_page(path, original, current))
        if kinds == {"copy"} and PDF not in changed:
            return sorted(pages)
        if kinds == {"insert-statement"} and pages == set(PAGES):
            pdf = Path(root) / PDF
            if (pdf.is_file() and not pdf.is_symlink() and not pdf.parent.is_symlink()):
                # File-type sanity only. PDF review is a separate release check.
                with pdf.open("rb") as stream:
                    header = stream.read(5)
                    stream.seek(max(0, pdf.stat().st_size - 1024))
                    trailer = stream.read(1024)
                if header != b"%PDF-" or not trailer.rstrip().endswith(b"%%EOF"):
                    return []
                return sorted(pages)
    except (OSError, UnicodeError, subprocess.CalledProcessError):
        return []
    return []
