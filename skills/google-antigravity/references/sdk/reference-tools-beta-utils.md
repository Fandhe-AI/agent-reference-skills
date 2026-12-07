---
source: https://antigravity.google/docs/sdk/reference
---

# API reference: tools, beta workflows, and utilities

Tool runner types, structured built-in tool outputs, the `google.antigravity.beta` namespace, and `google.antigravity.utils`.

## Signature / Usage

```python
ToolWithSchema(fn: Callable[..., Any], input_schema: dict[str, Any])
```

```python
async run_interactive_loop(config: AgentConfig, agent_class: type[Agent] = Agent) -> None
```

```python
get_otel_hooks(agent_name: str = "Antigravity") -> list[Hook]
```

## Options / Props

### Tools and structured tool outputs

| Symbol | Description |
| --- | --- |
| `ToolContext` (`google.antigravity.ToolContext` / `google.antigravity.tools.tool_context`) | Auto-injected into any custom tool parameter typed as `ToolContext` (including `Optional`, `Union`, `Annotated`, and deferred string annotations) and stripped from the model-facing schema. Exposes `conversation_id: str` and inherits thread-safe `StateStore` methods (independent from `HookContext`). |
| `ToolWithSchema(fn: Callable[..., Any], input_schema: dict[str, Any])` (`google.antigravity.tools.tool_runner`) | Wraps a callable with an explicit JSON Schema while preserving metadata and `ToolContext` injection. |
| `ToolRunner(tools=None)` (`google.antigravity.tools.tool_runner`) | Layer 2 registry with `register(tool, name=None)`, `unregister(name)`, `set_context(ctx)`, `get_public_callable(tool_name)`, `async execute(tool_name, **kwargs)`, `async process_tool_calls(tool_calls) -> list[ToolResult]`, `tool_names`, and `tools`. |
| Structured built-in tool outputs (`google.antigravity.connections.local`) | `RunCommandResult(output="")`, `ListDirectoryEntry(name="", is_directory=False, file_size=0)`, `ListDirectoryResult(entries=[])`, `SearchDirectoryResult(num_results=0)`, `FindFileResult(output="")`, `EditFileResult(summary="")`, `GenerateImageResult(image_name="", aspect_ratio="", output_path="")`, `SearchWebResult(summary="")`, `ReadUrlContentResult(title="", summary="", content_path="")`, `TextResult(text="")`, and their union `ToolOutput`. |

### Beta namespace and workflows (`google.antigravity.beta`)

| Group | Symbols |
| --- | --- |
| Namespace helpers | `@beta` (or `@beta("CustomName")`), `BetaNamespace`, `is_beta(obj) -> bool` |
| Workflow results | `beta.WorkflowResult` (subclasses `ChatResponse`; adds `script_path: str`, `script: str`, `description: str`, `output: str`, `response_text: str`) and `beta.WorkflowProgress(script_path="", script="", description="", output="")` |
| Authoring and validation (`google.antigravity.beta.workflows`) | `@workflows.define(fn) -> WorkflowDefinition(name, description, source, fn)` (zero-argument function; bans top-level `return`, any `yield`, and `print()`), `extract_workflow_source(fn_or_def) -> str`, `validate_workflow_source(source: str) -> None`, `WorkspaceMode = Literal["inherit", "branch", "share"]`, `WorkflowError`, `ToolError(tool: str, message: str)` |
| Script primitives (compile-time typed stubs; calling directly outside a workflow run raises `RuntimeError`) | `workflows.phase(name: str) -> str`; `workflows.log(*values: Any) -> None`; `workflows.agent(prompt: str \| None = None, schema: Any = None, role: str \| None = None, type_name: str = "self", workspace: WorkspaceMode = "inherit") -> WorkflowAgent` (await directly for single-turn, or bind and call `await handle(prompt: str, schema: Any = None)` for multi-turn); `await workflows.call_tool(name: str, **tool_args: Any) -> str`; `await workflows.parallel(items: Iterable[Any], fn: Callable[[Any], Awaitable[Any]]) -> list[Any]`; `await workflows.pipeline(items: Iterable[Any], fn: Callable[[Any], Awaitable[Any]]) -> list[Any]`; `workflows.args: dict[str, Any]` (populated from `agent.beta.run_workflow(..., args={...})`) |

### Utilities (`google.antigravity.utils`)

| Module | Symbols |
| --- | --- |
| `google.antigravity.utils.interactive` (development CLI helpers) | `async run_interactive_loop(config: AgentConfig, agent_class: type[Agent] = Agent) -> None`, `AskQuestionHook` (`OnInteractionHook`), `ToolConfirmationHook` (`PreToolCallDecideHook`), `async ask_user_handler(tc: ToolCall, reason: str = "") -> bool`, `async async_input(prompt: str = "") -> str`, `Spinner(message: str = "Thinking...")` |
| `google.antigravity.utils.otel` (requires `google-antigravity[otel]`) | `get_otel_hooks(agent_name: str = "Antigravity") -> list[Hook]`, plus `OTelSessionStartHook`, `OTelSessionEndHook`, `OTelPreTurnHook(agent_name="Antigravity")`, `OTelPostTurnHook`, `OTelPreStepHook`, `OTelPostStepHook`, `OTelPreToolCallHook`, `OTelPostToolCallHook`, `OTelOnToolErrorHook` |
| `google.antigravity.utils.state` | `StateStore(parent: StateStore \| None = None)` with `threading.RLock`-protected `get_state(key, default=None)`, `set_state(key, value)`, `update_state(key, updater_fn, default=None)`, `lock() -> RLock`, and `with store:` context manager protocol |

## Notes

- Experimental `google.antigravity.beta` APIs may change between minor releases.
- Source: https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [workflow-primitives.md](./workflow-primitives.md)
- [custom-tools.md](./custom-tools.md)
- [opentelemetry.md](./opentelemetry.md)
