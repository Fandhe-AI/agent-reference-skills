# Cron Scheduling

Schedule recurring agent tasks and deliver results to a messaging channel.

Adapted (not in the official docs): the create example and the lifecycle commands of the Cron page in one block (`edit` and `tick` left out); `<job_id_or_name>` is written `<job-id>` and short comments are added. `/sethome` is from the Messaging page.

```bash
hermes cron create "every 2h" "Check server status"

# List all scheduled jobs
hermes cron list

# Pause / resume a job
hermes cron pause <job-id>
hermes cron resume <job-id>

hermes cron run <job-id>

# Stop the job's current in-flight run (the schedule is untouched)
hermes cron cancel <job-id>

# Remove a job
hermes cron remove <job-id>

# Check scheduler status
hermes cron status
```

```bash
# Set a home channel for cron result delivery (inside a messaging session)
/sethome
```

## Notes

- Cron jobs run via the gateway process; `hermes gateway` must be running (or installed as a service) for scheduled tasks to execute.
- Delivery default: `origin` (back to where the job was created) on messaging platforms, `local` (`~/.hermes/cron/output/`) on the CLI. A platform name such as `--deliver telegram` uses that platform's home channel (`/sethome`).
- For a successful run, a reply of just `[SILENT]` suppresses delivery; the marker also works at the start of the response or on its own last line, but a mention inside a sentence does not. Failed jobs always deliver.
- `hermes cron create` takes the schedule and the prompt as positional arguments (schedule e.g. `"0 9 * * *"`, `"every 2h"` or `"every monday 9am"`) and repeatable `--skill` flags to attach skills to the job.
- To spread jobs that share a cron schedule, `hermes cron edit <job-id> --jitter-seconds N` (0-3600, `0` turns it off) starts each scheduled run a fixed 0-N seconds after its slot; it applies only to cron-expression schedules, not to manual runs.
- To keep small state between runs, use the job notepad: `hermes cron notepad JOB_ID set cursor 42` (also `get`, `list`, `delete`; takes the job ID, not the name; no secrets). A scheduled agent sees nonempty notes in its prompt.
- To re-arm a one-shot job, use `hermes cron resume JOB_ID --at <future ISO-8601 time>` or `--run-now`.
- Use `hermes cron tick` to run one scheduler pass and exit (for a system crontab or other external scheduler). The gateway must be running: agent jobs execute inside the gateway, and a tick never starts one. With no gateway up, agent jobs are skipped with a logged reason and fire on the next tick after `hermes gateway start`; `no_agent` script jobs still run from a bare tick.
- `hermes cron cancel <job-id>` (v0.23) stops only the current run: script jobs get the process tree terminated, agent jobs are interrupted at their next checkpoint, and the job stays enabled. `hermes cron remove` also cancels a run in flight. `hermes cron run` requests a real run now, not a dry run. It is an extra fire and does not spend the `repeat` count, unless the scheduled slot is already due (then it is that scheduled run); a script job can finish before the CLI returns, and a request can also be forwarded, queued or skipped, so check the reported outcome before retrying.
- The agent-side tool is `cronjob_manage` (single tool with `action="create" | "list" | "update" | "pause" | "resume" | "run" | "cancel" | "remove"`; older sessions may use the alias `cronjob`); the toolset name is `cronjob`. Agents launched by the scheduler cannot use `cronjob_manage` by default (`cron.allow_agent_scheduling: false`; a managed value for this key takes effect only once the profile has a `config.yaml`).
- For a watchdog that needs no LLM, see `cron-script-only.md`.
- v1.0.0: a job can pin its own zone (`--timezone America/New_York`, or omit / pass `--timezone ""` on edit to inherit the agent's `timezone:`); the `[CURRENT RUN TIME: ...]` line in the prompt is stated in the pinned zone, and `hermes cron list` shows the zone next to the schedule. `hermes cron runs` prints each run's delivery outcome (`delivered`, `NOT delivered`, `unknown (may have arrived)` for a send cut off mid-way, which is never retried, `failed or cut off (queue unreadable)` for a failed send when the delivery queue file exists but cannot be read, `delivery pending`, `not delivered: no target`, `nothing sent`, `notice withheld`); a failed send opens a `delivery_failed` incident (see `hermes cron incidents`). New delivery target `inbox` (Desktop/Web Inbox: the run's own session, unread and continuable; the default for jobs created in a Desktop/Web chat); `qqbot` delivery needs the `qqbot` plugin; `telegram:<chat>` on the job's own origin chat keeps the topic the job was created in, `telegram:-100123:1` posts to the forum's General topic top-level.
- Source: https://hermesagent.com/docs/user-guide/features/cron (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
