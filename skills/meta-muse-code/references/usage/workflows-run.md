---
source: https://dev.meta.ai/docs/muse-code/workflows
---

# Run multi-agent workflows

Use a workflow when one task benefits from several agents working independently or in stages. Muse Code creates the orchestration, runs the child agents, and returns a synthesized result to your session.

## Signature / Usage

Ask Muse Code to use a workflow and describe how you want the work divided. An explicit request starts the workflow without an extra confirmation:

```text
Use a workflow to review this service. Have separate agents inspect the API design,
security boundaries, and test coverage. Verify the findings, then return one prioritized report.
```

For tasks that change files, state whether parallel writers should use isolated worktrees:

```text
Use a workflow to update these independent packages. Give each writing agent an
isolated worktree, run the package tests, ask each writer to commit its changes,
then summarize the commits for review.
```

## Options / Props

### Workflows or subagents

| Use | Choose it when |
| --- | --- |
| Subagents | The lead agent needs one or more bounded helpers and can manage them directly. |
| Workflows | The task needs repeatable orchestration, parallel groups, dependent stages, progress phases, or a final synthesis step. |

### Control room keys (`/workflows`)

| Key | Action |
| --- | --- |
| Up and Down, or J and K | Select a run |
| Enter or Right | Open its phases and child agents |
| C | Cancel the selected workflow |
| R | Open the result of a completed workflow |
| Space or Esc | Close the control room |
| P (inside a workflow) | Pause or resume the run |
| X (inside a workflow) | Skip a selected running child |
| R (inside a workflow) | Restart a selected running child |

## Notes

- Workflows require a build that includes the workflow script engine and access to the staged `WorkflowTool` rollout. If either is unavailable, Muse Code omits the Workflow tool and `/workflows`. The current public `aarch64-apple-darwin` package does not include `workflow-script-engine-v8`, so workflows are unavailable in that Apple silicon macOS artifact.
- When the **Workflows** setting is `auto`, Muse Code can propose a workflow if the task has enough independent work to justify the added time and token usage.
- Use workflows for: auditing several subsystems in parallel; comparing independent implementation approaches; researching a question across several sources, then checking the claims; splitting a migration into isolated ownership areas; running an implementation, verification, and synthesis sequence. Keep a task on the main agent when it is a small edit, a short explanation, or a tightly coupled change that needs one continuous line of reasoning.
- A workflow can call up to 1,000 child tasks over its lifetime. The local active-child limit is CPU-derived and capped at 16. A request-array batch wider than the effective limit queues the remaining work. Attempting a 1,001st child call fails the workflow before that child launches. Each child makes its own model calls, so a broad workflow can use substantially more tokens than a normal turn.
- The `/workflows` list shows each workflow's status, elapsed time, token usage, and child progress. **R** inside a workflow is not a general retry for completed or failed children. Press **Esc** or **Left** to return to the previous level, or **Space** to close the control room from any level. The available action depends on the selected row and its current state.
- The workflow continues in the background. Muse Code delivers its completion to the conversation, so you don't need to poll it. Changelog 1.5.5 adds that a background workflow no longer ends the turn: the model keeps working and can start another workflow while the first one runs.
- Give each child a bounded responsibility and define the final deliverable. Isolation gives each child a separate Git worktree and prevents concurrent writes from colliding. Keep read-only children in the shared workspace. Worktree isolation follows the same rules as for subagents: it requires a Git repository and is never applied as a silent fallback.
- Muse Code workflows and subagents are distinct from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex subagents (openai-codex) and OpenCode agents (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/workflows (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [workflows-saved.md](./workflows-saved.md)
- [background-tasks.md](./background-tasks.md)
