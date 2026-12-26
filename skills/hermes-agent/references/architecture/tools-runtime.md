# Tools Runtime

Hermes tools are self-registering functions grouped into toolsets and executed through a central registry and dispatch system.

## Signature / Usage

```python
registry.register(
    name="terminal",               # Unique tool name (used in API schemas)
    toolset="terminal",            # Toolset this tool belongs to
    schema={...},                  # Model-facing schema (description, parameters)
    handler=handle_terminal,       # The function that executes when the tool is called
    check_fn=check_terminal,       # Optional: returns True/False for availability
    requires_env=["SOME_VAR"],     # Optional: env vars needed (for UI display)
    is_async=False,                # Whether the handler is an async coroutine
    description="Run commands",    # Optional ToolEntry registry metadata
    emoji="💻",                    # Emoji for spinner/progress display
)
```

Primary files: `tools/registry.py`, `tools/schemas.py`, `tools/calls.py`, `tools/toolsets.py`, `tools/terminal_tool.py`, `terminal_backends/*`.

Dispatch flow:

```
Model response with tool_call
    ↓
agent loop (`agent/conversation_loop.py`, via `run_agent.py`'s `AIAgent` facade)
    ↓
tools.calls.handle_function_call(name, args, task_id, user_task)
    ↓
[Agent-loop tools?] → handled directly by agent loop (todo, memory, session_search, delegate_task)
    ↓
[Plugin pre-hook] → invoke_hook("pre_tool_call", ...)
    ↓
registry.dispatch(name, args, **kwargs)
    ↓
Look up ToolEntry by name
    ↓
[Async handler?] → bridge via run_async()
[Sync handler?]  → call directly
    ↓
Return result string (or JSON error)
    ↓
[Plugin post-hook] → invoke_hook("post_tool_call", ...)
```

## Options / Props

`tools.schemas.get_tool_definitions(enabled_toolsets, disabled_toolsets, quiet_mode)` filtering:

| Case | Behavior |
|------|----------|
| `enabled_toolsets` given | Only tools from those toolsets (resolved via `resolve_toolset()`) |
| `disabled_toolsets` given | All toolsets minus the disabled ones |
| Neither | All known toolsets |

After resolution, `registry.get_definitions()` applies `check_fn` filtering; schemas such as `execute_code`, `browser_cdp` and `delegate_task` are then patched to reference only tools that passed filtering.

Terminal backends: local, docker, ssh, modal, daytona, vercel_sandbox, plus plugin backends registered through `ctx.register_terminal_environment_provider` (e.g. `singularity`). Also per-task cwd overrides, background process management, PTY mode, approval callbacks.

## Notes

- v1.1.1: `agent/tool_dispatch_helpers.py::_plan_tool_batch_segments` takes `trace=[]` to record why calls were serialized or split (index and reason code, never arguments or paths; the live dispatcher logs it at debug level). Malformed arguments are judged per call id: if broken JSON is only in calls whose well-formed siblings are no-effect reads, the reads run and each broken call gets a "not executed" result; if a sibling may have side effects the whole answer is retried. On the streaming route a call counts as cut off only when the stream ended without a finish reason or the arguments do not end in `}` or `]`.
- Source: https://hermesagent.com/docs/developer-guide/tools-runtime (pinned to v1.0.3, retrieved 2026-12-13; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- `check_fn` examples: API key present, service running, dependency installed (e.g. `browser-harness` importable for `browser_exec`, replacing the former `playwright` binary check).
- Discovery: `tools/schemas.py` calls `discover_builtin_tools()` on import, which imports every module in the `_TOOL_MODULES` list in order; nothing is scanned at startup (v1.0.2; v0.23.1 scanned `tools/*.py` with AST parsing). `scripts/check_tool_discovery.py` (part of `just check`) fails when a module with a top-level `registry.register()` call is missing from the list or a listed module registers nothing. MCP tools (`tools.mcp.manager.discover_mcp_tools()`) and plugin tools (`hermes_cli.plugins.discover_plugins()`) are discovered afterwards.
- A registration shadowing a tool from a different toolset is rejected unless `override=True`; plugin overrides of built-ins also need `plugins.entries.<plugin_id>.allow_tool_override: true`.
- `schema["description"]` is the authoritative model-facing description; `description=` only populates `ToolEntry.description`.
- `check_fn` results are cached per call; exceptions count as unavailable. Toolsets resolve from explicit lists, platform presets (`hermes-cli`, `hermes-telegram`, ...), dynamic MCP toolsets and special sets like `hermes-acp`. Legacy `*_tools` names map via `_LEGACY_TOOLSET_MAP`.
- Errors: `registry.dispatch()` returns `{"error": "Tool execution failed: ExceptionType: message"}`; `handle_function_call()` adds a second wrapper `{"error": "Error executing tool_name: message"}`.
- Agent-loop tools (`todo_list`, `memory`, `session_search`, `delegate_task`) are intercepted before registry dispatch; their registry handlers return a stub error.
- Async bridging via `run_async()`: persistent loop on CLI, disposable thread with `asyncio.run()` on gateway, per-thread persistent loops in worker threads.
- Dangerous-command approval (`approval/gate.py`): `DANGEROUS_PATTERNS` list of `(regex, description)`, `detect_dangerous_command(command)`, CLI interactive prompt, gateway async callback, optional smart approval via auxiliary LLM, per-session approvals, permanent allowlist in `config.yaml` `command_allowlist`.
- Process results: `terminal_backends/process_registry_checkpoint.py` owns running-process checkpoints; `terminal_backends/process_registry_results.py` writes one atomic, redacted receipt per process under the agent's `logs/process-results/`; reads require the commissioning durable session.

### Migration (v0.22 -> v0.23)

- `singularity` is no longer a built-in terminal backend; it is a plugin backend. The `execute_code` / `browser_navigate` schema-patching pair became `execute_code` / `browser_cdp` / `delegate_task`.

## Related

- [Agent Loop](./agent-loop.md)
- [ACP Internals](./acp-internals.md)
