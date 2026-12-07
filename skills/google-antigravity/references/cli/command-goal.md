---
source: https://antigravity.google/docs/commands/goal
---

# /goal

Run a complex, long-running objective autonomously. The agent keeps working, verifying, and fixing until it's confident the goal is fulfilled, instead of yielding after each step.

## Signature / Usage

```prompt
/goal Migrate the auth package from session cookies to OAuth2 and make sure all unit and integration tests pass
```

Cancel by telling the agent:

```text
Stop the current goal. I'll take it from here.
```

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Goal mode: Antigravity blocks premature stops and prompts the agent to audit its work and continue; before concluding the agent maps every deliverable of your request to concrete evidence (file contents, test results, build logs). There is no iteration cap; the goal ends when the agent declares it complete or you ask it to stop. It doesn't force continuation while subagents or background tasks it depends on are running. It changes only stopping behavior, not tool permissions or artifact review policies.
- Mechanism: the text after `/goal` is recorded; each time the agent tries to finish, a **goal stop hook** checks whether the goal is active and reminds the agent of time spent, continuation count, and the original request; the agent re-reads the request, builds a deliverable checklist, and verifies each against real output. This hook is internal to goal mode and is not the same as Claude Code hooks (anthropic-claude-code-extend) or Codex hooks (openai-codex).
- Only one goal is active per conversation; a new `/goal` cancels the previous one. App: an **Active Goal** indicator appears above the composer and the side panel lists goals as **Active**, **Completed**, or **Cancelled**. CLI: use `/tasks` to monitor background shell commands, timers, or subagents.
- Write goals with explicit, verifiable completion criteria: name the evidence (for example "`npm run build` exits with zero errors"), scope the work, run `/plan` or `/grill-me` first for big changes, and pair with `/schedule` for periodic progress reports.
- Source: https://antigravity.google/docs/commands/goal (retrieved 2026-12-07)

## Related

- [command-grill-me.md](./command-grill-me.md)
- [command-schedule.md](./command-schedule.md)
- [modes.md](./modes.md)
