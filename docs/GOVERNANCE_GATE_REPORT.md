# UPA-QRE-002 - Governance and Release Gates

## Binding release sequence

1. **Implementation:** isolated branch; conflict scan against active work; protected paths remain untouched unless explicitly authorized.
2. **Automated examination:** unit/regression tests, static diagnostics, and workflow checks execute against the exact merge candidate.
3. **Independent validation:** a reviewer other than the implementer verifies evidence, changed-file scope, check logs, and unresolved risks.
4. **Human approval:** Peter Schmithuisen or the explicitly delegated authority records acceptance after mandatory gates pass.
5. **Merge:** only after required checks and approval; no agent auto-merge.
6. **Deployment verification:** observe the authorized deployment, verify expected commit and public endpoints, and record any failure. This is verification, not permission to initiate another deployment.

Implementation success alone does not mean release readiness. Missing or failed required evidence is `BLOCKED` or `FAIL`, never `PASS`.

## Proposed technical safeguards - not applied

The available Phase 0 evidence reports no classic branch protection on `main` (HTTP 404); repository rulesets were not verified. This work order did not query or change settings. Recommended safeguards for an administrator to review:

- Add a repository ruleset requiring a pull request for `main`, disallowing force pushes/deletion, and requiring the exact quality status check.
- Require at least one human review by the named release authority or an approved CODEOWNERS group; dismiss stale approvals after new commits.
- Require all conversations resolved and prevent bypass for normal actors, retaining only a documented emergency administrator path.
- Keep deployment approval human-controlled through the hosting/deployment environment where supported; do not treat a successful build as approval.
- Require an independent validation record linked to the exact head SHA and a separate explicit release approval before merge/deployment.
- Keep the quality workflow read-only and non-deploying. Never grant `contents: write`, environment secrets, or deploy permissions to this validation job.

These are proposals only. Ruleset availability, plan capabilities, and administrator authorization remain unverified; no protections were changed.

## Current gate evidence

- Automated local checks: PASS (17 tests, diagnostics, static validator).
- Path isolation tests for PR #1 and PR #13: PASS.
- Draft PR hosted `quality` check: PASS on PR SHA `b495facc2eeaf4c220043f9df5b141881611440c` in [run 52163443266](https://github.com/unclp/unclp.github.io/actions/runs/52163443266). Human review and release approval remain pending.
- Independent reviewer approval: pending.
- Human release approval: pending.
- Merge/deployment authorization: not requested or performed by this work order.
