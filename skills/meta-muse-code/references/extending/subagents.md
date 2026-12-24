---
source: https://dev.meta.ai/docs/muse-code/extending#multi-agent
---

# Subagents and multi-agent

Distribute a large job across a team of agents that work in parallel, and steer them from one place. A lead session spawns child agents, hands each a bounded task, and keeps managing the group while they run.

## Signature / Usage

Snippet taken from https://dev.meta.ai/docs/muse-code/agents (Replace the default subagent section):

```bash
-c agents.execution_capacity=17
```

That setting runs the lead and up to 16 subagents at once. `agents.execution_capacity` can also be set from 1 through 64 in `settings.json`.

## Notes

- A **subagent** is a child agent that the lead spawns for one bounded task. Children share the lead's checkout unless the lead requests worktree isolation for that child. Ask for isolated worktrees when parallel children may write, and keep read-only children in the shared checkout.
- An isolated child gets a Muse Code-managed Git worktree. The request can be rejected when the current profile, workspace, provider, or Git state cannot support isolation. It never silently falls back to the shared checkout.
- The `--subagent-worktree-isolation` launch flag remains accepted for compatibility. It does not force every child into a worktree; isolation is still selected per child.
- Use subagents when a job splits into tasks that are each bounded, independently verifiable, and would otherwise contend for the same files. Keep the work on one agent when the steps are strictly sequential.
- To give children their own instructions, model, reasoning effort and tools, define [custom agents](./agent-definitions.md).
- Steer the agents: run `/subagents` to view running and past subagents. Run `/tasks` to manage direct subagent tasks and use the actions available for the selected row. The lead also manages children through its native subagent tools.
- One agent tree can execute eight agents at once by default, including the root agent. Set `agents.execution_capacity` from 1 through 64 in `settings.json` to change the limit. An unconfigured `ultra` root uses 64.
- A spawn attempted when the tree is full is rejected. An accepted child can still wait for a host scheduler slot before it starts.
- Children can spawn grandchildren. Every descendant shares the same root-tree capacity.
- Cancellation is cooperative: a cancelled child that never reaches a checkpoint keeps running, and one mid-write finishes that write.
- The runtime journals every spawn, status change, and control action, so you can answer "which child did what, and when" after the run. A child commits changes only when its task explicitly asks it to.
- Muse Code subagents are distinct from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex subagents (openai-codex) and OpenCode agents (opencode-usage).
- Source inconsistency: https://dev.meta.ai/docs/muse-code/agents says the default is 64 when the lead runs at `max` or `ultra` effort, and changelog 1.4.0 says new sessions at `max` allow 64 concurrent agents; https://dev.meta.ai/docs/muse-code/extending#multi-agent names only `ultra`.
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

### Background observer agents

Alongside the main session, Muse Code runs a team of background observer agents. Each one watches a single axis of quality, and can insert a short advisory into the main agent's next turn without an interruption. An observer never answers for you: it proposes, a reconciler decides, and only an accepted proposal reaches the main agent.

| Observer | Role |
| --- | --- |
| Memory recall | Surface a note from local project [memory](https://dev.meta.ai/docs/muse-code/configuration#local-memory) relevant to the next reply. |
| Skill recall | Surface a project [skill](./skills.md) the task should load first. |
| Goal tracking | Hold the agent to a declared [goal](https://dev.meta.ai/docs/muse-code/interactive#goals-loops) and decline to close the turn until the work is done. |
| Verification | Check that the agent ran the work it claims it finished. |

- All four observers, including verification, are on by default. Rollout gates and your [settings file](https://dev.meta.ai/docs/muse-code/configuration#settings-file) can still disable them.
- Changelog 1.4.24 says "The skill and verify reminders are now off by default" and can be turned back on in `/plugins` or with `plugins.skill-reminder.enabled` and `plugins.verify-reminder.enabled` in `settings.json`. The official pages do not say how these reminders relate to the skill recall and verification observers.
- Observers add token usage: each enabled observer makes its own model calls, so the default set of four adds token usage in addition to the main session.

## Related

- [agent-definitions.md](./agent-definitions.md)
- [custom-agents-model-request.md](./custom-agents-model-request.md)
- [skills.md](./skills.md)
- [overview.md](./overview.md)
