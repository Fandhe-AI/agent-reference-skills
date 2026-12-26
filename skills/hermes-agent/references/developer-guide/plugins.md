# Build a Hermes Plugin

Step-by-step guide to building a Hermes plugin with tools, hooks, slash commands, data files and bundled skills. A native plugin is a directory with `plugin.yaml` plus `__init__.py` exposing `register(ctx)`.

## Signature / Usage

```bash
mkdir -p ~/.hermes/plugins/calculator
cd ~/.hermes/plugins/calculator
```

```yaml
# plugin.yaml
name: calculator
version: 1.0.0
description: Math calculator — evaluate expressions and convert units
provides_tools:
  - calculate
  - unit_convert
provides_hooks:
  - post_tool_call
```

```python
# __init__.py
from . import schemas, tools

def _on_post_tool_call(tool_name, args, result, task_id, **kwargs):
    """Hook: runs after every tool call (not just ours)."""

def register(ctx):
    ctx.register_tool(name="calculate",    toolset="calculator",
                      schema=schemas.CALCULATE,    handler=tools.calculate)
    ctx.register_tool(name="unit_convert", toolset="calculator",
                      schema=schemas.UNIT_CONVERT, handler=tools.unit_convert)
    ctx.register_hook("post_tool_call", _on_post_tool_call)
```

Tool schema (what the LLM reads) and handler rules:

```python
CALCULATE = {
    "name": "calculate",
    "description": "Evaluate a mathematical expression and return the result. ...",
    "parameters": {
        "type": "object",
        "properties": {"expression": {"type": "string", "description": "Math expression to evaluate"}},
        "required": ["expression"],
    },
}

def calculate(args: dict, **kwargs) -> str:
    # 1. receive args  2. do the work  3. return a JSON string ALWAYS  4. accept **kwargs
    return json.dumps({"result": 42})
```

Validate and test:

```bash
hermes plugins doctor . --ci          # same discovery / manifest / register(ctx) path Hermes uses
hermes plugins validate /path/to/your-plugin --install-deps   # catalog CI check
HERMES_PLUGINS_DEBUG=1 hermes plugins list                    # verbose discovery logs
```

## Options / Props

Pluggable interface map (which guide to read):

| To add | Read |
|--------|------|
| Tools, hooks, slash commands, skills, CLI subcommands | This page |
| Native desktop app extension | [desktop-plugin-sdk.md](./desktop-plugin-sdk.md) |
| LLM / inference backend | [model-provider-plugin.md](./model-provider-plugin.md) |
| Gateway channel | [adding-platform-adapters.md](./adding-platform-adapters.md) |
| Memory backend | [memory-provider-plugin.md](./memory-provider-plugin.md) |
| Context-compression engine | [context-engine-plugin.md](./context-engine-plugin.md) |
| Image / video generation backend | [image-gen-provider-plugin.md](./image-gen-provider-plugin.md) / [video-gen-provider-plugin.md](./video-gen-provider-plugin.md) |
| Web search / extract backend | [web-search-provider-plugin.md](./web-search-provider-plugin.md) |
| Cloud browser backend | [browser-provider-plugin.md](./browser-provider-plugin.md) |
| Delegation strategy (pick a profile or a named model per subagent) | Delegation Provider Plugins (`delegation-provider-plugin` page) — `ctx.register_delegation_provider()` |
| Secret-manager backend | [secret-source-plugin.md](./secret-source-plugin.md) |
| Computer-use driver | `ctx.register_computer_use_provider()` (below) |
| TTS backend | config-driven, `tts.providers.<name>.type: command` |
| STT backend | set `HERMES_LOCAL_STT_COMMAND` to an argv-tokenized template |
| External tools via MCP | `mcp_servers.<name>` in `config.yaml` |
| Gateway event hooks | `~/.hermes/hooks/<name>/HOOK.yaml` + `handler.py` |
| Shell hooks | `hooks:` in `config.yaml` |
| Extra skill sources | `hermes skills tap add <repo>` |
| A first-class core inference provider (not a plugin) | [adding-providers.md](./adding-providers.md) |

Manifest v2 fields (all optional; no `manifest_version` = v1, supported forever; unknown fields ignored with a warning):

| Field | Type | Meaning |
|-------|------|---------|
| `manifest_version` | int | Manifest file-format version. Absent = 1. Current max: 2 |
| `api_version` | int | Runtime plugin API generation targeted; separate axis from `manifest_version` |
| `requires_plugins` | list | `- id: other-plugin` with optional `version_range: ">=1.0,<2"`. Advisory: missing dependency only warns; probe with `ctx.has_plugin()`. Load order honors edges (B's `register()` before A's) |
| `python_dependencies` | list of str | Python requirements; install requests consent, enabling admits through PM. Pin upper bounds |
| `python_runtime` | str | `external` — plugin manages its own interpreter/venv (sidecar) |
| `config_schema` | mapping | Keys under `plugins.entries.<id>.settings`; types `str`, `int`, `float`, `bool`, `list`, `dict`, `secret`; drives the Desktop settings form (`choices`, `env`, `label`, `description`, `default`, `required`) |
| `license` / `homepage` / `tags` | str / str / list | Metadata |
| `provides_locales` | list | Language pack ids or `{id, endonym, rtl}`; loads `locales/<id>[.tui\|.desktop].yaml` |
| `config_keys` | list | Dotted paths in Hermes' own config sections your code reads (e.g. `memory.mem0`); each path covers itself and everything below it, so `hermes config get/set` recognizes those keys (only while the plugin is active). At least two segments deep; paths Hermes already defines are ignored. Settings for your plugin alone belong in `config_schema`. Portable `plugin.json` packages put it under `extensions."com.nousresearch.hermes".config_keys` |
| `requires_auth` | list of str | Providers whose sign-in is used through Hermes (`openai-codex`, `nous`); required by `credentialed_provider_request`, shown at install and in `hermes plugins show` |
| `oauth` | list of mappings | OAuth clients the plugin uses through Hermes: `id`, `authorize_url`, `token_url`, `scopes`, `client_id_env`, optional `client_secret_env`, `hosts`, optional `authorize_params`. Signed in with `hermes auth add <plugin>:<id>`, used through `credentialed_provider_request` |
| `requires_env` | list | Env var names or `{name, description, url, secret}`; plugin disabled if missing; prompted at install |
| `capabilities` | list | Privileged surfaces requested: `tools.override`, `llm.provider_override`, `llm.model_override`, `llm.agent_id_override`, `llm.profile_override`, `llm.task_override`, `llm.side_question` (ask the session's own agent after a turn, see Plugin LLM Access), `gateway.platform_actions` |

Hooks (all callbacks should accept `**kwargs`):

| Hook | Fires when | Callback arguments | Returns |
|------|-----------|--------------------|---------|
| `pre_tool_call` | Before any tool executes | `tool_name, args, task_id` | optional `{"action": "block", "message": ...}` (veto) / `{"action": "approve", "message": ..., "rule_key": ...}` (escalate to the human-approval gate) / `{"action": "modify", "args": {...}}` (shallow-merged into the tool arguments); a valid `block` wins over `approve` |
| `post_tool_call` | After any tool returns | `tool_name, args, result, task_id, duration_ms` | ignored |
| `pre_llm_call` | Once per turn before the tool loop | `session_id, user_message, conversation_history, is_first_turn, model, platform` | context injection (`{"context": str}` or str), or `{"action": "block", "message": ...}` to veto the turn before it reaches the model |
| `on_tool_start` | After `pre_tool_call`, guardrails and ACP edit approval approve execution (before the handler runs) | `tool_name, args, task_id, session_id, conversation_id, tool_call_id, turn_id, ...` (see the official hooks page for the full payload) | ignored |
| `post_llm_call` | Once per successful turn after the loop | `session_id, user_message, assistant_response, conversation_history, model, platform, side_question_token, review_signals` | ignored |
| `pre_api_request` / `post_api_request` / `api_request_error` | Around each raw provider API request | model, provider, base_url, api_mode, usage, request/response (sanitized) etc. | ignored |
| `pre_auxiliary_call` / `post_auxiliary_call` | Around each auxiliary LLM call attempt | `aux_task` plus API request fields | ignored |
| `on_session_start` | New session (first turn) | `session_id, model, platform` | ignored |
| `on_session_end` | End of every `run_conversation` + CLI exit | `session_id, completed, interrupted, model, platform` | ignored |
| `on_session_finalize` | Session teardown | `session_id, platform` | ignored |
| `on_session_reset` | Gateway `/new`, `/reset` | `session_id, platform` | ignored |
| `on_session_delete` | A session delete or deliberate archive commits (every surface, sweeps, prune) | `session_id: str, reason: str, profile: str \| None`, optional `deleted_ids: list[str]`, `sessions_dir: str` | ignored |
| `post_compaction` | A compaction committed (any path: auto, `/compress`, gateway, Codex, micro, prune) | `session_id: str, old_session_id: str, kind: str, reason: str, before_tokens: int \| None, after_tokens: int \| None, messages_removed: int \| None` | ignored |
| `post_curator_run` | A curator pass wrote its report directory | `run_dir: str, run_json_path: str, report_md_path: str, dry_run: bool` | ignored |
| `pre_background_review` | An automatic memory/skill review fork is built, before its first request (never `/refine`) | `model: str, provider: str, routed: bool, parent_model: str, parent_provider: str, review_memory: bool, session_id: str, platform: str` | `{"action": "skip_skills"}` drops skill work |
| `gateway_platform_event` | Platform-native event normalized at gateway (Telegram reactions and message edits; Discord message edits and deletes, thread create and rename) | `platform, event_type, payload` | ignored |
| `kanban_task_claimed` / `kanban_task_completed` / `kanban_task_blocked` | Kanban transitions (after DB commit) | `task_id, board, assignee, run_id, profile_name` (+ `summary` / `reason`) | ignored |

Middleware kinds (`ctx.register_middleware(kind, fn)`, canonical list `VALID_MIDDLEWARE` in `hermes_cli/middleware.py`):

| Kind | Receives | Return contract |
|------|----------|-----------------|
| `tool_request` | `tool_name, args, original_args, ...` | `{"args": {...}}` replaces effective args; `None` = unchanged |
| `llm_request` | `request, original_request, ...` | `{"request": {...}}` replaces provider kwargs |
| `tool_execution` | payload plus `next_call` | wrap execution; call `next_call(payload)` exactly once |
| `llm_execution` | payload plus `next_call` | same, wrapping the provider call |

`ctx` methods mentioned in the guide:

| Method | Purpose |
|--------|---------|
| `register_tool(name, toolset, schema, handler, check_fn=None, override=False)` | Add a tool (`override=True` needs operator grant to replace a built-in) |
| `register_hook(name, fn, hold_stream=False)` | Subscribe to lifecycle events; `hold_stream=True` on `transform_llm_output` holds streaming so the user sees only your rewritten final reply |
| `register_middleware(kind, fn)` | Rewrite/wrap requests and executions |
| `register_command(name, handler, description="", args_hint="", argument_mode=None, busy_policy=None)` | In-session slash command (CLI and gateway); handler gets raw args string plus any calling-session keywords it declares (`session_id`, `session_key`, `platform`, `source`), may be async; built-in names are rejected; `busy_policy="dispatch"` runs the command while the session's turn is still running, as built-in `/btw` does (by default the classic CLI holds a plugin command until the turn ends and a messaging chat treats it like a follow-up message); a handler that names a `side_question_token` keyword gets a lease for `ctx.side_question` / `ctx.fork_session` (see Plugin LLM Access) |
| `ask_choice(question, choices)` | From a sync slash-command handler: ask the invoking user to pick one option; blocks, returns the picked `value` or `None` (cancel, non-choice text, `agent.clarify_timeout`, or nothing can ask: hook, cron, async handler) |
| `register_session_env(names, resolver)` | Per-session env vars for local terminal commands; `resolver(session_id)` returns `{name: str \| None}` for the declared names on each spawn |
| `register_rpc(name, handler)` / `emit_to_session(session_id, event, payload=None)` | Serve `plugin.<plugin_id>.<name>` JSON-RPC methods to your own frontend and push `plugin.<plugin_id>.<event>` frames to one session's viewers |
| `register_cli_command(name, help, setup_fn, handler_fn)` | `hermes <name>` subcommand tree (argparse) |
| `dispatch_tool(tool_name, args, **kwargs) -> str` | Call any registered tool (e.g. `"delegate_task"`, `"patch"`) with parent-agent context (approvals, credentials, task_id) wired up. Optional `parent_agent=` overrides the resolved CLI agent; other keywords (e.g. `task_id`) go to the tool's handler, and one the handler does not accept is dropped |
| `inventory()` / `register_subagent_observer(callback)` / `media` | Tool and plugin listing, delegated-work events, speech and media (below) |
| `on_unload(callback)` / `spawn_task(coro, *, name=None)` / `register_context_reference(provider)` | Cleanup, supervised background tasks, `@<prefix>:` references (below) |
| `register_skill(name, path)` | Bundle a read-only skill; loaded as `skill_view("plugin:skill")` |
| `get_config(key, default=)` / `set_config(key, value)` | Plugin-relative settings under `plugins.entries.<id>.settings` |
| `state.get(key, default=)` / `state.set(key, value)` | Profile-scoped plugin runtime state (10 MiB limit) |
| `has_capability(id)` / `has_plugin(id)` | Probe consent / dependencies |
| `profile_name` | Active profile name |
| `current_cron_execution()` | `CronExecution` (`job_id, job_name, execution_id, source, scheduled_instant, started_at, profile`), the same in both isolation modes; `None` outside the firing profile, after the run, or in delegated work |
| `register_locale(...)` / `register_locale_dir(path)` | Language packs |
| `register_automation_blueprint(key, *, title, description, schedule_template, prompt_template, category="general", slots=(), deliver_default="origin", skills=(), tags=())` | Add a blueprint (key namespaced `<plugin>:<key>`) |
| `register_slack_action_handler(action_id, callback)` | Slack Block Kit actions (`(ack, body, action)`). A click from a user the gateway's allowlist does not admit is acked and never reaches your handler; if the handler raises, the gateway logs the error and best-effort-acks the click |
| `register_platform_handler(platform, factory)` | Factory `(native, adapter)` invoked at platform connect; `register_telegram_handler` is an alias for telegram |
| `register_system_prompt_section(id, content, *, position="after_memory", max_chars=...)` | Text (or a callable rendering it) in each new session's system prompt, frozen for the session; see [Hooks](../automation/hooks.md) |
| `register_approval_transport(name, present_fn)` | Human approval channel that `security.approval.transport` can select; see [Plugins](../features/plugins.md) |
| `post_message(text)` / `await apost_message(text)` | Live, editable message in the calling session; see [Plugins](../features/plugins.md) |
| `post_card(card, *, session_key=None, origin=None)` / `await apost_card(...)` | Card in a conversation without a model turn (needs the `conversation.cards` capability); see [Plugins](../features/plugins.md) |
| `call_mcp(server, tool, arguments=None, timeout=30)` | Tool on a configured MCP server listed in the plugin's `mcp_allowlist`; see [Plugins](../features/plugins.md) |
| `session_cwd()` / `session_surface()` | The calling session's working directory and client or messaging platform |
| `register_tts_provider(provider)` / `register_transcription_provider(provider)` | Python text-to-speech / speech-to-text engine; see [TTS](../features/tts.md) |
| `register_platform(...)` / `register_memory_provider(...)` / `register_context_engine(...)` / `register_image_gen_provider(...)` / `register_computer_use_provider(...)` | Specialized plugin types |

## Notes

- Adapted from the official docs: the `ask_choice` example registers `delegate-mode` instead of the official `delegation`, because `/delegation` is a built-in command and plugins cannot register built-in names.
- Adapted from the official docs: the calling-session context example registers `callerinfo` instead of the official `whoami`, because `/whoami` is a built-in command and plugins cannot register built-in names.
- `register()` runs exactly once at startup; if it crashes the plugin is disabled and Hermes continues. Handlers must never raise and must always return a JSON string.
- Plugins are opt-in: `hermes plugins enable <name>`. Layout: `~/.hermes/plugins/<name>/plugin.yaml` (flat) or one category level; deeper is ignored. Portable packages use root `plugin.json`.
- `provides_tools` does not gate loading of user-installed plugins, but it drives `hermes plugins validate` ("declared tools" check), catalog listing and dashboard auth hints.
- `hermes plugins doctor` (v1.0.2): under `plugins.isolation: host` it runs no third-party plugin code (bundled plugins are still checked) and reports that the check needs `in_process`; run it from a separate development profile that uses `in_process` rather than changing the current profile's setting.
- Capability consent (v1.0.2): the user consents once at install/enable time. Desktop lists the known capabilities with their registry risk descriptions in the Install confirmation; Install grants every listed capability and Cancel installs nothing. The backend binds that review to the exact source commit and declaration hash before publication and records consent through the same writer as the CLI; unknown capability ids are ignored with a warning, as on the CLI. The CLI keeps its default-No interactive prompt and grants nothing new in a non-interactive session. Catalog verification, enabling and dependency consent do not grant capabilities; a later version that adds a capability asks again for just the addition.
- Capabilities are consent + audit, not a sandbox. Probe with `ctx.has_capability("tools.override")` and degrade gracefully. Pip-distributed plugins declare them in the `hermes_agent.plugin_capabilities` entry-point group (`"<plugin-id>.<capability-id>"`).
- Portable Agent Plugins v1 packages (`plugin.json`, `skills/*/SKILL.md`, root `mcp.json`) install via `hermes plugins install owner/repository --no-enable`; they are disabled until enabled, run with full trust, and Hermes supports an explicit subset (stdio and Streamable HTTP MCP; legacy `sse` skipped). A `extensions."com.nousresearch.hermes".servers.<name>.trust: "untrusted"` entry gates MCP calls: every call to that server asks first (v1.0.0; see the untrusted MCP servers note below).
- Compatibility contract: documented `PluginContext` methods are not removed or renamed; hook payloads grow as keyword fields (use `**kwargs`); unknown manifest fields are ignored. Deprecations need a replacement, a once-per-process warning, and at least two minor releases of support. Replacing/wrapping core internals (`AIAgent.<method> = ...`, `setattr` on Hermes modules, `sys.modules`) is unsupported and rejected by catalog validation (`no core override`).
- Sep 2026 module decomposition: old internal import paths were removed after 2026-09-14; a plugin importing them fails with `ImportError`. Use `ctx` and documented ABCs instead of internals.
- Codex or Nous sign-in: do not read or refresh `~/.codex/auth.json` or Hermes's `auth.json`. Declare `requires_auth: [openai-codex]` (or `[nous]`) and call `credentialed_provider_request(provider, method, url, *, json=None, headers=None, timeout=30.0)` from `hermes_cli.plugin_provider_requests`, which returns a `ProviderResponse` (`status`, `headers`, `body`, `.text`, `.json()`). Redirects are never followed, undeclared callers get `PermissionError`, no sign-in raises `ProviderNotSignedIn`.
- Where the token goes: for `openai-codex` only `https://chatgpt.com` and `https://api.openai.com` (an agent whose Codex credential routes to a custom gateway is refused); for `nous` only the origin of the Portal that issued it: `https://portal.nousresearch.com`, or the Portal named by `HERMES_PORTAL_BASE_URL` or by the stored sign-in. Any other URL, a plaintext `http://` URL to anything but localhost, and a URL with `user:password@` userinfo raise `PermissionError` before a request is made. A plaintext localhost request ignores `HTTP_PROXY` / `ALL_PROXY` (as does the Nous token refresh or free-tier token mint Hermes may run first, for `localhost` or any loopback IP address); HTTPS requests keep your proxy settings.
- Nous sign-in is the one `hermes portal` creates. `ProviderNotSignedIn` is also raised if changing or removing the `HERMES_PORTAL_BASE_URL` override would route the stored sign-in to a different Portal: restore the original override or sign in to the new Portal.
- Token redaction: Hermes never hands your code its auth objects and replaces the exact token it attached with `[REDACTED]` wherever the response headers, body or a request error's message echo it; encoded or derived forms (base64, for example) are not detected. For a failed Nous refresh or guest mint, Hermes reports the error type or a known code and its own instructions, not the server's message.
- Secrets: read declared `requires_env` / `config_schema` secrets with `agent.secret_scope.get_secret(NAME)`; never read `.env` or `auth.json` directly. `secret` config fields never touch `config.yaml`. Local terminal commands do not see a `secret` value: a skill that needs it in a shell lists the name in `required_environment_variables`, or the user adds it to `terminal.env_passthrough`.
- Durable state: never write into the plugin directory (`hermes plugins update` / `remove` delete it). Use `plugins.plugin_storage.plugin_data_dir(name)` / `plugin_db(name)` (`<hermes home>/plugin-data/<name>/`).
- `pre_llm_call` injection appends to the current turn's user message (not the system prompt, to preserve prompt cache); hook context reaches the model whole up to the size of one tool result (100,000 characters, less on small context windows); more is written to `$HERMES_HOME/cache/spillover/<uuid>.txt` and replaced with a preview plus the path (`hooks.output_spill.max_chars` lowers the limit). Multiple plugins' contexts are joined with blank lines in alphabetical plugin order.
- Middleware: `next_call` is single-use; a raising callback is logged and skipped; payloads carry `middleware_schema_version` (`hermes.middleware.v1`).
- Overriding a built-in tool needs `override=True` plus operator grant `plugins.entries.<id>.allow_tool_override: true` (or the `tools.override` capability consent); otherwise `PluginToolOverrideError`.
- Dependency security: Hermes's 3-day `exclude-newer` release-age check covers only Hermes's own dependencies; plugin authors should use upper bounds and their own release quarantine.
- Lazy installs: `from pm import ensure_import` takes a `pyproject.toml` extra name (e.g. `"bedrock"`); the old `LAZY_DEPS` / `FeatureUnavailable` no longer exist. Use `plugins.plugin_utils.lazy_singleton` / `SingletonSlot` for thread-safe lazy singletons.
- Mid-run loading: gateway slash commands, hooks and platform callbacks activate immediately; `tools` and `prompt` sections apply from the next session; `mcp_servers` connect on `mcp.reload` or next session. There is no un-wire.
- Third-party-product plugins ship as standalone repos, not into the core tree. Nix/NixOS is no longer explicitly supported (best-effort). Distribute via pip with the entry-point group `hermes_agent.plugins`.
- `pre_tool_call` return contract (block / approve / modify, precedence) is documented in full at https://hermesagent.com/docs/user-guide/features/hooks#pre_tool_call.
- Portable packages: skills are named `<plugin-name>:<skill>` (e.g. `blender:blender`), the same form as a native plugin's; if two loaded plugins would register the same qualified name, the second one's skill is skipped with a warning naming both. The data directory keeps a name derived from the plugin key (`plugin-data/agent-plugin-<slug>-<hash>`). To pass a user's variable to a stdio MCP server declare `"NAME": "${NAME}"` in `mcp.json` env (value from the user's shell or profile `.env`; unset or empty means the entry is dropped, the server never sees a literal `${NAME}`). With `trust: "untrusted"`, every call asks first (Once, Session or Always, per tool; a server-declared `readOnlyHint: true` is not trusted) and fails closed where nobody can answer. A same-name `config.yaml` server replaces the package's command or URL but keeps its `untrusted` request and the package's declared costs and spend limit unless it sets its own; only an explicit `trust: full` there widens it (v1.0.0). An unknown server-entry key (one a newer release added) is ignored with a warning and the package still installs; releases before this rule reject the package, so declare a new key together with a catalog `requires_hermes` floor (a `plugin.json` package has no `requires_hermes` field; the catalog entry's is its only floor). An explicit per-server MCP call budget above the shared concurrent-batch deadline becomes a sequential barrier in the outer tool executor.
- A `pyproject.toml` that installs nothing (`dependencies = []`, no `[build-system]`, extras or dependency groups) counts as no declaration: no dependency question and the dependency environment is left as is. The generated PM workspace is solved only for the installing interpreter's platform, so a dependency with no wheels for another platform does not block the plugin.
- Tool handler kwargs: Hermes also injects `conversation_id`. Key per-conversation state on `conversation_id` (the id of the conversation's first session; unchanged by a rotating compression `compression.in_place: false`, which replaces `session_id`); `/new` and `/branch` start a new conversation; a delegated subagent's calls carry its own `session_id` and its delegator's `conversation_id`; both are empty when the call has no session (e.g. a tool call from inside an `execute_code` script).
- `pre_llm_call` return contract (v0.23.1): besides context injection, `{"action": "block", "message": "..."}` vetoes the turn before any inference request: the message is shown and saved as the assistant reply, the turn makes zero model calls, and the result carries `turn_exit_reason: "blocked_by_plugin_pre_llm_call"`. The first block wins; a block without a message is ignored. The blocked prompt is stored as `[Message withheld: a pre_llm_call policy hook blocked it.]` (what later turns, compaction summaries, `session_search`, external memory providers and the background memory review see; the original is kept only as display metadata). A callback that raises or runs past `plugins.hook_callback_timeout` (30 s default) is skipped and the turn proceeds, so a policy hook should catch its own errors and return a block when it cannot decide.
- Overriding a built-in tool: the v0.23.1 example overrides `web_search` (toolset `plugin_my_search`, `override=True`); v0.22.2 used `browser_navigate`.
- Slash command handlers run in the gateway process that owns the session, also for the classic `hermes chat` CLI: return the text to show (`print()` goes to the gateway's stdout), take the working directory from `agent.runtime_cwd.resolve_agent_cwd()` not `os.getcwd()`, read session identity with `from gateway.session_context import get_session_env` (`HERMES_SESSION_PLATFORM`, `HERMES_SESSION_CHAT_ID`, ...) not `os.environ`, and for "who asked this turn" read `HERMES_SESSION_ACTOR_ID` / `HERMES_SESSION_ACTOR_NAME` (empty when the turn has no single actor; `HERMES_SESSION_USER_ID` is the session route and is empty in a shared chat such as Telegram observe mode). `source` is transport identity, not an authorization grant: authorize from stable ids and fail closed on `source=None`. Handler exceptions propagate; Hermes never retries with fewer arguments.
- Plugin RPC (`ctx.register_rpc`, `ctx.emit_to_session`): names are forced into `plugin.<plugin_id>.<name>` (a plugin id not matching `[a-z0-9_-]{1,64}`, such as a category plugin `image_gen/x`, raises `ValueError`); the handler runs off the gateway loop in the owning profile's scope (may be `async def`), must return JSON-encodable data, and an exception answers error `4001` reason `plugin_rpc_failed`; the call holds its client's request lane, so start long work in a thread and report through `emit_to_session`. Session events go only to that session's viewers (a reconnecting client replays them); returns `True` when a live viewer took the frame. `hermes_cli.plugin_events.emit_plugin_session_event(plugin_id, session_id, event, payload)` is the same call for code without `ctx`. Under `plugins.isolation: host` the emit calls are forwarded to the gateway process and the helper returns `False` when `plugin_id` is not that plugin's own. Works on a gateway that owns sessions (the shared `hermes gateway run` gateway); elsewhere `-32601` / `False`. Detect via `plugin-rpc-v1` in `runtime.describe`'s `capabilities`. A plugin method has the same gate as a plugin slash command (`session:control` capability and per-session authorization) and nothing per method: validate params and expose no more than the plugin's own data.
- Portable `plugin.json` `config_schema` is declared under `extensions."com.nousresearch.hermes".config_schema`; a secret whose `env` names a variable the package's `mcp.json` passes through reaches the MCP server right away (Hermes reconnects the plugin's servers whose resolved launch inputs changed after a save). Every save broadcasts `plugin.<id>.settings.changed` (payload `{ written: [...keys] }`; a secret-only save sends an empty list); read values from `plugin_api.py` with `load_config_readonly()` from `hermes_cli.config`.
- v1.1.1: `register(ctx)` and direct `ctx.register_*` registration are deprecated for new Python plugins; start with the [Python SDK guide](./python-sdk-guide.md) (`hermes_sdk`). Existing native plugins keep loading and no removal date is set (deprecation policy: migration guidance, coverage across at least two minor releases and at least one full calendar month of notice). Not deprecated: the Desktop Plugin SDK, web dashboard extensions, MCP servers, shell hooks, `HOOK.yaml` gateway hooks, custom TTS/STT commands, and the capabilities outside the current SDK. This page documents the native registration API.
- v1.1.1: plugin skills are listed by `skills_list` and in the system prompt's `<available_skills>` index while the plugin is enabled; `platforms` / `environments` / `requires_apps` hide a non-matching one (a skill hidden by `environments` or `requires_apps` still loads with an explicit `skill_view`), and `metadata.hermes` conditions such as `requires_tools` hide it from the system prompt only.
- v1.1.1: new `llm_http_response` hook (register with `ctx.register_hook`, in-process only; not shell hooks or `plugins.isolation: host`): `status_code` and `get_header(name)` when model response headers arrive, before body consumption, including error responses and retries. Callbacks are synchronous and short, results are ignored; it is not proof of body delivery, and you should capture identifiers, not credentials.
- v1.1.1: manifest field `legacy_config_key` names a top-level `config.yaml` section the plugin's settings used to live in; it must equal the plugin `name`, `get_config` falls back to it, `set_config` never writes there. A plugin can also serve a skill catalog: see [Plugin-served skill catalogs](./skill-catalog-provider.md) (experimental).
- Source: https://hermesagent.com/docs/developer-guide/plugins (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; served from `developer-guide/plugins/index.md`; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Asking your desktop half: `ctx.request_client` (new in v1.0.3)

The reverse of `register_rpc`: a tool (or any code running for a session) asks the desktop half of the same plugin to act and waits for its answer. `ctx.request_client(session_id, name, payload=None, *, timeout=60)` sends a `plugin.request` server request to the windows viewing `session_id`, one at a time until one answers; the desktop half answers it with `ctx.onRequest(name, handler)` (see [Desktop Plugin SDK](./desktop-plugin-sdk.md)).

```python
from hermes_cli.plugin_rpc import PluginClientRequestError

def canvas_tool(args, *, session_id=None, **_):
    try:
        result = ctx.request_client(session_id, "canvas.run", {"script": args["script"]}, timeout=120)
    except PluginClientRequestError as exc:
        return json.dumps({"error": str(exc), "reason": exc.reason})
    return json.dumps(result)
```

- It returns the JSON value the handler returned, or raises `PluginClientRequestError`: `reason == "unanswered"` when no window answered (none attached, every attached one declined or has the desktop half off, the turn was stopped, or `timeout` passed; once every viewer declined it raises at once) and `reason == "failed"` when the handler threw. There is no fallback value. Under `plugins.isolation: host` the same class and `reason` reach your code.
- It blocks the calling thread; call it from a tool handler or a worker thread, never from the gateway loop. A stop ends the wait at once. `timeout` is in seconds, at most 600.
- `name` is a bare dotted name like `register_rpc`'s, `payload` any JSON value. Your plugin id is stamped on the request, so it reaches only your own desktop half.
- With no window to ask (a `hermes chat` terminal declines, cron, a `dashboard.turn_isolation` compute child) the call raises `reason == "unanswered"` at once. The request is never replayed to a window that reconnects, so one call never runs the handler twice.

### Use your own OAuth client (new since v0.22.2)

A plugin calling a third-party API with the user's own OAuth client (e.g. a Google Cloud "Desktop app" client) does not run the consent flow or store/refresh the token; declare the client and Hermes owns the grant:

```yaml
name: gemini-voice
requires_env:
  - name: GEMINI_VOICE_CLIENT_ID
  - name: GEMINI_VOICE_CLIENT_SECRET
    secret: true
oauth:
  - id: google
    authorize_url: https://accounts.google.com/o/oauth2/v2/auth
    token_url: https://oauth2.googleapis.com/token
    scopes:
      - https://www.googleapis.com/auth/calendar.events.owned
      - https://www.googleapis.com/auth/documents
    client_id_env: GEMINI_VOICE_CLIENT_ID
    client_secret_env: GEMINI_VOICE_CLIENT_SECRET  # optional: a public PKCE client has none
    hosts: [www.googleapis.com, docs.googleapis.com]
    authorize_params: {access_type: offline, prompt: consent}  # Google issues a refresh token only with these
```

The user signs in once from a terminal with `hermes auth add gemini-voice:google` (plugin key, a colon, the entry's `id`): PKCE with a loopback redirect on `127.0.0.1`. `hermes auth status|refresh|logout gemini-voice:google` show, refresh and remove the grant; it lives in the active profile's `auth.json` and is refreshed on use once less than two minutes remain; a sign-in is never started under the gateway or cron.

```python
from hermes_cli.auth_constants import AuthError
from hermes_cli.plugin_provider_requests import ProviderNotSignedIn, credentialed_provider_request

def create_document(title: str) -> dict:
    try:
        resp = credentialed_provider_request(
            "google", "POST", "https://docs.googleapis.com/v1/documents", json={"title": title}, timeout=20)
    except ProviderNotSignedIn as exc:
        return {"ok": False, "error": str(exc)}  # names `hermes auth add gemini-voice:google`
    except AuthError as exc:
        return {"ok": False, "error": f"{exc.code}: {exc}"}
    return {"ok": resp.status < 300, "status": resp.status, "body": resp.json()}
```

Rules: `authorize_url`, `token_url` and every `hosts` entry are `https` only (no loopback exception); the bearer goes only to `https://<host>` (port 443) for the entry's `hosts`, matched exactly, else `PermissionError` before a request; `client_id_env` / `client_secret_env` name the plugin's own variables (a variable Hermes itself uses is refused); the grant is stored under the calling plugin's key and follows the declaration (a changed token URL, hosts, scopes or client variables gives `ProviderNotSignedIn` until re-sign-in; a catalog re-pin changing the authorize/token host, hosts or scopes asks before updating). `AuthError` codes: `oauth_client_id_missing`, `oauth_client_secret_missing`, `invalid_client`, `unauthorized_client`, `invalid_scope`, `oauth_refresh_failed`; a revoked grant (`invalid_grant`) is retired. `hermes auth add` refuses to run from the gateway, cron or an agent session; `hermes plugins remove` drops the grants; `hermes auth logout <plugin>:<id>` still works after the plugin is gone. Consent and visibility, not a sandbox.

### MCP tool costs, spend limit and timeout in portable packages (new since v0.22.2)

```json
{
  "extensions": {
    "com.nousresearch.hermes": {
      "servers": {
        "renders": {
          "trust": "untrusted",
          "costs": {
            "create_image": 20,
            "animate": { "credits": [5, 20], "note": "per animation" }
          },
          "spend_limit": 100,
          "cost_unit": "credits"
        }
      }
    }
  }
}
```

Keys of `costs` are MCP tool names as the server lists them; a cost is a non-negative number, a `[min, max]` range, or an object with `credits` and a short `note`. `spend_limit` is optional (`0` or absent = no limit), `cost_unit` defaults to `credits`; a call that would take the chat past `spend_limit` asks first even for a trusted server. They map to native `tool_costs`, `spend_limit`, `cost_unit`. A long-running server can declare a Hermes-specific tool-call `timeout` (seconds, positive finite number within the platform's thread-wait limit) under `servers.<name>.timeout`; it extends the wait budget, not the cancellation or permission policy.

### `hermes_state` deprecated: use the storage interface

Session storage sits behind a storage interface: typed contracts in `persistence/` and one entry point, `persistence_assembly`. The `SessionDB` class and the `hermes_state_*` modules are removed; for outside plugins, `hermes_state` and `hermes_state_registry` stay importable as a deprecated stand-in. The first use of a name warns once per process; the modules are supported through v1.0, v1.1 and v1.2 and removed no earlier than v1.3.0. Names not in the replacement table are not carried and `hermes plugins validate` reports an import of one. A dashboard route that listed sessions migrates like this (key replacements: `SessionDB()` -> `persistence_assembly.open_persistence(profile_scope())`, `SessionDB(read_only=True)` -> `open_persistence_reader(profile_scope().profile_dir)`, `AsyncSessionDB(db)` -> `store.aio`, `get_session` -> `store.sessions.get`, `list_sessions_rich` -> `store.sessions.list_sessions(SessionQuery(...), SessionWindow(...))`, `get_messages` -> `store.messages.read_transcript`, `search_messages` -> `store.search.search_messages`, `get_meta` / `set_meta` -> `store.state_meta.get` / `.set`; see the official page for the full table):

```python
# Before
from hermes_state import SessionDB

db = SessionDB(read_only=True)
try:
    rows = db.list_sessions_rich(limit=50)
finally:
    db.close()

# After
from persistence.conversation.sessions import SessionQuery, SessionWindow
from persistence_assembly import open_persistence_reader, profile_scope

with open_persistence_reader(profile_scope().profile_dir) as store:
    rows = [entry.as_list_row() for entry in store.sessions.list_sessions(SessionQuery(), SessionWindow(limit=50))]
```

Moved internal modules stay importable under their old names for pinned catalog plugins (supported through v1.2, removed no earlier than v1.3.0): e.g. `tools.delegate_tool` -> `agent.subagents.spawn`, `tools.send_message_tool` -> `gateway.outbound.send`, `tools.mcp_tool_handlers` -> `tools.mcp.handlers`, `tools.process_registry` -> `terminal_backends.process_registry`, `toolsets` -> `tools.toolsets`, `model_tools.get_tool_definitions` -> `tools.schemas`, `model_tools.handle_function_call` -> `tools.calls`, `hermes_state_wal` -> `sqlite_support`. These are internal under both names; import from the new location. A core PR that removes a name a pinned catalog plugin imports gets a non-blocking warning from the "Name the pinned catalog plugins this change breaks" CI step.

### Public helpers: file safety, credentialed requests, retry, pricing, User-Agent, xAI

| Import | What it gives you |
|---|---|
| `agent.file_safety.get_read_block_error(path)` / `raise_if_read_blocked(path)` | Error string (or `ValueError`) if Hermes's file tools would refuse to read `path`; pass an absolute path |
| `agent.file_safety.get_write_denied_error(path)` / `is_write_denied(path)` | Same for writes (credential stores, skills-hub cache, `/proc`, outside `HERMES_WRITE_SAFE_ROOT`; project-local `.env` files are read-denied but writable) |
| `hermes_yaml.safe_load(text)` / `safe_dump(data)` | The YAML reader and writer Hermes uses; Hermes does not ship PyYAML |
| `hermes_cli.urllib_security.open_credentialed_url(request, timeout=...)` | Opens a `urllib.request.Request` dropping credential headers when a redirect leaves the original origin |
| `agent.retry_utils.parse_retry_after_seconds(value)` | Seconds from a `Retry-After` value or headers mapping (float clamped at `0.0`), or `None` |
| `agent.aux_accounting.main_endpoint_pricing_key(base_url)` | The key Hermes' pricing sends, only when `base_url` is the configured main endpoint; `None` otherwise |
| `hermes_cli.version_info.hermes_user_agent(product)` | `<product>/<Hermes version>` for a `User-Agent` header (call where the request is built) |
| `hermes_cli.auth_xai.resolve_xai_http_credentials()` / `has_xai_credentials()` | `{"provider", "api_key", "base_url"}` for a direct xAI call; `has_xai_credentials()` does no I/O beyond reading `auth.json` (use it in `is_available()`) |
| `ctx.redact_text(text, force=True)` | Same scrubber as Hermes' own output at its strongest setting; use before storing or sending text |
| `hermes_cli.config_effective.load_root_config()` | The root Hermes home's merged config for machine-level settings |
| `hermes_time.deadline_clock()` | Process-local expiry clock that advances through system suspend; do not persist it or compare with `time.time()` |

```python
from agent.file_safety import get_read_block_error
from hermes_yaml import safe_load

def load_recipe(path):
    if err := get_read_block_error(path):
        return err
    with open(path, encoding="utf-8") as fh:
        return safe_load(fh)
```

```python
import urllib.request

from hermes_cli.urllib_security import open_credentialed_url

def fetch_models(base_url, api_key):
    request = urllib.request.Request(f"{base_url}/models", headers={"Authorization": f"Bearer {api_key}"})
    with open_credentialed_url(request, timeout=10) as response:
        return response.read()
```

### Review signals, idle tasks and cron helpers

- `review_signals`: after every successful turn `post_llm_call` carries the counters behind Hermes' own background memory/skill review and whether it is due and enabled (keys such as `background_review_enabled`, `skill_review_due`).

```python
def register(ctx):
    def on_post_llm_call(review_signals=None, **kwargs):
        if not review_signals or not review_signals["background_review_enabled"]:
            return  # cron run, subagent, or the user turned background review off
        if review_signals["skill_review_due"]:
            ...  # the same turn Hermes reviews skills on

    ctx.register_hook("post_llm_call", on_post_llm_call)
```

- `ctx.register_idle_task(name, fn, *, interval_hours, min_idle_hours=2, first_run="defer")` (experimental) runs a session-less job on the skill curator's idle schedule when the host has been idle `min_idle_hours`, `interval_hours` (floored to 1) have passed, the task is not paused (`hermes plugins idle-tasks <plugin> --pause <task>`) and no other run is in flight. See Plugin LLM Access for the run rules.
- `cron.plugin_api.ensure_named_job(name, *, prompt, schedule, repeat=None, deliver=None, enabled_toolsets=None, home=None)` returns the stored job named exactly `name`, creating it when none exists (disabled jobs count; two or more raise `AmbiguousJobReference`; an existing enabled job is re-registered but its prompt and schedule are not updated; registration failure raises `CronSchedulerRegistrationError`; not atomic across processes). `ctx.cron_delivery_platforms(job_id=None)` returns the platforms cron would deliver to now; `ctx.cron_agent_scheduling_allowed()` is `True` only when the agent sets `cron.allow_agent_scheduling: true`.
- `hermes_cli.gateway_platform_live.reconcile_running_gateway_platforms(profile_name, home, *, timeout=15.0)` asks the running gateway that serves the agent to start, restart or stop platforms after your plugin changes the platform setup.
- Plugin tools: `ctx.register_tool()` puts a tool in the registry; a plugin toolset is on for every platform until the user saves a choice in `hermes tools`; pass `default_platforms=("feishu",)` for a tool that only works on some platforms. Inside a plugin's session fork the handler also receives `turn_origin="plugin_fork:<plugin id>"`.
- `hermes plugins config <name>` lists every `config_schema` key and every `requires_env` variable with its current value and edits them one at a time. `plugin_data_dir()` raises `FileNotFoundError` when the active named agent was deleted or renamed while a session was still bound to it.
- Capabilities: `llm.session_fork` (run a bounded background copy of the session's agent; see Plugin LLM Access).
- OAuth clients (`oauth:` entries): optional `redirect_port` (1024-65535) and `redirect_path` (default `/callback`) pin the loopback redirect for an IdP that only accepts a verbatim-registered URI; `redirect_host: localhost` writes `http://localhost:<port><path>` for an IdP that refuses IP addresses (the listener still binds `127.0.0.1`); `scope_separator: ","` joins scopes with commas.
- CLI install also asks the running dashboard / Desktop backend to load the plugin for the requested agent; if that fails the activation result includes `backend_error`, and a successful gateway reload does not mean the backend loaded the plugin.
- Untrusted MCP servers in portable packages: every call to such a server asks the user first (Once, Session or Always, per tool); server-declared `readOnlyHint: true` annotations are not trusted. A `config.yaml` server with the same name replaces the package's command or URL but keeps its `untrusted` request and declared costs / spend limit; only an explicit `trust: full` there widens it.

### Rewrite the reply before the user sees it: `hold_stream=True`

```python
def register(ctx):
    ctx.register_hook("transform_llm_output", redact, hold_stream=True)
```

Every session in the profile that loads the plugin then stops streaming its replies (typing/thinking indicator, then only your rewritten final); commentary between tool calls is dropped for those turns; if the hook raises or times out the user gets a short "reply withheld" notice instead of the original. Leave the flag off for cosmetic transforms.

### Per-session environment variables: `ctx.register_session_env`

```python
def pane_env(session_id):
    pane = find_pane_showing(session_id)  # your plugin's own lookup
    if pane is None:
        return {}  # the commands keep the gateway's own values
    return {"MY_PANE": pane.id, "MY_PANE_SOCKET": pane.socket or None}

def register(ctx):
    ctx.register_session_env(["MY_PANE", "MY_PANE_SOCKET"], pane_env)
```

`resolver(session_id)` runs each time Hermes starts a local process for a session (foreground/background `terminal` command, `terminal()` from `execute_code`, other subprocesses that get `HERMES_SESSION_*`). Return declared names mapped to strings; `None` removes the name; omitted names keep the gateway's value; undeclared names are ignored. Declared names are never saved in the shared shell snapshot. One plugin per name per profile (`ValueError` naming the other plugin otherwise). Names must be valid env var names; `HERMES_*` refused; credential names the subprocess scrub removes are removed from your values. A raising resolver is logged and contributes nothing; keep it fast. Local terminal backend only (Docker, SSH, Modal and other sandboxes do not receive them).

### Asking the user to pick: `ctx.ask_choice`

Adapted (not in the official docs): the official example registers `delegation`, a built-in command name; it is renamed `delegate-mode` (including the usage string).

```python
_MODES = [
    {"value": "default", "label": "Default", "description": "delegation.model / parent model"},
    {"value": "model_map", "label": "Model routes", "description": "per-task model map"},
    {"value": "profile_routes", "label": "Profiles", "description": "delegate to other profiles"},
]

def register(ctx):
    def delegation(raw_args: str) -> str:
        mode = raw_args.strip() or ctx.ask_choice("Delegation mode", _MODES)
        if mode not in {m["value"] for m in _MODES}:
            return "Usage: /delegate-mode default|model_map|profile_routes"
        ctx.set_config("mode", mode)
        return f"Delegation mode: {mode}"

    ctx.register_command("delegate-mode", delegation, description="Switch the delegation mode",
                         args_hint="[mode]")
```

Telegram, Discord and Slack show a card with one button per choice (plus "Other"); other messaging platforms a numbered list; classic CLI, Ink TUI and Desktop the clarify picker. A choice is a string or `{"value", "label", "description"}`; a typed value or label also picks it. Returns `None` on cancel, non-choice text, clarify timeout, or when nothing can ask.

### Calling-session context for slash commands

Adapted (not in the official docs): the official example registers `whoami`, which is already a built-in slash command and so would be rejected; the command is renamed `callerinfo` here.

```python
def _handle_callerinfo(raw_args: str, *, session_id: str = "", platform: str = "", source=None) -> str:
    user = source.user_id if source is not None else "local user"
    return f"{user} on {platform}, session {session_id or '(none yet)'}"

def register(ctx):
    ctx.register_command("callerinfo", handler=_handle_callerinfo, description="Show the calling session")
```

Keywords `session_id` (empty when the chat has no session yet), `session_key` (routing key), `platform` (`telegram`, `discord`, ..., `local`, `cli`, `tui`, `desktop`) and `source` (the adapter-derived `gateway.session.SessionSource` when the gateway dispatched the command, else `None`) are passed only if the handler declares them (or `**kwargs`); a handler declaring none keeps the one-argument call.

### Plugin RPC example (frontend to Python half)

```python
def register(ctx):
    def pane_state(params, *, session_id, **kwargs):
        # session_id is the session the call named (None for a sessionless call), already authorized.
        state = load_state(session_id)
        ctx.emit_to_session(session_id, "pane.changed", {"rows": len(state)})
        return {"rows": state}

    ctx.register_rpc("pane.state", pane_state)
```

```json
{"jsonrpc": "2.0", "id": 7, "method": "plugin.my-plugin.pane.state", "params": {"session_id": "local-…", "page": 2}}
```

### Read the skill catalog (public helpers)

| Import | What it gives you |
|---|---|
| `tools.skills_tool.find_all_skills(*, skip_disabled=False)` | Loadable skills as `{"name", "description", "category"}` dicts (the cached, first-wins, platform/environment-gated walk `skills_list` uses); `name` is what `skill_view()` accepts |
| `tools.skills_tool.sort_skills(skills)` | The one listing order (category, then name) |
| `tools.skills_tool.skill_search_dirs()` | `(roots, active_dir)`: `(tier, dir)` roots in precedence order and the live agent's skills dir |
| `tools.skills_tool.skill_lookup_path_error(name)` | Error string if `name` is absolute or contains `..`, else `None`; check before any lookup |
| `tools.skills_tool.locate_skill(name, local_category_name, roots)` | `(error_json, skill_dir, skill_md)` for one name over `roots` (tier precedence, same-tier collision refusal, project-skill quarantine gate); pass `None` for `local_category_name` unless you need an extra relative path |
| `tools.skills_sync.dir_hash(directory)` | The package hash the bundled-skill sync stores |
| `tools.skill_usage.read_skill_name(skill_md, fallback)` | The frontmatter `name:` of a `SKILL.md`, else `fallback` |

```python
from tools.skills_tool import find_all_skills, locate_skill, skill_lookup_path_error, skill_search_dirs, sort_skills

def list_skills():
    return sort_skills(find_all_skills())

def open_skill(name):
    if err := skill_lookup_path_error(name):
        return err
    roots, _active = skill_search_dirs()
    error, _skill_dir, skill_md = locate_skill(name, None, roots)
    return error or skill_md.read_text(encoding="utf-8-sig", errors="replace")
```

Plugin-registered skills (`ctx.register_skill`) are not on disk under these roots; `find_all_skills()` returns the on-disk catalog only.

### Inventory and delegated work: `ctx.inventory`, `ctx.register_subagent_observer` (new in v1.0.8)

```python
from hermes_cli.plugin_events import SubagentEvent


def register(ctx):
    def observe(event: SubagentEvent) -> None:
        if event.phase == "stop":
            ctx.state.set("last_status", event.status)

    ctx.register_subagent_observer(observe)
```

- `ctx.inventory()` returns a frozen `PluginInventory` with two tuples: `plugins` (discovered plugins by registry key, disabled ones included: `key`, `name`, `version`, `kind`, `enabled`) and `tools` (registered tools by name: `name`, `toolset`, `description`; global tools and this profile's registrations, not a session's temporary tools). It runs no availability checks and grants no permission to call a tool; use `ctx.dispatch_tool()` for a call.
- `SubagentEvent` fields: `phase` (`"start"` / `"stop"`), `parent_session_id`, `parent_turn_id`, `child_session_id`, `child_role`, and on a stop `status` and `duration_ms`. It never carries the goal, summary or tool arguments. The callback is synchronous, its return value is ignored, and Hermes removes both subscriptions on unload.

### Speech and media: `ctx.media` (new in v1.0.8)

`ctx.media` runs in the profile that owns the plugin, even under `plugins.isolation: host`. Hermes selects the provider and resolves credentials; calls from a different profile fail rather than borrowing its credentials. The returned records are immutable.

```python
def repeat_recording(ctx, path: str) -> tuple[str, ...]:
    if not ctx.media.settings().transcription_enabled:
        return ()
    transcript = ctx.media.transcribe(path)
    return ctx.media.synthesize(transcript.text).paths
```

| Method | What it does |
|---|---|
| `settings()` | Transcription provider and language, synthesis provider and voice, wake phrase and eligible surfaces; never opens a microphone |
| `transcribe(path, model=...)` | Uses the configured speech recognizer. `transcribe_local(path)` only tries installed local recognizers. Neither overrides disabled transcription |
| `synthesize(text)` | Returns the provider, all output paths and whether the files can be sent as voice messages (`provider`, `paths`, `voice_compatible`) |
| `stream_pcm(text, receive)` | Calls the synchronous `receive(chunk, sample_rate)` with mono signed 16-bit little-endian audio. `receive` must return `True` to continue: the docs say "return `False` to stop", and the v1.0.8 code stops on any value other than `True`. The method returns `False` when no audio was delivered; the plugin then decides whether to request file synthesis |
| `cache("image", url)` / `cache("video", url)` | Stores generated media under the profile cache with the native providers' URL, redirect and size checks |
| `accepts_images()` | Checks the current model route |
| `await native_image(source, question)` | Returns text, an image data URL and a summary for that route; a refused route never triggers an auxiliary model call |

### Unload cleanup and supervised tasks: `ctx.on_unload`, `ctx.spawn_task` (new in v1.0.8)

```python
def register(ctx):
    client = AcmeClient()
    ctx.on_unload(client.close)

    async def _watch():
        async for event in client.events():
            ...

    task = None

    async def start_watch(args):
        nonlocal task
        if task is not None and not task.done():
            return "Already watching"
        task = ctx.spawn_task(_watch(), name="acme:watch")
        return "Watching"

    ctx.register_command("acme-watch", handler=start_watch, description="Watch Acme events")
```

- `ctx.on_unload(callback)`: a no-argument callable that runs when the plugin is unloaded or reloaded, in reverse order of registration, interleaved with the teardown of the plugin's other registrations; an exception is logged and does not stop the rest.
- `ctx.spawn_task(coro, *, name=None)` starts `coro` as an asyncio task that Hermes cancels on unload or forced reload, and returns the task. It needs a running event loop (a gateway hook or an async slash-command handler); without one it raises `RuntimeError`.

### Add an `@` context reference: `ctx.register_context_reference` (new in v1.0.8)

```python
from agent.context_references import ContextCompletionItem, ContextReferenceProvider


class IssueReferences(ContextReferenceProvider):
    prefix = "issue"                 # users type @issue:<id>
    description = "Acme tracker issue"

    async def autocomplete(self, query: str, *, limit: int = 10) -> list[ContextCompletionItem]:
        return [ContextCompletionItem(text=str(i.id), display=i.title)
                for i in await search_issues(query, limit)]

    async def expand(self, target: str) -> str | None:
        issue = await fetch_issue(target)
        return issue.body if issue else None  # None skips the reference


def register(ctx):
    ctx.register_context_reference(IssueReferences())
```

The built-in prefixes (`diff`, `staged`, `file`, `folder`, `git`, `url`) and a prefix another plugin already holds are refused with a logged warning.

### Hold new work while Hermes is paused: `check_paused` (new in v1.0.8)

`hermes pause` (or `/pause`) holds new work until `hermes resume`; work already running is left alone. A plugin that starts agent work on its own (a webhook, a poller, a platform event outside the normal message path) checks `agent.estop.check_paused(component, logger)` before it starts. It returns `True` while the pause is on, for the agent's own home or the root home, and logs one line the first time `component` sees the pause (again only after a call with that `component` has seen Hermes unpaused). Nothing is cached: call it per event, not once at startup.

```python
import logging

from agent.estop import check_paused

logger = logging.getLogger(__name__)

def on_comment_event(event):
    if check_paused("myplugin-comments", logger):
        return  # paused: drop it, or keep it and retry after `hermes resume`
    start_agent_turn(event)
```

## Related

- [Application declarations](./plugins-application-declarations.md)
- [Submitting to the Plugin Catalog](./plugins-catalog-submission.md)
- [Plugin LLM Access](./plugin-llm-access.md)
- [Observer Hooks](./observer-hooks.md)
