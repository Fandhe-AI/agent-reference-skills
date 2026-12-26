# Cron Jobs

Schedule tasks to run automatically with natural language or cron expressions. Hermes exposes cron management through a single `cronjob_manage` tool (agent-facing call shape `cronjob_manage(action=...)`; older sessions may use the alias `cronjob`) instead of separate schedule/list/remove tools. The gateway daemon ticks the scheduler every 60 seconds and runs due jobs in fresh isolated agent sessions.

## Signature / Usage

```bash
# In chat
/cron add "every 1h" "Summarize new feed items" --skill blogwatcher

# Standalone CLI
hermes cron create "every 2h" "Check server status"
hermes cron create "every 1h" "Use both skills and combine the result" \
  --skill blogwatcher \
  --skill maps \
  --name "Skill combo"
```

```python
cronjob_manage(action="create", ...)
cronjob_manage(action="list")
cronjob_manage(action="update", job_id="...")
cronjob_manage(action="pause", job_id="...")
cronjob_manage(action="resume", job_id="...")
cronjob_manage(action="run", job_id="...")
cronjob_manage(action="cancel", job_id="...")
cronjob_manage(action="remove", job_id="...")
```

## Schedule formats

| Kind | Examples |
|------|----------|
| Relative delay (one-shot) | `in 30m`, `in 2h`, `in 1d` |
| Interval (recurring) | `30m`, `every 30m`, `every 2h`, `every 1d`, `every hour` |
| Natural day/time (recurring) | `every monday 9am`, `weekdays at 9am`, `weekends at 10am`, `daily at 7am`, `monday, wednesday at 9am` |
| Cron expression | `0 9 * * *`, `0 9 * * MON-FRI`, `0 */6 * * *` |
| ISO timestamp (one-shot) | `2026-03-15T09:00:00` |

Times accept `9am`, `9:30pm`, `14:00`, bare 24-hour hours (`at 7`), `noon`, `midnight`. Natural day/time forms compile to cron expressions and require `croniter` (installed by default).

| Schedule type | Default repeat |
|---------------|----------------|
| One-shot (`in 30m`, timestamp) | 1 (runs once) |
| Interval / cron expression | forever |

Override with `repeat=5` on `cronjob_manage(action="create", ...)`.

## CLI / chat commands

```bash
hermes cron list
hermes cron pause <job_id_or_name>
hermes cron resume <job_id_or_name>
hermes cron run <job_id_or_name>
hermes cron cancel <job_id_or_name> [--reason "..."]   # stop the current run, schedule untouched
hermes cron remove <job_id_or_name>
hermes cron edit <job_id_or_name> [...flags]
hermes cron status
hermes cron tick                          # needs a running gateway for agent jobs
hermes cron runs [job-id] --limit 20      # alias: history
hermes cron incidents                     # filter: --state detected|alerted|resolved|closed; ack <id>
hermes cron doctor                        # read-only fleet health check; exits 1 while any finding stands
hermes pause [--reason ...]               # global emergency stop (hermes resume lifts it)
```

Chat equivalents: `/cron list | pause | resume | run | remove | edit <job_id> ...`.

Per-job timezone and catch-up (new in v0.23):

```bash
hermes cron create "0 9 * * 1-5" --timezone Asia/Hong_Kong "HK market open brief"
hermes cron create "0 9 * * 1-5" --timezone America/New_York "US market open brief"
hermes cron edit market-open --grace-minutes 0    # never catch up: skip a missed occurrence
hermes cron edit market-open --grace-minutes 180  # run up to 3h late
hermes cron create "0 7 * * 1-5" "Morning brief" --catch-up off   # a stale brief is useless: skip
hermes cron edit <job> --catch-up on                                # always run once on return
```

Edit flags: `--schedule`, `--prompt`, `--skill` (repeated replaces list), `--add-skill`, `--remove-skill`, `--clear-skills`, `--pin` / `--unpin`, `--provider` / `--model`, `--reasoning-effort`, `--workdir`, `--continuity` / `--no-continuity`. Create-only: `--paused [--paused-reason ...]`, `--no-agent --script <file>`, `--deliver <target>`, `--name`, `--interpreter`.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `prompt` | string | Task instruction. Must be self-contained: cron runs in a fresh session. |
| `schedule` | string | One of the schedule formats above. |
| `name` | string | Job name; all mutating verbs accept the name (case-insensitive) in place of the hex ID. Exact ID wins; ambiguous names are refused with candidate IDs. |
| `skills` | list | Skills loaded in order before the prompt; the v1.0.8 examples use `skills=[...]` for a single skill too (the CLI flag stays `--skill`). `update` with `skills=[]` removes all. |
| `deliver` | string | Delivery target (see below). Default `origin` on messaging platforms, `local` on CLI. |
| `repeat` | int | Run-count limit. |
| `workdir` | string | Absolute existing directory. Injects `AGENTS.md` / `CLAUDE.md` / `.cursorrules` into the system prompt and sets the cwd of `terminal`, `read_file`, `write_file`, `patch`, `search_files`, `execute_code`. Empty string clears it. |
| `enabled_toolsets` | list | Per-job toolsets (e.g. `["web", "file"]`); wins over the `cron` platform config from `hermes tools`. |
| `script` | string | Pre-run script (must resolve inside `$HERMES_HOME/scripts/`). |
| `no_agent` | bool | Script-only job: stdout delivered verbatim, no LLM. |
| `context_from` | string / list | Job ID(s)/name(s) whose most recent completed output is prepended to the prompt. |
| `continuity` | bool | Inject the job's own previous output into each run (stored as reserved `self` entry in `context_from`). |
| `attach_to_session` | bool | Make delivery continuable (reply into the delivered brief); overrides `cron.mirror_delivery` for this job. |
| `pinned` | bool | Lock the current main model onto the job (agent may set only when the user asks). |
| `paused` / `paused_reason` | bool / string | Create paused (canary). |

### Remember a cursor between runs

Use a job's notepad for small pieces of state, such as the last processed issue ID. Use the **job ID** from `hermes cron list`, not its display name:

```bash
hermes cron notepad JOB_ID set cursor 42
hermes cron notepad JOB_ID get cursor
hermes cron notepad JOB_ID list
hermes cron notepad JOB_ID delete cursor
```

A scheduled agent sees nonempty notes in its prompt. Don't store secrets here. Advance the cursor only after processing succeeds. Each value can hold 16 KiB of UTF-8 text, with 64 KiB total per job including keys. Removing the job clears its notes.

The Markdown files under `cron/output/JOB_ID/` are separate from notes and execution history. Hermes keeps the newest 50 per job by default. Set `cron.output_retention` to a nonpositive number only if you manage cleanup yourself.

To re-arm a one-shot job, use `hermes cron resume JOB_ID --at 2030-01-01T09:00:00Z` with your desired future timestamp, **or** `hermes cron resume JOB_ID --run-now`. This changes the scheduled run, unlike a manual test fire.

### Jitter

Jobs that share a cron schedule all start in the same second, which can trip a provider's rate limit. `--jitter-seconds N` (0–3600) starts each scheduled run of that job a fixed 0–N seconds after its slot:

```bash
hermes cron edit nightly-digest --jitter-seconds 300   # start somewhere in the first 5 minutes
hermes cron edit nightly-digest --jitter-seconds 0     # back to starting on time
```

The delay is never early and never moves the schedule: the 09:00 run is still the 09:00 run, the next one is still at its usual time, and each job keeps the same delay for a given slot across gateway restarts (it comes from the job, the slot and a random value stored once per profile). It is capped below the job's catch-up window, so a delayed run is never counted as missed. Until its delay passes the job simply is not due yet, so `hermes cron cancel` has nothing to stop and `hermes cron pause` still applies.

The agent sets the same thing with the `jitter_seconds` field of the `cronjob_manage` tool. Only cron-expression schedules are spread: one-shot reminders and `every` intervals run exactly, manual runs (`hermes cron run`, Run now) start immediately, and a job fired by an external scheduler provider is not delayed again.

## Delivery targets

| Option | Description |
|--------|-------------|
| `origin` | Back to where the job was created |
| `local` | Save only to `~/.hermes/cron/output/` |
| `telegram`, `discord`, `slack`, `whatsapp`, `signal`, `matrix`, `mattermost`, `email`, `sms`, `homeassistant`, `dingtalk`, `feishu`, `wecom`, `weixin`, `bluebubbles`, `qqbot` | Platform home channel (`qqbot` is the official plugin and uses `QQBOT_HOME_CHANNEL`) |
| `telegram:123456`, `telegram:-100123:17585`, `discord:#engineering` | Specific chat / topic (`chat_id:thread_id`) / channel. On the job's own origin chat a `telegram:<chat_id>` target keeps the topic the job was created in (Telegram and Slack only); `telegram:-100123:1` is the forum's General topic and posts top-level even when the job was created in a topic |
| `inbox` | The Desktop/Web Inbox: the run's own session, unread, continuable. Default for jobs created in a Desktop/Web chat (not Bot Chat) |
| `bot-chat`, `bot-chat:<profile>` | Deliver into an agent's Bot Chat session as a real message (same machine only; never included in `all`) |
| `all` | Every connected home channel, resolved at fire time |
| `telegram,discord`, `origin,all` | Comma-separated fan-out (de-duplicated by platform, chat_id, thread_id) |

The agent's final response is delivered automatically; the agent does not send messages itself. For a successful run, a reply of just `[SILENT]` suppresses delivery; the bracketed marker also works at the start of the response or on its own last line, but a mention inside a sentence does not (output still saved locally). `[CRON_FAILURE]` alone on the first line declares the run failed. Output is wrapped with a "Cronjob Response" header/footer unless `cron.wrap_response: false`.

## Config keys (`~/.hermes/config.yaml`, `cron:`)

| Key | Default | Description |
|-----|---------|-------------|
| `model` / `model_provider` | unset | Cron-fleet default for unpinned jobs. Resolution: per-job pin, then `cron.model`, then main agent model. |
| `preflight` | true | Pre-dispatch validation (provider key, skills, delivery targets, MCP servers). Failure sets `last_status: blocked_config`, alerts once, makes no LLM call. |
| `allow_agent_scheduling` | false | Let scheduled agents use `cronjob_manage`. Managed settings apply to cron even when the profile has no `config.yaml`, except this key: it stays off until the file exists (an empty mapping `{}` is enough to use the managed value). |
| `require_restart_safe_scope` | false | Under systemd, fail closed when `systemd-run --user --scope` cannot be created. |
| `failure_nudge_threshold` | 3 | Consecutive failures before a review nudge; 0 disables. |
| `retry_unreachable` | true | Automatic re-runs at 5, 15, 30 minutes after a transient network/DNS failure before any model call. |
| `failure_repeat_alert_hours` | 6 | Reminder cooldown for the same failing error signature; 0 = alert every failing run. |
| `catch_up_missed` | true | Fire once for a slot missed during a gateway gap. |
| `misfire_grace_minutes` | 10 | Hosted-scheduler catch-up grace; 0 disables. |
| `wrap_response` | true | Header/footer around delivered output. |
| `delivery.notify` | true | Notification flag on cron deliveries. |
| `mirror_delivery` | false | Make cron deliveries continuable (thread-preferred; Slack `slack.cron_continuable_surface: in_channel` for flat). |
| `script_timeout_seconds` | 3600 | Pre-run script timeout (env `HERMES_CRON_SCRIPT_TIMEOUT` wins). |
| `cleanup_timeout_seconds` | 10 | Post-run cleanup bound; 0 = legacy unbounded. |
| `media_send_timeout_seconds` | 300 | Per-attachment upload bound (env `HERMES_CRON_MEDIA_SEND_TIMEOUT`). |
| `bot_chat_delivery_timeout_seconds` | removed in v0.23 | Retired: Bot Chat deliveries are admitted to the target agent's running gateway and tracked by receipt; config migration v51 removes the key |
| `standalone_send_timeout_seconds` | 60 | Standalone sender bound. |
| `max_parallel_jobs` | unset | Limit total cron concurrency. |

## Notes

- v1.1.1: Hermes schedules jobs on its own for time-bound things you mention and says so in one line. Tiers: a job you asked for that only messages you is checked by the approval model (`auxiliary.approval`) and saved with an undo command; jobs Hermes suggests are shown on one card after its reply; jobs that act outward (other chats, scripts, write-capable toolsets) always get their own card, as does every edit. Cards ignore `approvals.mode`. Set `cron.proactive: false` to stop proposals (and new suggested automations). Unattended surfaces (cron, `hermes chat -q`, kanban workers, API server) save at once.
- v1.1.1: a self-created job that only messages you without named toolsets runs with the read-only toolsets among `web`, `search`, `x_search`, `vision`, `session_search` enabled for `cron`. A non-empty `enabled_toolsets` also gets every enabled MCP server unless it names specific servers or includes `no_mcp`; `[]` means no tools.
- v1.1.1: source-job output, pre-check script output and monitor change blocks reach the prompt whole up to 100,000 characters (`context_from` sources share it, at least 8,000 each); beyond that the prompt names the file with the full text. Desktop **Routines** lists external-scheduler routines under **External scheduler**.
- Source: https://hermesagent.com/docs/user-guide/features/cron (pinned to v1.0.3, retrieved 2026-12-13; tool name, `[SILENT]` rule, notepad and jitter updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Per-job timezone (v0.23): `--timezone <IANA zone>` pins the cron expression to that zone's wall clock (stays at 09:00 across that zone's DST changes); omit it (or `--timezone ""` on edit) to inherit the agent `timezone:` (one agent can serve several markets). The run-time line the job's prompt carries (`[CURRENT RUN TIME: ...]`) is stated in the pinned zone, and `hermes cron list`, `/cron list` and `cronjob_manage(action="list")` show the pinned zone next to the schedule. An offset-less one-shot timestamp is read in the job's zone; one with its own offset is already an instant. Changing the zone recomputes `next_run_at` at once. No effect on `interval` jobs.
- Catch-up (v0.23): a missed cron occurrence runs late only inside a window of half the job's period, clamped to 2 minutes-2 hours; `--grace-minutes` (0-1440; `0` never catches up; `""` restores the computed window) overrides it per job and only applies to cron expressions. `--catch-up on|off` (agent tool `catch_up: true|false`; Desktop editor "Missed runs") overrides `cron.catch_up_missed` per job, beats `--grace-minutes`, and makes a one-shot fire once late instead of being dropped after its 120-second grace. Every passed-over slot is booked as a `missed ×N` row in the execution ledger (visible in `hermes cron runs <job>` and run history).
- `hermes cron cancel <job>` (v0.23) stops only the current run; the job stays enabled and its next fire is unchanged. Script jobs get the whole process tree terminated (`SIGTERM` to the process group, then `SIGKILL` after a grace period); agent jobs have the turn interrupted at its next checkpoint. It is a request recorded against the run's execution id; the run books a `cancelled` row with its reason, sends no failure notice and does not count toward the failure streak. Also `POST /api/cron/jobs/{id}/cancel`, the agent's `cronjob_manage` action `cancel`, and **Stop** in the Desktop job header. Removing a job cancels its live run ("job removed while running"). Cancelling an idle job is a no-op; a cancel cannot roll back side effects.
- `hermes cron run` requests a real run now, not a dry run (v1.0.8). A local script can finish before the CLI returns, even without a running gateway; the request can also be forwarded, queued or skipped, so check the reported outcome before retrying. It is an extra fire (v0.23): the scheduled run still happens and the `repeat` count is not spent; it exits nonzero for a known synchronous execution failure (background dispatch is not a terminal verdict). `hermes cron tick` runs one scheduler pass and exits but never starts a gateway: with none running, agent jobs are skipped with a logged reason (in `hermes cron list`) without advancing or penalising their schedule, and fire on the next tick after `hermes gateway start`; `no_agent` script jobs still run from a bare tick.
- Admission recovery (v0.23): agent-backed runs keep their fire identity until output and a durable delivery handoff are recorded; the scheduler reconciles unfinished receipts each tick (also after an owner restart), hands a known terminal result to the delivery queue without re-running the agent, and leaves delivery interrupted after a send claim `unknown` (not retried). An interrupted execution or an unfindable prepared fire stays paused for operator review; paused jobs are never auto-resumed.
- Bot Chat delivery: admitted to the target agent's running gateway; an agent with no Bot Chat gets one on first delivery. If that gateway is not running, or refuses the delivery for its own state (draining for a restart or update, compression busy, a full queue), nothing was handed over: the output is parked under its receipt ID in `cron/bot_chat_pending/` and a later tick hands it to the gateway once (oldest first), and the run shows `delivery_queued` meanwhile; a refusal about the delivery itself (for example a permission error) is recorded `delivery_failed` with the reason and is not retried. Cron never starts its own Bot Chat turn. For agent jobs the run settles to `ok` once the gateway hands the send to the bot (accepted, not answered; `last_delivery_queued` keeps the receipt) and a refused hand-off settles to `delivery_failed`; script-only (`no_agent`) deliveries stay `delivery_queued`. The `hermes chat -c "Bot Chat"` fallback of v0.22 is gone; the `cron/bot_chat_pending/` directory is now the park-and-retry lane described above (v1.0.0 docs).
- Script jobs (v0.23): `script` is always a file, never a command line; `--script "echo hi"` is refused at creation (write it to `~/.hermes/scripts/hi.sh` and pass `hi.sh`).
- Cron-run sessions cannot create more cron jobs unless `cron.allow_agent_scheduling: true`; then `deliver: origin` is resolved at create time to the creating job's concrete target.
- Each run model: per-job pin, `cron.model`, main model at fire time. Per-job reasoning effort (`none` ... `ultra`) via `--reasoning-effort`; not exposed on the agent tool. A pinned job never falls back to `fallback_providers`; credential-pool rotation applies to all jobs.
- No-agent example: `hermes cron create "every 5m" --no-agent --script memory-watchdog.sh --deliver telegram --name "memory-watchdog"`. Empty stdout = silent tick; non-zero exit or timeout = error alert; `{"wakeAgent": false}` on the last stdout line skips the agent (default `true`). `.sh`/`.bash` run under bash, others under the current Python interpreter; subprocess env is sanitized. Credentials go through `terminal.env_passthrough` (Hermes-managed provider credentials cannot be declared).
- `cronjob_manage(action="run")` is asynchronous in a chat that supports asynchronous replies (returns a handle; result re-enters the conversation); an optional `prompt` adds one-shot `## Run Context`. CLI `hermes cron run`, `hermes -z`, cron child sessions and Kanban workers run synchronously.
- Storage: `~/.hermes/cron/jobs.json`, outputs `~/.hermes/cron/output/{job_id}/{timestamp}.md`, execution ledger `~/.hermes/cron/executions.db` (states `claimed` / `running` / `completed` / `failed` / `unknown`; unknown attempts are never rerun). Not an exactly-once guarantee. Manage jobs via tool / CLI / `/cron`, not by editing `jobs.json`. Lock file `~/.hermes/cron/.tick.lock`.
- `last_status: delivery_failed` is distinct from `ok` and does not count toward `failure_streak`; adapters without positive send evidence are recorded as `last_delivery_unverified`.
- Quota hold: when a subscription provider reports a closed usage window with a retry-after hint, the job is parked (`quota_hold_until`) with one alert.
- Under systemd each due job runs in an external worker (`python -m cron.scheduler`) in a transient user scope; without a user session it degrades to no cgroup isolation. Kanban workers always require the scope.
- Cron store not writable (ENOSPC / EROFS / EACCES): due jobs are skipped, not double-fired later; surfaced by `hermes cron status`, `hermes doctor`, home-channel notices, and metrics `hermes.cron.store.writable` / `hermes.cron.store.skipped_runs`.
- Desktop **Save paused** creates the routine paused for review before **Resume**. Desktop reads `GET /api/cron/jobs/paused/{draft_id}` to identify the machine and the actual profile, then sends one POST with `paused: true` guarded by `expected_install` and `expected_profile`; if the destination changed or an older server lacks the route, it stops rather than creating an enabled routine. If the response is lost, retry in the same sheet on the same machine: an unchanged retry opens the original routine; a changed draft must be edited in **Routines**. A new sheet is a new draft, so check the list first; a retry cannot restore a deleted or expired routine.
- Prompts are scanned for prompt-injection and credential-exfiltration patterns at create/update time.
- Event-triggered cron (webhook route with `cron_job` set) is documented on the webhooks messaging page.

- Inbox delivery (`inbox`, v1.0.0): files each run's own session into the agent's Inbox (a sidebar entry in the Desktop and Web apps with an unread badge); nothing is copied, and read state is the session's normal unread watermark. A run that compressed is filed at its live tip. A job created from a Desktop or Web chat that is not the canonical Bot Chat, with `deliver` omitted or `origin`, delivers to `inbox` (it used to write a note into the creating chat); Bot Chat jobs keep Bot Chat delivery and CLI/TUI jobs keep the local-chat note. A script-only (`no_agent`) job writes no run session, keeps its old default, and an explicit `inbox` target on one is refused at create or update. A fire that fails before its run session exists sends its notice to the chat that created the job. Replying to a finished item makes it an ordinary chat on that surface (the frozen cron policy is rebuilt once and that one turn re-sends the prompt prefix uncached); a still-running item stays read-only, and a reply from the CLI or TUI keeps the run read-only.
- Failed delivery stays visible (v1.0.0): each failed send opens or refreshes one `delivery_failed` incident per job and target (`hermes cron incidents`); one `ran, but delivering its result failed: <reason>` notice goes to the job's `failure_deliver` when set, otherwise to the home channel of the platform that refused when that is a different destination (the refusing target is never sent to again), throttled like failure pings (`cron.failure_repeat_alert_hours`); acking the incident silences it and the next clean send resolves it. A send cut off by a gateway exit says the result `may not have been delivered`. `last_delivery_error` survives `[SILENT]` / `no_change` ticks, and `hermes cron runs` prints each run's delivery outcome (`delivered`, `NOT delivered`, `unknown (may have arrived)` for a send cut off mid-way, which is never retried, `delivery pending`, `not delivered: no target`, `nothing sent`, `notice withheld`); when the delivery queue file exists but cannot be read, a failed send shows as `failed or cut off (queue unreadable)` and a log warning names the file. With `continuity=true` the injected previous-output block says so when the previous message was refused, had no target or was never confirmed; for a send cut off mid-way it says the message may already have arrived and that missing confirmation alone is no reason to resend it.
- A home channel saved in `config.yaml` for a platform whose plugin is not loaded in that agent cannot be reached by `all` or the origin-less `origin` fallback; the run reports it in `last_delivery_error` and logs one warning naming the platform and the fixing command.
- Wrapped deliveries: replying to a wrapped delivery gives the agent the quoted report marked as a past scheduled delivery, so its action items are not treated as a new request; a long delivery split into several messages is marked on every part; unwrapped deliveries (`wrap_response: false`) carry no marker. The wrapper footer now says "To stop or manage this job, send me a new message (e.g. "stop reminder Morning feeds")." and the header carries `(job_id: <id>)`. A single job can override the global setting; an override on the job always wins, a job without one follows `cron.wrap_response`:

```bash
hermes cron create "0 8 * * *" "Morning briefing" --no-wrap-response   # deliver raw
hermes cron edit <job_id> --wrap-response                               # force the wrapper on
hermes cron edit <job_id> --inherit-wrap-response                       # follow the global setting again
```

  Through the `cronjob_manage` tool set `wrap_response` to `on`, `off` or `inherit` (omitting it keeps the job's current setting; a new job inherits). The dashboard API accepts `true`, `false` or `null` (inherit); any other value, including the string `"false"`, is rejected rather than stored.
- A shipped agent distribution can carry both kinds of job in one `cron/jobs.json`: jobs that pin `timezone` fire on that zone's wall clock for every installer, jobs without it follow each user's own `timezone:`. Leave `timezone:` out of the shipped `config.yaml` if users should keep their own zone (`hermes profile update` preserves a user's `config.yaml` by default). Install and update reject a shipped job whose `timezone` is not an IANA zone and name the job; give every shipped job a stable `id`, because update matches on it:

```json
{
  "jobs": [
    {"id": "premarket0001", "name": "pre-market", "prompt": "US pre-market update before the 09:30 NYSE open.",
     "schedule": "0 9 * * 1-5", "timezone": "America/New_York", "deliver": "origin"},
    {"id": "morningbrf01", "name": "morning-brief", "prompt": "My personal morning brief.",
     "schedule": "0 7 * * *", "deliver": "origin"}
  ]
}
```

- Attachments (v1.0.0): each attachment's timeout grows by 1.5x the time the file takes to upload at 128 KB/s (at most one hour), because a platform answers an upload only once the whole file has arrived; text-only sends keep the configured value.
- `[SILENT]`: a whole reply that is a damaged marker also stays silent (one dropped, extra, swapped or wrong letter such as `[SLENT]`, a missing closing bracket, padding or invisible characters inside the brackets, code formatting, or a reply cut off mid-marker such as `[` or `[SIL`); a reply with any other words (`[SLENT] extra words`) or a different bracketed word (`[URGENT]`, `[SILVER]`) is delivered.
- A run in which every tool call was refused before it ran (a plugin `pre_tool_call` block, a guardrail or scope, or a terminal command the approval policy or a terminal guard refused) is recorded as failed automatically; a run where at least one tool ran, a text-only run, a call that execution middleware answered without running the tool, and a call with invalid JSON arguments are unchanged. The failed run's line in `cron/usage_audit.jsonl` still records the tokens used.
- Retries: a turn that fails closed because the session store stayed locked before any tool ran re-runs after 1 and 5 minutes (a failure after a tool may have run is never re-run). Jobs with a pre-run `script`, monitor jobs (`monitor_script` / `monitor_url`) and manual run-nows are never re-run this way. Any run that gets past the transient gate resets the retry ladder.
- A worker or gateway that spans an in-place `hermes update` keeps the code it booted on: the post-run bookkeeping path (status, next run, execution ledger, incidents, failure notice) is loaded at import, and delivery targets are resolved once before the job body, so the run is always recorded, and its delivery handed off, on the generation that started it. `hermes cron runs` rows also show what happened to the run's message (`delivery=delivered`, `NOT delivered`, `nothing sent`, ...).
- Fresh thread per run: a job created inside a Telegram topic (or another thread) keeps delivering to that topic because its origin pins it; set `platforms.telegram.extra.cron_fresh_thread_per_run: true` to give such jobs a fresh thread per run too (Telegram forum topics; a Discord job created in a thread keeps delivering there). It only affects deliveries back to the job's own topic; an explicit `chat_id:thread_id` target is never overridden.
- Authenticated `curl`: a `curl` that sends an `Authorization` header built from a secret variable is blocked for every host, `api.github.com` included. For GitHub API calls from a scheduled job use `gh api ...` in the prompt, or put the request in a script under `~/.hermes/scripts/` and give it a token through `terminal.env_passthrough` under a name of your own (e.g. `MY_GITHUB_PAT`); `GITHUB_TOKEN` and `GH_TOKEN` are Hermes-managed and never passed through. Skill bodies attached with `--skill` get the looser assembled-prompt scan.
- Script credentials come from the owning agent's `config.yaml` (variable name) and that agent's `.env` (value), resolved through that agent's secret scope on multi-agent gateways; one agent's `.env` credentials never reach another agent's scripts. Also, the output excerpt of a finished manual run that re-enters the conversation is included only for `deliver: local` jobs and for runs whose delivery failed on every target; the desktop routine dialog is now in the Agents pane.

### Migration (v0.22 -> v0.23): Bot Chat delivery timeout removed

- `cron.bot_chat_delivery_timeout_seconds` (v0.22 default 600) is retired; there is no cron-side turn left to time out. Config migration v51 removes the key with a one-time note. See the Bot Chat delivery note above and the Updating page's gateway-owned session runtime section for legacy `cron/bot_chat_pending/*.json` records.

## Related

- [Delegation](./delegation.md)
- [Kanban](./kanban.md)
- [Heartbeat](./heartbeat.md)
- [Loops](./loops.md)
