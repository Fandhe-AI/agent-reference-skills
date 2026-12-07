---
source: https://antigravity.google/docs/sdk/reference
---

# API reference: Agent and agent configuration classes

`google.antigravity.Agent(config: AgentConfig)` is the Layer 1 async context manager entry point; `LocalAgentConfig`, `LiteRTAgentConfig`, and `LocalOpenAIAgentConfig` are its configurations.

## Signature / Usage

```python
async with Agent(config) as agent:
```

```python
async chat(prompt: Content) -> ChatResponse
```

```python
lightweight() -> Self
```

```python
eval(thinking_level: ThinkingLevel | None = ThinkingLevel.HIGH) -> Self
```

## Options / Props

### `Agent` members

| Member | Signature or type | Description |
| --- | --- | --- |
| `__aenter__` / `__aexit__` | `async with Agent(config) as agent:` | Starts and cleanly tears down the session, subprocess, WebSocket transport, and background triggers. Raises `ValueError` if write tools or MCP servers are active without a policy or `PreToolCallDecideHook`. |
| `chat` | `async chat(prompt: Content) -> ChatResponse` | Sends a non-empty text or multimodal prompt and returns a lazy streaming `ChatResponse` immediately. Raises `ValueError` for `None`, empty/whitespace strings, or empty sequences. |
| `beta.run_workflow` | `async beta.run_workflow(workflow=None, script_path=None, description="", args=None) -> WorkflowResult` | _(Beta)_ Executes either a `@beta.workflows.define` function (`workflow`) or a `.py` file (`script_path`) with optional JSON-serializable `args: Mapping[str, Any]`. Requires `enable_subagents=True` and `BuiltinTools.RUN_WORKFLOW` active. |
| `is_started` | `bool` | `True` while the agent session has an active `Conversation`. |
| `conversation` | `Conversation` | Active Layer 2 `Conversation`. Raises `RuntimeError` before entering `async with Agent(config)`. |
| `conversation_id` | `str \| None` | Runtime-assigned session ID (populated once the first live step of a turn is received), or `None` before a turn runs. |
| `sandbox_status` | `SandboxStatus \| None` | OS command sandbox status reported at startup, or `None` before startup or when unreported. |

### Common config fields (`AgentConfig` and local configs)

| Parameter | Type | Local config default | Description |
| --- | --- | --- | --- |
| `system_instructions` | `str \| SystemInstructions \| None` | `None` | Plain `str` (appended as a templated section), `TemplatedSystemInstructions`, or `CustomSystemInstructions` (full replacement). |
| `capabilities` | `CapabilitiesConfig` | `CapabilitiesConfig()` | Built-in tool selection, `agent_behavior`, subagent depth/allowlist, `run_command_config`, output truncation, and MCP byte limit. (Base abstract `AgentConfig` defaults to `BuiltinTools.read_only()`.) |
| `tools` | `list[Callable[..., Any] \| str]` | `[]` | Custom Python callables (sync, async, `functools.partial`, callable class/dataclass, or `ToolWithSchema`). Duplicate names with distinct callables across root and subagents raise `ValueError`. |
| `policies` | `Sequence[Policy \| Sequence[Policy]]` | `policy.confirm_run_command()` | Declarative tool policies. Nested lists are flattened automatically. |
| `hooks` | `list[Hook]` | `[]` | Decorated functions or `Hook` subclass instances routed by type. |
| `triggers` | `list[Trigger]` | `[]` | Long-lived background async trigger callables started for the session. |
| `mcp_servers` | `list[McpServerConfig]` | `[]` | `McpStdioServer` and `McpStreamableHttpServer` configurations. |
| `subagents` | `list[SubagentConfig]` | `[]` | Static subagent definitions available to `invoke_subagent` and `workflows.agent(type_name=...)`. |
| `workspaces` | `list[str]` | `[os.getcwd()]` | Workspace directories. Expands `~`, normalizes `file://` URIs, and resolves relative paths against `os.getcwd()`. |
| `env` | `dict[str, str] \| None` | `None` | Environment variable overrides for the local runtime subprocess and `run_command` executions. |
| `conversation_id` | `str \| None` | `None` | Session ID to create or resume. Must be `>= 32` characters and match `^[a-zA-Z0-9-]+$`. |
| `session_continuation_mode` | `SessionContinuationMode \| None` | `None` | `RESUME` (requires `conversation_id`), `CREATE_OR_RESUME`, or `CREATE_ONLY`. |
| `save_dir` | `str \| None` | `None` | Directory for persisted session trajectories (auto-creates a temporary `antigravity_*` directory when `None`). |
| `app_data_dir` | `str \| None` | `None` | Absolute path overriding default `~/.gemini/antigravity` storage for artifacts, scratch files, and media. Rejects relative and unexpanded `~` paths. |
| `response_schema` | `dict[str, Any] \| type[BaseModel] \| str \| None` | `None` | Pydantic `BaseModel` subclass, JSON Schema `dict`, or JSON `str` enforcing structured output through `finish`. |
| `skills_paths` | `list[str]` | `[]` | Directories containing `SKILL.md` files or skill subfolders. Mutually exclusive with `inline_skills` on local configs. |
| `inline_skills` | `list[InlineSkill]` | `[]` | In-memory skill definitions. Mutually exclusive with `skills_paths` on local configs. |
| `retry_config` | `RetryConfig \| None` | `None` | API exponential backoff and model output retry settings. |
| `budget_config` | `BudgetConfig \| None` | `None` | Call and token budget caps (`LIFETIME` or `FORWARD_LOOKING`). |
| `compaction_config` | `CompactionConfig \| None` | `None` | Context compaction token ceiling (`token_threshold`). |
| `debug_config` | `DebugConfig \| bool \| dict \| None` | `None` | Enables `"google.antigravity"` logger level and backend tracing (`True` constructs `DebugConfig()`). |

### `LocalAgentConfig` additional parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `model` | `str \| ModelTarget \| None` | `None` | Shorthand text model name or `ModelTarget`. Falls back to `DEFAULT_MODEL` (`"gemini-4-hydrogen"`). |
| `models` | `list[ModelTarget] \| None` | `None` | Explicit model target list. Merge precedence: `models` > `model` > defaults (`DEFAULT_MODEL` for `TEXT`, `DEFAULT_IMAGE_GENERATION_MODEL` for `IMAGE`). |
| `api_key` | `str \| None` | `None` | API key for Gemini Developer API (default) or Gemini Enterprise Express Mode (when `vertex=True`). |
| `vertex` | `bool \| None` | `None` | Routes to Gemini Enterprise (`VertexEndpoint`). Auto-set to `True` when `GOOGLE_GENAI_USE_VERTEXAI` or `GOOGLE_GENAI_USE_ENTERPRISE` is `"true"` or `"1"`. |
| `project` | `str \| None` | `None` | Google Cloud project ID for Gemini Enterprise Standard Mode (ADC). Falls back to `GOOGLE_CLOUD_PROJECT`. |
| `location` | `str \| None` | `None` | Google Cloud region for Gemini Enterprise Standard Mode (for example, `"us-central1"`). Falls back to `GOOGLE_CLOUD_LOCATION`. |

### `LiteRTAgentConfig` parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `model_path` | `str` | _(required)_ | Absolute path to a `.litertlm` checkpoint (use `os.path.expanduser()` for `~`). |
| `backend` | `LiteRTBackend \| str` | `LiteRTBackend.GPU` | Hardware backend: `LiteRTBackend.CPU` (`"cpu"`), `LiteRTBackend.GPU` (`"gpu"`), or `LiteRTBackend.NPU` (`"npu"`). |
| `enable_speculative_decoding` | `bool` | `False` | Enables multi-token prediction speculative decoding. |
| `cache_dir` | `str \| None` | `None` | Writable directory for engine compilation cache. |
| `audio_backend` | `LiteRTBackend \| str \| None` | `None` | Hardware backend override for audio processing. |
| `vision_backend` | `LiteRTBackend \| str \| None` | `None` | Hardware backend override for image/vision processing (auto-detected from `litert_lm.ModelInfo` when `None`). |
| `port` | `int` | `0` | Local loopback server port (`0` selects an ephemeral port). |
| `download_if_missing` | `bool` | `False` | Reserved flag for automatic weight downloads (currently not enforced in `v0.1.24`; `model_path` must exist on disk or startup raises `AntigravityValidationError`). |

### `LocalOpenAIAgentConfig` parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `model` | `str \| ModelTarget \| None` | `None` | Model identifier served by the external endpoint (for example, `"gemma-4-26B-A4B-it"`). |
| `base_url` | `str \| None` | `None` | Non-empty base URL (for example, `"http://localhost:11434/v1"`). Raises `AntigravityValidationError` at startup if empty and not set on `model.endpoint.base_url`. |

### Preset methods and `DebugConfig`

| Symbol | Signature / Fields | Description |
| --- | --- | --- |
| `config.lightweight()` | `lightweight() -> Self` | Returns a copy with `enabled_tools=BuiltinTools.minimal()`, `agent_behavior=AgentBehavior.MINIMAL`, `enable_subagents=False`, and `compaction_config=CompactionConfig(token_threshold=65536)` (`40960` on `LiteRTAgentConfig`), preserving caller overrides. |
| `config.eval(...)` | `eval(thinking_level: ThinkingLevel \| None = ThinkingLevel.HIGH) -> Self` | Returns a benchmark preset copy with `disabled_tools=[BuiltinTools.GENERATE_IMAGE]`, `enable_subagents=False`, `RunCommandConfig(enable_daemons=True)`, `policies=[policy.allow_all()]`, `retry_config=RetryConfig.benchmark()`, and `thinking_level` on text Gemini/Vertex models, preserving explicit caller fields (including `LiteRTAgentConfig`'s auto-applied lightweight defaults). Pass `thinking_level=None` on local or pre-configured targets. |
| `config.create_strategy(...)` | `create_strategy(*, tool_runner, hook_runner) -> ConnectionStrategy` | Instantiates the Layer 3 `ConnectionStrategy` for the config. |
| `DebugConfig` | `enable_server_side_tracing: bool = True`, `logging_level: int \| str \| None = logging.DEBUG`, `apply_logging() -> None` | Imported from `google.antigravity.connections.connection`. Sets the `google.antigravity` Python logger level (attach a standard logging handler to display output; `enable_server_side_tracing` has no effect on local agent configs). |

## Notes

- Source: https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [local-agent-config-fields.md](./local-agent-config-fields.md)
- [reference-models.md](./reference-models.md)
- [reference-modules.md](./reference-modules.md)
