---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Goals and long-running loops

Set a goal for work that spans many turns, or schedule a recurring prompt with `/loop`.

## Signature / Usage

```
/goal <objective>       # set the session goal
/goal                   # show the current goal
/goal edit <objective>  # revise it
/goal pause             # pause goal tracking
/goal resume            # resume it
/goal clear             # drop the goal
```

```
/loop 10m /run-tests          # every 10 minutes, run the /run-tests skill
/loop "0 9 * * 1-5" standup   # weekdays at 9am (5-field cron)
```

## Notes

- With a goal set, the runtime keeps the agent working toward it. After a turn finishes, the runtime queues a follow-up to continue unfinished work, and it prompts the agent to `report_progress` if the agent goes about 10 model steps without one. The goal reminder also holds the agent to a requirement-by-requirement completion check before it declares the goal done. When you interrupt a turn with `Esc`, Muse Code automatically pauses an unfinished goal, and `/goal resume` restarts it.
- `/loop` schedules a recurring prompt as a cron job. It accepts a shorthand interval (`5m`, `1h`, `2d`) or a full 5-field cron expression (`minute hour day-of-month month day-of-week`, local time). With no cadence, it defaults to every 10 minutes.
- The bundled command creates recurring jobs with `fire_when_active_run: false`. An occurrence that lands during an active run is skipped, and the job remains scheduled for its next eligible occurrence. Skipped occurrences are not queued or replayed. Recurring jobs auto-expire after 7 days.
- Source inconsistency: changelog 1.4.0 says a new `/loop` job "now runs until you delete it instead of stopping on its own after about a week", while the source page still gives a 7-day expiry. Don't rely on expiry: delete a loop you no longer need.
- A scheduled prompt can be a plain instruction or a `/skill` invocation, and Muse Code passes it through verbatim.
- There is no dedicated loop-monitor panel. A loop is an ordinary scheduled job the agent manages with its cron tools. Pair it with a `/goal` if you want the runtime to hold progress to a defined outcome.
- Muse Code skills and `/loop` are distinct from Claude Code skills and `/loop` (anthropic-claude-code-extend), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) features.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [background-tasks.md](./background-tasks.md)
- [slash-commands.md](./slash-commands.md)
