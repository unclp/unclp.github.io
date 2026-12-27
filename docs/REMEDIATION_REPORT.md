# UPA-QRE-002 - Quality Gate Remediation Report

**Technical status:** PASS for implementation and hosted CI; human acceptance remains pending

**Branch:** `feature/upa-qre-002-ci-hardening`

**Baseline:** `e4737b23a9f6034885bf43878d5b39101f87830b`

## Preserved evidence and constraints

The four UPA-QRE-001 post-merge reports were copied byte-for-byte into `docs/evidence/UPA-QRE-001/`; SHA-256 values and verification procedure are in `HANDOVER_MANIFEST.md`. The accepted conflict matrix was rechecked: PR #1 and PR #13 remain open, with independent file scopes. No SEO or analytics implementation files, `index.html`, other PR branch, main branch, repository protection, deployment, or external account was changed.

## Findings and remediations

| Prior finding | Remediation | Verification |
|---|---|---|
| Diagnostics hardcoded `feature/upa-qre-001` | Removed branch-name gate. Branch name is informational; main, feature, and detached checkouts are supported. | Main, feature, PR base/head, and detached HEAD regression tests |
| CI checkout lacked baseline history | Workflow fetches full history and passes exact base/head SHAs. Diagnostics resolves merge-base and reports unresolved commits or histories as `BLOCKED`. | Missing-SHA and unrelated-history tests |
| Missing Git object caused all protected paths to appear modified | Git resolution/diff errors now block explicitly; changed files are reported only after successful diff. Committed, working-tree, staged, and untracked paths are considered. | Missing-history and protected-path violation tests |
| Root-relative URL such as `/traffic.js` resolved against filesystem root | Root-leading paths resolve from repository root; relative paths resolve from the document directory; traversal outside the root is rejected. | Root-relative, page-relative, and reference regression tests |
| QRE workflow ran on unrelated PR #1/#13 | Pull-request workflow is path-filtered to the QRE workflow, diagnostics, tests, and requirements manifest; it is not triggered by either unrelated PR's changed paths. | Workflow path-filter regression tests against both recorded PR file sets |
| Duplicate push + PR runs | Removed push trigger; one PR validation run is the merge-candidate check. | Workflow definition and path/event tests |
| Mutable/old actions produced Node 20 deprecation warnings | Updated to immutable official commit pins for checkout v7.0.1 and setup-python v7.1.0 (both Node 24 releases). | Public action tag refs resolved to the pinned commit SHAs |

## Verification

- Local suite: 17 unit/integration tests passed, including the synthetic-marker false-positive regression.
- Local branch diagnostics and static validator: PASS.
- Exact-main-tree replay at `e4737b23a9f6034885bf43878d5b39101f87830b`: PASS in a disposable detached clone, using the updated scripts.
- Hosted draft-PR CI: `quality` PASS on implementation SHA `fe09c87a2f3cc2181df5d3bd710b42e24a5e434f`; [run 52163195489](https://github.com/unclp/unclp.github.io/actions/runs/52163195489) completed all steps successfully.
- No code, test, or workflow changes followed that validated SHA; the final update is limited to reports and evidence references.
- Workflow permissions remain `contents: read`; checkout does not persist credentials. No secrets, external services, or deployment steps were introduced.

## Residual risk

GitHub does not provide a required-check/review enforcement guarantee merely because a workflow exists. Main branch rulesets are not modified in this work order; the hosted workflow result and human review remain subject to repository configuration. Full browser/accessibility/privacy/legal/SEO acceptance is outside this targeted CI remediation.

No merge, deployment, rollback, external setting change, or branch-protection update was performed.
