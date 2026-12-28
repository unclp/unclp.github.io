#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

BASELINE_COMMIT = "eb55500417f8ee7016a787f10bfdb64ea3d887ee"
PROTECTED_FILES = (
    "index.html",
    "traffic.js",
    ".github/workflows/upa-wta-001-browser.yml",
)


class ReferenceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        if tag not in ("a", "link", "script", "img"):
            return
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.references.append(value)


def run_git(root, *args):
    return subprocess.run(
        ["git", *args],
        cwd=root,
        check=False,
        capture_output=True,
        text=True,
    )


def git_value(root, *args):
    result = run_git(root, *args)
    return result.stdout.strip() if result.returncode == 0 else ""


def local_reference_exists(root, html_file, reference):
    parsed = urlparse(reference)
    if parsed.scheme or parsed.netloc or reference.startswith(("data:", "mailto:", "tel:", "javascript:", "#")):
        return True
    path_text = parsed.path
    if not path_text:
        return True
    base = html_file.parent
    target = (base / path_text).resolve()
    if not target.is_relative_to(root.resolve()):
        return False
    if target.exists():
        return True
    if not path_text.endswith("/") and target.suffix == "":
        return (target / "index.html").exists()
    return False


def inspect_references(root):
    missing = []
    html_files = sorted(root.rglob("*.html"))
    for html_file in html_files:
        if ".git" in html_file.parts:
            continue
        parser = ReferenceParser()
        parser.feed(html_file.read_text(encoding="utf-8", errors="replace"))
        for reference in parser.references:
            if not local_reference_exists(root, html_file, reference):
                missing.append({
                    "file": html_file.relative_to(root).as_posix(),
                    "reference": reference,
                })
    return missing


def inspect_sitemap(root):
    sitemap = root / "sitemap.xml"
    missing = []
    if not sitemap.exists():
        return [{"file": "sitemap.xml", "reference": "missing sitemap"}]
    try:
        document = ET.parse(sitemap)
    except ET.ParseError as error:
        return [{"file": "sitemap.xml", "reference": str(error)}]
    for loc in document.getroot().iter():
        if loc.tag.endswith("loc") and loc.text:
            parsed = urlparse(loc.text.strip())
            if parsed.hostname != "unclp.github.io":
                missing.append({"file": "sitemap.xml", "reference": loc.text})
                continue
            path = parsed.path
            if path == "/":
                target = root / "index.html"
            elif path.endswith("/"):
                target = root / path.lstrip("/") / "index.html"
            else:
                target = root / path.lstrip("/")
            if not target.exists():
                missing.append({"file": "sitemap.xml", "reference": loc.text})
    return missing


def protected_changes(root):
    changed = []
    for path in PROTECTED_FILES:
        result = run_git(root, "diff", "--quiet", BASELINE_COMMIT, "--", path)
        if result.returncode != 0:
            changed.append(path)
    return changed


def working_branch_is_acceptable(branch):
    if not branch:
        return True
    return branch in ("feature/upa-qre-001", "main") or branch.startswith("unclp-")


def diagnose(root):
    status = run_git(root, "status", "--porcelain")
    head = git_value(root, "rev-parse", "HEAD")
    branch = git_value(root, "branch", "--show-current")
    missing_references = inspect_references(root)
    sitemap_issues = inspect_sitemap(root)
    protected = protected_changes(root)
    checks = {
        "baseline_commit": {
            "expected": BASELINE_COMMIT,
            "actual": git_value(root, "merge-base", "HEAD", BASELINE_COMMIT),
            "pass": git_value(root, "merge-base", "HEAD", BASELINE_COMMIT) == BASELINE_COMMIT,
        },
        "working_branch": {
            "expected": "feature/upa-qre-001, merge commit, pull request HEAD, or main",
            "actual": branch,
            "pass": working_branch_is_acceptable(branch),
        },
        "protected_files": {
            "changed": protected,
            "pass": not protected,
        },
        "local_html_references": {
            "missing": missing_references,
            "pass": not missing_references,
        },
        "sitemap_targets": {
            "issues": sitemap_issues,
            "pass": not sitemap_issues,
        },
    }
    return {
        "work_order": "UPA-QRE-001",
        "phase": "1",
        "execution_status": "NOT VERIFIED",
        "baseline_commit": BASELINE_COMMIT,
        "current_commit": head,
        "branch": branch,
        "working_tree_porcelain": status.stdout if status.returncode == 0 else "git status unavailable",
        "checks": checks,
        "all_pass": all(check["pass"] for check in checks.values()),
    }


def main():
    parser = argparse.ArgumentParser(description="UPA-QRE-001 Phase 1 local diagnostics")
    parser.add_argument("--root", default=".", help="Repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    report = diagnose(root)
    report["execution_status"] = "PASS" if report["all_pass"] else "FAIL"
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
