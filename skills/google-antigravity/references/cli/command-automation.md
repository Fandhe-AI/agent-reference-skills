---
source: https://antigravity.google/docs/commands/automation
---

# /automation

Set up a scheduled background automation by describing it to the agent, instead of writing `sidecar.json` by hand.

## Signature / Usage

```prompt
/automation every Monday at 9am Pacific time, check my open pull requests and list any with failing checks
```

Guided setup:

```prompt
/automation
```

More examples:

```prompt
/automation every weekday at 9am in New York, triage new GitHub issues and label them by severity
```

```prompt
/automation every night at midnight UTC, run the integration test suite and summarize any failures
```

## Options / Props

`/automation` compared with `/schedule`:

|  | `/automation` | [`/schedule`](https://antigravity.google/docs/commands/schedule) |
| --- | --- | --- |
| **Best for** | Recurring jobs such as daily reports, nightly maintenance, and triage | Timers, CI polling, and check-ins during a task |
| **Surfaces** | Antigravity App and Antigravity Web ([Remote Agents](https://antigravity.google/docs/remote-agents#automations-and-swarm)) | Antigravity App, Antigravity CLI, and Antigravity IDE |
| **Schedule** | Cron expression pinned with `CRON_TZ=<IANA zone>` | One-time timer or cron loop |
| **Lifetime** | Persists across sessions and restarts until you turn it off | Current conversation |
| **Context** | Local automations in Antigravity App can continue in the same conversation (**Same conversation each run**, default in the **Automations** tab) or start a fresh one (**New conversation each run**); cloud automations on Antigravity Web start a fresh conversation on each run | Wakes the existing agent with its full conversation history |
| **Where it lives** | `~/.gemini/config/sidecars/<automation-id>/sidecar.json` locally in Antigravity App, or in your cloud environment on Antigravity Web—both managed in the **Automations** tab | A tool call the agent makes for you |
| **Permissions** | Scoped `agent_permissions` recorded after a test run | The current conversation’s permissions |

## Notes

- Available on: Antigravity App (local automations) and Antigravity Web (cloud automations on Remote Agents), not the CLI. Cloud automations require Google AI Pro, Google AI Ultra, or an eligible work plan with **Hosted remote agents** enabled.
- Background automations were formerly called Scheduled Tasks. Automations created with `/automation` start a fresh conversation each run unless you ask to reuse the same conversation.
- Flow: the agent asks a cadence (**Hourly**, **Daily**, **Weekly**, or **Custom cron schedule**), the day and time, converts it into a five-field cron expression prefixed with `CRON_TZ=<IANA zone>` (for example `CRON_TZ=America/Los_Angeles 0 9 * * 1`), refines a self-contained prompt, creates the automation at `~/.gemini/config/sidecars/<automation-id>/sidecar.json`, and optionally runs a test now to record needed permissions in `agent_permissions`.
- New automations start under **Paused** in the **Automations** tab until turned on; **Create with Prompt** there opens a conversation with `/automation` prefilled. Once on, **Run Now** starts a run immediately. Automations run on Flash by default; choose Flash Lite, Flash, or Pro in the tab.
- Unattended runs automatically deny anything that would normally ask for approval, which is why the test run matters. Grants should be scoped, such as `command(gh issue list)`, `read_file(/abs/path)`, `write_file(/abs/path)`, `mcp(<server>/<tool>)`, or `read_url(github.com)`, not bare or wildcard grants. Review them before turning the automation on.
- `sidecar.json` fields (`arguments`, `agent_permissions`) are documented at https://antigravity.google/docs/sidecars#automations.
- Antigravity automations are unrelated to Claude Code routines (anthropic-claude-code-extend) or Codex automations (openai-codex).
- Source: https://antigravity.google/docs/commands/automation (retrieved 2026-12-23)

## Related

- [command-schedule.md](./command-schedule.md)
- [command-goal.md](./command-goal.md)
