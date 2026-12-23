# Cron Troubleshooting

Diagnose Hermes cron issues in four categories: timing, delivery, permissions, and skill loading.

## Signature / Usage

```bash
hermes cron list                    # states, next_run times
hermes cron run <job_id>            # request a real run now; may send messages
hermes cron tick                    # manually trigger a tick (needs a running gateway)
hermes cron edit <job_id>           # fix configuration
hermes logs
hermes skills list
```

Disable response wrapping:

```yaml
cron:
  wrap_response: false
```

Skill ordering:

```bash
/cron add "0 9 * * *" "..." --skill context-skill --skill target-skill
```

## Options / Props

Schedule expressions:

| Expression | Evaluates to |
|------------|--------------|
| `0 9 * * *` | 9:00 AM every day |
| `0 9 * * 1` | 9:00 AM every Monday |
| `every 2h` | Every 2 hours from now |
| `in 30m` | 30 minutes from now (one-shot) |
| `30m` | Every 30 minutes (recurring) |
| `2025-06-01T09:00:00` | June 1, 2025 at 9:00 AM UTC |

Delivery target requirements:

| Target | Requires |
|--------|----------|
| `telegram` | `TELEGRAM_BOT_TOKEN` in `~/.hermes/.env` |
| `discord` | `DISCORD_BOT_TOKEN` |
| `slack` | `SLACK_BOT_TOKEN` |
| `whatsapp` / `signal` / `matrix` | Gateway configured |
| `email` | SMTP configured in `config.yaml` |
| `sms` | SMS provider configured |
| `local` | Write access to `~/.hermes/cron/output/` |
| `origin` | Chat where the job was created |

## Notes

- Jobs fire from the gateway's ticker (every 60 s); a plain CLI chat session does not fire cron jobs. A local Desktop attaches to this machine's gateway, which ticks every local agent's cron store; an SSH-connected Desktop's remote backend runs its own ticker over every agent on that host.
- `hermes cron tick` never starts a gateway: with none running it skips agent jobs (logged, shown in `hermes cron list`) until the next tick after `hermes gateway start`.
- State `[completed]` may mean the repeat count is exhausted; one-shot schedules (`in 30m`, `in 1d`, ISO timestamps) disappear after firing.
- The upstream guide (still at v1.0.8) lists bare `30m`/`1d` as one-shot; the user-guide Cron page states bare durations are recurring and one-shots need the `in` prefix — this page follows the user guide.
- Jobs use the local timezone.
- Delivery targets are case-sensitive; misconfigured targets silently drop output (job still runs). Bot needs permissions: Telegram admin in group/channel, Discord send permission, Slack `chat:write`.
- A successful run with no output sends nothing. `[SILENT]` suppresses delivery when it is the whole reply, at its start, or on its own last line, not when it is mentioned mid-sentence; use prompts like "respond with only [SILENT] if nothing changed".
- Relay-fronted platforms (Hermes Cloud / Team Gateway): the running gateway is the only sender. `hermes cron run <id>` forwards to the gateway via the api_server (`POST /api/jobs/{id}/run`), which needs `api_server` enabled with an `API_SERVER_KEY` (16+ characters). On every platform a manual run is a real run that may send messages: run it only if it is safe to repeat its effects, and check the CLI outcome and `hermes cron runs <id>` before retrying. The CLI `run` command has no `--prompt` (`edit --prompt` changes the stored job); for one-run context, ask the agent to use `cronjob_manage(action="run", job_id="…", prompt="…")`.
- Cron runs with `cronjob`, `messaging`, and `clarify` toolsets disabled; skills relying on them will not work.
- Skill names are case-sensitive and must match the folder name; skills must be installed on the scheduler machine.
- Script paths must exist (`~/.hermes/scripts/...`).
- Inactivity timeout default 600 s (`HERMES_CRON_TIMEOUT`, `0` for unlimited).
- File-based locking: duplicate gateway processes cause delayed or skipped jobs. Jobs live in `~/.hermes/cron/jobs.json` (`chmod 600`, user-owned).
- Logs: `~/.hermes/logs/agent.log`, `~/.hermes/logs/errors.log`.
- Jobs due together can run concurrently (v1.0.8); stagger schedules or set `cron.max_parallel_jobs` to a positive limit for the agent (it limits concurrent work, not the number of jobs you can schedule). Filter large script output at the script level.
- Source: https://hermesagent.com/docs/guides/cron-troubleshooting (v1.0.3, retrieved 2026-12-13; `[SILENT]` rule, `cron run` behavior and concurrent execution updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

## Related

- [automate-with-cron](./automate-with-cron.md)
- [cron-script-only](./cron-script-only.md)
