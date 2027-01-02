# Root Cause Analysis

## Primary defect

The quality validator used a fixed historical baseline and fixed feature branch name. In pull-request and merge checkouts, `GITHUB_SHA` is not the original feature head and `git branch --show-current` may be empty. The script therefore compared against or required values that do not represent the actual review context.

## CI trigger defect

The workflow ran a shallow checkout and did not pass the PR base SHA to the diagnostics. This could prevent merge-base resolution and reproduced branch assumptions instead of the actual GitHub context.

## Verified evidence

- PR 13, 18, 19, 20, 21, and 22 quality runs failed in the Phase 1 diagnostic.
- PR 16 and PR 17 passed their recorded runs.
- PR 22 only relaxed branch validation and did not implement robust base/head or shallow-fetch handling.
- PR 16 already contains a full-history base/head implementation that is suitable as the source for the isolated remediation.

## Applied correction

The isolation branch now:
- fetches full history in CI;
- accepts explicit base/head arguments;
- derives a fallback from GitHub event variables;
- resolves merge-base before computing changed files;
- includes staged, unstaged, untracked, and commit-diff changes;
- fails BLOCKED rather than inventing a comparison context;
- removes fixed branch-name and fixed-baseline assumptions from quality validation.

## Known limits

The fix does not prove PR product behavior, browser behavior, privacy/compliance, or human release acceptance.
