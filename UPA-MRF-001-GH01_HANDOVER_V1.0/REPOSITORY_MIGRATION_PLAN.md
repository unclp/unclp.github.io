# Repository Migration Plan

No repository or visibility change was performed.

Proposed mapping:
- `unclp/unclp.github.io`: public website and public-safe content only.
- `unclp/unclep-enterprise`: proposed private enterprise repository, not treated as existing.
- `unclp/unclep-development`: proposed private development repository, not treated as existing.

Migration requires lossless export, file classification, human approval, and an immutable source manifest. Do not delete originals or rewrite history. Historically public PRs, branches, and commits remain public and require separate exposure assessment.
