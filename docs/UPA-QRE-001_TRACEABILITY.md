# UPA-QRE-001 - Requirements Traceability

| Requirement | Deliverable | Evidence | Gate | Status |
|---|---|---|---|---|
| Phase 0 evidence and conflict matrix | `docs/UPA-QRE-001_PHASE_0.md` | Git and GitHub evidence | QG-02 | PASS |
| Reproducible baseline diagnostics | `scripts/phase1_diagnostics.py` | Machine-readable JSON; unit tests | QG-01, QG-03 | PASS |
| Functional and regression engine | `scripts/quality_validator.py`, `tests/` | Six unittest cases | QG-04 | PASS |
| Motion and accessibility static checks | `scripts/quality_validator.py` | Reduced-motion and HTML structure checks | QG-06, QG-07 | NOT VERIFIED |
| Technical SEO static checks | `scripts/phase1_diagnostics.py` | Sitemap target validation | QG-08 | NOT VERIFIED |
| Security and privacy static checks | `scripts/quality_validator.py` | Protected files, external scripts, tracking and secret signatures | QG-09 | NOT VERIFIED |
| Non-deploying CI workflow | `.github/workflows/upa-qre-001-quality.yml` | Read-only permissions and validation-only steps | QG-10 | PASS |
| Documentation and traceability | `docs/UPA-QRE-001_*.md`, findings JSON | Commit history and report files | QG-11 | PASS |
| Human acceptance and release approval | Phase 0 acceptance and PR #15 | Final review remains external | QG-12 | BLOCKED |
| Isolate external dependencies | Conflict checks | PR #13, PR #1, protected files unchanged | QG-02 | PASS |
