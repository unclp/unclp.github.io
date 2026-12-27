# UPA-QRE-002 - Handover Manifest

**Branch:** `feature/upa-qre-002-ci-hardening`

**Base:** `main` at `e4737b23a9f6034885bf43878d5b39101f87830b`

**Draft PR:** [#16](https://github.com/unclp/unclp.github.io/pull/16), targeting `main`

**Technical status:** PASS for the implemented and hosted-validated code/workflow; human review and release approval remain pending.

**Hosted CI:** `quality` passed on implementation SHA `fe09c87a2f3cc2181df5d3bd710b42e24a5e434f` in [run 52163195489](https://github.com/unclp/unclp.github.io/actions/runs/52163195489). Subsequent commit changes only the evidence/status reports; source, tests, and workflow are unchanged.

## Deliverables

- `docs/REMEDIATION_REPORT.md`
- `docs/CI_VALIDATION_MATRIX.md`
- `docs/REGRESSION_TEST_REPORT.md`
- `docs/GOVERNANCE_GATE_REPORT.md`
- `docs/PRODUCT_ADAPTATION_REPORT.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/EXECUTION_LOG.md`
- `docs/HANDOVER_MANIFEST.md`
- Preserved source evidence: `docs/evidence/UPA-QRE-001/`
- Updated diagnostics, validators, tests, and non-deploying workflow.

## Preserved evidence integrity

SHA-256 hashes are uppercase hexadecimal. These checksums were computed before and after the byte-identical copy from the session evidence folder.
The evidence files have Git text normalization disabled in `.gitattributes` so their bytes and hashes remain stable across platforms.

| File | SHA-256 |
|---|---|
| `docs/evidence/UPA-QRE-001/POST_MERGE_VALIDATION.md` | `CD1E942BA1774B05CFEB12293EAD64A7B8D6D7909BBA18CB620A801695788117` |
| `docs/evidence/UPA-QRE-001/CHECK_FAILURE_ANALYSIS.md` | `6CC819A0F2FE46C51B7FB4049AB694E241119D5D4D53B950CFC2A7E6379AA1B2` |
| `docs/evidence/UPA-QRE-001/RELEASE_IMPACT_REPORT.md` | `7067780307BC99D4B26649C568658C82190A0F913DC76995BA9059C83D91C71A` |
| `docs/evidence/UPA-QRE-001/EXECUTION_LOG.md` | `4A04EC15B556330B6CA9B9A756C685A88FB843D5BCE3C21AFCFFA3B99A431F9E` |

To re-verify on Windows PowerShell:

```powershell
Get-ChildItem docs/evidence/UPA-QRE-001 -File | Get-FileHash -Algorithm SHA256
```

## Verification status

- Unit/regression suite: 17 passed locally.
- Workflow path-scope scenarios: covered in unit tests.
- Exact-main tree replay: PASS in a disposable detached clone at `e4737b23a9f6034885bf43878d5b39101f87830b`.
- Hosted CI checks on the draft PR: pending final execution entry.
- Main remains unchanged; PR is draft; no merge, deployment, or protection changes authorized.
- Final release acceptance remains with the human owner and independent validation authority.
