---
source: https://geminicli.com/docs/issue-and-pr-automation
---

# Issue and PR automation

GitHub workflows that triage issues, audit and label pull requests, unassign inactive assignees and size-label PRs in the Gemini CLI repository.

## Signature / Usage

Comments and PR description lines that interact with the automation (inline code in the source):

```text
Resolves #<issue-number>
```

```text
Fixes #<issue-number>
```

```text
/assign
```

```text
/unassign
```

## Options / Props

| Workflow | File | When it runs | What it does |
| --- | --- | --- | --- |
| Automated Issue Triage | `.github/workflows/gemini-automated-issue-triage.yml` | Immediately after an issue is created or reopened | Gemini model applies one `area/*`, one `kind/*`, one `priority/*` (P0 critical to P3 low) label; may apply `status/need-information` or `status/need-retesting` (CLI version more than six versions old). |
| Continuous Integration (CI) | `.github/workflows/ci.yml` | On every push to a pull request | Lint; Test (macOS, Windows, Linux, multiple Node.js versions); Post Coverage Comment after tests pass. |
| PR Auditing and Label Sync | `.github/workflows/gemini-scheduled-pr-triage.yml` | Every 15 minutes on all open PRs | Checks for a linked issue (for example `Fixes #123`, `Closes #456`); adds `status/need-issue` if none; otherwise syncs PR labels to the issue's labels and removes `status/need-issue`. |
| Scheduled Issue Triage | `.github/workflows/gemini-scheduled-issue-triage.yml` | Every hour on all open issues | Finds issues with no labels or still labeled `status/need-triage` and runs the same Gemini-based analysis. |
| Unassign Inactive Issue Assignees | `.github/workflows/unassign-inactive-assignees.yml` | Every day at 09:00 UTC; manual with optional `dry_run` | Unassigns external assignees of `help wanted` issues with no ready-for-review linked PR within 7 days and posts an explanatory comment. |
| PR Size Labeler | `.github/workflows/pr-size-labeler.yml` | When a PR is created, synchronized or reopened; manual via `workflow_dispatch` with a PR number | Applies a size label and updates one status comment inline. |
| Release automation | `.github/workflows/release-manual.yml` | Daily schedule for nightly releases; manually for official patch/minor releases | Builds, bumps versions, publishes to npm and creates a GitHub release with generated notes. |

### PR size labels

| Label | Lines changed |
| --- | --- |
| `size/XS` | < 10 |
| `size/S` | 10-49 |
| `size/M` | 50-249 |
| `size/L` | 250-999 |
| `size/XL` | >= 1000 |

## Notes

- Almost every PR should be linked to an issue: the issue is the "what" and "why", the PR the "how". Issues tagged "Maintainers only" are reserved for maintainers and PRs for them are not accepted.
- Inactive-assignee rule: privileged users (team members, write+ collaborators, maintainers) are always exempt. A qualifying PR is open and non-draft, or already merged; draft PRs do not count. Open a real PR with `Fixes #<issue-number>` within 7 days, comment `/assign` to re-assign, or `/unassign` to release the issue.
- Once your PR is merged to `main`, it is included in the next nightly release.
- This describes the Gemini CLI repository's own bots; it does not configure Claude Code, Codex or OpenCode GitHub integrations.
- Source: https://geminicli.com/docs/issue-and-pr-automation (v0.72.1, retrieved 2026-12-07)

## Related

- [Contribution guide](./contributing-guide.md)
- [Release channels and cadence](./release-channels.md)
