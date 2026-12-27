# UPA-QRE-002 - Regression Test Report

**Runner:** Python 3.13.14, local Windows host

**Test command:** `python -m unittest discover -s tests -v`

## Results

**17 tests passed, 0 failed.** Tests use temporary Git repositories and synthetic content. They do not access live user data or external services.

| Scenario | Coverage |
|---|---|
| `main` branch | Explicit base/head at main commit passes |
| Feature branch | Feature commit compared to baseline passes |
| Pull request | Explicit base SHA and candidate head SHA context passes |
| Detached HEAD | Branch is absent but commit-based validation passes |
| Missing baseline commit | Status is `BLOCKED`; no protected files are falsely listed |
| Unrelated/missing merge history | Status is `BLOCKED` with a specific merge-base error |
| Relevant unprotected change | Does not create a protected-path conflict |
| Protected worktree change | Detected from working-tree comparison and fails |
| PR #1 overlap | `index.html` and SEO governance path are protected |
| PR #13 overlap | Main/localized pages, `traffic.js`, and analytics workflow are protected |
| Root-relative references | `/style.css` resolves against repository root |
| Page-relative references | `../style.css` and same-directory paths resolve |
| Workflow trigger isolation | QRE paths run; PR #1 and #13 path sets are excluded |
| HTML/SEO sitemap references | Existing local targets pass |
| External scripts | Static validator reports external script references |
| Missing baseline in quality validator | Validator returns `BLOCKED` rather than a success-shaped fallback |
| Tracking signature | Static validator detects synthetic `gtag` marker |
| Documentation false positive | A synthetic tracking marker in Markdown is not treated as active web code |

## Separate command results

- `python scripts/phase1_diagnostics.py --root . --base-ref origin/main`: PASS on the feature worktree baseline at test time.
- `python scripts/quality_validator.py --root . --base-ref origin/main`: PASS, zero findings.
- Current-main replay against the exact `e4737b23a9f6034885bf43878d5b39101f87830b` source tree in a disposable detached clone: PASS for diagnostics and static validator.
- Hosted PR #16 `quality` check: PASS on implementation SHA `fe09c87a2f3cc2181df5d3bd710b42e24a5e434f`; all job steps succeeded in [run 52163195489](https://github.com/unclp/unclp.github.io/actions/runs/52163195489).

Static checks do not constitute full browser, accessibility, motion-device, legal/privacy, or search-index validation.

No local YAML parser was available. No parser dependency was installed; GitHub Actions will validate and execute the workflow after the draft PR is opened.
