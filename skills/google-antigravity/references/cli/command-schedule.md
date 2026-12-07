---
source: https://antigravity.google/docs/commands/schedule
---

# /schedule

Set a one-time timer or a recurring cron schedule that wakes the agent with an instruction, without blocking the conversation while it waits.

## Signature / Usage

App:

```prompt
/schedule in 10 minutes, check whether the deploy to staging finished and summarize any errors
```

CLI:

```prompt
/schedule every weekday at 9am, run git fetch, list stale local branches, and summarize open PR reviews
```

Timer with early-cancel condition:

```prompt
/schedule wait up to 5 minutes for the test subagent to report back, then check its results either way
```

Recurring:

```prompt
/schedule every 2 minutes for the next 30 minutes, poll the CI status for PR #482 and tell me when it goes green
```

## Options / Props

One-shot timer parameters of the `schedule` tool:

| Parameter | Description |
| --- | --- |
| `DurationSeconds` | Seconds to wait before firing. |
| `Prompt` | Instruction delivered to the agent when the timer fires. |
| `TimerCondition` | Optional early-cancel condition: `never` (default), `any` (any incoming message), or the ID of a specific subagent or background task. |

Recurring cron parameters:

| Parameter | Description |
| --- | --- |
| `CronExpression` | Standard five-field cron expression, such as `*/5 * * * *` for every five minutes. |
| `Prompt` | Instruction delivered on each trigger, suffixed with the iteration number. |
| `MaxIterations` | Optional cap on the number of triggers. Defaults to unlimited. |
| `IsDaemon` | Optional. When `true`, the schedule keeps firing after the agent’s current task is done. |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- A schedule runs as a background task in the current conversation: non-blocking (the agent ends its turn instead of idling in `sleep`), wakes the agent with your instruction as a high-priority notification, and is conversation-scoped. For standing jobs that outlive a session use a sidecar or `/automation`.
- The agent picks timer or cron mode (mutually exclusive) from your instruction. A matching `TimerCondition` message cancels the timer early and itself wakes the agent. Set `IsDaemon` only for an independent standing job; non-daemon schedules are tied to the creating task. At `MaxIterations` the agent is notified that the schedule completed.
- App: appears as a **Timed** or **Scheduled** step moving from **Pending** to **Fired**, or **Active** to **Completed**. CLI: appears in the `/tasks` panel and the status line task count; in Task Manager select with arrow keys, k kills, x removes finished entries, Enter shows details. You can also ask the agent to list or cancel its schedules.
- This is distinct from Claude Code scheduled routines and loops (anthropic-claude-code-extend).
- Source: https://antigravity.google/docs/commands/schedule (retrieved 2026-12-07)

## Related

- [command-automation.md](./command-automation.md)
- [command-goal.md](./command-goal.md)
