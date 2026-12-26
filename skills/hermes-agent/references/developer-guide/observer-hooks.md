# Observer Hooks

Read-only telemetry contract for plugins (trace, metrics, audit, replay, export): event families, correlation IDs and payload safety. Backend-neutral; does not change runtime behavior.

## Signature / Usage

```python
def register(ctx):
    ctx.register_hook("pre_api_request", on_pre_api_request)
    ctx.register_hook("post_api_request", on_post_api_request)
    ctx.register_hook("pre_tool_call", on_pre_tool_call)
    ctx.register_hook("post_tool_call", on_post_tool_call)

def on_post_tool_call(**kwargs):
    tool_name = kwargs.get("tool_name")
    status = kwargs.get("status")
    result = kwargs.get("result")
```

## Options / Props

Every payload carries `telemetry_schema_version = "hermes.observer.v1"`. Callbacks receive keyword arguments; accept `**kwargs`.

Behavior-affecting hooks (other hook returns are ignored):

| Hook | Return behavior |
|------|-----------------|
| `pre_llm_call` | String or `{"context": "..."}` injects ephemeral context into the current user message, or `{"action": "block", "message": "..."}` ends the turn before any inference request (the message becomes the reply and the prompt is stored as a withheld placeholder). A callback that raises or times out is skipped, so it never blocks |
| `pre_tool_call` | `{"action": "block", "message": "..."}` blocks; `{"action": "approve", "message": "...", "rule_key": "..."}` escalates to the human-approval gate; `{"action": "modify", "args": {...}}` shallow-merges into the input arguments (block wins over approve) |
| `transform_tool_result` | Replacement tool result string after `post_tool_call` |
| `transform_llm_output` | Replacement final assistant text string |

Correlation IDs:

| Field | Meaning |
|-------|---------|
| `session_id` | Conversation/session identity |
| `task_id` | Task identity (subagents, isolated execution) |
| `turn_id` | User-turn identity shared by API attempts and tool calls |
| `api_request_id` | Opaque provider-attempt identity; do not parse |
| `api_call_count` | Numeric API attempt count within the loop |
| `tool_call_id` | Provider-supplied tool call ID when available |
| `parent_session_id` / `child_session_id` | Delegated subagent session link |
| `parent_subagent_id` / `child_subagent_id` | Subagent link |
| `parent_turn_id` | Parent turn that spawned delegated work |

Event families:

| Family | Hooks |
|--------|-------|
| Session lifecycle | `on_session_start`, `on_session_end` (turn/run scoped; failure fields below), `on_session_finalize`, `on_session_reset`, `on_session_delete` (a session delete or deliberate archive committed; `reason` says which) |
| Turn-scoped LLM | `pre_llm_call`, `post_llm_call` |
| Request-scoped API | `pre_api_request`, `post_api_request`, `api_request_error`, `pre_auxiliary_call`, `post_auxiliary_call` |
| Tool lifecycle | `pre_tool_call`, `post_tool_call`, `transform_tool_result` |
| Human input | `on_human_input_request`, `on_human_input_resolved` (`kind` = `sudo` / `clarify` / `approval`; typed answer never included) |
| Session prompt | `on_session_prompt`, `on_session_prompt_settled` (gateway-only; carry the `prompt_id` that answers the prompt; see Notes) |
| Approval | `pre_approval_request`, `post_approval_response` (`choice`: `once`, `session`, `always`, `deny`, `timeout`, `cancelled`) |
| Subagent | `subagent_start`, `subagent_stop` |

Failure fields on every `on_session_end` (all `None` unless the turn failed on a provider error; they never carry provider response text):

| Field | Value on a turn that failed on a provider error |
|-------|--------------------------------------------------|
| `failure_class` | The error classifier's reason, a closed set (`rate_limit`, `billing`, `auth_permanent`, `server_error`, `overloaded`, `timeout`, `context_overflow`, ...) |
| `failure_retryable` | The classifier's own retry verdict (`True` / `False`) |
| `failure_resets_at` | Unix epoch seconds when the provider named a limit reset, else `None` |
| `failure_attempts` | Failed requests sent on the route that failed last this turn, including retries after a repair, a client rebuild or an auto-recovery wait. A fallback switch starts a new count; reconnects inside one request count as that one request |

`post_tool_call` common `status` values: `ok`, `error`, `blocked`, `cancelled`, and `timeout` for a tool that ran past its deadline; it also carries `result`, `duration_ms`, `error_type`, `error_message`.

`pre_api_request` fields: identity (`session_id`, `task_id`, `turn_id`, `api_request_id`), runtime (`platform`, `model`, `provider`, `base_url`, `api_mode`), attempt metadata (`api_call_count`, `message_count`, `tool_count`, `approx_input_tokens`, `request_char_count`, `max_tokens`), `started_at`, sanitized `request`. `post_api_request` adds `api_duration`, `ended_at`, `finish_reason`, `response_model`, `usage`, `assistant_content_chars`, `assistant_tool_call_count`, sanitized `response`, compat `assistant_message`. `api_request_error` adds `status_code`, `retry_count`, `max_retries`, `retryable`, `reason`, `error = {"type", "message"}`.

## Notes

- Callbacks are fail-open: exceptions are logged and the agent loop continues.
- `on_session_end` is not necessarily the final lifetime boundary; use `on_session_finalize` / `on_session_reset` for once-per-identity cleanup.
- Once `pre_llm_call` has been dispatched, `on_session_end` is delivered once even if an early return (including the native Codex runtime) or an exception bypasses normal finalization; these fallback notifications keep the start event's `session_id`, `task_id` and `turn_id`. An exit before `pre_llm_call`, or a persistence-disabled internal fork, produces no synthetic turn-end event, and process termination cannot guarantee delivery.
- A turn that ends because the provider kept failing (retries and fallbacks exhausted) reports `failed: true` with the classified cause as `turn_exit_reason` (for example `server_error`, `rate_limit`, `billing`). `turn_exit_reason` is `early_return`, `exception` or `interrupted` when no more specific reason exists.
- The four failure fields stay `None` on a turn that recovers after retries, on one interrupted while waiting between retries (`interrupted: true`), and on one that failed for a local reason (process shutdown, persistence; read `turn_exit_reason` there).
- `post_tool_call` is emitted for blocked and cancelled paths so spans can close.
- Approval hooks are observer-only; to prevent a tool reaching approval use `pre_tool_call` blocking. Smart (aux-LLM) approvals do not fire the human-input hooks.
- `subagent_stop` carries a metadata-only `tool_call_history` (tool name, argument names, bounded side-effect targets, byte counts, outcome; query strings and fragments removed).
- Prefer sanitized `request` / `response` / `error` fields; legacy `request_messages`, `conversation_history`, `assistant_message` may still be present. Sanitization bounds payloads and redacts sensitive keys.
- Expensive payload construction is gated behind `has_hook(...)`: register only hooks you consume, keep callbacks fast, offload network export.
- Behavior-changing request/execution wrappers are middleware, not observers. A first-party NeMo Relay shared-metrics path exists that does not need an observability plugin; the official Langfuse catalog plugin is an example consumer.
- `pre_tool_call` full return contract: https://hermesagent.com/docs/user-guide/features/hooks#pre_tool_call.
- Session Prompt Lifecycle: `on_session_prompt` / `on_session_prompt_settled` fire in the gateway when the session owner opens a prompt that a person answers for a session's viewers (CLI, Ink TUI, Desktop or a phone app), and again when it stops being open. Unlike `on_human_input_request`, each call carries the answering id. `kind` / `prompt_id` answers through: `approval` (`approval.request` event / `approval.respond`), `clarify` (`clarify.request` / `clarify.respond`), and `sudo`, `secret`, `clarify` (batch panel), `vault.unlock_prompt`, `vault.code`, `vault.save_login` (server-to-client request frame / a response frame with that `srq-` id, or `clarify.lock`). Window requests a client app answers on its own (`theme.*`, `tour`, `preview.*`, `window.read`, `terminal.read`, `setup_beat`), requests never replayed to a reconnecting viewer, and prompts with no viewer attached do not fire. Fields: `session_id`, `kind`, `prompt_id`, `execution_generation` (turn generation for `approval` / `clarify`, `None` for request frames), and on the opened hook `params` (deep copy of what the viewers received, every string force-redacted even with `security.redact_secrets: false`); the settled hook adds `reason` (`resolved`, `timeout`, `interrupted` for a frame, or `settled` for an `approval.settled` / `clarify.settled` event). What the person typed is never included. Each prompt id gets exactly one opened and one settled call, in that order. Calls are queued and run in order on one worker thread, never under the session's locks, on the agent thread or on the event loop, in the scope of the agent that owns the session. Use them to answer or track a specific gateway-session prompt; use `on_human_input_request` for a surface-neutral "waiting on you" signal (also covers messaging platforms and CLI prompts, no answerable id, once per `clarify` call). Source: `gateway/session_prompt_hooks.py`.
- v1.1.1: `ctx.register_hook` is deprecated for new Python plugins; use `@plugin.on(...)` with the hook targets (see the [Python SDK guide](./python-sdk-guide.md)). Existing plugins keep loading, and this page documents their API. `llm_http_response` has no SDK target; a plugin that needs it stays on this API.
- Source: https://hermesagent.com/docs/developer-guide/observer-hooks (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Build a Hermes Plugin](./plugins.md)
- [Public Subagent Lifecycle API](./subagent-lifecycle-api.md)
