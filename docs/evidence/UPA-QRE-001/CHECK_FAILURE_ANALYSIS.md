# UPA-QRE-001 - Check Failure Analysis

## Scope and result

The two failed checks attached to PR #15 are two executions of the same `quality` job against head `1ea9d3a750f6c832ae12032a20d407be54249828`: push run [52005802651](https://github.com/unclp/unclp.github.io/actions/runs/52005802651) and pull-request run [52005807191](https://github.com/unclp/unclp.github.io/actions/runs/52005807191). Both unit-test steps passed (six tests); both runs then stopped at `python scripts/phase1_diagnostics.py --root .` with exit code 1. The validator emitted JSON and no Python exception.

## Run 52005802651 - push

- Event: `push`; branch `feature/upa-qre-001`; duration approximately 15 seconds (20:41:42-20:41:57Z).
- Failed diagnostics: baseline commit actual value empty; protected-file check marked `index.html`, `traffic.js`, and `.github/workflows/upa-wta-001-browser.yml` changed; all local HTML references and sitemap targets passed.
- Root cause: `actions/checkout` uses its default shallow history. The baseline commit `eb555004...` was not present. `git merge-base HEAD <baseline>` therefore returned no SHA. The protected-file check interprets any nonzero `git diff --quiet <baseline>` result as a file change, conflating an unavailable commit/error with a real diff. The resulting protected-file list is a false positive.

## Run 52005807191 - pull_request

- Event: `pull_request`; GitHub checked out synthetic merge commit `69cba15b538129b6f6a87fd46ceebf60940c0774` in detached-HEAD state; duration approximately 14 seconds (20:41:44-20:41:58Z).
- Failed diagnostics: baseline commit actual value empty; branch actual value empty; same three protected files falsely reported changed; local HTML references and sitemap targets passed.
- Root causes: shallow checkout omitted the baseline, as above; additionally, `git branch --show-current` is empty for the detached synthetic PR merge checkout, while the script hardcodes `feature/upa-qre-001` as the only valid branch. The branch-name assertion is not valid in the GitHub `pull_request` execution model.

## Non-failure annotation

Both failed check runs also emitted a warning that `actions/checkout` and `actions/setup-python@v5` target Node.js 20 and were being forced to Node.js 24. This warning was not the exit cause. The workflow pins checkout to a full commit SHA but uses the movable `actions/setup-python@v5` tag; this is a supply-chain/version-maintenance concern, not the observed failure cause.

## Later collateral failure on PR #13

Run [52160163987](https://github.com/unclp/unclp.github.io/actions/runs/52160163987) (2026-12-27 19:31:31-19:31:46Z) ran the newly merged quality workflow on the still-open analytics PR. Its tests passed, but baseline and branch checks failed in the detached PR checkout; protected paths were flagged; additionally, the reference scanner reported `/traffic.js` missing in each of `index.html`, `en/index.html`, `fr/index.html`, and `nl/index.html`. Those pages refer to a root-relative URL; `pathlib` treats a leading slash as filesystem-root-relative rather than repository-root-relative. The validator therefore reports false missing-file findings even though PR #13 adds `traffic.js` at repository root.

The workflow has a general `pull_request` trigger for all PRs targeting `main`, with no QRE-specific path or branch filter. Consequently it runs unrelated work and makes its branch-specific assertions against PR #13. This is a confirmed cross-PR check failure and a conflict with the accepted Phase 0 isolation boundary. It is distinct from PR #15's two failed executions.

## Remediation proposal (not executed)

1. Make baseline and expected branch explicit inputs; for PR events use GitHub-provided base/head SHAs rather than requiring the current local branch name.
2. Fetch adequate history (`fetch-depth: 0` or explicitly fetch the baseline). Treat a missing baseline as `BLOCKED` with a clear error, never as evidence that every protected path changed.
3. Resolve URL paths beginning with `/` from the repository root, while keeping page-relative paths relative to each document; add root-relative-reference tests.
4. Scope this validator workflow to its authorized quality package/path set or configure it to validate PRs generically without enforcing UPA-specific branch/protected-path assumptions. Avoid running duplicate push and PR events for the same change if one event suffices.
5. Pin `setup-python` to a reviewed immutable SHA and upgrade runner-compatible action revisions after review; do not treat the Node warning as the reason for the current failure.

Re-run tests and inspect resulting check runs after a separately authorized change. No workflow changes were made during this post-merge review.
