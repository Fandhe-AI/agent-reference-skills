---
source: https://antigravity.google/docs/sdk/models
---

# LocalAgentConfig fields reference

All parameters on `LocalAgentConfig` are keyword-only and validated with Pydantic when constructed.

## Signature / Usage

```python
from google.antigravity import LocalAgentConfig

config = LocalAgentConfig(
    model="gemini-4-hydrogen",
)
```

## Options / Props

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `model` | `str`, `ModelTarget`, or `None` | `None` | Shorthand model override. Merged after `models` and before `DEFAULT_MODEL` (`"gemini-4-hydrogen"`). |
| `models` | `list[ModelTarget]` or `None` | Default text + image targets | Explicit `ModelTarget` list with highest merge priority across `ModelType.TEXT` and `ModelType.IMAGE`. |
| `api_key` | `str` or `None` | `None` | API key for the Gemini Developer API (falls back to `GEMINI_API_KEY`) or Gemini Enterprise Express Mode (`vertex=True`). |
| `vertex` | `bool` or `None` | `None` | Routes shorthand models to `VertexEndpoint` when `True`. Auto-set to `True` if `GOOGLE_GENAI_USE_VERTEXAI` or `GOOGLE_GENAI_USE_ENTERPRISE` is `"true"` or `"1"`. |
| `project` | `str` or `None` | `None` | Google Cloud project ID for Gemini Enterprise Standard Mode (falls back to `GOOGLE_CLOUD_PROJECT`; mutually exclusive with `api_key`). |
| `location` | `str` or `None` | `None` | Google Cloud region for Gemini Enterprise Standard Mode (falls back to `GOOGLE_CLOUD_LOCATION`; mutually exclusive with `api_key`). |
| `system_instructions` | `str`, `SystemInstructions`, or `None` | `None` | Plain string (wrapped as `TemplatedSystemInstructions`), `TemplatedSystemInstructions`, or full-replacement `CustomSystemInstructions`. |
| `workspaces` | `list[str]` or `None` | `[os.getcwd()]` | Workspace directories accessible to the agent. Expands `~` and resolves relative paths to absolute paths; file tools are confined to these directories by default. |
| `env` | `dict[str, str]` or `None` | `None` | Environment variable overrides merged onto `os.environ` for the `localharness` subprocess and `run_command` executions (also consulted for `ANTIGRAVITY_HARNESS_PATH` and `GOOGLE_GEMINI_BASE_URL`). |
| `app_data_dir` | `str` or `None` | `None` (`~/.gemini/antigravity`) | Root directory for runtime data, `brain/` artifacts, scratch files, and generated media. Must be an absolute path; unexpanded `~` or relative paths raise `ValueError`. |
| `capabilities` | `CapabilitiesConfig` or `None` | `CapabilitiesConfig()` | Controls visible built-in tools (`enabled_tools` or `disabled_tools`), `agent_behavior`, `enable_subagents`, `max_subagent_depth`, `allowed_subagents`, `run_command_config`, `tool_output_truncation_config`, and `mcp_max_output_bytes`. |
| `policies` | `Sequence[Policy]`, nested `Sequence`, or `None` | `policy.confirm_run_command()` | Declarative tool execution policies (nested lists are flattened automatically). Allows standard tools and denies `run_command` by default. Passing `policies=[]` while write tools or MCP servers are active without a `PreToolCallDecideHook` raises `ValueError` at startup. |
| `hooks` | `list[Hook]` or `None` | `[]` | Lifecycle hooks (`InspectHook`, `DecideHook`, `TransformHook`) for session, turn, tool, error, interaction, compaction, and stop interception. |
| `triggers` | `list[Trigger]` or `None` | `[]` | Background async triggers (such as `triggers.every()` and `triggers.on_file_change()`) that send proactive prompts during the session. |
| `tools` | `list[Callable[..., Any]]` or `None` | `[]` | Custom sync or async Python functions, callables, or `ToolWithSchema` wrappers exposed as tools (with optional auto-injected `ToolContext`). |
| `mcp_servers` | `list[McpServerConfig]` or `None` | `[]` | External `McpStdioServer` and `McpStreamableHttpServer` definitions. |
| `subagents` | `list[SubagentConfig]` or `None` | `[]` | Static subagent definitions with dedicated instructions, capabilities, tools, model overrides, and skill configurations. |
| `skills_paths` | `list[str]` or `None` | `[]` | Filesystem paths containing `SKILL.md` directories. Mutually exclusive with `inline_skills` (combining both raises `ValueError`). |
| `inline_skills` | `list[InlineSkill]` or `None` | `[]` | In-memory `InlineSkill` definitions passed without filesystem directories. Mutually exclusive with `skills_paths`. |
| `response_schema` | `dict[str, Any]`, `type[BaseModel]`, `str`, or `None` | `None` | Pydantic `BaseModel` subclass, JSON Schema dict, or JSON string constraining the agent's final output (read with `await response.structured_output()`). |
| `save_dir` | `str` or `None` | `None` (temporary dir) | Directory used to persist conversation trajectories across runs. When `None`, the SDK creates a temporary `antigravity_*` directory. |
| `conversation_id` | `str` or `None` | `None` | Session identifier for creating or resuming a saved conversation. When set, must be at least `32` characters matching `^[a-zA-Z0-9-]+$`. Required when `session_continuation_mode` is `RESUME`. |
| `session_continuation_mode` | `SessionContinuationMode` or `None` | `None` | Session resume policy (`RESUME`, `CREATE_OR_RESUME`, or `CREATE_ONLY` from `google.antigravity.types`). |
| `compaction_config` | `CompactionConfig` or `None` | `None` (backend default) | Sets `CompactionConfig(token_threshold=...)` for automatic history compaction (replaces deprecated `CapabilitiesConfig.compaction_threshold`). |
| `budget_config` | `BudgetConfig` or `None` | `None` | Enforces ceilings on model calls, tool calls, and input, output, or total tokens (`BudgetScope.LIFETIME` or `FORWARD_LOOKING`). |
| `retry_config` | `RetryConfig` or `None` | `None` (8 API / 4 output retries) | Overrides API backoff retries (`ModelAPIRetryConfig`) and output validation retries (`ModelOutputRetryConfig`). |
| `debug_config` | `DebugConfig`, `bool`, `dict`, or `None` | `None` | Configures client-side SDK logging (`google.antigravity` logger level, defaulting to `logging.DEBUG` when `debug_config=True`; attach a standard Python logging handler such as `logging.basicConfig()` to emit output, while `enable_server_side_tracing` is unused on local configs). |

## Notes

- `LiteRTAgentConfig` and `LocalOpenAIAgentConfig` inherit the same core runtime fields from `BaseLocalAgentConfig` and replace the Gemini/Vertex model and auth shorthands with local backend parameters.
- Source: https://antigravity.google/docs/sdk/models (retrieved 2026-12-07)

## Related

- [models-and-targets.md](./models-and-targets.md)
- [reference-agent-configs.md](./reference-agent-configs.md)
- [local-models-litert.md](./local-models-litert.md)
