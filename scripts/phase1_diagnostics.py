#!/usr/bin/env python3
import argparse
import json
import os
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

PROTECTED_FILES = (
    "index.html",
    "en/index.html",
    "fr/index.html",
    "nl/index.html",
    "traffic.js",
    ".github/workflows/upa-wta-001-browser.yml",
    "docs/SEO_GOVERNANCE_STANDARD.md",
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


def resolve_git_context(root, base_sha=None, head_sha=None, base_ref=None):
    head_spec = head_sha or os.environ.get("UPA_QRE_HEAD_SHA") or os.environ.get("GITHUB_SHA") or "HEAD"
    base_spec = base_sha or os.environ.get("UPA_QRE_BASE_SHA") or os.environ.get("GITHUB_BASE_SHA")
    source = "explicit"

    if not base_spec:
        before = os.environ.get("GITHUB_EVENT_BEFORE")
        if before and set(before) != {"0"}:
            base_spec = before
            source = "push-before"

    if not base_spec:
        ref = base_ref or os.environ.get("UPA_QRE_BASE_REF") or os.environ.get("GITHUB_BASE_REF")
        if ref:
            base_spec = ref
            source = "base-ref"
        else:
            for candidate in ("origin/main", "main"):
                if run_git(root, "rev-parse", "--verify", f"{candidate}^{{commit}}").returncode == 0:
                    base_spec = candidate
                    source = "default-main"
                    break

    if not base_spec:
        return {
            "status": "BLOCKED",
            "error": "No comparison base was supplied and neither origin/main nor main exists.",
            "base_spec": None,
            "head_spec": head_spec,
            "base_sha": None,
            "head_sha": None,
            "merge_base": None,
            "branch": git_value(root, "branch", "--show-current"),
            "source": source,
            "changed_files": [],
        }

    resolved = {}
    for label, spec in (("base", base_spec), ("head", head_spec)):
        result = run_git(root, "rev-parse", "--verify", f"{spec}^{{commit}}")
        if result.returncode != 0:
            return {
                "status": "BLOCKED",
                "error": f"Cannot resolve {label} commit {spec!r}; fetch sufficient history or pass a valid SHA.",
                "base_spec": base_spec,
                "head_spec": head_spec,
                "base_sha": None,
                "head_sha": None,
                "merge_base": None,
                "branch": git_value(root, "branch", "--show-current"),
                "source": source,
                "changed_files": [],
            }
        resolved[label] = result.stdout.strip()

    merge_base_result = run_git(root, "merge-base", resolved["base"], resolved["head"])
    if merge_base_result.returncode != 0:
        return {
            "status": "BLOCKED",
            "error": "The selected base and head have no available merge-base.",
            "base_spec": base_spec,
            "head_spec": head_spec,
            "base_sha": resolved["base"],
            "head_sha": resolved["head"],
            "merge_base": None,
            "branch": git_value(root, "branch", "--show-current"),
            "source": source,
            "changed_files": [],
        }

    merge_base = merge_base_result.stdout.strip()
    diff_result = run_git(root, "diff", "--name-only", "--no-renames", merge_base, resolved["head"], "--")
    worktree_diff = run_git(root, "diff", "--name-only", "--no-renames", resolved["head"], "--")
    untracked = run_git(root, "ls-files", "--others", "--exclude-standard")
    if diff_result.returncode != 0 or worktree_diff.returncode != 0 or untracked.returncode != 0:
        return {
            "status": "BLOCKED",
            "error": "Git could not calculate the base-to-head or workspace file diff.",
            "base_spec": base_spec,
            "head_spec": head_spec,
            "base_sha": resolved["base"],
            "head_sha": resolved["head"],
            "merge_base": merge_base,
            "branch": git_value(root, "branch", "--show-current"),
            "source": source,
            "changed_files": [],
        }

    changed_files = set(line for line in diff_result.stdout.splitlines() if line)
    changed_files.update(line for line in worktree_diff.stdout.splitlines() if line)
    changed_files.update(line for line in untracked.stdout.splitlines() if line)
    return {
        "status": "PASS",
        "error": None,
        "base_spec": base_spec,
        "head_spec": head_spec,
        "base_sha": resolved["base"],
        "head_sha": resolved["head"],
        "merge_base": merge_base,
        "branch": git_value(root, "branch", "--show-current"),
        "source": source,
        "changed_files": sorted(changed_files),
    }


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


def protected_changes(context):
    return sorted(set(PROTECTED_FILES).intersection(context["changed_files"]))


def diagnose(root, base_sha=None, head_sha=None, base_ref=None):
    status = run_git(root, "status", "--porcelain")
    context = resolve_git_context(root, base_sha, head_sha, base_ref)
    head = context["head_sha"] or "UNAVAILABLE"
    branch = context["branch"]
    missing_references = inspect_references(root)
    sitemap_issues = inspect_sitemap(root)
    protected = protected_changes(context)
    checks = {
        "comparison_context": {
            "pass": context["status"] == "PASS",
            "status": context["status"],
            "error": context["error"],
            "base_sha": context["base_sha"],
            "head_sha": context["head_sha"],
            "merge_base": context["merge_base"],
            "source": context["source"],
            "branch": branch or None,
        },
        "protected_files": {
            "changed": protected,
            "pass": context["status"] == "PASS" and not protected,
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
        "baseline_commit": context["base_sha"],
        "current_commit": head,
        "branch": branch,
        "working_tree_porcelain": status.stdout if status.returncode == 0 else "git status unavailable",
        "checks": checks,
        "all_pass": all(check["pass"] for check in checks.values()),
    }


def main():
    parser = argparse.ArgumentParser(description="UPA-QRE-001 Phase 1 local diagnostics")
    parser.add_argument("--root", default=".", help="Repository root")
    parser.add_argument("--base-sha", help="Explicit base commit SHA")
    parser.add_argument("--head-sha", help="Explicit head commit SHA")
    parser.add_argument("--base-ref", help="Explicit base ref")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    report = diagnose(root, args.base_sha, args.head_sha, args.base_ref)
    report["execution_status"] = "PASS" if report["all_pass"] else "FAIL"
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
