# Independent Validation Protocol

## Reproduction

1. Use a fresh clone with `fetch-depth: 0`.
2. Check out the remediation head.
3. Run `python -m unittest discover -s tests -v`.
4. Run `python scripts/phase1_diagnostics.py --root . --base-sha <PR_BASE_SHA> --head-sha <PR_HEAD_SHA>`.
5. Run `python scripts/quality_validator.py --root . --base-sha <PR_BASE_SHA> --head-sha <PR_HEAD_SHA>`.
6. Repeat against PR 13, 16, 17, 18, 19, 20, 21, and 22 heads.

## Acceptance criteria

- No fixed feature branch assumption.
- Missing or unresolved Git data returns BLOCKED.
- Protected-file changes are detected against the supplied merge-base/head.
- Unit tests pass independently.
- Hosted CI rerun is recorded from a PR head, not from a merge commit.
- Live browser, privacy, SEO, and accessibility claims remain separate external gates.

## Stop conditions

Do not merge or release if any comparison is BLOCKED, protected conflicts are present, or independent evidence is missing.
