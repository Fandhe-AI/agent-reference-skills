---
source: https://dev.meta.ai/docs/muse-code/workflows#structure-effective-workflow-requests
---

# Workflow requests

Ask Muse Code to run a multi-agent workflow, read-only or with isolated worktrees for writers.

## Signature / Usage

Start a workflow explicitly:

```text
Use a workflow to review this service. Have separate agents inspect the API design,
security boundaries, and test coverage. Verify the findings, then return one prioritized report.
```

A structured read-only request:

```text
Use a workflow to prepare this repository for the dependency upgrade.

1. Inspect production call sites and compatibility risks.
2. Inspect tests, build configuration, and release constraints in parallel.
3. Have a verifier challenge every high-risk finding.
4. Synthesize an ordered implementation plan with file references.

Keep this run read-only.
```

Parallel writers with isolated worktrees:

```text
Use a workflow to update these independent packages. Give each writing agent an
isolated worktree, run the package tests, ask each writer to commit its changes,
then summarize the commits for review.
```

## Notes

- Workflows need a build with the workflow script engine and the staged rollout; otherwise the Workflow tool and `/workflows` are omitted. The public `aarch64-apple-darwin` package does not include it.
- Give each child a bounded responsibility and define the final deliverable. A workflow may call up to 1,000 child tasks; the local active-child limit is capped at 16.
- Worktree isolation requires a Git repository and is never a silent fallback. Keep read-only children in the shared workspace.
- Monitor with `/workflows` (cancel with C, open result with R). The Workflows setting (`auto`, `explicit`, `off`) is under `/settings` > Tools. These are not Claude Code subagents or routines (anthropic-claude-code-extend).
- Source: https://dev.meta.ai/docs/muse-code/workflows (retrieved 2026-12-07)

## Related

- [Run workflows](../references/usage/workflows-run.md)
- [Save a reusable workflow](./save-reusable-workflow.md)
