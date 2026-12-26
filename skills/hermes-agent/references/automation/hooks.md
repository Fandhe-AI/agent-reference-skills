# Hooks

Hermes has four hook systems that run custom code at lifecycle points: gateway hooks, plugin hooks, shell hooks and outbound webhooks. Hook callback errors are isolated and logged; directive/control hooks can change flow, transforms can replace content, and a shell `pre_tool_call` hook can block or fail closed.

## Signature / Usage

| System | Registered via | Runs in | Use case |
|--------|---------------|---------|----------|
| Gateway hooks | `HOOK.yaml` + `handler.py` in `~/.hermes/hooks/<name>/` | Gateway only | Logging, alerts, webhooks |
| Plugin hooks | `ctx.register_hook()` in a plugin | CLI + Gateway | Tool interception, metrics, guardrails |
| Shell hooks | `hooks:` block in the agent's `config.yaml` | CLI + Gateway + Desktop/TUI/dashboard chat | Blocking, auto-format, context injection, waking an idle session (`async_rewake`) |
| Outbound webhooks | `hooks.outbound:` list in `config.yaml` | CLI + Gateway | Signed lifecycle events to external HTTP endpoints |

Gateway hook:

```yaml
# ~/.hermes/hooks/my-hook/HOOK.yaml
name: my-hook
description: Log all agent activity to a file
events:
  - agent:start
  - agent:end
  - agent:step
```

```python
# ~/.hermes/hooks/my-hook/handler.py
async def handle(event_type: str, context: dict):
    """Called for each subscribed event. Must be named 'handle'."""
    ...
```

Plugin hook:

```python
def register(ctx):
    ctx.register_hook("pre_tool_call", my_tool_observer)
    ctx.register_hook("post_tool_call", my_tool_logger)
    ctx.register_hook("pre_llm_call", my_memory_callback)
    ctx.register_hook("kanban_task_blocked", my_blocked_callback)
```

Shell hook:

```yaml
hooks:
  <event_name>:                  # Must be in VALID_HOOKS
    - matcher: "<regex>"         # Optional; used for pre_tool_call/on_tool_start/post_tool_call only
      command: "<shell command>" # Required; runs via shlex.split, shell=False
      timeout: <seconds>         # Optional; default 60, capped at 300
                                 # (async_rewake: default 3600, capped at 86400)
      fail_closed: <bool>        # Optional; default false. pre_tool_call only.
                                 # `failClosed` also accepted (Cursor/Claude Code compat)
      async_rewake: <bool>       # Optional; default false. Run in the background and
                                 # wake the session on exit 2 (see "Async rewake").
                                 # `asyncRewake` also accepted (Claude Code compat)
      max_consecutive_wakes: <n> # Optional; async_rewake only. Default 20, 0 = no limit.

hooks_auto_accept: false         # See "Consent model" below
```

Outbound webhook:

```yaml
hooks:
  outbound:
    - name: ci-notify
      url: https://ci.example.com/hermes-events
      events: [on_session_end, subagent_stop]
      secret_env: HERMES_OUTBOUND_WEBHOOK_SECRET
      timeout: 10                           # per-attempt seconds (1-60)
    - name: tool-monitor
      url: https://metrics.example.com/hooks/hermes
      events: [post_tool_call]
      matcher: "terminal|delegate_task"
```

## Options / Props

Gateway events:

| Event | When it fires | Context keys |
|-------|---------------|--------------|
| `gateway:startup` | Gateway process starts | `platforms` |
| `session:start` | New messaging session | `platform`, `user_id`, `session_id`, `session_key` |
| `session:end` | Session ended (before reset) | `platform`, `user_id`, `session_key` |
| `session:reset` | `/new` or `/reset` | `platform`, `user_id`, `session_key` |
| `session:compress` | Context compression done | `platform`, `session_id`, `old_session_id`, `in_place`, `compression_count` |
| `agent:start` | Agent begins a message | `platform`, `user_id`, `chat_id`, `thread_id`, `chat_type`, `session_id`, `message` (500 chars) |
| `agent:step` | Each tool-loop iteration | `platform`, `user_id`, `session_id`, `iteration`, `tool_names` |
| `agent:end` | Agent finishes | as `agent:start` plus `response` (500 chars) |
| `reaction:added` / `reaction:removed` | Emoji reaction (Slack adapter; needs `reactions:read` scope and bot events) | `platform`, `reaction`, `user_id`, `item_user_id`, `item_type`, `channel_id`, `message_ts`, `team_id`, `event_ts`, `raw_event` |
| `command:*` | Any slash command (wildcard) | `platform`, `user_id`, `command`, `args` |

Plugin hook catalog (category; return behavior):

| Hook | Category | Behavior |
|------|----------|----------|
| `pre_tool_call` | Directive | Before each tool; return `{"action": "block", "message": ...}`, `{"action": "approve", ...}` or `{"action": "modify", "args": {...}}`. `block` beats `approve`; `modify` args are shallow-merged. Fails closed on timeout/raise. |
| `on_tool_start` | Observer | New in v1.0.0. Once after `pre_tool_call`, guardrails and ACP edit approval approve execution, immediately before the handler runs; bounded fail-open like `post_tool_call`, return ignored and never blocks execution. Payload `tool_name`, `args` (final, possibly `pre_tool_call`-modified), `task_id`, `session_id`, `conversation_id`, `tool_call_id`, `turn_id`, `api_request_id`, `middleware_trace` |
| `post_tool_call` | Observer | After block/error/success (`tool_name`, `args`, `result`, `task_id`, `duration_ms`, `status`, ...; `cancellation` on stop, deadline, or a call skipped after a save failure) |
| `transform_tool_result`, `transform_terminal_output`, `transform_llm_output`, `pre_transcription`, `transform_api_error_classification` | Transform | First valid string/dict replaces the value |
| `pre_llm_call` | Directive | Once per turn; return string or `{"context": ...}` appended to the user message (never the system prompt). New in v0.23: the first valid `{"action": "block", "message": ...}` ends the turn before any inference request |
| `post_llm_call` | Observer | After a successful, non-interrupted turn (payload gained `side_question_token`, a one-use token for `ctx.side_question` or `ctx.fork_session` (one request per turn); `None` unless a loaded plugin holds the `llm.side_question` or `llm.session_fork` capability, always `None` for cron runs and subagent turns; v1.0.0 adds `review_signals`, see Notes) |
| `pre_verify` | Directive | Edited-code verify gate; continue/block directive keeps the turn going |
| `pre_api_request`, `post_api_request`, `api_request_error`, `pre_auxiliary_call`, `post_auxiliary_call` | Observer | Provider request telemetry (prefer sanitized `request` / `response`) |
| `on_stream_start`, `on_stream_delta`, `on_stream_end`, `on_interim_message` | Observer | Streaming output via bounded queues (reasoning deltas need `plugins.stream_reasoning_deltas: true`) |
| `on_session_start`, `on_session_end`, `on_session_finalize`, `on_session_reset`, `agent_loop_stopped` | Observer | Session lifecycle |
| `on_session_open` | Observer | New in v0.23. Each time a client creates or opens a local session (CLI, TUI, Desktop, ACP, kanban/A2A workers), in the gateway under the session's profile, before its first turn; never for messaging chats. Payload `session_id`, `platform`, `reason` (`create` \| `resume`). Callback runs on its own thread; the next turn waits for it up to 5 s or `plugins.hook_callback_timeout` if longer |
| `on_session_delete` | Observer | New in v0.23. After a delete or deliberate archive commits (CLI, TUI, Desktop/dashboard, gateway API, sweeps, prune). Payload `session_id`, `reason` (`delete` \| `archive` \| `empty_sweep` \| `prune` \| `ghost_prune` \| `profile_repair`), `profile`, optional `deleted_ids`, `sessions_dir`. Process-local, no exactly-once guarantee, no message content |
| `post_compaction` | Observer | New in v0.23. Once per committed compaction (agent-loop auto/manual, gateway `/compress`, Codex app-server, micro-compaction, proactive tool-result pruning); not fired when nothing changed. Payload `session_id`, `old_session_id`, `kind` (`summarize` \| `micro_summarize` \| `prune_tool_results` \| `provider_native`), `reason`, `before_tokens`, `after_tokens`, `messages_removed`. Timeout-bounded |
| `post_curator_run` | Observer | New in v0.23. After a curator pass wrote its report (`logs/curator/<run>/run.json` + `REPORT.md`). Payload `run_dir`, `run_json_path`, `report_md_path`, `dry_run` (check it before acting) |
| `pre_background_review` | Directive | New in v1.0.8. Once per automatic memory/skill review (never `/refine`), after the review fork is built and before its first request; return `{"action": "skip_skills"}` to drop skill work. Python plugins only; fail-open. Payload `model`, `provider`, `routed`, `parent_model`, `parent_provider`, `review_memory`, `session_id`, `platform` |
| `on_skill_lifecycle`, `subagent_start`, `subagent_stop`, `pre_command`, `pre_approval_request`, `post_approval_response`, `on_human_input_request`, `on_human_input_resolved`, `on_room_member_activity`, `gateway_platform_event` | Observer | See official page for fields |
| `on_session_prompt` | Observer | New in v1.0.0. In the gateway, once when a session's owner opens a prompt a person answers for that session's viewers (approval, clarify, sudo, secret, password-manager prompts), after it is registered; queued off the prompt path, in the owning agent; return ignored. Payload `session_id`, `kind`, `prompt_id`, `execution_generation`, `params` (strings always force-redacted; never the answer) |
| `on_session_prompt_settled` | Observer | New in v1.0.0. Exactly once per `on_session_prompt`, when the prompt stops being open (answered, timed out, interrupted, withdrawn, turn ended); return ignored. Payload `session_id`, `kind`, `prompt_id`, `execution_generation`, `reason` |
| `pre_gateway_dispatch`, `post_gateway_admission` | Directive | Gateway admission (`skip` / `rewrite` / `allow`; `handled` skips the agent turn, fail-open). v0.23: `pre_gateway_dispatch` runs once per incoming non-internal message at ingress; platform-adapter messages and relay slash commands before auth/pairing, webhook and relay deliveries after their authorization and before admission commits (a skipped delivery is acknowledged and never admitted); never for local CLI/TUI/Desktop or API turns, a retry of an already-admitted delivery, or a queued admission when it executes |
| `kanban_task_claimed`, `kanban_task_completed`, `kanban_task_blocked`, `on_kanban_worker_spawned`, `on_kanban_worker_exited`, `on_kanban_worker_stale_claim`, `on_kanban_task_updated`, `on_kanban_dispatch_tick` | Observer | Kanban lifecycle (claimed fires in the dispatcher process; completed/blocked in the worker process) |

Shell hook stdin payload: `hook_event_name`, `tool_name`, `tool_input`, `session_id`, `cwd`, `profile`, `extra` (`tool_name` / `tool_input` null for non-tool events). Stdout responses: `{"decision": "block", "reason": ...}` or `{"action": "block", "message": ...}`, `{"action": "modify", "args": {...}}` (or `{"decision": "modify", "tool_input": {...}}`), `{"action": "approve", ...}`, `{"context": ...}` for `pre_llm_call`, `{"action": "continue", ...}` for `pre_verify`. New in v0.23: `pre_llm_call` also accepts `{"action": "block", "message": ...}` or `{"decision": "block", "reason": ...}` to block the turn before any inference request. The payload's `extra.kanban_task_id` identifies the board task owned by the firing execution (empty for ordinary sessions, delegated children and in-process cron runs; metadata only, it grants no worker authority).

`hermes hooks` CLI:

| Command | What it does |
|---------|--------------|
| `hermes hooks list` | Configured shell and outbound hooks with matcher, timeout, consent status (outbound shows signed/UNSIGNED) |
| `hermes hooks test <event> [--for-tool X] [--payload-file F]` | Fire matching hooks against a synthetic payload; an `async_rewake` hook runs in the foreground, capped at 300 seconds, and the wake it would deliver is printed |
| `hermes hooks revoke <command>` | Remove allowlist entries (a running gateway stops running it within about 30 seconds) |
| `hermes hooks doctor` | Exec bit, allowlist, mtime drift, JSON validity, timing; does not execute `async_rewake` hooks |

Outbound webhook headers: `Content-Type: application/json`, `X-Hermes-Event`, `X-Hermes-Delivery` (same as body `delivery_id`), `X-Hermes-Signature-256: sha256=<hex>` (HMAC-SHA256 of raw body, only with a secret). Body: `hook_event_name`, `profile`, `tool_name`, `tool_input`, `session_id`, `cwd`, `extra`, `delivery_id`, `timestamp`.

```python
import hashlib, hmac

def verify(body: bytes, header: str, secret: str) -> bool:
    expected = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, header)
```

## Notes

- v1.1.1: plugin system-prompt sections share the limit a context file such as `AGENTS.md` gets for the model's context window (`plugins.system_prompt_sections_max_chars` pins it); `max_chars` is an optional lower limit for one section (the 4,000 / 8,000 character caps are gone). A section that does not fit is replaced by a note naming the plugin, size and file.
- v1.1.1: new observer `llm_http_response` (`status_code`, `get_header`) fires when model HTTP response headers arrive, before body consumption, once per response including errors and retries; in-process plugins only, synchronous, read named identifiers and never credentials. A blocking `pre_tool_call` shell hook's stderr is now kept whole up to 100,000 characters.
- Source: https://hermesagent.com/docs/user-guide/features/hooks (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Changes in v0.23 (plugin hooks): tool hooks (`pre_tool_call`, `post_tool_call`, `transform_tool_result`) also carry `conversation_id` (the conversation's first session id; unchanged by a rotating compression and shared by a delegated subagent with its delegator). System-prompt-section callables receive `conversation_id`, `client` and `client_version` too (self-declared on `session.create`, `""` when absent; never grant anything on them). The three kanban hooks now fire after their board write commits (dependency-wait blocks included), so callbacks can read and write the board. `pre_command` now fires once in the gateway for commands the classic CLI, TUI or Desktop send through `slash.exec` / `command.dispatch`, and CLI-run commands are reported via `command.observe` after they ran: a command that is refused or that a client has no handler for fires nothing (a deliberate change from v0.22; Desktop pickers and many TUI-local commands fire nothing yet). Approval hook `surface` is `"cli"` for classic CLI sessions, also when the gateway renders the prompt.
- `pre_llm_call` block details (v0.23): the message is shown in place of a model reply and saved as the assistant reply (`--resume` works), zero model calls, `turn_exit_reason: "blocked_by_plugin_pre_llm_call"`; the first block wins and a block without a message is ignored. The prompt is stored as `[Message withheld: a pre_llm_call policy hook blocked it.]` so it never reaches a model later (the typed text stays as display metadata only). A callback that raises or exceeds `plugins.hook_callback_timeout` is logged and skipped and the turn proceeds, so a policy hook should catch its own errors and return a block when it cannot decide.
- `transform_llm_output` `hold_stream=True` (v0.23): `ctx.register_hook("transform_llm_output", redact, hold_stream=True)` holds the reply until rewritten; the agent's sessions show only the rewritten final (typing indicator on messaging, busy indicator in TUI/Desktop/CLI/ACP, empty open stream on the API server). Commentary and model text the user never got is dropped (stored hidden); a failing hook withholds the reply with a short notice; the hook set is fixed per turn; tool progress and reasoning keep their own `display.*` settings. Ignored with a warning on any other hook. Without it, TUI, Desktop and edit-in-place messaging chats replace the streamed reply with the rewrite when the turn completes.
- `pre_auxiliary_call` / `post_auxiliary_call`: `aux_task` now includes `plugin_side_question` (a plugin's `ctx.side_question`, also carrying the asking plugin's `plugin_id`) and, in v1.0.0, `plugin_fork` for each request of a plugin's `ctx.fork_session`.
- Timeout-bounded hooks (v1.0.0): `on_tool_start` joins the hot-path observers (`post_tool_call`, `pre_llm_call`) and the policy hook `pre_tool_call` under `plugins.hook_callback_timeout` (default 30s, `0` disables, max 600); timed-out `pre_tool_call` callbacks fail closed, other bounded hooks fail open, and `subagent_stop` is never moved onto a timeout worker.
- `on_tool_start` fires once per approved tool call (inline, registry, `tool_search`, `tool_describe` and unwrapped deferred `tool_call` inner tools, never the `tool_call` bridge wrapper itself); it does not fire when a call is blocked by `pre_tool_call`, guardrails, scope checks or ACP edit approval, and it receives the final arguments after any `pre_tool_call` `modify` rewrite. Use it instead of `pre_tool_call` for pure pre-execution observers (tracing, telemetry, UI notifications). Its callback signature is `def my_callback(tool_name: str, args: dict, task_id: str, session_id: str, conversation_id: str, tool_call_id: str, turn_id: str, api_request_id: str, middleware_trace: list, **kwargs)`. `pre_tool_call` and `post_tool_call` now fire in `tools/calls.py` (was `model_tools.py`), `subagent_start` / `subagent_stop` in `agent/subagents/spawn.py` (was `tools/delegate_tool.py`), and the `pre_transcription` dispatcher is `speech.transcription.transcriber.transcribe_audio` (was `tools.transcription_tools`).
- `on_session_prompt` kinds: `"approval"` (answered through `approval.respond`), `"clarify"` (`clarify.respond`; the classic CLI's batch clarify panel or a plugin command's choice arrive as request frames answered through a response frame or `clarify.lock` with the `srq-` id), and `"sudo"`, `"secret"`, `"vault.unlock_prompt"`, `"vault.code"`, `"vault.save_login"` (server-to-client request frames answered with a response frame carrying that `srq-` id). Desktop window requests a client app answers without a person never fire it, nor does a prompt never opened because no viewer was attached. `execution_generation` is the turn's generation for `approval` / `clarify` events and `None` for request frames. Calls run in order on one background worker, never on the agent thread or event loop and never under a session lock, in the scope of the agent that owns the session; a raising callback is logged at debug and does not affect the prompt. `on_human_input_request` is surface-neutral but carries no answerable id, fires once for a whole multi-question clarify and never for secret or password-manager prompts; use `on_session_prompt` to answer or track a specific prompt of a gateway session (detect support with `importlib.util.find_spec("gateway.session_prompt_hooks")`). `on_session_prompt_settled` `reason` is the `request.cancel` reason for a request frame (`"resolved"`, `"timeout"`, `"interrupted"`) or `"settled"` for an approval or clarify event.

```python
def register(ctx):
    waiting = {}

    def on_prompt(session_id, kind, prompt_id, params, **kwargs):
        waiting[prompt_id] = (session_id, kind)  # e.g. notify, with prompt_id as the answer target

    def on_settled(prompt_id, **kwargs):
        waiting.pop(prompt_id, None)  # e.g. withdraw the notification

    ctx.register_hook("on_session_prompt", on_prompt)
    ctx.register_hook("on_session_prompt_settled", on_settled)
```

- `review_signals` (v1.0.0, `post_llm_call`, read-only mapping shared by every callback): the counters behind Hermes' own background memory/skill review, firing before the review decision. Keys: `tool_iterations_since_skill_review` (int; resets after the hook when `skill_review_due`), `user_turns_since_memory_review` (int; already reset to `0` on a turn where `memory_review_due`), `skill_review_due` (bool; `skills.creation_nudge_interval` reached and `skill_manage` available), `memory_review_due` (bool; `memory.nudge_interval` reached, built-in memory available), `background_review_enabled` (bool; `auxiliary.background_review.enabled`, not a cron run, not a subagent), `skill_nudge_interval` (int; `skills.creation_nudge_interval`, 0 = off) and `memory_nudge_interval` (int; `memory.nudge_interval`, 0 = off). Hermes forks its review when `background_review_enabled and (skill_review_due or memory_review_due)`.

```python
def on_post_llm_call(review_signals=None, side_question_token=None, **kwargs):
    if review_signals and review_signals["skill_review_due"]:
        ...  # the user's skill cadence is due: do the plugin's own skill follow-up now
```
- Shell hook and outbound webhook payload `profile` names the Hermes agent that fired the hook (`"default"` outside named agents), so receivers behind a multiplexed gateway can tell agents apart. The `on_session_delete` `profile` field is the agent that owns the session store (`"default"` for the root home, `None` outside any agent home) and its `reason` value `profile_repair` is described as agent repair.
- Shell hooks (v0.23): the gateway re-reads `hooks:` and the allowlist whenever a local session (CLI, TUI, Desktop) is created or resumed, and a change to an agent's allowlist or `hooks:` block takes effect within about 30 seconds. Only a foreground `hermes chat` (or `hermes rl`) ever prompts; the gateway, cron, `hermes mcp-serve --tools`, `hermes acp` and CI never prompt even when stdin looks like a terminal, so they need `--accept-hooks`, `HERMES_ACCEPT_HOOKS=1`, `hooks_auto_accept: true` or an allowlist entry (a warning names the missing allowlist file, `profiles/<name>/shell-hooks-allowlist.json` for non-default profiles). `hermes gateway run --accept-hooks` approves hooks of every profile that gateway serves, including ones added later.
- Gateway hooks are trusted-by-placement: loaded once at gateway startup (per served profile on first event under multi-profile gateways) from every `<profile home>/hooks/*/` containing both `HOOK.yaml` (non-empty `events` list) and `handler.py`. `handler.py` is imported in-process with no sandbox or prompt; `HERMES_SAFE_MODE` does not skip it; CLI, TUI, Desktop and cron never load gateway hooks. Handler must be named `handle`, sync or async.
- Hermes ships no built-in `BOOT.md` hook; the documented pattern is a user hook on `gateway:startup` that spawns a one-shot `AIAgent` using `_resolve_gateway_model()` / `_resolve_runtime_agent_kwargs()` and a `[SILENT]` convention.
- Plugin-hook general rules: callbacks receive keyword arguments (always accept `**kwargs`); exceptions are logged and skipped; timeout-bounded hooks (`plugins.hook_callback_timeout`, default 30s, 0 disables, max 600) are abandoned on timeout, with `pre_tool_call` failing closed and others failing open; `PluginManager` adds `telemetry_schema_version="hermes.observer.v1"` to every callback; valid event names come from `hermes_cli.plugins.VALID_HOOKS`.
- `pre_llm_call` fires once per turn after compression; context from multiple plugins is joined with blank lines in alphabetical plugin order. `register_system_prompt_section(id, callable_or_str, position="after_memory", max_chars=...)` adds cache-safe sections (ID 1-128 chars lowercase `[a-z0-9._-]`; all sections share the limit a context file such as `AGENTS.md` gets, `max_chars` optionally lowers one section; rendered once per new session).
- Shell hooks: first-use consent per exact `(event, command)` pair stored in `~/.hermes/shell-hooks-allowlist.json` (`{"approvals": [{"event": ..., "command": ...}]}`); bypass with `--accept-hooks`, `HERMES_ACCEPT_HOOKS=1` or `hooks_auto_accept: true` (non-TTY runs need one). Script edits are silently trusted (keyed on command string, not hash). `timeout` above 300 (86400 for `async_rewake`) is clamped with a warning; `fail_closed: true` on another event than `pre_tool_call`, or together with `async_rewake: true`, warns and is ignored. Default fail-open; exit code 2 on other events is an ordinary non-zero exit (except for `async_rewake` hooks) and on `pre_tool_call` blocks (message from stdout JSON, else stderr, whole up to 100,000 characters (v1.1.1), else `Blocked by shell hook.`); `fail_closed: true` blocks on missing command, timeout, non-zero exit without directive, or non-JSON stdout. Python plugin decisions are evaluated first; the first valid block wins. Shell hooks run with your full credentials; keep scripts in `~/.hermes/agent-hooks/` by convention. On Windows, script-file commands run via the file's interpreter.
- Claude Code `UserPromptSubmit` has no separate Hermes event; use `pre_llm_call`.
- Outbound webhooks are notify-only (response ignored), fire-and-forget on one background thread, retried once on connection errors/5xx (not 4xx), never follow redirects, drop events when the bounded queue is full, and run no consent prompt (`HERMES_SAFE_MODE=1` still skips registration). Prefer `secret_env` over inline `secret:`; dedupe on `delivery_id` and reject stale `timestamp`s. Changes apply on next CLI session / gateway restart.

### v1.0.8 additions

- `cancellation` on `post_tool_call`: `{"issuer": ..., "phase": ...}` on calls cut short by a stop or deadline (`status="cancelled"` or `"timeout"`), or skipped because a tool result could not be saved (`issuer="session_persistence_failed"`, `phase="not_started"`, `error_type="tool_interrupted"`). `issuer` is `user`, `timeout` or a system producer's slug (`gateway_shutdown`, `terminal_batch_timeout`, ...). `phase` is `not_started` (no effect) or `in_flight` (may have acted). `error_type`: `keyboard_interrupt` only for a plain Ctrl+C, `user_interrupt` for another human stop, `tool_interrupted` for a system producer or a sequential call abandoned on Stop, `tool_timeout` for a deadline. Do not rely on a second `post_tool_call` when an abandoned worker finishes; a late result does not replace the recorded one.
- `on_session_end` adds `failure_class`, `failure_retryable`, `failure_resets_at`, `failure_attempts` (set only when the provider kept failing, else `null`).
- `pre_background_review`: `model` / `provider` are what the review will run on (`auxiliary.background_review` when that route resolves, else the main model with `routed=False`; no fallback chain). With `skip_skills` a skill-only review is skipped before any request; a memory-only or combined review runs with the memory-only prompt and `skill_manage` is refused at dispatch, even if `auxiliary.background_review.extra_tools` lists it. Any other return changes nothing.
- Shell hooks with `async_rewake: true` run in the background; when one exits 2, Hermes starts a new turn in the session that fired it, even an idle one:

```yaml
hooks:
  post_llm_call:                 # every finished turn re-arms the watcher
    - command: "~/.hermes/agent-hooks/wait-for-inbox.sh"
      async_rewake: true
      timeout: 43200             # 12 h; default 3600, capped at 86400
```

- Async rewake outcomes: exit 2 wakes with stderr (stdout when stderr is empty, last 100,000 characters); exit 0 does nothing; any other exit or a spawn error logs a warning; a timeout kills the hook and everything it started. Accepted on `on_session_start`, `post_tool_call`, `post_llm_call`, `on_session_end`, `subagent_stop`; on any other event the entry is skipped with a warning.
- The wake starts a turn between turns only, in the classic CLI, TUI, Desktop, dashboard chat and messaging chats (same chat and thread). The text arrives as a user-role notice marked as the command's output, not as a message from you. `display.background_process_notifications: off` does not mute it.
- Checkpoint: the `max_consecutive_wakes`th wake (default 20, `0` = no limit) without a message from you asks the model for a summary and your confirmation; the hook is not started again until you reply. Turns Hermes starts itself (heartbeat, `/loop`, `/goal`, its own notices) do not count as your message.
- A new firing of the same hook for the same session (for a file edit, also the same file) replaces the previous run, which never wakes unless it had already exited 2. At most 64 hooks wait per profile in one Hermes process. A stop sends SIGTERM to the process group, then SIGKILL after two seconds (on Windows the tree is killed at once, and helpers of a hook that exits on its own are not cleaned up). Runs are stopped without waking when the session is finalized, reset or left with `/resume` or `/branch`, when the gateway sees the hook removed or revoked (a CLI or TUI process keeps it until the session ends), and when Hermes exits (there the kill is immediate, without the SIGTERM grace); a compression rotation keeps the run under the new session id.
- On `post_tool_call` for `write_file` / `patch` with a `path`, each edit gets a per-session revision of that file; a failure for a file edited since is marked `STALE` and names the newer revision. A multi-file `patch` has no revision, and a relative and an absolute path count as two files.
- Never started for subagents, one-shots (`hermes chat -q` / `-z`), cron jobs, Kanban workers and stateless API requests.
- If Hermes is killed, nothing stops a waiting hook and its `timeout` is not enforced: watch the parent (`kill -0 "$PPID"`) and set your own time limit. After a restart the hook is armed again only by the session's next firing. Consume the event before exiting 2, or the next run finds it again.
- Adding `async_rewake: true` to an already approved hook does not ask for consent again: review such a `config.yaml` change like a new hook.
- Presence pattern: an `async_rewake` hook on `on_session_end` registers the session as idle and blocks until there is work, a synchronous `pre_llm_call` hook marks it busy, and an `on_session_finalize` hook says goodbye.

## Related

- [Kanban Multi-Agent](./kanban.md)
- [Cron Jobs](./cron.md)
- [Delegation](./delegation.md)
