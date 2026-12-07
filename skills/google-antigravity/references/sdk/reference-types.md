---
source: https://antigravity.google/docs/sdk/reference
---

# API reference: boundary types (google.antigravity.types)

Capabilities, instructions, multimodal content, skills, MCP servers, subagents, sessions, budgets, hook payloads, and exceptions.

## Signature / Usage

```python
ContentPrimitive = str | Image | Document | Audio | Video | SlashCommand
```

## Options / Props

### Capabilities and `BuiltinTools`

| Item | Definition |
| --- | --- |
| `CapabilitiesConfig` | `enable_subagents: bool = True`, `agent_behavior: AgentBehavior = AgentBehavior.AUTONOMOUS`, `enabled_tools: list[BuiltinTools] \| None = None`, `disabled_tools: list[BuiltinTools] \| None = None` (mutually exclusive), `finish_tool_schema_json: str \| None = None`, `max_subagent_depth: int \| None = None` (`>= 1`, default `1`), `allowed_subagents: list[str] \| None = None`, `run_command_config: RunCommandConfig \| None = None`, `tool_output_truncation_config: ToolOutputTruncationConfig \| int \| None = None`, `mcp_max_output_bytes: int \| None = None` (`(0, 2^31 - 1]`, runtime default `10240`), `compaction_threshold: int \| None = None` (deprecated; use `CompactionConfig`). |
| `RunCommandConfig` | `RunCommandConfig(enable_daemons: bool = False, timeout_seconds: float \| None = None, enable_sandbox: bool = False)` (default timeout `600`s). |
| `ToolOutputTruncationConfig` | `ToolOutputTruncationConfig(max_tokens: int)` (`0 <= max_tokens <= 2^31 - 1`; preserves prefix, truncates tail; `0` disables). |
| `BuiltinTools` default-enabled (`BuiltinTools.default()`, 11 members) | `VIEW_FILE` (`"view_file"`), `CREATE_FILE` (`"create_file"`), `EDIT_FILE` (`"edit_file"`), `RUN_COMMAND` (`"run_command"`), `INVOKE_SUBAGENT` (`"invoke_subagent"`; `START_SUBAGENT` / `"start_subagent"` is a deprecated alias), `RUN_WORKFLOW` (`"run_workflow"`), `GENERATE_IMAGE` (`"generate_image"`), `SEARCH_WEB` (`"search_web"`), `READ_URL_CONTENT` (`"read_url_content"`), `SCHEDULE` (`"schedule"`), `FINISH` (`"finish"`). The runtime also auto-enables `manage_task` whenever `RUN_COMMAND` or `SCHEDULE` is active. |
| `BuiltinTools` opt-in only | `ASK_QUESTION` (`"ask_question"`), and legacy `BuiltinTools.deprecated()` members `LIST_DIR` (`"list_directory"`), `SEARCH_DIR` (`"search_directory"`), `FIND_FILE` (`"find_file"`). |
| `BuiltinTools` classmethod sets | `default()`, `read_only()` (`VIEW_FILE`, `READ_URL_CONTENT`, `SCHEDULE`, `FINISH`), `nondestructive()` (all non-deprecated except `RUN_COMMAND`), `minimal()` (`RUN_COMMAND`, `VIEW_FILE`, `CREATE_FILE`, `EDIT_FILE`), `file_tools()` (`VIEW_FILE`, `CREATE_FILE`, `EDIT_FILE`), `deprecated()`, `all_tools()`, `none()`. |

### Instructions, behavior, and slash commands

| Item | Definition |
| --- | --- |
| `TemplatedSystemInstructions` | `TemplatedSystemInstructions(identity: str \| None = None, sections: list[SystemInstructionSection] = [])` |
| `SystemInstructionSection` | `SystemInstructionSection(content: str, title: str = "user_system_instructions")` |
| `CustomSystemInstructions` | `CustomSystemInstructions(text: str, title: str \| None = None)`: replaces all default system instructions; optional `title` renders `<title>` instead of `<System>`. |
| `SystemInstructions` | `SystemInstructions = CustomSystemInstructions \| TemplatedSystemInstructions` |
| `AgentBehavior` | `AUTONOMOUS = "autonomous"`, `INTERACTIVE = "interactive"`, `MINIMAL = "minimal"` |
| `SlashCommand` | `SlashCommand(name: BuiltinSlashCommandName)` (frozen); `BuiltinSlashCommandName`: `PLAN = "plan"` |

### Multimodal content

| Item | Definition |
| --- | --- |
| Content aliases | `ContentPrimitive = str \| Image \| Document \| Audio \| Video \| SlashCommand` and `Content = ContentPrimitive \| Sequence[ContentPrimitive]` |
| Media classes | `Image`, `Document`, `Audio`, `Video`: frozen models with `data: bytes`, `mime_type: str` (trimmed, case-insensitive validation), `description: str \| None = None`, and classmethod `from_file(path: str \| Path, description: str \| None = None)` |
| Loaders | `from_file(path: str \| Path, description: str \| None = None) -> Image \| Document \| Audio \| Video` (expands `~` and infers MIME type) and `from_bytes(data: bytes, mime_type: str, description: str \| None = None) -> Image \| Document \| Audio \| Video` |
| `Image` MIME types | `image/bmp`, `image/jpeg`, `image/png`, `image/webp` |
| `Document` MIME types | `application/pdf`, `application/json`, `text/css`, `text/csv`, `text/html`, `text/javascript`, `text/plain`, `text/rtf`, `text/xml` |
| `Audio` MIME types | `audio/wav`, `audio/x-wav`, `audio/wave`, `audio/vnd.wave`, `audio/mp3`, `audio/mp4`, `audio/webm`, `audio/aac`, `audio/ogg`, `audio/flac`, `audio/opus`, `audio/mpeg`, `audio/m4a`, `audio/l16` |
| `Video` MIME types | `video/3gpp`, `video/avi`, `video/mp4`, `video/mpeg`, `video/mpg`, `video/quicktime`, `video/webm`, `video/wmv`, `video/x-flv` |

### Skills, MCP servers, and subagents

| Item | Definition |
| --- | --- |
| `InlineSkill` | `InlineSkill(name: str, description: str, content: str, allowed_tools: list[str] = [], dependent_tools: list[str] = [], dependent_skills: list[str] = [], metadata: dict[str, str] = {})` |
| `BaseMcpServerConfig` | `name: str` (pattern `^[a-zA-Z0-9_-]+$`), `timeout_seconds: int \| None = None` (applies to both transports; defaults to `300`s for connection/discovery and `180`s per tool call), `enabled_tools: list[str] \| None = None`, `disabled_tools: list[str] \| None = None` (mutually exclusive), `force_all_tools_eager: bool = False` |
| `McpStdioServer` | `McpStdioServer(name, command: str, args: list[str] = [], env: dict[str, str] \| None = None, type: Literal["stdio"] = "stdio", ...)` |
| `McpStreamableHttpServer` | `McpStreamableHttpServer(name, url: str, headers: dict[str, str] \| None = None, timeout: float = 30.0, sse_read_timeout: float = 300.0, terminate_on_close: bool = True, type: Literal["http"] = "http", ...)` (local agent configs honor `timeout_seconds` and ignore `timeout`, `sse_read_timeout`, and `terminate_on_close`) |
| `McpServerConfig` | `McpServerConfig = McpStdioServer \| McpStreamableHttpServer` |
| `SubagentConfig` | `SubagentConfig(name: str, description: str, system_instructions: str \| SystemInstructions \| None = None, capabilities: SubagentCapabilities \| None = None, tools: list[Callable[..., Any] \| str] \| None = [], model: str \| None = None, skills_config: SubagentSkillsConfig \| SubagentInheritSkillsConfig \| SubagentNoneSkillsConfig \| SubagentOverrideSkillsConfig \| None = None)`. When `capabilities` is `None`, defaults to read-only tools. `model` overrides the model name on the parent agent's endpoint. |
| `SubagentCapabilities` | `SubagentCapabilities(agent_behavior: AgentBehavior = AUTONOMOUS, allowed_subagents: list[str] \| None = None, enabled_tools: list[BuiltinTools] \| None = None, disabled_tools: list[BuiltinTools] \| None = None, run_command_config: RunCommandConfig \| None = None)` (on local configs, `run_command_config` overrides per-subagent `timeout_seconds` while `enable_sandbox` and `enable_daemons` inherit from the root config) |
| Subagent skills | `SubagentSkillsConfig(inherit_config=None, none_config=None, override_config=None)` (at most one set), `SubagentInheritSkillsConfig(skill_names: list[str] = [], extra_skills_paths: list[str] = [])`, `SubagentNoneSkillsConfig()`, `SubagentOverrideSkillsConfig(skills_paths: list[str] = [], inline_skills: list[InlineSkill] = [])` (at least one non-empty; on local configs only `skills_paths` is supported and non-empty `inline_skills` raises `ValueError`) |

### Sessions, compaction, budgets, hook payloads, and errors

| Item | Definition |
| --- | --- |
| `SessionContinuationMode` | `RESUME = "resume"`, `CREATE_OR_RESUME = "create_or_resume"`, `CREATE_ONLY = "create_only"` |
| `CompactionConfig` | `CompactionConfig(token_threshold: int \| None = None)` (`> 0`) |
| `BudgetConfig` | `BudgetConfig(max_model_calls: int \| None = None, max_tool_calls: int \| None = None, max_input_tokens: int \| None = None, max_output_tokens: int \| None = None, max_total_tokens: int \| None = None, scope: BudgetScope = BudgetScope.LIFETIME)` (all limits `>= 1`; `max_input_tokens` and `max_total_tokens` measure net uncached input tokens) |
| `BudgetScope` | `LIFETIME = "LIFETIME"`, `FORWARD_LOOKING = "FORWARD_LOOKING"` |
| `StopReason` | `UNSPECIFIED`, `MAX_MODEL_CALLS_EXCEEDED`, `MAX_TOOL_CALLS_EXCEEDED`, `MAX_INPUT_TOKENS_EXCEEDED`, `MAX_OUTPUT_TOKENS_EXCEEDED`, `MAX_TOTAL_TOKENS_EXCEEDED`, `QUOTA_EXHAUSTED` |
| `HookResult` | `HookResult(allow: bool = True, message: str = "", modified_args: dict[str, Any] \| None = None)` |
| Interaction payloads | `AskQuestionInteractionSpec(questions: list[AskQuestionEntry])`, `AskQuestionEntry(question: str, options: list[AskQuestionOption], is_multi_select: bool = False)`, `AskQuestionOption(id: str, text: str)`, `QuestionHookResult(responses: list[QuestionResponse], cancelled: bool = False)`, `QuestionResponse(selected_option_ids: list[str] \| None = None, freeform_response: str = "", skipped: bool = False)` |
| Stop payloads | `StopArgs(response_text: str = "", trajectory_id: str = "", continuation_count: int = 0, stop_reason: StopReason = UNSPECIFIED, error_message: str = "")`, `StopHookResult(decision: StopDecision = ALLOW_STOP, reason: str = "")` (non-empty `reason` required when `CONTINUE`), `StopDecision` (`ALLOW_STOP`, `CONTINUE`) |
| Exceptions | `AntigravityConnectionError`, `AntigravityExecutionError`, `AntigravityCancelledError` (subclasses `asyncio.CancelledError`), `AntigravityValidationError(message, errors=None)`, `ToolExecutionError(message, tool_name, server_name=None, call_id=None, step_id=None)` (subclasses `RuntimeError`) |

## Notes

- Source: https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [reference-responses-conversation.md](./reference-responses-conversation.md)
- [error-handling.md](./error-handling.md)
- [builtin-tools.md](./builtin-tools.md)
