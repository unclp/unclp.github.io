# Rollback Plan

No remote merge or deployment occurred. Locally applied changes can be reverted with `git restore .gitignore` and no commit/branch deletion is required. For any future accepted merge, roll back using the merge commit revert, then rerun:

```text
python -m unittest discover -s tests -v
python scripts/phase1_diagnostics.py --root .
python scripts/quality_validator.py --root .
```

Do not rewrite history. Remove private repository visibility or protection changes only by human-authorized GitHub settings actions.
