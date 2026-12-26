<!-- source: https://code.claude.com/docs/en/code-review-costs.md / last verified: 2026-11-14 -->

# Code Review costs and usage

Estimate and cap what your organization spends on Claude Code Review: how reviews are billed through usage credits, what drives cost, and where to track usage. There is no flat per-review price.

## Signature / Usage

Limit spend at `https://claude.ai/admin-settings/usage` (configure the limit for the Claude Code Review service; applies to the whole organization). View activity at `https://claude.ai/analytics/code-review`.

Estimating monthly spend from a pilot:

```text
monthly spend = average cost per review x PRs opened per month
(for "After every push": x typical pushes per PR)
```

## Options / Props

Cost drivers:

| Driver | What it depends on |
|--------|--------------------|
| Cost of each review | Review level, size of the change, complexity of surrounding code, number of candidate issues needing verification |
| Number of reviews | Each repository's **Review runs** setting |

Review runs setting and count:

| Setting | Reviews |
|---------|---------|
| Once after PR creation | One when the PR is opened, reopened, or marked ready |
| After every push | One per push (cost multiplied by number of pushes) |
| Manual (@claude review) | None on open or push |

Analytics sections:

| Section | What it shows |
|---------|---------------|
| PRs reviewed | Daily count of PRs reviewed over the selected range |
| Code Review cost | Code Review spend so far this month |
| Feedback | Count of review comments auto-resolved because a developer addressed the issue |
| Code Review findings | Daily count of findings by severity level, from reviews Claude posted over the selected range |
| Repository breakdown | Per-repo PRs reviewed, comments resolved, review runs, estimated cost, and a per-PR view |

## Notes

- From the changelog only: v2.1.354 added optional monthly spend limits per repository in the Code Review admin settings (a default for each repository, or a limit for just one), and v2.1.353 added a "Pull request" choice to the cost CSV there (one row per pull request reviewed in the chosen dates, with review count and cost).
- Billed on token usage through usage credits, separately from your plan's included usage, to the organization (not the developer who opened the PR or requested the review). Costs appear on your Anthropic bill even if the organization uses Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry for other Claude Code features.
- A repository added from the admin page starts at **After every push**, the setting that runs the most reviews.
- `@claude review always` in Once or Manual mode opts the PR into push-triggered reviews (extra cost per push thereafter); in Every-push mode it doesn't change per-push cost. `@claude review` runs a single review. Drafts and fork PRs are skipped by automatic reviews, so pushes there add no reviews.
- Pilot: set a monthly spend limit, enable a few representative repositories with Once or Manual, then after several reviews open `https://claude.ai/analytics/code-review`, select the week or month when most of the pilot's reviews ran, and read each repository's **Avg \$/run** value in the **Repository breakdown** table (estimated average cost, before credits, of the reviews Claude posted). The average moves with PR size and review level.
- To pay for fewer reviews where PR Steward pushes fixes, you can skip Code Review on its pushes: with Code Review and PR Steward both on, turn on the **Skip reviews of Steward's own pushes** switch in **Organization settings > Claude Ship**, for the organization (under the **Steward** switch) or for one repository (**Edit**; overrides the organization's setting). Without it, each of those pushes can start a billed review. Skipped commits can merge unreviewed, because a required **Claude Code Review** check still passes; require an approval after each push first. A billed review can still start if one is already queued or running, or if someone else's commit is unreviewed.
- Code Review skips reviews when the Code Review spend limit (resets next billing period), the organization spend limit, or the usage credits balance runs out, and also when what's left is less than the expected cost of one review. Developers see a PR comment naming the cause and linking to usage settings.
- The Code Review cost card shows an amount only for the current month. Analytics costs can differ from your invoice (estimated at list price, before discounts or credits, and only for reviews Claude posted on a PR); use your Anthropic bill for accurate spend.

- Source: https://code.claude.com/docs/en/code-review-costs.md, fetched 2026-11-14; the pilot step re-checked 2026-12-23
- Source: https://code.claude.com/docs/en/changelog.md, fetched 2026-12-23
- Source: https://code.claude.com/docs/en/pr-steward-setup.md, retrieved 2026-12-26 (skip switch)
- Source: https://code.claude.com/docs/en/code-review-costs.md, retrieved 2026-12-26 (only the PR Steward item was added, so `last verified` is unchanged)

## Related

- [Code Review](./code-review.md)
- [Set up Code Review](./code-review-setup.md)
- [Read and request reviews on a pull request](./code-review-pull-requests.md)
- [Set up PR Steward](../claude-ship/pr-steward-setup.md)
- [Troubleshoot Code Review](./code-review-troubleshooting.md)
