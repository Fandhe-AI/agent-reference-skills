# Plugins

Hermes plugin system for adding custom tools, hooks, slash commands and integrations without modifying core code. Drop a directory with `plugin.yaml` and Python code into `~/.hermes/plugins/`.

## Signature / Usage

```text
~/.hermes/plugins/hello-world/
├── plugin.yaml      # manifest
└── __init__.py      # register(ctx)
```

```yaml
# plugin.yaml
name: hello-world
version: "1.0"
description: A minimal example plugin
provides_tools:
  - hello_world
provides_hooks:
  - post_tool_call
```

```python
import json

def register(ctx):
    schema = {
        "name": "hello_world",
        "description": "Returns a friendly greeting for the given name.",
        "parameters": {
            "type": "object",
            "properties": {"name": {"type": "string", "description": "Name to greet"}},
            "required": ["name"],
        },
    }

    def handle_hello(params, **kwargs):
        del kwargs
        name = params.get("name", "World")
        return json.dumps({"success": True, "greeting": f"Hello, {name}!"})

    ctx.register_tool(name="hello_world", toolset="hello_world", schema=schema, handler=handle_hello)

    def on_tool_call(tool_name, args, result, **kwargs):
        print(f"[hello-world] tool called: {tool_name}")

    ctx.register_hook("post_tool_call", on_tool_call)
```

## What plugins can do (`ctx.*`)

| Capability | API |
|-----------|-----|
| Add tools | `ctx.register_tool(name=, toolset=, schema=, handler=)` |
| Add hooks | `ctx.register_hook("post_tool_call", cb)` |
| Slash commands | `ctx.register_command(name, handler, description)` |
| Dispatch tools | `ctx.dispatch_tool(tool_name, args)` |
| CLI commands | `ctx.register_cli_command(name, help, setup_fn, handler_fn)` |
| Inject messages | `ctx.inject_message(content, role="user", *, session_key=None, origin=None) -> bool` |
| Post a card with no model turn | `ctx.post_card({"text": ..., "directive": ...}, session_key=...)` (async: `await ctx.apost_card(...)`); experimental, see Notes |
| Post and edit a status message | `handle = ctx.post_message(text)`, then `handle.edit(text)` (async: `await ctx.apost_message(text)` / `await handle.aedit(text)`) |
| Working dir / client of the calling session | `ctx.session_cwd()`, `ctx.session_surface()` (`"cli"`, `"tui"`, `"desktop"`, `"acp"` or the messaging platform) |
| Bundle skills | `ctx.register_skill(name, path)` (namespaced `plugin:skill`) |
| Gate on env vars | `requires_env: [API_KEY]` in `plugin.yaml` |
| Distribute via pip | `[project.entry-points."hermes_agent.plugins"]` |
| Gateway platform | `ctx.register_platform(name, label, adapter_factory, check_fn, ...)` |
| Image / video gen backend | `ctx.register_image_gen_provider(p)` / `ctx.register_video_gen_provider(p)` |
| Delegation strategy | `ctx.register_delegation_provider(provider)` (routes each `delegate_task` subagent; selected by `delegation.backend`; lives in `plugins/delegation/<name>/`, `default` = today's routing) |
| Context engine | `ctx.register_context_engine(engine)` |
| Terminal backend | `ctx.register_terminal_environment_provider(p)` |
| Computer-use driver | `ctx.register_computer_use_provider(p)` (select via `computer_use.backend`) |
| Approval prompts | `ctx.register_approval_transport(name, present_fn)` |
| TTS / STT backend | `ctx.register_tts_provider()` / `ctx.register_transcription_provider()` |
| Host-owned LLM call | `ctx.llm.complete(...)` / `ctx.llm.complete_structured(...)` |
| MCP tool call | `ctx.call_mcp(server, tool, arguments=None, timeout=30) -> dict` |
| Platform actions | `await ctx.platform_actions.add_reaction(...)` / `set_thread_title(...)` (Telegram, Discord; capability-gated) |
| Memory backend / model provider | Subclass `MemoryProvider` in `plugins/memory/<name>/`; `register_provider(ProviderProfile(...))` in `plugins/model-providers/<name>/` (separate loaders) |

## Options / Props

```yaml
plugins:
  enabled: [my-tool-plugin, disk-cleanup]
  disabled: [noisy-plugin]        # deny-list, always wins
  clone_timeout_seconds: 300      # clamped to 3600
  hook_callback_timeout: 30       # 0 disables; clamped to 600; timed-out pre_tool_call fails closed
  load_timeout_seconds: 10        # 0 disables; clamped to 600
  scan_on_install: true
  isolation: in_process           # or: host
  host:
    launcher: []
  entries:
    my-plugin:
      allow_gateway_injection: true
      mcp_allowlist: ["knowledge_rag", "github"]
```

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `plugins.enabled` | list | — | Allow-list of plugin names to load |
| `plugins.disabled` | list | — | Deny-list, always wins |
| `plugins.clone_timeout_seconds` | number | `300` | Clamped to 3600 |
| `plugins.hook_callback_timeout` | number | `30` | `0` disables; clamped to 600; timed-out `pre_tool_call` fails closed |
| `plugins.load_timeout_seconds` | number | `10` | `0` disables; clamped to 600 |
| `plugins.scan_on_install` | boolean | `true` | — |
| `plugins.auto_apply` | boolean | `true` | Auto-update: the gateway's scheduled check applies catalog re-pins and tracked Git pulls |
| `plugins.auto_update_check_hours` | number | `24` | Interval of the scheduled check; `0` disables it |
| `plugins.isolation` | string | `in_process` | `in_process` or `host` |
| `plugins.host.launcher` | list | `[]` | — |
| `plugins.entries.<name>.allow_gateway_injection` | boolean | — | Required for `ctx.inject_message` in gateway mode |
| `plugins.entries.<name>.mcp_allowlist` | list | — | Per-server allow-list for `ctx.call_mcp` (no wildcards) |

Plugin sources:

| Source | Path |
|--------|------|
| Bundled | `<repo>/plugins/` |
| User | `~/.hermes/plugins/` |
| Project | `.hermes/plugins/` (not loaded by the gateway that runs sessions; see Notes) |
| pip | `hermes_agent.plugins` entry points |
| Nix | `services.hermes-agent.extraPlugins` / `extraPythonPackages` |

Valid hooks: directive `pre_tool_call`, `pre_llm_call`, `pre_verify`, `pre_gateway_dispatch`; transform `transform_tool_result`, `transform_terminal_output`, `transform_llm_output`, `pre_transcription`; observer `on_tool_start`, `post_tool_call`, `post_llm_call`, `pre_api_request`, `post_api_request`, `api_request_error`, `pre_auxiliary_call`, `post_auxiliary_call`, `on_stream_start`, `on_stream_delta`, `on_stream_end`, `on_interim_message`, `on_session_start`, `on_session_end`, `on_session_finalize`, `on_session_reset`, `post_compaction`, `post_curator_run`, `on_session_delete`, `agent_loop_stopped`, `on_skill_lifecycle`, `subagent_start`, `subagent_stop`, `pre_approval_request`, `post_approval_response`, `on_human_input_request`, `on_human_input_resolved`, `on_session_prompt`, `on_session_prompt_settled`, `pre_command`, `kanban_task_claimed`, `kanban_task_completed`, `kanban_task_blocked`.

## Management commands

```bash
hermes plugins                          # unified interactive UI
hermes plugins list | search <term> | install <name|owner/repo> [--enable|--no-enable] [--ref <40-hex sha>]
hermes plugins update|remove|enable|disable <name>
hermes plugins update <name> --force   # accept a caution scan verdict on a Git update without the question
hermes plugins update [--yes]          # no name: list every updatable plugin, "Update all N? [Y/n]"; --yes required without a terminal
hermes plugins auto-update [on|off]    # same switch as plugins.auto_apply (chat: /plugins auto-update; /plugins update)
hermes plugins capabilities [name] | check-updates | adopt <name> | trust-update-url <name>
hermes plugins validate <dir> | show <name>
hermes plugins config my-plugin         # view and edit the plugin's settings (interactive editor); a terminal install also lists them and asks "Edit these now?"
hermes plugins idle-tasks [my-plugin]   # background idle jobs plugins registered: last run, next run
hermes plugins idle-tasks my-plugin --pause suggest   # stop one until --resume
hermes plugins pack show|install|export ./hermes-pack.yaml
```

## Notes

- Opt-in: general plugins and user-installed backends are disabled until listed in `plugins.enabled`. Not gated: bundled platform plugins, bundled backends, memory providers (`memory.provider`), context engines (`context.engine`), model providers. Gateway event hooks under `~/.hermes/hooks/<name>/` are not plugins and are not gated by `plugins.enabled`.
- States in `hermes plugins list`: `enabled`, `invalid manifest` (enabled, but `plugin.yaml` cannot be parsed; `list --enabled` keeps the row, `--plain` and `--json` send the reason to stderr), `disabled` (explicit off), `not enabled`. Existing user plugins were grandfathered into `plugins.enabled` at config schema v21+; bundled standalone plugins were not.
- Later sources override earlier ones on name collision, except memory providers where the bundled provider wins.
- `ctx.dispatch_tool`: the first parameter is `tool_name` (`hermes_cli/plugins_context.py` at v1.0.8 and the developer guide's signature); the table on the official plugins page writes `name`.
- `schema["description"]` is what the model sees; `ctx.register_tool(description=...)` is separate `ToolEntry` metadata.
- Install pinning: `--ref` needs a full 40-character commit SHA; pinned plugins are not moved by `update`. Private repos use `GITHUB_TOKEN` / `GH_TOKEN`, `gh` login, or git credential helper after an anonymous attempt fails.
- Capabilities (`plugin.yaml` `capabilities:` e.g. `tools.override`, `llm.model_override`) are a consent and audit layer, not a sandbox; non-interactive installs do not grant them. Legacy `allow_*` keys are deprecated.
- Install scan verdicts: safe, caution (confirm or `--force`), dangerous (blocked, `--force` does not override).
- `ctx.inject_message` in gateway mode takes at most one of `session_key` / `origin` (neither = key-less routing, see below) and needs `allow_gateway_injection: true`; text is conversational only (no slash commands, approvals). `ctx.call_mcp` needs a per-server `mcp_allowlist` (no wildcards), a JSON result arrives whole and a text result or error over 100,000 characters is cut and flagged `"truncated": True` (v1.1.1), timeout clamped to 1-600.
- Approval transports change where a prompt is shown, not whether approval is needed; select with `security.approval.transport` and `transport_fallback: deny` (default) or `builtin`.
- `plugins.isolation: host` runs user plugins in a separate per-profile process; platform adapters, approval transports, `create_client` provider profiles (only that profile is refused; the plugin's other profiles keep running in the host), streaming dashboard endpoints and monkeypatching plugins need `in_process`.
- Config-driven surfaces are not Python plugins: MCP `mcp_servers`, TTS/STT `type: command` providers, shell `hooks:`, skill taps.
- The v0.22.2 plugins guide example declared `on_tool_call(tool_name, params, result)`; v0.23.1 corrects it to `on_tool_call(tool_name, args, result, **kwargs)`, now used verbatim above. The hook contract (keyword args `tool_name`, `args`, `result`, `task_id`, `duration_ms`; callbacks must accept `**kwargs`) is in the hooks reference: https://hermesagent.com/docs/user-guide/features/hooks
- Slash command handlers (`ctx.register_command`) run in the gateway process that owns the session, including commands typed in classic `hermes chat`. Return the text instead of `print()`; read the working directory with `agent.runtime_cwd.resolve_agent_cwd()` (not `os.getcwd()`); declare `session_id`, `session_key`, `platform` or `source` as handler keywords to receive the calling session (one-argument handlers still work; the same values are bound as `HERMES_SESSION_*`, read via `gateway.session_context.get_session_env`). Ctrl+C in the classic CLI stops the wait, not the handler.
- Plugin code inside the gateway: hooks, tools and injected turns of every chat and local session (CLI, TUI, Desktop) run in the one gateway process. `os.getcwd()` is the gateway's own directory (use `ctx.session_cwd()`, pass as `cwd=` to subprocesses; ingress hooks such as `pre_gateway_dispatch` get the profile's terminal cwd or `""`); `ctx.session_surface()` returns `"cli"` / `"tui"` / `"desktop"` / `"acp"` / the platform / `""` outside a session; `hermes_cli.plugin_session.session_client()` returns the client's self-declared `{"name", "version"}` or `None` (a label, never an authentication); `print()` goes to `gateway-stdio.log` and `input()` gets end-of-file, so use `logging`.
- `ctx.post_message(text) -> PluginMessage` posts one message into the conversation the calling code is bound to and `PluginMessage.edit(text) -> dict` updates it (no per-platform code; text clamped to the platform limit, plain text). Never raises: inspect `handle.ok` / `handle.message_id` / `handle.error`; error codes `no_conversation`, `gateway_unavailable`, `adapter_unavailable`, `send_failed`, `edit_failed`, `on_event_loop`, `timeout` (30 s; operation continues, `handle.pending`). Platforms without edit support send a new message (`fallback: True`). Not available under `plugins.isolation: host`. From async code on the gateway loop use `ctx.apost_message` / `handle.aedit`.
- Project-local plugins: the gateway never loads `./.hermes/plugins/`; `HERMES_ENABLE_PROJECT_PLUGINS=true` has no effect on sessions (a CLI/TUI session started with it set in a folder containing such plugins shows a warning and logs it to `gateway.log`). Install as a user plugin (`~/.hermes/plugins/` or `hermes plugins install`) and run `hermes plugins enable <name>`.
- `hermes plugins update` with no name lists catalog installs (re-pinned to the reviewed catalog commit) and tracked Git installs (pulled), names every skipped plugin and why (pinned, held with `--ref`, needs fixing, status unknown, pip distribution), asks once in a terminal, and continues past individual failures (exit 1 if any failed); without a terminal it updates nothing unless `--yes` (consent prompts then fail closed). `--force` accepts a caution scan verdict on a Git update; a dangerous verdict still disables the plugin until reviewed.
- Auto-update is on by default (`plugins.auto_apply: true`, per profile; a value you set explicitly is kept): the gateway's scheduled check (`plugins.auto_update_check_hours`; `hermes plugins check-updates` is the read-only check on demand) applies catalog re-pins and tracked Git pulls on its own. Turn it off with `hermes plugins auto-update off`, `/plugins auto-update off`, the Desktop or dashboard switch, or `plugins.auto_apply: false`; plugins then only update when you run `hermes plugins update`. The next chat you open starts with a one-time notice naming each updated plugin (old -> new commit) and each one that needs your review. An unattended update never accepts a widened catalog pin or Git update, new capabilities, or a caution verdict on a Git update (a catalog re-pin accepts caution). Since v1.1.1, catalog re-pins of active `tier: official` installs are the exception: they skip the widening prompt. `--ref` installs at a commit other than the catalog pin are skipped by every Update all.
- Auto-update also never moves a catalog plugin to an older commit (reported as unknown when the live catalog cannot be downloaded and the shipped catalog is older than the install), never installs new Python dependencies (except for re-pins of active `tier: official` installs since v1.1.1), and never applies an update that turns on a plugin you have not enabled (new version declares `kind: model-provider`): run `hermes plugins update <name>` in a terminal for the last two. After `hermes update` replaced the code under a running gateway, plugin updates wait for the gateway's restart. When `hermes update` moves catalog pins, each agent's gateway checks again on its next tick and applies them unless auto-update is off.
- `llm.side_question`, `llm.session_fork` and `conversation.cards` capabilities have no legacy key: each is open only when declared and granted through the consent flow. A catalog re-pin that adds a new or changed OAuth client (`oauth:`) also needs `y/N` confirmation.
- `plugins.isolation: host` additionally refuses terminal backends (e.g. the `singularity` plugin) and websocket dashboard endpoints; every non-startup profile on a multi-profile gateway runs its dashboard plugins in its own host (websocket routes refused with HTTP 501, unanswered requests get HTTP 504 after 60 s). Secret sources and `@` context references are also bridged to the host.
- `ctx.inject_message` without `session_key` / `origin` (when the plugin runs in the gateway): the call's own local session if known; otherwise the single classic-CLI (`hermes chat`) session of the plugin's profile with a viewer attached; otherwise refused (`False`). Mid-turn injection now queues as the next turn instead of interrupting. A `session_key` must belong to the plugin's own profile. An `origin` whose chat has no admitted human message yet is refused. Prefer passing `session_key`; key-less injection may be retired.
- A plugin directory that is a link to a checkout somewhere else is never tracked, because Hermes does not change files outside the plugins directory: pull updates in that checkout, and delete the link to remove the plugin.
- No cookies: a hosted plugin's API answers are served from the gateway's own address, so Hermes drops any `Set-Cookie` header they carry (logging it once per plugin) rather than let a plugin set or overwrite the dashboard's cookies; this also applies to another agent's plugins, which always run in a host.
- Posting a card: `ctx.post_card(card, *, session_key=None, origin=None) -> dict` puts a display-only card into a conversation (e.g. from a timer or background thread) without starting a model turn. The model is told only that the plugin posted a card with an opaque reference, and never reads its text, directive or attrs (Hermes also strips them before transcript rows go to memory providers). It never raises and needs the `conversation.cards` capability (declared in `plugin.yaml` and granted on the consent screen; separate from `allow_gateway_injection`). It is experimental (like `ctx.fork_session`); under `plugins.isolation: host` a third-party plugin's `ctx.post_card` / `ctx.apost_card` raise `PluginHostUnsupported`. `text` (1 to 2,000 characters) is required; `directive` (a transcript directive name with `attrs`: string values, at most 16 keys, 2,048 characters in all) is optional; `id` is optional (same `id` and card again is `duplicate`, a different card is `card_conflict`). `session_key` names an existing session and `origin` resolves an existing private-chat session of the plugin's own agent (a card never creates a new messaging session); group chats are refused. Result: `{"ok": True, "card_id", "status": "queued" | "duplicate"}` or `{"ok": False, "error"}`; `cancelled`, `post_failed` and `timeout` are uncertain (`"certain": false`, the card may have landed: retry the same `id` and unchanged card rather than injecting a fallback turn). Other refusals: `consent_required`, `invalid_target`, `no_conversation`, `group_not_allowed`, `invalid_card`, `rate_limited` (more than 6 cards in 60 seconds per session), `gateway_unavailable`, `on_event_loop`, `refused`. Desktop renders the directive component inline (or the text as a system row); the Ink TUI, dashboard chat and classic CLI show the text as a system line; messaging platforms show nothing from core.
- Session helpers: `hermes_cli.plugin_session.turn_client()` (also `ctx.turn_client()`) returns the client that submitted the running turn, `session_viewers()` lists the clients attached to the calling session, `active_clients()` lists every live client connection across the gateway process (same dict shape; connection-level presence across all served profiles; deduplicated per transport; `[]` in a delegated child, in a managed worker and outside a gateway process; under `plugins.isolation: host` the module-level form returns `[]`, so use `ctx.active_clients()`), `webhook_delivery_platforms()` says where a webhook-started turn already delivers its reply, `session_source()` returns the session's launch label, `in_delegated_child()` and `fork_origin()` tell a delegated child or detached fork (`"background_review"`, `"side_question"`, `"plugin_fork:<plugin id>"`) from the user's own turn; each is also a `ctx.` method (use the `ctx` forms under `plugins.isolation: host`).
- A plugin with its own chat client: a plugin can add a command (`hermes <name>`, via `ctx.register_cli_command`) that starts its own chat frontend attached to the agent's shared gateway with `hermes gateway attach --json`; this exists only with `plugins.isolation: in_process` (the default). Launcher helpers: `hermes_cli.gateway_chat.shell_client_env()` (send as `client_env` on `session.create`), `hermes_cli.chat_launch.hermes_command(args)` (argv that runs this install) and `print_exit_summary(session_id, command=...)` (the command must accept `--resume <id>` and `-c "<title>"`), and `hermes_cli.session_worktree.create()` / `restore(session_id)` / `finish(info, session_id, ask=...)` for a `-w` worktree (do not use `git worktree add` yourself). The official page has full launcher examples.
- v1.1.1: catalog re-pins of active `tier: official` installs skip the widening and new Python-dependency prompts (`dangerous` scans, `requires_hermes`, `--ref` holds and the host-capability grant store still apply); `verified`, `community`, inactive official and Git updates still prompt. New capability `skills.catalog` (no legacy key).
- v1.1.1: `plugins.system_prompt_sections_max_chars` (default 0) sets the shared budget for plugin system-prompt sections. A plugin MCP call returns JSON whole; text results or errors over 100,000 characters are cut and flagged `"truncated": True`. `plugins.host.launcher` confines only the plugin process, not tools it dispatches or variables it registers.
- Source: https://hermesagent.com/docs/user-guide/features/plugins (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

- `HERMES_ENABLE_PROJECT_PLUGINS=true` no longer makes project plugins load in sessions (see Notes).
- `ctx.inject_message` in the CLI no longer interrupts a running turn (queued as the next turn); the "gateway mode requires `session_key` or `origin`" rule is relaxed to the key-less routing above, and `False` is now returned when both are given, or neither is given and no chat is chosen.
- `plugins.auto_apply` now documents unattended updates for catalog re-pins as well as Git pulls, and `hermes plugins update` with no name is an "Update all".

### Migration (v0.23 -> v1.0)

- `VALID_HOOKS` grows from 27 to 51 lifecycle events (new observers include `on_tool_start`, `on_session_prompt` and `on_session_prompt_settled`); the Event Hooks catalog is canonical.
- `ctx.post_card`, `hermes plugins config` and `hermes plugins idle-tasks` are new.

## Related

- [Built-in Plugins](./built-in-plugins.md)
- [Plugin Catalog](./plugin-catalog.md)
- [Hooks](../automation/hooks.md)
- [MCP](./mcp.md)
