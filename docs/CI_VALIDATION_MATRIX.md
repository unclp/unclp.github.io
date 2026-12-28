# UPA-QRE-002 - CI Validation Matrix

## Workflow contract

| Event/context | Trigger | Baseline and head | Expected behavior |
|---|---|---|---|
| PR targeting `main`, QRE files changed | `pull_request` with QRE-only `paths` | Event base SHA and `github.sha` candidate merge commit; checkout has full history | Run tests and diagnostics once; fail on protected path changes; block if Git history cannot resolve |
| PR #1 only | No matching QRE path | Not invoked | No unrelated SEO check failure |
| PR #13 only | No matching QRE path | Not invoked | No analytics check failure or `/traffic.js` false positive |
| PR touching QRE code and a protected file | QRE path matches | Base SHA to candidate merge commit | Run and fail specifically on protected-file overlap |
| Push without a PR | Not invoked | N/A | Validation is required through a PR targeting `main`; no duplicate push run |

## Path scope

Included:
- `.github/workflows/upa-qre-001-quality.yml`
- `scripts/**`
- `tests/**`
- `requirements-phase1.txt`

Explicitly excluded as triggers:
- `index.html`, `en/index.html`, `fr/index.html`, `nl/index.html`
- `traffic.js`
- `.github/workflows/upa-wta-001-browser.yml`
- `docs/SEO_GOVERNANCE_STANDARD.md`

The validator still identifies protected paths when they are changed in a QRE PR because a QRE source/test/workflow path also causes the workflow to run. PR #1 and #13 do not match the QRE path filter.

## History, permissions, and actions

- `actions/checkout` fetches full history (`fetch-depth: 0`) and uses `persist-credentials: false`.
- The exact GitHub base SHA and candidate head SHA are passed as command arguments. Initial-push all-zero base is not a trigger because the workflow is PR-only. GitHub evaluates `paths` against the aggregate PR file set, so later documentation-only synchronizations of this QRE PR also rerun the workflow.
- Diagnostics computes and records the merge-base. Missing refs, diff errors, or unrelated histories produce `BLOCKED`; they are never translated into a changed-file list.
- Workflow token permission is `contents: read` only. No secrets, write token permissions, publish, merge, deployment, or external-account steps are present.
- `actions/checkout` v7.0.1 is pinned to `3d3c42e5aac5ba805825da76410c181273ba90b1`.
- `actions/setup-python` v7.1.0 is pinned to `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`.
- Pin identities were read from the official `actions/checkout` and `actions/setup-python` GitHub tag refs.

## Status

| Validation | Result |
|---|---|
| Local workflow path filter tests | PASS |
| PR #1 file-scope simulation | PASS - filtered out |
| PR #13 file-scope simulation | PASS - filtered out |
| Relevant QRE path trigger simulation | PASS |
| Hosted CI on this draft PR | PASS - `quality` job, [run 52163692819](https://github.com/unclp/unclp.github.io/actions/runs/52163692819), validated PR SHA `9187904bccf399b96ed439a24277a958b85a3a62` |
