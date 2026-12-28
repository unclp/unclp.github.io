#!/usr/bin/env python3
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path

if __package__:
    from .editorial import editorial_pages
    from .phase1_diagnostics import PROTECTED_FILES, resolve_git_context
else:
    from editorial import editorial_pages
    from phase1_diagnostics import PROTECTED_FILES, resolve_git_context


class StructureParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.in_title = False
        self.lang = ""
        self.images_without_alt = 0
        self.external_scripts = []
        self.html = ""

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "html":
            self.lang = values.get("lang", "")
        if tag == "title":
            self.in_title = True
        if tag == "img" and "alt" not in values:
            self.images_without_alt += 1
        if tag == "script":
            source = values.get("src", "")
            if source.startswith(("http://", "https://")):
                self.external_scripts.append(source)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title and data.strip():
            self.title = True


def validate_html(root):
    findings = []
    for relative in ("index.html", "en/index.html", "fr/index.html", "nl/index.html",
                     "ki-expedition.html", "wissenskontrolle.html"):
        path = root / relative
        if not path.exists():
            findings.append({"id": "HTML-001", "severity": "HIGH", "file": relative,
                             "finding": "Required HTML page is missing"})
            continue
        parser = StructureParser()
        parser.feed(path.read_text(encoding="utf-8", errors="replace"))
        if not parser.lang:
            findings.append({"id": "HTML-002", "severity": "MEDIUM", "file": relative,
                             "finding": "HTML lang attribute is missing"})
        if not parser.title:
            findings.append({"id": "HTML-003", "severity": "MEDIUM", "file": relative,
                             "finding": "Document title is missing"})
        if parser.images_without_alt:
            findings.append({"id": "A11Y-001", "severity": "MEDIUM", "file": relative,
                             "finding": f"{parser.images_without_alt} image(s) have no alt attribute"})
        for source in parser.external_scripts:
            findings.append({"id": "PRIV-001", "severity": "HIGH", "file": relative,
                             "finding": f"External script reference: {source}"})
    return findings


def validate_static(root):
    findings = []
    css = "\n".join(
        path.read_text(encoding="utf-8", errors="replace")
        for path in (root / "style.css", root / "winter.css")
        if path.exists()
    )
    if "prefers-reduced-motion" not in css:
        findings.append({"id": "A11Y-002", "severity": "MEDIUM", "file": "style.css/winter.css",
                         "finding": "No reduced-motion media rule found"})

    patterns = {
        "SEC-001": re.compile(r"(?:AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)",
                              re.I),
        "PRIV-002": re.compile(r"\b(?:gtag|GTM-[A-Z0-9]+|Google Analytics|Matomo)\b", re.I),
    }
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() not in (".html", ".js", ".css", ".json", ".yml", ".yaml", ".txt", ".md"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for finding_id, pattern in patterns.items():
            if finding_id == "PRIV-002" and path.suffix.lower() not in (".html", ".js", ".css"):
                continue
            if pattern.search(text):
                findings.append({"id": finding_id, "severity": "HIGH",
                                 "file": path.relative_to(root).as_posix(),
                                 "finding": "Sensitive or tracking signature found"})
    return findings


def validate(root, base_sha=None, head_sha=None, base_ref=None):
    findings = []
    context = resolve_git_context(root, base_sha, head_sha, base_ref)
    if context["status"] == "BLOCKED":
        findings.append({"id": "REPO-BASE-001", "severity": "HIGH", "file": ".git",
                         "finding": context["error"], "status": "BLOCKED"})
    editorial = editorial_pages(root, context)
    protected = sorted(set(PROTECTED_FILES).intersection(context["changed_files"]) - set(editorial))
    if protected:
        findings.append({"id": "CONFLICT-001", "severity": "CRITICAL", "file": ", ".join(protected),
                         "finding": "Protected conflict file changed from resolved merge-base",
                         "status": "FAIL"})
    findings.extend(validate_html(root))
    findings.extend(validate_static(root))

    severities = {item["severity"] for item in findings}
    if context["status"] == "BLOCKED" or any(item.get("status") == "BLOCKED" for item in findings):
        status = "BLOCKED"
    elif "CRITICAL" in severities or "HIGH" in severities:
        status = "BLOCKED"
    elif findings:
        status = "NOT VERIFIED"
    else:
        status = "PASS"
    return {
        "work_order": "UPA-QRE-001",
        "phase": "1-5",
        "editorial_pages": editorial,
        "execution_status": status,
        "baseline_commit": context["base_sha"],
        "current_commit": context["head_sha"],
        "merge_base": context["merge_base"],
        "branch": context["branch"],
        "findings": findings,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--base-sha", help="Exact comparison base commit")
    parser.add_argument("--head-sha", help="Exact commit under test")
    parser.add_argument("--base-ref", help="Local base ref")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    report = validate(root, args.base_sha, args.head_sha, args.base_ref)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["execution_status"] == "PASS" else 2 if report["execution_status"] == "BLOCKED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
