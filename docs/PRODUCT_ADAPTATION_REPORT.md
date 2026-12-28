# UPA-QRE-002 - Product Adaptation Assessment

**Assessment only; no commercialization or product development initiated.**

## Customer problem and segments

Teams maintaining static or repository-hosted sites often lack repeatable checks for broken local references, sitemap drift, protected-file overlap, privacy-signature regressions, and release evidence. Potential users include small web agencies, internal platform teams, public-sector web owners, and organizations with regulated review gates.

## Reusable components

- Git-aware base/head/merge-base resolver with explicit blocked state.
- Configurable protected-path and workflow-trigger policy.
- Static HTML local-reference and sitemap checks.
- Unit-test scaffolding for branch, pull-request, and detached checkouts.
- JSON diagnostic output and machine-readable gate results.
- Least-privilege, non-deploying CI pattern.

The existing implementation is still site-specific: it assumes the `unclp.github.io` sitemap host, fixed HTML page list, and this repository's PR #1/#13 protected paths. It is not a drop-in customer product.

## Required customer inputs and automated outputs

Customer configuration would need repository root, base/head event context, site origin, protected paths, allowed external assets/scripts, page inventory, required gates, and a named release authority. Outputs could include JSON findings, CI check results, reproducibility metadata, conflict matrices, and remediation guidance.

## Acceptance and integrations

Acceptance should require deterministic results for clean, failing, missing-history, and detached contexts; tested trigger scope; configurable policies; clear PASS/FAIL/BLOCKED semantics; and a documented human release gate. Likely integrations are GitHub Actions, GitHub status checks, branch rulesets, and optional artifact retention.

## Costs, scalability, and readiness

Current local execution uses Python standard library and should have low compute cost. Hosted Actions usage is subject to each customer's plan and runner policy; no billing was measured. A shared service would add maintenance, support, multi-tenant security, policy versioning, privacy obligations, and runner compatibility costs.

**Commercial readiness: NOT READY.** Before product use, separate generic engine from site policies, validate security/isolation, test multiple repositories/frameworks, establish support/SLA and data-retention rules, and measure real customer costs. No product code, account, or customer outreach is part of UPA-QRE-002.
