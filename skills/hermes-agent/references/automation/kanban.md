# Kanban Multi-Agent

Hermes Kanban is a durable, SQLite-backed task board shared across all Hermes profiles (`~/.hermes/kanban.db`). Every task is a row, every handoff is a row anyone can read and write, and every worker is a full OS process with its own profile identity. Agents drive the board through a dedicated `kanban_*` toolset; humans and scripts use `hermes kanban ...`, `/kanban ...` or the dashboard. Both surfaces route through the same `kanban_db` layer.

## Signature / Usage

```bash
hermes kanban init                       # create the board
hermes gateway start                     # hosts the embedded dispatcher
hermes kanban create "research AI funding landscape" --assignee researcher
hermes kanban watch                      # live events
hermes kanban list
hermes kanban stats
```

Worker turn (tool calls, not CLI):

```text
kanban_show()
kanban_heartbeat(note="halfway through — 4 of 8 files transformed")
kanban_complete(
    summary="migrated limiter.py to token-bucket; added 14 tests, all pass",
    metadata={"changed_files": ["limiter.py", "tests/test_limiter.py"], "tests_run": 14},
)
```

## Options / Props

Worker / orchestrator tools:

| Tool | Purpose | Required params |
|------|---------|-----------------|
| `kanban_show` | Read the current task (defaults to `HERMES_KANBAN_TASK`) incl. `worker_context` | — |
| `kanban_list` | List task summaries (filters: assignee, status, tenant, archived, limit) | — |
| `kanban_complete` | Finish with structured handoff | `summary` and/or `result` |
| `kanban_request_review` | Same-card review; task moves to `review` (not a block) | `summary` |
| `kanban_request_changes` | Reviewer verdict; routes back to original implementer | `reason` |
| `kanban_block` | Stop work: `kind=dependency` (waits in `todo`), `needs_input` / `capability` / `transient` (human) | `reason` |
| `kanban_heartbeat` | Liveness signal | — |
| `kanban_comment` | Append a note to the task thread | `task_id`, `body` |
| `kanban_attach` / `kanban_attach_url` / `kanban_attachments` | Attach (25 MB cap) / list files | file bytes+name / `url` / — |
| `kanban_create` | (Orchestrators) create child tasks; accepts `parents`, `skills`, `goal_mode`, `completion_contract` | `title`, `assignee` |
| `kanban_link` | (Orchestrators) add parent-to-child edge | `parent_id`, `child_id` |
| `kanban_unblock` | (Orchestrators) restore a blocked task to `review` / `ready` / `todo` | `task_id` |

CLI reference:

Adapted (not in the official docs): condensed command synopsis; `--body-file`, `boards export | import` and `repair` added from the v1.0.8 page.

```text
hermes kanban create "<title>" [--body ... | --body-file <path>|-] [--assignee <profile>] [--parent <id>]... [--tenant <name>]
    [--workspace scratch|worktree|worktree:<path>|dir:<path>] [--branch <name>] [--priority N] [--triage]
    [--idempotency-key KEY] [--max-runtime 30m|2h|1d|<seconds>] [--max-retries N] [--goal] [--goal-max-turns N]
    [--skill <name>]... [--model M --provider P] [--completion-contract OWNER/REPO] [--json]
hermes kanban list | show | assign | reassign | edit | promote | diagnostics | link | unlink | claim | comment
hermes kanban complete | block | unblock | archive <id>...
hermes kanban request-review | request-changes | reopen-review
hermes kanban tail | watch | heartbeat | runs | assignees | dispatch | stats | log | context | specify | decompose | gc | swarm
hermes kanban set-model <id> <model> [--provider P]    # "none" clears
hermes kanban schedule <id> [reason] [--until <ISO8601>]  # park in Scheduled; --until auto-wakes at the deadline
hermes kanban notify-subscribe | notify-list | notify-unsubscribe
hermes kanban boards list | create | switch | show | rename | rm [--delete]
hermes kanban boards export [<slug>] [--output <file>] [--no-attachments] [--include-logs]
hermes kanban boards import <file> [--as <slug>]
hermes kanban --board <slug> repair
```

`kanban:` config keys (`~/.hermes/config.yaml`):

| Key | Default | Description |
|-----|---------|-------------|
| `dispatch_in_gateway` | true | Run the dispatcher inside the gateway (env `HERMES_KANBAN_DISPATCH_IN_GATEWAY`) |
| `dispatch_interval_seconds` | 60 | Tick interval |
| `review_dispatch` | true | Spawn assigned profile with bundled `sdlc-review` skill; false for human-only review boards |
| `dispatch_profiles` | unset | Per-home claim allowlist (fail-closed when present but empty/null) |
| `failure_limit` | 2 | Consecutive spawn failures before auto-block (`gave_up`) |
| `max_in_progress` / `max_in_progress_per_profile` | memory-derived / unlimited | Concurrency caps; unset `max_in_progress` derives a default from system memory (`MemTotal / 512 MiB`, clamped 2-8; no cap where memory is unreadable). Live: re-read every dispatcher tick together with `kanban.max_spawn`, no gateway restart |
| `auto_decompose` / `auto_decompose_per_tick` | true / 3 | Auto-run decomposer on Triage tasks |
| `orchestrator_profile` / `default_assignee` | "" | Root-task owner after fan-out / fallback assignee |
| `auto_subscribe_on_create` | true | Resume originating agent on terminal events |
| `notify_in_gateway` | true | Poll and deliver subscriptions from this gateway |
| `done_sub_retention_days` | 30 | GC for stale subscriptions (0 disables) |
| `auto_promote_children` | true | Promote decomposer children with no blockers to `ready` |
| `default_workdir` | unset | Board-level default workspace dir |
| `dispatch_stale_timeout_seconds` | 14400 (4 h) | Reclaim runs without a heartbeat in the last hour |
| `reconcile_orphans` | true | Requeue `running` cards with broken claim bookkeeping |

## Notes

- v1.1.1: the `worker_context` returned by `kanban_show()` is complete up to 100,000 characters; on larger tasks fields are shortened and say which call returns the full text.
- Source: https://hermesagent.com/docs/user-guide/features/kanban (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Gateway-owned workers (v0.23): canonical workers execute through the assigned profile's gateway owner; the local transport carries the dispatcher's exact board database path (custom paths and shared boards assigned to another profile included) and creates no separate transcript writer. A kanban task runs in an isolated managed worker; its `delegate_task` children are reserved by that gateway under the worker's execution (own session listed as a subagent of the card's session, counted against `delegation.max_concurrent_children` / `delegation.max_spawn_depth`, result returned inside the card's turn, ended with the worker; a child is retired, never resumed, if the gateway goes down). Work that must outlive the gateway or needs its own reviewer belongs in child cards (`kanban_create` with `parents`).
- Unknown admissions (v0.23): if the owner or managed worker disappears with an unknown admission while the interpreter bound to the attempt (`worker_bound` event) may still run, the card keeps its run and claim (expired claims, stale heartbeats and runtime limits do not reexecute it; an unavailable owner ledger also pauses reclaim). Once the bound interpreter is dead, the crash sweep closes the run as crashed and returns the card to `ready` (or `review`) under the normal crash budget, which can re-execute effects the lost attempt already had. A run that never bound an interpreter is released the same way once its owner settled the admission and every recorded worker pid is dead (or, with none recorded, its claim expired). `prompt.resolve_unknown` (admission ID + execution generation) settles it the same way and can lead to another attempt: inspect effects and complete or block the card first; unblock a blocked card only when a new attempt is intended. Confirmed timeouts and provider rate-limit results keep their ordinary retry/failure accounting.
- v1.0.3: in the desktop app the board's Project selector lists every agent's Projects, grouped under each agent (Projects belong to one agent; boards are shared). The board records the owning agent (`project_profile`), so a task added while any agent is active still resolves the Project, and its repo, in that agent; boards bound before the owner was recorded keep resolving in the agent that adds the task.
- Dashboard plugin extension: no per-card slot; on the desktop board, plugins add per-card labels via the `KANBAN_CARD_AREAS.badges` contribution area (Desktop Plugin SDK). Backend portability reasoning now lists "Docker / Modal / SSH / a plugin sandbox" as remote terminal backends (Singularity is no longer named).
- Core model: Board (own DB, workspaces, logs; `default` board DB at `~/.hermes/kanban.db`, others `~/.hermes/kanban/boards/<slug>/kanban.db`; slug lowercase alphanumerics/hyphens/underscores, 1-64 chars). Task status: `triage | todo | ready | running | blocked | review | done | archived`. Links promote `todo` to `ready` when all parents are `done`. Tenant is a soft namespace; boards are the hard isolation boundary. Board resolution: `--board`, then `HERMES_KANBAN_BOARD`, then `~/.hermes/kanban/current`, then `default`. Cross-board links are not allowed.
- Workspaces: `scratch` (default, deleted on completion; files declared via `artifacts=[...]` are copied to durable attachment storage first), `dir:<absolute path>` (relative paths rejected), `worktree[:<path>]` (git worktree under `.worktrees/<id>/`); the last two are preserved.
- Dispatcher: reclaims stale claims and dead-PID workers, reaps workers that outlived their finished run (`terminal_worker_reaped`), promotes ready tasks, claims and spawns profiles; one dispatcher sweeps all boards. Workers are launched in a transient systemd scope (`systemd-run --user --scope`); gateway-under-systemd makes the scope mandatory, an unreachable bus is an infrastructure failure that does not advance `consecutive_failures` (`sudo loginctl enable-linger <user>`). `hermes kanban daemon` is deprecated (`--force`); do not run both against one `kanban.db`. Shared `kanban.db` across homes: set `dispatch_profiles` per home and avoid assigning to `default`.
- Worker exit contract: a clean exit while still `running` is a `protocol_violation` (bounded retries, `_PROTOCOL_VIOLATION_FAILURE_LIMIT` default 3, then auto-block); exit `75` (EX_TEMPFAIL) records `rate_limited` and requeues without counting a failure; exit `78` (EX_CONFIG) is a terminal provider error that blocks immediately (`gave_up` with `terminal_provider: true`). Up to two synthetic stop-nudges are injected (`HERMES_KANBAN_STOP_NUDGE=0` disables). Workers get a checkpoint notice near 90% of their iteration budget (`agent.budget_warning_ratio`). Heartbeat at least hourly for long work.
- Unblock lands in `review`, `ready` or `todo`; same-reason re-block `BLOCK_RECURRENCE_LIMIT` times (default 2) routes to `triage` (`block_loop_detected`). Do not `kanban_link` a support card under the parent it is meant to unblock (deadlock; use free-text mention).
- PR completion contracts: `--completion-contract OWNER/REPO` (or exact PR URL; `local-only` default) with `metadata.published_pr` on completion; required checks are verified via the assignee profile's own `gh` login (GitHub Enterprise not covered).
- Live-claim guard: completing a `running` card with a live claim needs the worker itself or `hermes kanban complete <id> --force`. Bulk `complete a b c --summary X` is refused. Completing with unsatisfied parents is refused (`unsatisfied parent dependencies`).
- Follow-up work on a done card: create a new child card with `--parent <done-id>` (created straight into `ready`; parent summary and metadata appear under `## Parent task results`), not a reopened card.
- Orchestrators decide shared design choices once and copy them into every sibling card body; collision hotspots use a `hotspot:` comment convention; colliding branches go to a neutral reconciler card with both as parents.
- Triage: default Auto decomposer uses `auxiliary.kanban_decomposer` plus profile descriptions (`hermes profile describe`, `auxiliary.profile_describer`); Manual mode via `kanban.auto_decompose: false`; `specify` uses `auxiliary.triage_specifier`.
- Per-task extras: `--skill` (skills must be installed on assignee), `--model` / `--provider` override, `--body-file <path>` (or `-` for stdin) instead of `--body` for a multi-line task, `--goal` (Ralph-style judge loop inside the card's worker session; `--goal-max-turns` default 250; budget exhaustion or an unachievable verdict blocks the card; shares the engine with `/goal` but not state), `--idempotency-key` for retried automation, `--max-retries`.
- Scheduled parks (v1.0.0; the v0.23.1 `--scheduled-at` / `scheduled_at` start-time option is no longer documented): `hermes kanban schedule <id> [reason] [--until <ISO8601>]` (or a worker's `kanban_schedule` call with the `until` field, or `SCHEDULED_UNTIL=<ISO8601>` in the `reason`) parks a card in Scheduled, where it waits on time or an outside event and is never dispatched. With a deadline the dispatcher wakes it on the first tick after that time into `ready` (or `todo` while a parent is open) with an `unblocked` event (reason `scheduled deadline elapsed`); a stamp without an offset is read in the configured Hermes `timezone` (server-local when none), a date alone means local midnight, and an unreadable deadline is refused. A park with no deadline is an event-park that only `hermes kanban unblock` ends. `hermes kanban show <id> --json` reports `scheduled_until` (epoch).
- Concurrency caps (`kanban.max_in_progress`, `kanban.max_in_progress_per_profile`, `kanban.max_spawn`) are re-read every dispatcher tick, so an edit takes effect within one `kanban.dispatch_interval_seconds` without restarting the gateway; lowering a cap never stops a running worker. A read the dispatcher cannot trust (empty or unreadable `config.yaml`, a non-mapping `kanban` section, a non-integer cap) keeps the current caps and logs one warning, so a `max_spawn: 0` pause holds through a save. The interval, failure limit, stale timeout, orphan reconcile and default assignee settings are read once at gateway start.
- Respawn guard (v1.0.0 wording): it applies to ready and review cards; `blocker_auth` is judged on the latest ended run's quota/auth/429 error (crashes and rate-limit requeues don't count; completion, unblocking a blocked or scheduled card, a manual reclaim or `hermes kanban assign` to another agent clears it), while `recent_success` and `active_pr` apply to the ready lane only. Reasons: `blocker_auth`, `recent_success`, `active_pr`, `rate_limit_cooldown`, `infrastructure_cooldown` (cooldown `HERMES_KANBAN_RATE_LIMIT_COOLDOWN_SECONDS` default 300). Diagnose with `hermes kanban dispatch --dry-run`.
- `notify-subscribe --notifier-profile` selects the agent that delivers the notification, not the worker assigned to the card (default: the active agent).
- Notifications: gateway `/kanban create` auto-subscribes the origin chat; delivery modes `notify` (default), `notify+wake`, `wake`; waking events: `completed`, `blocked`, `gave_up`, `crashed`, `timed_out`, `review_requested`, `block_loop_detected`. Delivery is profile-owned in multi-gateway setups. Desktop app raises toasts while its event socket is connected.
- Events: lifecycle (`created`, `promoted`, `claimed`, `completed`, `blocked`, `dependency_wait`, `block_loop_detected`, `unblocked`, `archived`), edits (`assigned`, `edited`, `reprioritized`, `status`), worker telemetry (`spawned`, `worker_registered`, `heartbeat`, `reclaimed`, `crashed`, `timed_out`, `stale`, `reconciled`, `respawn_guarded`, `spawn_failed`, `skipped_nonspawnable`, `protocol_violation`, `gave_up`). Runs: one `task_runs` row per attempt with `outcome`, `summary`, `metadata`; downstream children read parents' latest completed run.
- Dashboard: bundled plugin, REST under `/api/plugins/kanban/` (unauthenticated by design on localhost; WebSocket needs the session token). `POST /dispatch?max=…&dry_run=…` nudges the dispatcher and honours `kanban.max_in_progress` and `kanban.max_in_progress_per_profile`; `max` replaces `kanban.max_spawn` only. Do not bind `--host 0.0.0.0` on shared hosts. Single-host by design; no multi-host boards. Swarm topology: `hermes kanban swarm "<goal>" --workers a,b,c --verifier v --synthesizer s`.
- `delegate_task` vs Kanban: delegate_task runs child agents inside one conversation and returns their summaries to it (top-level calls return a handle immediately and the result is posted back as a later message; sessions that cannot receive one, such as one-shot runs, cron jobs and Kanban workers, and nested orchestrators wait in the call; a finished or stopped child continues with `action="continue"`); Kanban is a durable queue where every handoff is a row any agent (or human) can read, with retries, human-in-the-loop and an audit trail (rows persist until the task is deleted; `hermes kanban gc` prunes old events of done and archived tasks). A gateway, TUI or Desktop chat that creates a task is subscribed to its completion and block events by default (a classic CLI, cron or scripted create is not; the result's `subscribed` flag says which); set `kanban.auto_subscribe_on_create: false` to keep new tasks passive (this applies to `kanban_create` and gateway `/kanban create`; existing subscriptions stay, and an explicit `notify+wake` or `wake` subscription still requests a turn). They also coexist inside one run (see the gateway-owned workers note above).
- The v0.23.1 comparison table said "Parent blocks until child returns" for `delegate_task`; the v1.0.0 table says the parent gets a handle at once and the result as a later message, as on the Delegation page.
- Unattended wake turns: a wake turn nobody typed runs unattended, so a command that would ask for approval resolves from `approvals.unattended_mode` (default `deny`) instead of posting an approval card, and it cannot merge a PR, write through `gh api`, publish a release or push to `main`/`master` on its own (pushing a work branch still runs); a message sent into the running wake turn makes it attended again. For `notify-subscribe` run from inside a gateway chat to that same chat, a missing `--user-id` is filled with the turn's sender; without `--thread-id` the subscription targets the caller's own topic or the thread of the task's existing subscription to the same chat (lowest thread id when several, others named on stderr). A Telegram forum topic or Slack DM thread needs no `--parent-chat-id` when a `--chat-type` (`dm`, `group` or `channel`) is stated.
- The `dir:<path>` trust is about which path is used: the dispatcher's worker launcher does not import Python files from the workspace, so a file such as `inspect.py` or a Hermes checkout there cannot replace the installed Hermes or the standard library for the launcher. `unblocked` events also cover `scheduled` cards whose deadline passed (payload `{reason: "scheduled deadline elapsed", status, deadline}`). `skipped_nonspawnable` is also written when a plugin runs the assignee elsewhere. The dashboard plugin opens `kanban.db` through `connect()`, which initializes it on the first read or write in each process.
- Enable orchestration tools in a chat agent with `hermes -p <profile> tools enable kanban [--platform telegram]`; dispatcher-spawned workers receive task-scoped tools automatically.

### v1.0.8 additions

- `hermes kanban boards export|import` moves boards. Import always creates a new board and never merges into the original; if the slug is taken, use the suffixed slug the command prints. Keep the archive private: it includes tasks, comments, history and, unless `--no-attachments` is set, attachments. `hermes kanban --board <slug> repair` checks integrity and can modify the board: for supported index-only corruption it backs up the damaged database and rebuilds the affected indexes; other corruption is reported, not repaired.

## Related

- [Kanban Tutorial](./kanban-tutorial.md)
- [Kanban worker lanes](./kanban-worker-lanes.md)
- [Kanban Multi-Gateway Deployment](./kanban-multi-gateway.md)
- [Delegation](./delegation.md)
- [Persistent Goals](./goals.md)
