# Delegation

The `delegate_task` tool spawns child AIAgent instances with isolated context, inherited tool access and their own terminal sessions. Each child gets a fresh conversation; only its final summary enters the parent's context. Top-level calls run in the background wherever the session can receive a later message: Hermes returns a handle immediately and posts the result back as a new message. One-shot runs, cron jobs, Kanban workers, stateless API requests and inline gateway chats wait for their children inside the call, as does a call made while the background pool is full. Orchestrator subagents wait for their own workers.

## Signature / Usage

```python
# Single task
delegate_task(
    goal="Debug why tests fail",
    context="Error: assertion in test_foo.py line 42"
)

# Parallel batch (up to 10 concurrent by default)
delegate_task(tasks=[
    {"goal": "Research topic A", "context": "Focus on recent primary sources"},
    {"goal": "Research topic B", "context": "Compare the leading explanations"},
    {"goal": "Fix the build", "context": "Project root: /home/user/project"}
])
```

Control actions (synchronous, scoped to the caller's own spawn tree, never consume the spawn cap):

```json
{"action": "list"}
{"action": "steer", "subagent_id": "sa-0-1a2b3c4d", "message": "focus on pricing instead"}
{"action": "stop",  "subagent_id": "sa-0-1a2b3c4d"}
```

`continue` is not a control action in this sense: it starts a new background delegation and is subject to `max_concurrent_children`, `max_spawn_depth` and the spawn pause (see "Approvals, continue and automatic resume (v1.0.0)" under Notes):

```json
{"action": "continue", "subagent_id": "sa-0-1a2b3c4d", "message": "now add tests for it"}
```

## Options / Props

Per-task fields: `goal`, `context`, `images` (up to 8 local paths / `http(s)` / `data:image/...` URLs), `output_schema` (JSON Schema the final answer must validate against), `group` (only when `delegation.independent_completions` is on; the schema then marks it required on every task), `background`. `delegate_task` has no `role` parameter in v1.0.0: a call that still passes one is accepted and the value is ignored, and the runtime decides from depth (a child keeps the `delegation` toolset while its depth is below `max_spawn_depth`).

`delegate_task` has no model-facing `toolsets` or per-task model parameter; children inherit the parent's enabled toolsets.

`delegation:` keys in `~/.hermes/config.yaml`:

| Key | Default | Description |
|-----|---------|-------------|
| `max_iterations` | `null` (unlimited) | Optional cap on tool-calling turns per child; same values as `agent.max_turns` (a positive integer caps; `null`, `"unlimited"`, `"none"`, `"inf"`, `0` or `-1` mean no limit). A capped child that exhausts it returns `exit_reason: max_iterations`, `truncated: true` |
| `max_concurrent_children` | 10 | Parallel children per batch (floor 1, no ceiling); larger batches return a tool error unless `max_tasks_per_call` (default 0 = this value) is raised; `max_cost_usd_per_call` (default 0 = no ceiling) stops starting queued tasks after that spend |
| `independent_completions` | false | Results land per completion unit / group instead of one message per call (start a new session after changing) |
| `worktree_isolation` | false | Per-child git worktree `<repo>/.worktrees/subagent-<id>` on branch `hermes-subagent/subagent-<id>` |
| `max_spawn_depth` | 1 | Tree depth (1 = flat, every child is a leaf; 2 lets children spawn leaf grandchildren) |
| `orchestrator_enabled` | true | `false` makes every child a leaf regardless of `max_spawn_depth` |
| `resumable_ttl_hours` | 48 | How long a stopped child stays continuable after a restart, its worktree kept |
| `max_resumable` | 32 | Resumable children per agent whose worktree is kept (oldest unpinned first) |
| `auto_resume` | false | Opt-in: the gateway resumes limit- or restart-stopped background children itself (spends tokens unattended) |
| `auto_resume_deadline_minutes` | 360 | Give up (one failure to the parent) this long after a child's first stop |
| `oneshot_max_children` | 2 | Total children for `hermes chat -q` / `--oneshot` (0 = unlimited) |
| `model` / `provider` | inherit parent | Child model / provider |
| `base_url` / `api_key` / `api_mode` | | Direct endpoint (`api_mode`: `chat_completions`, `codex_responses`, `anthropic_messages`; auto-detected from URL) |
| `request_overrides` | | Per-child API kwargs; `extra_body` deep-merged one level; works on all resolution branches |
| `child_timeout_seconds` | 0 | Opt-in inactivity cap (floor 30s); 0 or negative = none |
| `surface_child_process_notifications` | false | Show child background-process notifications in the parent chat |
| `inherit_mcp_toolsets` | true | When an integration narrows a child's toolsets, the parent's MCP toolsets stay available; `false` respects the narrower list |
| `subagent_auto_approve` | false | `true` grants a child's approval-needing commands without asking (it does not forward requests to chat); by default the noninteractive callback normally denies them. Leave off for untrusted tasks |
| `max_summary_chars` | 24000 | Cap on the summary returned to the parent; a smaller context budget can shorten it further, `0` removes only the static cap. Save large results to a file and return its path |
| `compression_threshold_tokens` | 0 (off) | Absolute cap on a child's compaction trigger (at least 16000 to enable) |
| `backend` | `default` | Delegation strategy (`default` \| plugin strategies `model_map` / `profile_routes`); settings under `delegation.backends.<name>` |
| `gateway_mode` | `auto` | `auto` \| `inline` \| `background` (alias `async`): whether gateway sessions join children inside the turn (see Notes) |

Related: `auxiliary.review.{provider,model}` pins the `/review` model.

```yaml
delegation:
  model: "google/gemini-flash-2.0"
  provider: "openrouter"
```

## Notes

- v1.1.1: results carry a `checks` record built from the subagent's tool results (`runs` with `exit_code`, `passed`, `current`, and `files_changed`). `passed` is true only for checks joined by `&&` (optionally after `cd`) exiting 0; pipes, `;`, `|| true`, redirects and similar are unverified (`null`). Run a check yourself only when it is missing, failed, unverified or stale, or after you change files.
- v1.1.1: large fan-outs: `delegation.max_tasks_per_call` above `max_concurrent_children` accepts longer lists with a rolling window; `max_cost_usd_per_call` stops starting queued tasks after that spend; tasks may carry a `key` (duplicates refuse the call) and a call may set `fail_fast: true`. Launch order is not guaranteed; result order is by `task_index`.
- v1.1.1: repeating an unconfirmed side-effect call after auto-resume is refused (`status: "blocked"`, `exit_reason: "blocked_by_effect_fence"`); re-sending a `delegate_task` under the same tool call id returns the original receipt (`replayed: true`), kept 7 days.
- v1.1.1: one-shot runs: a batch exceeding the remaining `oneshot_max_children` allowance starts no children and reports how many slots are left.
- Source: https://hermesagent.com/docs/user-guide/features/delegation (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Subagents know nothing: pass everything needed in `goal` / `context`. `context` and `goal` arrive as the subagent's first user message, context first, kept verbatim through context compression; its system prompt carries nothing task-specific, so subagents of one parent (and, with v1.0.8 named routes that set `instructions`, subagents on one route) share an identical prompt prefix and can read each other's prompt cache. If the parent has a workspace, the child's system prompt embeds project context files (`.hermes.md` > AGENTS.md chain > CLAUDE.md > `.cursorrules`; SOUL.md excluded), each capped at `context_file_max_chars` or 20,000 characters when unset.
- `output_schema`: child gets one bounded correction turn on validation failure; result gains `schema_valid` and, on failure, `schema_errors` / `schema_note` while keeping `status: completed` with the raw text in `summary`.
- Blocked for leaf subagents: `delegate_task`, `clarify`, `memory`, `send_message`, `cronjob_manage` (named `cronjob` in v0.23.1), `desktop_project` (v1.0.8). A child above the leaf depth keeps `delegate_task` when `max_spawn_depth` is 2 or more. Both roles keep `execute_code`.
- Resolution order for children: `delegation.base_url` (unless `delegation.provider` is a native-SDK provider: `bedrock`, `vertex`, `google`, `google-genai`), then `delegation.provider`, else parent provider and credential pool; `delegation.model` applies in all cases (a `delegation.provider` with its own default model supplies it when `delegation.model` is empty). A pinned child never falls back to the global fallback chain.
- Background process lifetime: a child's background processes die when it finishes (unless started with `persist_on_release=true`); use `process_manage(action="wait" | "kill" | "handoff", ...)` (handoff up to 3 per child) before returning. Unread results are attached as `unread_completions`; still-running ones named in `orphaned_processes`.
- Timeouts: no wall-clock cap by default; a stale-progress monitor (450s idle, 1200s inside a tool) interrupts frozen children and returns `status: "timeout"` with metadata (`timeout_seconds`, `timed_out_after_seconds`, `last_event_age`, `timeout_phase`). Background delegations also get a 120s grace and a terminal `stalled` event (`stalled_after_quiet_seconds`, `stall_threshold_seconds`, `stall_phase`, `stall_grace_seconds`). A `[delegation budget warning]` is steered at ~80% of an idle window. Zero-call timeouts write `~/.hermes/logs/subagent-timeout-<subagent_id>-<timestamp>.log` (config snapshot, toolsets, prompt and schema sizes, activity summary, stack traces).
- Durability: completion events are stored in `state.db` before delivery; a process restart does not resume a running child unless `delegation.auto_resume` is on (recorded `unknown`; the child stays continuable with `action="continue"` for `delegation.resumable_ttl_hours`). A child that completed before the restart and whose result is still pending delivery is restored and delivered through the owning session's normal checks. For durable work use `cronjob_manage` (action=`create`) or `terminal(background=true, persist_on_release=true)` (outlives its session; a gateway or host shutdown still ends it). Gateways acknowledge completion only after adapter admission; crash/restart delivery is at least once.
- Stopping one child: `delegate_task(action="stop", subagent_id=...)` interrupts its synchronous workers first. It returns `status="interrupted"` and `exit_reason="interrupted"`; if it produced text, `summary` keeps its last message and the interrupt placeholder goes in `error`. The unit reports under the normal delivery rules once its other children finish.
- Stopping the session: when the gateway records an explicit stop (`/stop`, also from a connected CLI or TUI, `/new`, `/reset`, or the last viewer closing the session), it suppresses delivery for each still-running completion unit with at least one child registered in durable storage: the whole unit's late result is saved but queues no turn or note, even after a restart. A standalone CLI `/stop` interrupts children without suppressing delivery.
- Failures are surfaced in CLI, gateway chat (even with `tool_progress` off) and the tool result (`status: "failed"` plus `error`).
- Steering: `steer` is queued, not delivered; undelivered text surfaces as `pending_steer` or `missed_steer`. Gateway RPC `subagent.steer` / `subagent.interrupt` accept only the exact spawning UI session.
- Live transcripts: `<hermes_home>/cache/delegation/live/<delegation_id>/task-<n>.log` plus `manifest.json`, pruned after 7 days (`tail -f` works).
- Worktree isolation is git-only and local-terminal-only; otherwise silently degrades. Result gains `worktree` (`path`, `branch`, `commits`, `dirty`, `pruned`, `inspection_failed`); empty clean worktrees are pruned.
- `/review [extra instructions]` spawns a full-privilege background reviewer over the last 10 user/assistant messages; distinct from `/refine` (reviews conversation to update memory and skills). `/agents` (alias `/tasks`) lists background delegations; TUI overlay and classic CLI monitor via Ctrl+T / F6 with steer and stop controls.
- Worker cost strategy: keep the parent on a frontier model and pin `delegation.model` to an inexpensive one; the pin is global, so use kanban's per-task model override for quality-sensitive subtasks.

### Approvals, continue and automatic resume (v1.0.0)

- Approvals from background children: a background child that needs approval for a command after the parent's turn has ended still asks in the chat the parent was started from (on messaging platforms the approval card or the plain-text `/approve` prompt appears there; `/approve`, `/deny` or a tap answers it). A card raised while the parent was still replying stays answerable after the parent finishes; `/stop`, `/new` or the child finishing withdraws open prompts. Where no chat can show the prompt (API-server runs, webhooks, local viewers) the child's command is refused with an explicit "no approval channel" result, never reported as pending.
- Continue a finished child: `{"action": "continue", "subagent_id": "sa-0-1a2b3c4d", "message": "now add tests for it"}` gives a child that already returned its result a follow-up. The child is rebuilt on the same route (model, provider, agent) and toolsets, its history is loaded from its saved transcript, and `message` becomes its next turn; it keeps its `subagent_id` and session and runs as a new background delegation with its own `delegation_id`. A still-running child is refused with a pointer to `steer`, and so is a child whose inherited route now resolves to a different provider or endpoint. Only the owning conversation (or an ancestor in its spawn tree) can continue a child; background processes it started are gone, so it gets a fresh terminal that starts in the directory and worktree the child stopped in. A continue is an ordinary dispatch (a closed chat, `max_concurrent_children`, `max_spawn_depth` and the spawn pause refuse it like a spawn); it is not offered in one-shot sessions or managed worker sessions. A `stop` recorded on the pending claim keeps the child from starting (the continue reports `interrupted`); once the child registers, a stop requests a cooperative interrupt. If the store is busy and the stop cannot be recorded or delivered, the child may still run. If the child's run record cannot be written (a busy or failing `state.db`), the continue does not run and reports `error`; continue the child again.
- Resumable after a restart or crash: every child keeps a durable record in the agent's `state.db`, so `continue` works after a gateway restart, hard kill or crash. A child that did not complete and was not stopped by you or its parent is resumable; its completion entry carries `resume_mode` (`AUTO_AT`: usage/rate limit with a reset time or transient provider errors, wait until `failure_resets_at`; `AUTO_ON_BOOT`: gateway shutdown, crash or hard kill, check git state and the last tool before re-running side effects; `ON_FIX`: credits, auth, model access, account policy or request-shape errors, fix the cause first; `REPAIR_THEN_CONTINUE`: the conversation no longer fits or an image/reasoning part is rejected, repair the transcript first; `HANDOFF`: a provider safety refusal, another model or the parent takes over), and a limit failure also carries `failure_resets_at` (and `usage_limit` on a plan window). A resumable child's worktree is kept from the startup worktree sweep for `delegation.resumable_ttl_hours` (default 48), at most `delegation.max_resumable` (default 32) per agent; when the pin ends the sweep archives the tree to `refs/hermes/archive/` before removing it.
- Automatic resume (`delegation.auto_resume: true`, opt-in, default `false`): the gateway continues stopped background children itself through the same claim and `continue` path, with a message naming the real cause, checking every agent it serves every 15 seconds under that agent's own configuration, credentials and `state.db`. `AUTO_AT` children resume once their reset time has passed and `AUTO_ON_BOOT` children once the gateway is back; `ON_FIX`, `REPAIR_THEN_CONTINUE` and `HANDOFF` children, children you or the parent stopped, children whose stop did not promise a resume, expired records, records whose worktree pin was dropped by `max_resumable` and nested children never resume. While waiting, the child shows as `waiting_to_resume` in `delegate_task(action='list')` and the parent gets no completion; the parent hears once per child (the resumed result, or ONE terminal failure) and the scheduler gives up after 2 automatic attempts, after `delegation.auto_resume_deadline_minutes` (default 360) since the first stop, when the limit's reset is known to land after that deadline, or on a permanent reason. Only `delegate_task(action='stop', subagent_id=...)` on the waiting child, the parent continuing the child itself, or the parent conversation being stopped (`/stop`), reset (`/new`), closed or deleted cancels a waiting resume. A spawn whose goal exactly matches a waiting child's goal is refused with a tool error naming that `subagent_id` (the guard is off when `auto_resume` is off). The resume message tells the child not to repeat a last tool call whose result is unrecorded and to finish with a result starting with `BLOCKED:` naming that call. Resumes stay within `delegation.max_concurrent_children`, run on the parent conversation's own model route, and children waiting on the same reset start one per provider endpoint per pass (15 s apart). Cost: a resumed child spends tokens with nobody watching, and so does the parent turn its result starts.
- Other v1.0.0 changes: subagents have no iteration limit by default (v0.23.1: 250), so a child that stops making progress is caught only by the inactivity guards (heartbeat staleness monitor, and `child_timeout_seconds` when opted in); `/review` routes like any other subagent (on `delegation.model` / `delegation.provider` when set, otherwise the main model) unless `auxiliary.review` is set, inherits up to eight loaded skills, and in a session that cannot receive a later message runs inside the command and prints its result; worktree cleanup now archives a worktree holding commits or uncommitted edits to a `refs/hermes/archive/…` ref and removes it with its branch kept (the entry's `note` gives the `hermes worktree restore` command; with `worktrees.archive_dirty: false` such a worktree stays on disk); a background child's final result runs as the parent's turn in CLI, TUI, Desktop and web sessions whether or not a viewer is attached (after the chat has closed, results still eligible for delivery become notes for the next turn instead), and a result with a failed child wakes the parent at most three times in a row while nobody is watching; the `/reload-mcp` command is written `/reload mcp`; background delegations summaries print as `**Background delegations:** 1` rows on gateway platforms and the classic CLI prints only the count when attached to a gateway session; Desktop lists every live worker in a scrolling section (its Simple interface mode hides it).

### Delegation strategies, finite runs and inline mode (new in v0.23)

- Strategies: with the default strategy `delegate_task` has no per-task model parameter. The official `advanced-delegation` plugin adds `model_map` (named options each with description and provider/model, the model picks per task) and `profile_routes` (each child runs as one of your agents with its model, credentials, skills and persona), plus `hermes delegation config` and `/delegation`. While either is active, `delegation.model` / `delegation.provider` are inactive. The model sees only configured names and descriptions; each routed result carries `route` (backend, option/profile, provider, model, reasoning effort, speed tier, `fallback_activated: true` when a fallback took over). Listing a profile in `profile_routes` lets this profile's subagents use that profile's credentials, credential pool, `SOUL.md` and terminal policy.
- Failures are explicit: a missing or unavailable backend makes `delegate_task` return a tool error and start no subagent (never a silent run on the default route). A task its backend cannot route (unknown option, unsupported parameter, missing agent, unoffered `service_tier`, unknown `reasoning_effort`, missing credentials) is refused alone with `status: "error"` and `route.refused: true`. A model route without `fallback_providers` uses `delegation.fallback_providers`; `[]` on the route disables fallback.
- Switching back: `/delegation default` saves `delegation.backend` and applies from the next session (`/new`); `/delegation <backend> --now` rebuilds the current chat's tools at its next turn (one prompt-cache miss). Without the plugin: `hermes config set delegation.backend default`.
- Desktop: **Settings → Model → Subagents** edits the same keys for the agent chosen under **Applies to**; it affects only subagents launched after **Apply**.
- Finite chat runs (`-Q`, `chat --oneshot`, or a query with non-TTY stdio): `delegate_task` waits for its children and returns results in the same turn (no opt-in). Interactive TTY chat keeps background delegation. A one-shot's schema omits the live-control parameters (`action`, `subagent_id`, `message`). `approvals.single_query_mode` and delegation limits still apply; joining does not auto-approve commands.
- `delegation.gateway_mode`: `auto` joins children inside the turn when the messaging chat's resolved `display.interim_assistant_messages` is off (chats with interim messages on, the API server, local sessions and webhooks keep background delegation); `inline` joins for every gateway session; `background` keeps background delegation everywhere. An inline session's schema omits the live-control parameters; `/stop` or a follow-up under `busy_input_mode: interrupt` stops the children. The periodic "still working" notice (`agent.gateway_notify_interval`, 180 s) is controlled by `display.long_running_notifications`. The mode is pinned per session: changes apply from `/new`. Listing `delegate_task` in `tools.tool_search.defer` turns inline off for that session.
- Cancellation (changed in v0.23): follow-up messages and stopping the current turn (Ctrl+C, Esc, the Desktop/TUI Stop button, an ACP cancel) do not cancel background children; the `/stop` command (gateway or CLI) or closing/resetting the owning session does. When the CLI or TUI connects to a gateway, the gateway owns the session: when the last viewer exits or runs `/new` (a TUI resume switch counts too), background children are interrupted at once and new ones are blocked while the session is closing; a plain detach (closing Desktop, a dropped connection, exiting while another viewer is attached) cancels nothing. In v0.23, a completion arriving while no viewer is attached is written into the session as a note instead of starting a turn (messaging chats are unchanged); v1.0.0 changed this: the result runs as the parent's turn whether or not a viewer is attached, and a closed chat gets a note only for results still eligible for delivery, for example a completion queued before the close (see "Stopping the session" above). A watch-pattern notice, the early per-task failure notice and a manual cron run's result are also notes while no viewer is attached.
- `/review` on the gateway reads the last 10 messages from the stored transcript when the agent was released after `agent.agent_cache.idle_ttl_secs` (default one hour).

### Migration (v0.22 -> v0.23): cancellation wording

- v0.22.2 listed Ctrl+C / Esc / the Stop button / an ACP cancel together with `/stop` as ending background children; v0.23.1 says those only end the turn and only `/stop` or session close/reset ends the children.

### v1.0.8 additions

- Named routes can set `instructions` (added to the system prompt of every child on the route) and `toolsets` (intersected with the parent's tools, so it can only remove tools; a cap that leaves no tool refuses the task).
- If a named provider has no usable sign-in when a child starts, the route's configured backups are tried in order with the backup's model and endpoint; with no usable backup the task reports the error. An OpenRouter key in the environment is not a backup for a named subscription. Leave the child route unset to follow the parent's active provider.
- A failed child wakes an unattended parent at most three times in a row.

## Related

- [Code Execution](./code-execution.md)
- [Kanban Multi-Agent](./kanban.md)
- [Cron Jobs](./cron.md)
