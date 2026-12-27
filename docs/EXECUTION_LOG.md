# UPA-QRE-002 - Execution Log

## Run record

- Start: 2026-12-27 20:41:03 +01:00.
- Branch created from `main`: `feature/upa-qre-002-ci-hardening`.
- Baseline: `e4737b23a9f6034885bf43878d5b39101f87830b`.
- Model: Auto mode; exact dynamically selected model is not exposed.
- Token/credit/compute consumption: not available at task granularity. No paid services or package installation used.

## Actions and outcomes

1. Rechecked the UPA-QRE-001 conflict matrix; PR #1 and PR #13 remain open and their implementation paths remain out of scope.
2. SHA-256 hashed and preserved all four predecessor post-merge reports byte-for-byte.
3. Implemented context-independent Git baseline/head resolution, merge-base comparison, explicit BLOCKED errors, root-relative URL resolution, and staged/unstaged/untracked path checking.
4. Narrowed the quality workflow to QRE-relevant PR paths, removed duplicate push execution, enabled full history, passed exact GitHub base/candidate SHAs, and pinned current official Node 24 action releases to immutable commits.
5. Added branch/PR/detached/missing-history/path-overlap/workflow-scope regression cases.
6. Local test result: 17 passed, 0 failed. Feature-branch diagnostics and static validator passed.
7. Replayed diagnostics and static validator against exact current main in a disposable detached clone; both passed. Temporary clone removed.
8. Workflow path-filter tests exclude PR #1 and PR #13 while selecting relevant QRE code.
9. Hosted CI, final elapsed time, commit SHA, and draft PR URL: to be recorded before handoff.

## Restrictions

No main change, merge, deployment, protection change, schedule, account modification, unrelated branch mutation, SEO implementation change, or analytics implementation change was performed.
