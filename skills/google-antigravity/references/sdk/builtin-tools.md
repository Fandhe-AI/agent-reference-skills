---
source: https://antigravity.google/docs/sdk/tools
---

# Built-in tools and tool groups (BuiltinTools)

The SDK identifies built-in tools through the `BuiltinTools` string enum (`google.antigravity.BuiltinTools`, also exported from `google.antigravity.types`). `LocalAgentConfig` enables the 11 tools in `BuiltinTools.default()` and omits `ASK_QUESTION` plus the 3 deprecated directory tools.

## Signature / Usage

```python
from google.antigravity import (
    BuiltinTools,
    CapabilitiesConfig,
    LocalAgentConfig,
)

# Allowlist: expose only read-only built-in tools
read_only_config = LocalAgentConfig(
    capabilities=CapabilitiesConfig(
        enabled_tools=BuiltinTools.read_only(),
    ),
)

# Denylist: keep default tools except image generation and web search
offline_config = LocalAgentConfig(
    capabilities=CapabilitiesConfig(
        disabled_tools=[
            BuiltinTools.GENERATE_IMAGE,
            BuiltinTools.SEARCH_WEB,
            BuiltinTools.READ_URL_CONTENT,
        ],
    ),
)
```

### Web tools

```python
config = LocalAgentConfig(
    capabilities=CapabilitiesConfig(
        enabled_tools=[
            BuiltinTools.SEARCH_WEB,
            BuiltinTools.READ_URL_CONTENT,
            BuiltinTools.VIEW_FILE,
        ],
    ),
)
```

## Options / Props

### Built-in tools

| Enum member | Wire name | Default status | Purpose |
| --- | --- | --- | --- |
| `BuiltinTools.VIEW_FILE` | `view_file` | Enabled | Read file contents from disk. |
| `BuiltinTools.CREATE_FILE` | `create_file` | Enabled | Create a new file. |
| `BuiltinTools.EDIT_FILE` | `edit_file` | Enabled | Edit an existing file. |
| `BuiltinTools.RUN_COMMAND` | `run_command` | Enabled (denied by default policy) | Execute a shell command. Denied at runtime until you update `policies` from the default `policy.confirm_run_command()`. |
| `BuiltinTools.INVOKE_SUBAGENT` | `invoke_subagent` | Enabled | Invoke a child subagent when `enable_subagents=True`. `BuiltinTools.START_SUBAGENT` (`"start_subagent"`) is a deprecated alias that resolves to `INVOKE_SUBAGENT`. |
| `BuiltinTools.RUN_WORKFLOW` | `run_workflow` | Enabled | Execute a multi-agent Python workflow script when `enable_subagents=True`. |
| `BuiltinTools.SCHEDULE` | `schedule` | Enabled | Schedule a one-shot timer or recurring cron job during a session. |
| `BuiltinTools.GENERATE_IMAGE` | `generate_image` | Enabled | Generate or edit images with the configured `ModelType.IMAGE` model. |
| `BuiltinTools.SEARCH_WEB` | `search_web` | Enabled | Run Google Search queries for live web information. |
| `BuiltinTools.READ_URL_CONTENT` | `read_url_content` | Enabled | Fetch and read content from an HTTP or HTTPS URL. |
| `BuiltinTools.FINISH` | `finish` | Automatic with `response_schema` | Conclude a turn and return validated output when `response_schema` is set (registered automatically rather than toggled by `enabled_tools` or `disabled_tools`; still gated by safety policies). |
| `BuiltinTools.ASK_QUESTION` | `ask_question` | Disabled (opt-in) | Prompt a human for structured or freeform input. Requires explicit inclusion in `enabled_tools`. |
| `BuiltinTools.LIST_DIR` | `list_directory` | Disabled (deprecated) | List directory contents. Legacy tool; enable explicitly through `enabled_tools` if needed. |
| `BuiltinTools.SEARCH_DIR` | `search_directory` | Disabled (deprecated) | Search file contents within directories (grep). Legacy tool; off by default. |
| `BuiltinTools.FIND_FILE` | `find_file` | Disabled (deprecated) | Find files by name within a directory. Legacy tool; off by default. |

### Tool group helpers

| Helper method | Included tools | Typical use |
| --- | --- | --- |
| `BuiltinTools.default()` | All 11 default tools (`VIEW_FILE`, `CREATE_FILE`, `EDIT_FILE`, `RUN_COMMAND`, `INVOKE_SUBAGENT`, `RUN_WORKFLOW`, `GENERATE_IMAGE`, `SEARCH_WEB`, `READ_URL_CONTENT`, `SCHEDULE`, `FINISH`) | Standard autonomous agent baseline; add opt-in tools with `[*BuiltinTools.default(), BuiltinTools.ASK_QUESTION]`. |
| `BuiltinTools.read_only()` | `VIEW_FILE`, `READ_URL_CONTENT`, `SCHEDULE`, `FINISH` | Inspection-only agents and default subagent capabilities when `SubagentConfig.capabilities` is `None`. |
| `BuiltinTools.nondestructive()` | `VIEW_FILE`, `CREATE_FILE`, `EDIT_FILE`, `ASK_QUESTION`, `INVOKE_SUBAGENT`, `RUN_WORKFLOW`, `GENERATE_IMAGE`, `SEARCH_WEB`, `READ_URL_CONTENT`, `SCHEDULE`, `FINISH` | Agents that can read, write files, and ask questions without executing shell commands. |
| `BuiltinTools.minimal()` | `RUN_COMMAND`, `VIEW_FILE`, `CREATE_FILE`, `EDIT_FILE` | Core software engineering toolset used by `.lightweight()` and small-context models. |
| `BuiltinTools.file_tools()` | `VIEW_FILE`, `CREATE_FILE`, `EDIT_FILE` | File read, create, and edit operations (the marker set emitted by `policy.workspace_only()`; local workspace containment also validates directory tools, `run_command` working directories, and `run_workflow` script paths). |
| `BuiltinTools.all_tools()` | All 15 `BuiltinTools` members (including `ASK_QUESTION` and deprecated tools) | Full tool surface when interactive prompts and legacy directory tools are both wanted. |
| `BuiltinTools.none()` | `[]` (empty list) | Agents limited exclusively to custom Python tools or MCP servers. |
| `BuiltinTools.deprecated()` | `LIST_DIR`, `SEARCH_DIR`, `FIND_FILE` | Legacy directory tools excluded from `default()`, `read_only()`, and `nondestructive()`. |

## Notes

- `enabled_tools` is an explicit allowlist (plus `finish` automatically when `response_schema` is set) and is required to opt into `ASK_QUESTION`, `LIST_DIR`, `SEARCH_DIR`, or `FIND_FILE`. `disabled_tools` is a denylist subtracted from `BuiltinTools.default()`. They are mutually exclusive; setting both raises `ValueError`.
- Filtering in `CapabilitiesConfig` removes tools from the model's prompt and declarations entirely, saving context tokens. Runtime policies (`policy.deny()`, `policy.ask_user()`) leave the tool visible and evaluate each call. Prefer `enabled_tools` / `disabled_tools` for tools an agent should never call, and policies for argument-dependent guardrails.
- Whenever `RUN_COMMAND` or `SCHEDULE` is active, the runtime automatically enables its paired `manage_task` tool (no separate `BuiltinTools` member; off when both are disabled).
- Keep `VIEW_FILE` enabled alongside `READ_URL_CONTENT` when fetching long pages: the runtime caches large downloaded pages to disk so the agent can inspect sections with `view_file`. `GENERATE_IMAGE` routes to `DEFAULT_IMAGE_GENERATION_MODEL` and writes assets under `app_data_dir`.
- Sample: `web_tools.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/tools (retrieved 2026-12-26)

## Related

- [capabilities-config.md](./capabilities-config.md)
- [custom-tools.md](./custom-tools.md)
- [policy-builders.md](./policy-builders.md)
