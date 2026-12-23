<!-- source: https://code.claude.com/docs/en/agent-sdk/python / last verified: 2026-12-23 -->

# Agent SDK reference - Python

Complete API reference for the Python Agent SDK: functions, classes, and types.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install claude-agent-sdk
```

On recent Debian, Ubuntu, and Homebrew Python installs, `pip install` against system Python fails with `error: externally-managed-environment` — use a virtual environment as above.

## Choosing between `query()` and `ClaudeSDKClient`

| Feature | `query()` | `ClaudeSDKClient` |
|---|---|---|
| Session | Creates a new session by default | Reuses same session |
| Conversation | Single exchange | Multiple exchanges in same context |
| Connection | Managed automatically | Manual control |
| Streaming Input | Supported | Supported |
| Interrupts | Not supported | Supported |
| Hooks | Supported | Supported |
| Custom Tools | Supported | Supported |
| Continue Chat | Manual via `continue_conversation` or `resume` | Automatic |
| Use Case | One-off tasks | Continuous conversations |

Use `query()` for one-off questions, independent tasks, simple automation, or a fresh start each time. Use `ClaudeSDKClient` for continuing conversations, follow-up questions, interactive applications (chat/REPL), response-driven logic, and explicit session lifecycle control.

## Functions

Signature blocks and bare `async for`/`async with` fragments below are illustrative — wrap the body in `async def main(): ...` and call `asyncio.run(main())` to run them.

### `query()`

Creates a new session for each interaction by default. Returns an async iterator that yields messages as they arrive. Each call starts fresh with no memory of previous interactions unless you pass `continue_conversation=True` or `resume` in `ClaudeAgentOptions`.

```python
async def query(
    *,
    prompt: str | AsyncIterable[dict[str, Any]],
    options: ClaudeAgentOptions | None = None,
    transport: Transport | None = None
) -> AsyncIterator[Message]
```

| Parameter | Type | Description |
|---|---|---|
| `prompt` | `str \| AsyncIterable[dict]` | The input prompt as a string or async iterable for streaming mode |
| `options` | `ClaudeAgentOptions \| None` | Optional configuration object (defaults to `ClaudeAgentOptions()` if `None`) |
| `transport` | `Transport \| None` | Optional custom transport for communicating with the CLI process |

Returns an `AsyncIterator[Message]`.

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    options = ClaudeAgentOptions(
        system_prompt="You are an expert Python developer",
        permission_mode="acceptEdits",
    )
    async for message in query(prompt="Create a Python web server", options=options):
        print(message)

asyncio.run(main())
```

### `tool()`

Decorator for defining MCP tools with type safety.

```python
def tool(
    name: str,
    description: str,
    input_schema: type | dict[str, Any],
    annotations: ToolAnnotations | None = None
) -> Callable[[Callable[[Any], Awaitable[dict[str, Any]]]], SdkMcpTool[Any]]
```

| Parameter | Type | Description |
|---|---|---|
| `name` | `str` | Unique identifier for the tool |
| `description` | `str` | Human-readable description of what the tool does |
| `input_schema` | `type \| dict[str, Any]` | Schema for the tool's input parameters: simple type mapping (e.g. `{"text": str}`), full JSON Schema, or a `TypedDict` class (`NotRequired` keys are left out of `required`; on Python 3.10 import `TypedDict` / `NotRequired` from `typing_extensions`). Wrap a type in `Annotated[type, "description"]` to set a field description |
| `annotations` | `ToolAnnotations \| None` | Optional MCP tool annotations providing behavioral hints to clients |

Returns a decorator that wraps the tool implementation into an `SdkMcpTool` instance.

```python
from claude_agent_sdk import tool
from typing import Any

@tool("greet", "Greet a user", {"name": str})
async def greet(args: dict[str, Any]) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": f"Hello, {args['name']}!"}]}
```

`ToolAnnotations` (`from claude_agent_sdk import ToolAnnotations`) extends `mcp.types.ToolAnnotations` with `maxResultSizeChars`; each hint can be written in camelCase or snake_case (`readOnlyHint=True` or `read_only_hint=True`). Reading back uses the spelling your installed `mcp` declares (`.readOnlyHint` on `mcp` 1.x, `.read_only_hint` on 2.x; `.maxResultSizeChars` on both). The snake_case names and typed `maxResultSizeChars` require Python Agent SDK 0.2.140 or later; a plain `mcp.types.ToolAnnotations` is also accepted. All fields are optional hints and clients should not rely on them for security decisions:

| Field | Type | Default | Description |
|---|---|---|---|
| `title` | `str \| None` | `None` | Human-readable title for the tool |
| `readOnlyHint` | `bool \| None` | `False` | If `True`, the tool does not modify its environment |
| `destructiveHint` | `bool \| None` | `True` | If `True`, may perform destructive updates (only meaningful when `readOnlyHint` is `False`) |
| `idempotentHint` | `bool \| None` | `False` | If `True`, repeated calls with the same arguments have no additional effect (only meaningful when `readOnlyHint` is `False`) |
| `openWorldHint` | `bool \| None` | `True` | If `True`, the tool interacts with external entities; `False` for a closed domain |
| `maxResultSizeChars` | `int \| None` | `None` | Characters (up to 500,000) up to which Claude Code keeps this tool's text result inline instead of saving it to a file; image results unaffected. A Claude Code setting, sent in the tool's `_meta` as `anthropic/maxResultSizeChars` |

### `create_sdk_mcp_server()`

Creates an in-process MCP server that runs within your Python application.

```python
def create_sdk_mcp_server(
    name: str,
    version: str = "1.0.0",
    tools: list[SdkMcpTool[Any]] | None = None
) -> McpSdkServerConfig
```

| Parameter | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | — | Unique identifier for the server |
| `version` | `str` | `"1.0.0"` | Server version string |
| `tools` | `list[SdkMcpTool[Any]] \| None` | `None` | List of tool functions created with `@tool` |

Returns an `McpSdkServerConfig` passable to `ClaudeAgentOptions.mcp_servers`.

```python
from claude_agent_sdk import tool, create_sdk_mcp_server, ClaudeAgentOptions

@tool("add", "Add two numbers", {"a": float, "b": float})
async def add(args):
    return {"content": [{"type": "text", "text": f"Sum: {args['a'] + args['b']}"}]}

calculator = create_sdk_mcp_server(name="calculator", version="2.0.0", tools=[add])

options = ClaudeAgentOptions(
    mcp_servers={"calc": calculator},
    allowed_tools=["mcp__calc__add"],
)
```

### `list_sessions()`

Lists past sessions with metadata. Synchronous.

```python
def list_sessions(
    directory: str | None = None,
    limit: int | None = None,
    offset: int = 0,
    include_worktrees: bool = True
) -> list[SDKSessionInfo]
```

Results are sorted by `last_modified` descending; omit `directory` to list across all projects. `offset` + `limit` paginate; `include_worktrees` includes sessions from all worktree paths when `directory` is inside a git repository. Returns a list of `SDKSessionInfo`: `session_id`, `summary` (custom title, most recent prompt, auto-generated summary, or first prompt), `last_modified` (ms epoch), `file_size` (`None` for remote storage backends), `custom_title` (user-set title, or the auto-generated title when none is set), `first_prompt`, `git_branch`, `cwd`, `tag`, `created_at` (ms epoch).

```python
from claude_agent_sdk import list_sessions

for session in list_sessions(directory="/path/to/project", limit=10):
    print(f"{session.summary} ({session.session_id})")
```

### `get_session_messages()`

Retrieves messages from a past session. Synchronous.

```python
def get_session_messages(
    session_id: str,
    directory: str | None = None,
    limit: int | None = None,
    offset: int = 0
) -> list[SessionMessage]
```

`SessionMessage`: `type` (`"user" | "assistant"`), `uuid`, `session_id`, `message` (raw content), `parent_tool_use_id` (`str | None`; for subagent messages the id of the spawning `Agent` tool-use block, `None` for main-session messages and older sessions), `parent_agent_id` (`str | None`; for messages from a nested subagent, the agent id of the parent subagent, otherwise `None`; requires Python Agent SDK 0.2.140 or later). `directory` defaults to searching all projects.

### `get_session_info()`

Reads metadata for a single session by ID without scanning the full project directory. Synchronous.

```python
def get_session_info(
    session_id: str,
    directory: str | None = None,
) -> SDKSessionInfo | None
```

### `rename_session()`

Renames a session by appending a custom-title entry. Synchronous.

```python
def rename_session(session_id: str, title: str, directory: str | None = None) -> None
```

Raises `ValueError` if `session_id` is not a valid UUID or `title` is empty; `FileNotFoundError` if the session cannot be found.

### `tag_session()`

Tags a session; pass `None` to clear. Synchronous.

```python
def tag_session(session_id: str, tag: str | None, directory: str | None = None) -> None
```

Raises `ValueError` if `session_id` is not a valid UUID or `tag` is empty after sanitization; `FileNotFoundError` if the session cannot be found. The tag is Unicode-sanitized before storing; repeated calls are safe (the most recent tag wins).

### `fork_session()`

Copies a session's transcript into a new session so the conversation can go in another direction while the original stays unchanged. Synchronous.

```python
def fork_session(
    session_id: str,
    directory: str | None = None,
    up_to_message_id: str | None = None,
    title: str | None = None,
) -> ForkSessionResult
```

`up_to_message_id` copies the transcript up to and including that message UUID (e.g. a `uuid` from `get_session_messages()`); omitted copies the whole transcript. `title` defaults to a title derived from the original followed by `(fork)`. Returns a `ForkSessionResult` whose `session_id` is the new session's UUID; pass it as `resume` to continue the fork. The fork doesn't include the original's file checkpoints, so you can't rewind it to a checkpoint captured before the fork. Raises `ValueError` (`session_id` / `up_to_message_id` not a valid UUID, session has no messages, or `up_to_message_id` matches no message) and `FileNotFoundError` (session not found).

```python
from claude_agent_sdk import fork_session, list_sessions

sessions = list_sessions(directory="/path/to/project", limit=1)
if sessions:
    forked = fork_session(sessions[0].session_id, title="Try the OAuth approach")
    print(forked.session_id)  # pass as ClaudeAgentOptions(resume=...) to continue the fork
```

## Classes

### `ClaudeSDKClient`

Maintains a conversation session across multiple exchanges — the Python equivalent of how the TypeScript `query()` continues conversations internally.

```python
class ClaudeSDKClient:
    def __init__(self, options: ClaudeAgentOptions | None = None, transport: Transport | None = None)
    async def connect(self, prompt: str | AsyncIterable[dict] | None = None) -> None
    async def query(self, prompt: str | AsyncIterable[dict], session_id: str = "default") -> None
    async def receive_messages(self) -> AsyncIterator[Message]
    async def receive_response(self) -> AsyncIterator[Message]
    async def interrupt(self) -> None
    async def set_permission_mode(self, mode: PermissionMode) -> None
    async def set_model(self, model: str | None = None) -> None
    async def rewind_files(self, user_message_id: str) -> None
    async def get_mcp_status(self) -> McpStatusResponse
    async def get_context_usage(self) -> ContextUsageResponse
    async def reconnect_mcp_server(self, server_name: str) -> None
    async def toggle_mcp_server(self, server_name: str, enabled: bool) -> None
    async def stop_task(self, task_id: str) -> None
    async def get_server_info(self) -> dict[str, Any] | None
    async def disconnect(self) -> None
```

| Method | Description |
|---|---|
| `connect(prompt)` | Connect with an optional initial prompt or message stream |
| `query(prompt, session_id)` | Send a new request in streaming mode |
| `receive_messages()` | Receive all messages as an async iterator |
| `receive_response()` | Receive messages until and including a `ResultMessage` (with `wait_for_background_agents`, the response can continue past it; see Notes) |
| `interrupt()` | Send interrupt signal (streaming mode only) |
| `set_permission_mode(mode)` | Change permission mode for the current session |
| `set_model(model)` | Change the model; pass `None` to reset to Claude Code's default model. A session in `auto` mode changes to `default` mode if the new model doesn't support auto mode |
| `rewind_files(user_message_id)` | Restore files to their state at the given user message. Requires `enable_file_checkpointing=True` |
| `get_context_usage()` | Breakdown of context window usage by category, skill, and tool; the same data `/context` shows in an interactive session. Returns `ContextUsageResponse`. Claude Code makes several token-counting API requests that don't appear in the message stream |
| `get_mcp_status()` | Status of all configured MCP servers (`McpStatusResponse`) |
| `reconnect_mcp_server(server_name)` | Retry connecting to a failed/disconnected MCP server |
| `toggle_mcp_server(server_name, enabled)` | Enable/disable an MCP server mid-session; disabling removes its tools |
| `stop_task(task_id)` | Stop a running background task; a `TaskNotificationMessage` with status `"stopped"` follows |
| `get_server_info()` | Server initialization info, including available commands and output styles |
| `disconnect()` | Disconnect from Claude |

Usable as an async context manager for automatic connection management. When iterating over messages, avoid `break` to exit early — it can cause asyncio cleanup issues; let iteration complete naturally or use flags instead.

```python
import asyncio
from claude_agent_sdk import ClaudeSDKClient

async def main():
    async with ClaudeSDKClient() as client:
        await client.query("Hello Claude")
        async for message in client.receive_response():
            print(message)

asyncio.run(main())
```

Multiple `query()` calls on the same client retain conversation context (each followed by draining `receive_response()`). Streaming input is supported by passing an async generator to `query()`. `interrupt()` sends a stop signal but does not clear the message buffer — messages already produced by the interrupted task, including its `ResultMessage`, remain in the stream and must be drained with `receive_response()` before reading the response to a new query.

Advanced permission control uses `can_use_tool` in `ClaudeAgentOptions` (don't also list the gated tools in `allowed_tools`: allow rules approve calls before `can_use_tool` runs). Streaming input: `query()` accepts an async iterable of user message dicts (`{"type": "user", "message": {"role": "user", "content": ...}}`); Claude Code starts responding to the first yielded message without waiting for the iterable to finish, so put everything Claude should read into one message and pair each `query()` with its own `receive_response()` loop. To follow `session_state_changed` system messages, set `CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS=1` and iterate with `receive_messages()` (`receive_response()` stops at the `ResultMessage`).

```python
from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions
from claude_agent_sdk.types import PermissionResultAllow, PermissionResultDeny, ToolPermissionContext

async def custom_permission_handler(
    tool_name: str, input_data: dict, context: ToolPermissionContext
) -> PermissionResultAllow | PermissionResultDeny:
    if tool_name == "Write" and input_data.get("file_path", "").startswith("/system/"):
        return PermissionResultDeny(message="System directory write not allowed", interrupt=True)
    return PermissionResultAllow(updated_input=input_data)

options = ClaudeAgentOptions(can_use_tool=custom_permission_handler)
```

## Types

`@dataclass` classes (e.g. `ResultMessage`, `AgentDefinition`, `TextBlock`) are object instances at runtime with attribute access (`msg.result`). `TypedDict` classes (e.g. `ThinkingConfigEnabled`, `McpStdioServerConfig`, `SyncHookJSONOutput`) are plain dicts at runtime and require key access (`config["budget_tokens"]`, not `config.budget_tokens`). The `ClassName(field=value)` call syntax works for both, but only dataclasses produce objects with attributes.

### `SdkMcpTool`

```python
@dataclass
class SdkMcpTool(Generic[T]):
    name: str
    description: str
    input_schema: type[T] | dict[str, Any]
    handler: Callable[[T], Awaitable[dict[str, Any]]]
    annotations: ToolAnnotations | None = None
```

### `Transport`

Abstract base class for custom transport implementations (e.g. a remote connection instead of a local subprocess). Low-level internal API; the interface may change in future releases.

```python
class Transport(ABC):
    @abstractmethod
    async def connect(self) -> None: ...
    @abstractmethod
    async def write(self, data: str) -> None: ...
    @abstractmethod
    def read_messages(self) -> AsyncIterator[dict[str, Any]]: ...
    @abstractmethod
    async def close(self) -> None: ...
    @abstractmethod
    def is_ready(self) -> bool: ...
    @abstractmethod
    async def end_input(self) -> None: ...
```

Import: `from claude_agent_sdk import Transport`.

### `ClaudeAgentOptions`

Configuration dataclass for Claude Code queries.

```python
@dataclass
class ClaudeAgentOptions:
    tools: list[str] | ToolsPreset | None = None
    allowed_tools: list[str] = field(default_factory=list)
    system_prompt: str | SystemPromptPreset | SystemPromptCustom | SystemPromptFile | None = None
    mcp_servers: dict[str, McpServerConfig] | str | Path = field(default_factory=dict)
    strict_mcp_config: bool = False
    permission_mode: PermissionMode | None = None
    continue_conversation: bool = False
    resume: str | None = None
    session_id: str | None = None
    max_turns: int | None = None
    max_budget_usd: float | None = None
    disallowed_tools: list[str] = field(default_factory=list)
    model: str | None = None
    fallback_model: str | None = None
    betas: list[SdkBeta] = field(default_factory=list)
    output_format: dict[str, Any] | None = None
    permission_prompt_tool_name: str | None = None
    cwd: str | Path | None = None
    cli_path: str | Path | None = None
    settings: str | None = None
    add_dirs: list[str | Path] = field(default_factory=list)
    env: dict[str, str] = field(default_factory=dict)
    extra_args: dict[str, str | None] = field(default_factory=dict)
    max_buffer_size: int | None = None
    stderr: Callable[[str], None] | None = None
    can_use_tool: CanUseTool | None = None
    hooks: dict[HookEvent, list[HookMatcher]] | None = None
    user: str | None = None
    include_partial_messages: bool = False
    include_hook_events: bool = False
    fork_session: bool = False
    agents: dict[str, AgentDefinition] | None = None
    setting_sources: list[SettingSource] | None = None
    skills: list[str] | Literal["all"] | None = None
    sandbox: SandboxSettings | None = None
    plugins: list[SdkPluginConfig] = field(default_factory=list)
    thinking: ThinkingConfig | None = None
    effort: EffortLevel | None = None
    enable_file_checkpointing: bool = False
    session_store: SessionStore | None = None
    session_store_flush: SessionStoreFlushMode = "batched"
    load_timeout_ms: int = 60_000
    task_budget: TaskBudget | None = None
    forward_subagent_text: bool = False
    verbatim_prompts: bool = False
    resume_session_at: str | None = None
    resume_drops_turn: str | None = None
    ask_when_auto_mode_cannot_check: bool = False
    debug_stderr: Any = sys.stderr  # Deprecated
    max_thinking_tokens: int | None = None  # Deprecated: use thinking instead
```

| Property | Type | Default | Description |
|---|---|---|---|
| `tools` | `list[str] \| ToolsPreset \| None` | `None` | Tools configuration. `{"type": "preset", "preset": "claude_code"}` for Claude Code's default tools |
| `allowed_tools` | `list[str]` | `[]` | Tools to auto-approve without prompting, apart from reads from network paths. Does not restrict Claude to only these tools; unlisted tools fall through to `permission_mode`/`can_use_tool`. Naming one of the task-tracking tools here also opts the session in to it. Use `disallowed_tools` to block |
| `system_prompt` | `str \| SystemPromptPreset \| SystemPromptCustom \| SystemPromptFile \| None` | `None` | Custom string, `{"type": "preset", "preset": "claude_code"}` with optional `"append"`, `{"type": "custom", "prompt": "..."}` (can also set `"snapshot"`), or `{"type": "file", "path": "..."}` |
| `mcp_servers` | `dict[str, McpServerConfig] \| str \| Path` | `{}` | MCP server configs or path to config file |
| `strict_mcp_config` | `bool` | `False` | When `True`, use only servers passed in `mcp_servers`; ignore project `.mcp.json`, user settings, plugin-provided servers, and claude.ai connectors |
| `permission_mode` | `PermissionMode \| None` | `None` | Permission mode for tool usage |
| `ask_when_auto_mode_cannot_check` | `bool` | `False` | Set to `True` to get tool calls in your `can_use_tool` callback instead of denials when auto mode's safety check isn't available. Claude Code denies some itself, such as when the check times out, and denies all if the session loads any custom auto mode block rule. Use it only if a person answers, because allowed calls run unchecked. Requires Python Agent SDK 0.2.194 and Claude Code v2.1.339 or later |
| `continue_conversation` | `bool` | `False` | Continue the most recent conversation |
| `resume` | `str \| None` | `None` | Session ID to resume |
| `session_id` | `str \| None` | `None` | Specific UUID session ID. Can't combine with `continue_conversation`/`resume` unless `fork_session` is also set |
| `max_turns` | `int \| None` | `None` | Maximum agentic turns (tool-use round trips) |
| `max_budget_usd` | `float \| None` | `None` | Stop the query when the client-side cost estimate reaches this USD value. The estimate can pass this value, so leave headroom. Counts only the call's own spend; totals restored from a resumed session don't count |
| `disallowed_tools` | `list[str]` | `[]` | Tools to deny. A bare name removes the tool from context; a scoped rule (e.g. `"Bash(rm *)"`) denies matching calls in every mode including `bypassPermissions` |
| `enable_file_checkpointing` | `bool` | `False` | Enable file change tracking for rewinding |
| `model` | `str \| None` | `None` | Claude model alias or full model name |
| `fallback_model` | `str \| None` | `None` | Fallback model if the primary model fails. Accepts a comma-separated list |
| `betas` | `list[SdkBeta]` | `[]` | Beta features to enable |
| `output_format` | `dict[str, Any] \| None` | `None` | Structured response format, e.g. `{"type": "json_schema", "schema": my_json_schema}` where `my_json_schema` is a JSON Schema dict |
| `permission_prompt_tool_name` | `str \| None` | `None` | MCP tool name for permission prompts |
| `cwd` | `str \| Path \| None` | `None` | Current working directory |
| `cli_path` | `str \| Path \| None` | `None` | Custom path to the Claude Code CLI executable |
| `settings` | `str \| None` | `None` | Path to a settings file or an inline JSON string |
| `add_dirs` | `list[str \| Path]` | `[]` | Additional directories Claude can access. Each entry is passed to Claude Code as `--add-dir`, so with the `project` setting source Claude Code also loads that directory's skills, commands, and subagents |
| `env` | `dict[str, str]` | `{}` | Environment variables merged on top of the inherited process environment. Set `CLAUDE_AGENT_SDK_CLIENT_APP` to identify your app in the User-Agent header |
| `extra_args` | `dict[str, str \| None]` | `{}` | Additional CLI arguments passed directly |
| `max_buffer_size` | `int \| None` | `None` | Maximum bytes when buffering CLI stdout |
| `stderr` | `Callable[[str], None] \| None` | `None` | Callback for stderr output from CLI |
| `can_use_tool` | `CanUseTool \| None` | `None` | Tool permission callback, invoked only when the permission flow falls through to a prompt. Not invoked for calls auto-approved by `allowed_tools`, allow rules, or `permission_mode`. An allow rule doesn't pre-approve the actions no mode auto-approves: `AskUserQuestion`, connector tools set to `ask`, and MCP tools marked `requiresUserInteraction` reach it even if allowed; in `dontAsk` mode these are denied instead |
| `hooks` | `dict[HookEvent, list[HookMatcher]] \| None` | `None` | Hook configurations for intercepting events |
| `user` | `str \| None` | `None` | On POSIX platforms, the OS user account the Claude Code subprocess runs as. Keeps the parent process's environment, including `HOME`, and runs in `cwd` |
| `include_partial_messages` | `bool` | `False` | Include partial message streaming events (`StreamEvent`) |
| `include_hook_events` | `bool` | `False` | Include hook lifecycle events in the message stream as `HookEventMessage` objects |
| `fork_session` | `bool` | `False` | When resuming with `resume`, fork to a new session ID instead of continuing the original |
| `agents` | `dict[str, AgentDefinition] \| None` | `None` | Programmatically defined subagents |
| `plugins` | `list[SdkPluginConfig]` | `[]` | Load custom plugins from local paths |
| `sandbox` | `SandboxSettings \| None` | `None` | Configure sandbox behavior programmatically |
| `setting_sources` | `list[SettingSource] \| None` | `None` (CLI defaults: all sources) | Which filesystem settings to load. `[]` disables user/project/local settings. With `skills` set and this field unset, only user and project sources load; set it explicitly to keep local settings. Endpoint-managed policy loads regardless |
| `skills` | `list[str] \| Literal["all"] \| None` | `None` | Skills available to the session. `"all"` enables every discovered skill. Exact names only — malformed/wildcard names raise `ValueError` before starting the process (requires Python Agent SDK 0.2.129 or later). Adds the Skill tool to `allowed_tools` automatically; if you also pass `tools`, include `"Skill"` in that list |
| `thinking` | `ThinkingConfig \| None` | `None` | Controls extended thinking behavior. Takes precedence over `max_thinking_tokens` |
| `effort` | `EffortLevel \| None` | `None` | Effort level for thinking depth |
| `session_store` | `SessionStore \| None` | `None` | Mirror session transcripts to an external backend so any host can resume them |
| `session_store_flush` | `Literal["batched", "eager"]` | `"batched"` | When to flush mirrored transcript entries. `"batched"` flushes once per turn or when the buffer fills; `"eager"` flushes in the background after every frame. Ignored when `session_store` is `None` |
| `load_timeout_ms` | `int` | `60000` | Per-call timeout for `session_store.load()` / `list_subkeys()` during resume materialization |
| `task_budget` | `TaskBudget \| None` | `None` | API-side token budget. Sent as `output_config.task_budget` with the `task-budgets-2026-03-13` beta header. Pass `{"total": <int>}` |
| `forward_subagent_text` | `bool` | `False` | Forward subagent text and thinking blocks in the message stream. Without it, Claude Code omits the text and thinking blocks of a subagent that runs in the foreground. Requires Python Agent SDK 0.2.140 or later |
| `verbatim_prompts` | `bool` | `False` | Deliver every prompt as written: the SDK sends each user message with `client_composed` set to `True`. While on, the SDK overwrites any `client_composed` value you set. Requires Python Agent SDK 0.2.158 or later and Claude Code v2.1.248 or later |
| `resume_session_at` | `str \| None` | `None` | When resuming, load the conversation only up to and including the message with this UUID. Use with `resume`, and usually `fork_session`. Requires Python Agent SDK 0.2.137 or later |
| `resume_drops_turn` | `str \| None` | `None` | UUID of the user prompt whose turn a `resume_session_at` truncation discards; the CLI refuses the resume if the discarded range holds entries not attributable to that turn. Requires Python Agent SDK 0.2.137 or later and Claude Code v2.1.223 or later |
| `debug_stderr` | `Any` | `sys.stderr` | *Deprecated* - the SDK ignores this value. Use the `stderr` callback for CLI stderr output |
| `max_thinking_tokens` | `int \| None` | `None` | *Deprecated* - maximum tokens for thinking blocks. Use `thinking` instead |

`AgentDefinition` field names use camelCase (`disallowedTools`, `permissionMode`, `maxTurns`) to match the wire format shared with TypeScript, differing from `ClaudeAgentOptions`'s Python snake_case (`disallowed_tools`, `permission_mode`). Passing a snake_case keyword to `AgentDefinition` raises `TypeError` at construction.

#### Handle slow or stalled API responses

```python
from claude_agent_sdk import ClaudeAgentOptions

options = ClaudeAgentOptions(
    env={
        "API_TIMEOUT_MS": "120000",
        "CLAUDE_CODE_MAX_RETRIES": "2",
        "CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS": "120000",
    },
)
```

- `API_TIMEOUT_MS`: how long each request attempt can wait for response headers, default `600000`ms; doesn't limit a streaming response after headers arrive. Applies to the main loop and all subagents.
- `CLAUDE_CODE_MAX_RETRIES`: max API retries, default `10`, capped at `15`; each retry gets its own `API_TIMEOUT_MS` window. Set `CLAUDE_CODE_RETRY_WATCHDOG=1` for unattended runs to retry transient capacity errors indefinitely; on Claude Code v2.1.199 or later it also raises the default for other transient errors to `300` and removes the cap.
- `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS`: stall watchdog for subagents. With the stream watchdog on, the default is `CLAUDE_STREAM_IDLE_TIMEOUT_MS` plus 5 minutes (`600000` unless you raise that variable); with it off, `600000`. Before v2.1.257 the default was always `600000`. The timer resets on each stream event; on a stall Claude Code aborts the subagent and reports it to the parent (a background subagent is also marked failed with any partial result).
- `CLAUDE_ENABLE_STREAM_WATCHDOG` / `CLAUDE_STREAM_IDLE_TIMEOUT_MS`: aborts a request when headers arrived but the body stopped streaming; on by default for all providers (`CLAUDE_ENABLE_STREAM_WATCHDOG=0` disables it), `CLAUDE_STREAM_IDLE_TIMEOUT_MS` defaults to `300000` and is clamped to that minimum. While the watchdog waits out a response held open by a gateway behind `ANTHROPIC_BASE_URL` with keep-alive pings, hosts with `include_partial_messages` keep receiving `ping` `StreamEvent` messages: read them as liveness. Before v2.1.257 the frames stopped 5 minutes after the last real stream event.

### `SystemPromptPreset`

```python
class SystemPromptPreset(TypedDict):
    type: Literal["preset"]
    preset: Literal["claude_code"]
    append: NotRequired[str]
    exclude_dynamic_sections: NotRequired[bool]
    snapshot: NotRequired[bool]
```

`exclude_dynamic_sections` moves per-user context (such as the auto memory location) into the first user message instead of the system prompt, improving prompt-cache reuse across users/machines. `snapshot`: set to `False` to rebuild the system prompt on every request instead of reusing the prompt the session recorded on its first request (requires `claude-agent-sdk` v0.2.153 or later).

### `SystemPromptCustom`

Object form of a custom system prompt (equivalent to passing a string) that can also set `snapshot`. Requires `claude-agent-sdk` v0.2.153 or later. `prompt` is passed to the CLI as a command-line argument, so the command-line length limits described under `SystemPromptFile` apply; `snapshot` is the same as on `SystemPromptPreset`.

```python
class SystemPromptCustom(TypedDict):
    type: Literal["custom"]
    prompt: str
    snapshot: NotRequired[bool]
```

### `SystemPromptFile`

Loads a custom system prompt from disk instead of a string, mapped to the CLI `--system-prompt-file` flag. Use this for large prompts: the string form is passed on the subprocess argv and is subject to OS command-line length limits (roughly 128 KB on Linux, roughly 32 KB total on Windows).

```python
class SystemPromptFile(TypedDict):
    type: Literal["file"]
    path: str
```

### `SettingSource`

```python
SettingSource = Literal["user", "project", "local"]
```

| Value | Description | Location |
|---|---|---|
| `"user"` | Global user settings | `~/.claude/settings.json` |
| `"project"` | Shared project settings (version controlled) | `.claude/settings.json` |
| `"local"` | Local project settings, gitignored | `.claude/settings.local.json` |

When `setting_sources` is omitted or `None` and `skills` is not set, `query()` loads the same filesystem settings as the CLI (user, project, local); with `skills` set, see the `setting_sources` row of `ClaudeAgentOptions`. To load CLAUDE.md project instructions, include `"project"`. Endpoint-managed policy always loads; server-managed settings load when the session authenticates with an organization credential on an eligible configuration. In Python SDK 0.1.59 and earlier, `setting_sources=[]` was treated the same as omitting the option (bug fixed in later releases; TypeScript is unaffected). Settings precedence (highest to lowest): local, project, user. Programmatic options such as `agents`, `allowed_tools`, and `settings` override filesystem settings; managed policy settings override programmatic options.

### `AgentDefinition`

```python
@dataclass
class AgentDefinition:
    description: str
    prompt: str
    tools: list[str] | None = None
    disallowedTools: list[str] | None = None
    model: str | None = None
    skills: list[str] | None = None
    memory: Literal["user", "project", "local"] | None = None
    mcpServers: list[str | dict[str, Any]] | None = None
    initialPrompt: str | None = None
    maxTurns: int | None = None
    background: bool | None = None
    effort: EffortLevel | int | None = None
    permissionMode: PermissionMode | None = None
```

| Field | Required | Description |
|---|---|---|
| `description` | Yes | Natural language description of when to use this agent |
| `prompt` | Yes | The agent's system prompt |
| `tools` | No | Allowed tool names; if omitted, inherits every tool available to subagents |
| `disallowedTools` | No | Tool names to remove. MCP server-level patterns accepted: `mcp__server`, `mcp__server__*`, `mcp__*` |
| `model` | No | `"sonnet"` / `"opus"` / `"haiku"` / `"inherit"` alias, or full model ID |
| `skills` | No | Skill names preloaded into the agent's context at startup; unlisted skills remain invocable through the Skill tool |
| `memory` | No | Memory source: `"user"`, `"project"`, or `"local"` |
| `mcpServers` | No | MCP servers available to this agent: a server name or an inline `{name: config}` dict |
| `initialPrompt` | No | Auto-submitted as the first user turn when this agent runs as the main thread agent |
| `maxTurns` | No | Maximum agentic turns before stopping |
| `background` | No | Run as a non-blocking background task when invoked |
| `effort` | No | Reasoning effort: named level or integer |
| `permissionMode` | No | Permission mode for tool execution within this agent |

### `PermissionMode`

```python
PermissionMode = Literal[
    "default",           # Standard permission behavior
    "acceptEdits",        # Auto-accept file edits
    "plan",                # Planning mode - Claude explores and plans
    "dontAsk",             # Deny anything not pre-approved instead of prompting
    "bypassPermissions",   # Bypass permission checks; explicit ask rules still prompt (use with caution)
    "auto",                 # A model classifier reviews actions such as shell commands and network requests
]
```

### `EffortLevel`

```python
EffortLevel = Literal["low", "medium", "high", "xhigh", "max"]
```

`"xhigh"` falls back to `"high"` on models that don't support it.

### `CanUseTool`

```python
CanUseTool = Callable[
    [str, dict[str, Any], ToolPermissionContext], Awaitable[PermissionResult]
]
```

The callback is the SDK replacement for the interactive permission prompt: invoked only when the permission evaluation flow resolves to a prompt. Tool calls already approved by `allowed_tools`, a settings allow rule, or the permission mode (e.g. `acceptEdits`, `bypassPermissions`) never invoke it. To gate every tool call, use a `PreToolUse` hook instead. `AskUserQuestion`, MCP tools marked `requiresUserInteraction`, and connector tools your organization set to `ask` reach the callback even when an allow rule matches; in `dontAsk` mode these calls are denied instead.

### `ToolPermissionContext`

```python
@dataclass
class ToolPermissionContext:
    signal: Any | None = None
    suggestions: list[PermissionUpdate] = field(default_factory=list)
    tool_use_id: str | None = None
    agent_id: str | None = None
    blocked_path: str | None = None
    decision_reason: str | None = None
    title: str | None = None
    display_name: str | None = None
    description: str | None = None
    auto_mode_unchecked: bool = False
```

| Field | Description |
|---|---|
| `signal` | Reserved for future abort signal support |
| `suggestions` | Permission update suggestions from the CLI. Bash prompts include a `localSettings`-destination suggestion; returning it in `updated_permissions` persists the rule to `.claude/settings.local.json` |
| `tool_use_id` | Identifier of the specific tool call; always populated |
| `agent_id` | Sub-agent ID when the call originates from a subagent; `None` for the main agent |
| `blocked_path` | File path that triggered the permission request, if applicable |
| `decision_reason` | Reason this prompt was triggered, forwarded from a PreToolUse hook's `permissionDecisionReason` when it returned `"ask"` |
| `title` | Full permission prompt sentence, e.g. `Claude wants to read foo.txt` |
| `display_name` | Short noun phrase for the tool action, e.g. `Read file` |
| `description` | Human-readable subtitle for the permission UI |
| `auto_mode_unchecked` | `True` when Claude Code asks your app in place of auto mode's safety check. Show a person the `decision_reason` text, and say that auto mode didn't check the call. A `PermissionResultAllow` result covers only that call: Claude Code drops any `updated_permissions` you return. See `ask_when_auto_mode_cannot_check`. Requires Python Agent SDK 0.2.194 or later |

### `PermissionResult`

```python
PermissionResult = PermissionResultAllow | PermissionResultDeny
```

### `PermissionResultAllow`

```python
@dataclass
class PermissionResultAllow:
    behavior: Literal["allow"] = "allow"
    updated_input: dict[str, Any] | None = None
    updated_permissions: list[PermissionUpdate] | None = None
```

More than 4,096 items in `updated_permissions` (each `PermissionUpdate` counts as one, and so does each entry in its `rules` or `directories` list) makes Claude Code treat the result as invalid and deny the tool call; the denial message ends with `updatedPermissions may hold at most 4096 updates, rules and directories in all.`

### `PermissionResultDeny`

```python
@dataclass
class PermissionResultDeny:
    behavior: Literal["deny"] = "deny"
    message: str = ""
    interrupt: bool = False
```

### `PermissionUpdate`

```python
@dataclass
class PermissionUpdate:
    type: Literal[
        "addRules", "replaceRules", "removeRules",
        "setMode", "addDirectories", "removeDirectories",
    ]
    rules: list[PermissionRuleValue] | None = None
    behavior: Literal["allow", "deny", "ask"] | None = None
    mode: PermissionMode | None = None
    directories: list[str] | None = None
    destination: (
        Literal["userSettings", "projectSettings", "localSettings", "session"] | None
    ) = None
```

### `PermissionRuleValue`

```python
@dataclass
class PermissionRuleValue:
    tool_name: str
    rule_content: str | None = None
```

### `ToolsPreset`

```python
class ToolsPreset(TypedDict):
    type: Literal["preset"]
    preset: Literal["claude_code"]
```

### `ThinkingConfig`

```python
ThinkingDisplay = Literal["summarized", "omitted"]

class ThinkingConfigAdaptive(TypedDict):
    type: Literal["adaptive"]
    display: NotRequired[ThinkingDisplay]

class ThinkingConfigEnabled(TypedDict):
    type: Literal["enabled"]
    budget_tokens: int
    display: NotRequired[ThinkingDisplay]

class ThinkingConfigDisabled(TypedDict):
    type: Literal["disabled"]

ThinkingConfig = ThinkingConfigAdaptive | ThinkingConfigEnabled | ThinkingConfigDisabled
```

| Variant | Fields | Description |
|---|---|---|
| `adaptive` | `type`, `display` | Claude adaptively decides when to think |
| `enabled` | `type`, `budget_tokens`, `display` | Thinking with a specific token budget |
| `disabled` | `type` | Turn thinking off where the model and provider allow it |

`display` controls whether thinking text returns `"summarized"` or `"omitted"`. On Claude Opus 4.7 and later, the API default is `"omitted"`; set `"summarized"` to receive content in `ThinkingBlock` outputs. On providers such as Amazon Bedrock and Google Cloud's Agent Platform, Claude Code doesn't pass `display` for earlier models it recognizes (Opus 4.6, Sonnet 4.6, Haiku 4.5, and earlier), which use their default.

```python
from claude_agent_sdk import ClaudeAgentOptions, ThinkingConfigEnabled

# Option 1: dict literal (recommended, no import needed)
options = ClaudeAgentOptions(thinking={"type": "enabled", "budget_tokens": 20000})

# Option 2: constructor-style (returns a plain dict)
config = ThinkingConfigEnabled(type="enabled", budget_tokens=20000)
print(config["budget_tokens"])  # 20000
# config.budget_tokens would raise AttributeError
```

### `SdkBeta`

```python
SdkBeta = Literal["context-1m-2025-08-07"]
```

On the Claude API, the `context-1m-2025-08-07` beta is retired for Claude Sonnet 4.5 and Claude Sonnet 4: requests exceeding the standard 200K-token window with either model return an error, so remove it from `betas`. For a 1M-token window, set `model` to a model that runs with the 1M window by default (such as `claude-sonnet-5-5` or `claude-opus-5-5`); for a model that reaches 1M only through its `[1m]` variant, append the suffix (e.g. `claude-opus-4-6[1m]`).

### Content block and message types

```python
@dataclass
class TextBlock:
    """Text content block."""
    text: str

@dataclass
class ThinkingBlock:
    """Thinking content block."""
    thinking: str
    signature: str

@dataclass
class ToolUseBlock:
    """Tool use content block."""
    id: str
    name: str
    input: dict[str, Any]

@dataclass
class ToolResultBlock:
    """Tool result content block."""
    tool_use_id: str
    content: str | list[dict[str, Any]] | None = None
    is_error: bool | None = None

ContentBlock = (
    TextBlock | ThinkingBlock | ToolUseBlock | ToolResultBlock
    | ServerToolUseBlock | ServerToolResultBlock
)

@dataclass
class UserMessage:
    """User message."""
    content: str | list[ContentBlock]
    uuid: str | None = None
    parent_tool_use_id: str | None = None
    tool_use_result: dict[str, Any] | None = None
    origin: MessageOrigin | None = None

@dataclass
class AssistantMessage:
    """Assistant message with content blocks."""
    content: list[ContentBlock]
    model: str
    parent_tool_use_id: str | None = None
    error: AssistantMessageError | None = None
    usage: dict[str, Any] | None = None
    message_id: str | None = None
    stop_reason: str | None = None
    session_id: str | None = None
    uuid: str | None = None

@dataclass
class SystemMessage:
    """System message with metadata."""
    subtype: str
    data: dict[str, Any]

@dataclass
class ResultMessage:
    """Result message with cost and usage information."""
    subtype: str
    duration_ms: int
    duration_api_ms: int
    is_error: bool
    num_turns: int
    session_id: str
    stop_reason: str | None = None
    total_cost_usd: float | None = None
    usage: dict[str, Any] | None = None
    result: str | None = None
    structured_output: Any = None
    model_usage: dict[str, ModelUsage] | None = None
    permission_denials: list[Any] | None = None
    deferred_tool_use: DeferredToolUse | None = None
    errors: list[str] | None = None
    api_error_status: int | None = None
    uuid: str | None = None
    terminal_reason: str | None = None
    origin: MessageOrigin | None = None

@dataclass
class StreamEvent:
    """Stream event for partial message updates during streaming."""
    uuid: str
    session_id: str
    event: dict[str, Any]
    parent_tool_use_id: str | None = None
```

`Message` is the union `UserMessage | AssistantMessage | SystemMessage | ResultMessage | StreamEvent | RateLimitEvent | ConversationResetMessage`. Subtypes of `SystemMessage` with no dataclass of their own arrive as `SystemMessage`.

`UserMessage.origin` (`MessageOrigin | None`) is the provenance of the message, populated on injected turns such as task notifications and peer messages (`None` when the CLI didn't attribute it; Python Agent SDK 0.2.137 or later). `UserMessage.tool_use_result` is passed through from the CLI unmodified; for a tool on an external MCP server whose result contains `resource_link` blocks it carries a `resourceLinks` key (list of dicts; at most 50 links, stops adding at 64 KiB of serialized JSON; omitted when there are no links and on subagent results; never produced for in-process `tool()` tools). `resourceLinks` requires Python Agent SDK 0.2.150 or later and Claude Code v2.1.257 or later.

`ResultMessage.subtype` is one of `"success"`, `"error_during_execution"`, `"error_max_turns"`, `"error_max_budget_usd"`, `"error_max_structured_output_retries"`; fields that don't apply to the subtype are `None`.

- `is_error`: always `True` on `error_*` subtypes. On `"success"` it is `True` in three cases, told apart by `stop_reason`: `"refusal"` (declined; read `result` or the preceding `AssistantMessage`), `"tool_deferred_unavailable"` (the deferred tool was no longer available on resume: with no prompt the call stays pending and runs first once the tool is available again; with a prompt Claude Code answers without the tool's result and the deferred call is gone), or any other value (an error reported in place of a model response; read `terminal_reason`, `result`, `api_error_status`).
- `api_error_status`: HTTP status of the terminating API error; populated only on `"success"`. `errors`: loop-level error strings, populated only on `error_*` subtypes. `result`: final assistant text on `"success"`; on `"success"` with `is_error=True` it can be empty.
- `terminal_reason`: why the loop ended, such as `"completed"`, `"max_turns"`, `"api_error"`, `"aborted_streaming"`, `"aborted_tools"` (aborted before completing: `interrupt()` or a permission callback returning `PermissionResultDeny` with `interrupt=True`). `None` on older CLIs, on local commands such as `/voice` or `/usage`, and on synthesized fatal-error results.
- `origin`: origin of the user message that triggered the turn. In streaming input mode, `None` or `{"kind": "human"}` means the result of your own prompt; otherwise an injected turn such as a background-task notification (0.2.137+). When several background tasks finish close together you get one `ResultMessage` per notification, in order, each with `origin` kind `"task-notification"`; all but the last have `num_turns` `0` and an empty `result`.
- `usage` covers the main agent loop only (excludes subagents and auxiliary calls; per-turn in streaming input mode): `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`. Prefer `model_usage` for accounting; see `../operations/cost-tracking.md`.
- `model_usage` maps model names to `ModelUsage` (`from claude_agent_sdk.types import ModelUsage`, camelCase keys passed through from the CLI). It covers the main loop, subagents, and internal calls such as compaction and Workflow agents; excludes the permission classifier and token-counting requests; treat it as an estimate. In streaming input mode `model_usage` and `total_cost_usd` are cumulative across turns, so read the latest result rather than summing.

| `ModelUsage` key | Type | Description |
|---|---|---|
| `inputTokens` / `outputTokens` | `int` | Input / output tokens for this model |
| `cacheReadInputTokens` / `cacheCreationInputTokens` | `int` | Cache read / creation tokens |
| `webSearchRequests` | `int` | Web search requests made by this model |
| `thinkingTokens` | `int` | Thinking tokens, already counted in `outputTokens`. Not declared on the TypedDict, read with `.get()`. Requires Python Agent SDK 0.2.150 or later |
| `costUSD` | `float` | Estimated cost in USD, computed client-side |
| `contextWindow` / `maxOutputTokens` | `int` | Context window size / output token limit |
| `canonicalModel` | `str` | Canonical model ID used for the pricing lookup; not always present |
| `provider` | `str` | `firstParty`, `bedrock`, `vertex`, `foundry`, `anthropicAws`, `mantle`, or `gateway`; not always present |
| `costBasis` | `str` | `list`, `managed` (a `modelPricing` table), or `unknown`; read with `.get()`. Requires Claude Code v2.1.246 or later |

`StreamEvent.parent_tool_use_id` is always `None` (stream events are for the main session only); use complete messages such as `AssistantMessage` for subagent attribution.

### `RateLimitEvent` and `RateLimitInfo`

Emitted when rate limit status changes (e.g. `"allowed"` to `"allowed_warning"`); use it to warn before a hard limit or back off on `"rejected"`.

```python
RateLimitStatus = Literal["allowed", "allowed_warning", "rejected"]
RateLimitType = Literal[
    "five_hour", "seven_day", "seven_day_opus", "seven_day_sonnet", "overage"
]


@dataclass
class RateLimitInfo:
    status: RateLimitStatus
    resets_at: int | None = None
    rate_limit_type: RateLimitType | None = None
    utilization: float | None = None
    overage_status: RateLimitStatus | None = None
    overage_resets_at: int | None = None
    overage_disabled_reason: str | None = None
    raw: dict[str, Any] = field(default_factory=dict)

@dataclass
class RateLimitEvent:
    rate_limit_info: RateLimitInfo
    uuid: str
    session_id: str
```

`resets_at` / `overage_resets_at` are Unix timestamps; `utilization` is the fraction consumed (0.0 to 1.0); `raw` is the full raw dict from the CLI.

### `ConversationResetMessage`

Emitted when the conversation is replaced without ending the connection, such as after `/clear`. Requires Python Agent SDK 0.2.137 or later. Messages after the reset carry a new `session_id`; `new_conversation_id` is opaque and is not that `session_id`.

```python
@dataclass
class ConversationResetMessage:
    new_conversation_id: str
    uuid: str
    session_id: str
```

### `TaskStartedMessage`, `TaskUsage`, `TaskProgressMessage`

A background task is anything tracked outside the main turn: a backgrounded Bash command, a Monitor watch, a subagent spawned via the Agent tool, or a remote agent.

```python
@dataclass
class TaskStartedMessage(SystemMessage):
    task_id: str
    description: str
    uuid: str
    session_id: str
    tool_use_id: str | None = None
    task_type: str | None = None

class TaskUsage(TypedDict):
    total_tokens: int
    tool_uses: int
    duration_ms: int

@dataclass
class TaskProgressMessage(SystemMessage):
    task_id: str
    description: str
    usage: TaskUsage
    uuid: str
    session_id: str
    tool_use_id: str | None = None
    last_tool_name: str | None = None
```

`task_type` is `"local_bash"` (background Bash and Monitor watches), `"local_agent"` (subagents), `"mcp_task"` (background MCP tool calls), or `"remote_agent"`. `TaskProgressMessage` is emitted periodically for a running task.

### `DeferredToolUse`

```python
@dataclass
class DeferredToolUse:
    """Tool use that was deferred by a PreToolUse hook returning "defer"."""
    id: str
    name: str
    input: dict[str, Any]
```

When a `PreToolUse` hook returns `permissionDecision: "defer"`, the run stops and the result message carries the deferred tool call here.

### `TaskBudget`

```python
class TaskBudget(TypedDict):
    """API-side task budget in tokens."""
    total: int
```

Sent as `output_config.task_budget` with the `task-budgets-2026-03-13` beta header, so the model can pace tool use and wrap up before the limit.

### MCP server configuration types

```python
class McpSdkServerConfig(TypedDict):
    type: Literal["sdk"]
    name: str
    instance: Any  # MCP Server instance

McpServerConfig = (
    McpStdioServerConfig | McpSSEServerConfig | McpHttpServerConfig | McpSdkServerConfig
)

class McpStdioServerConfig(TypedDict):
    """MCP stdio server configuration."""
    type: NotRequired[Literal["stdio"]]
    command: str
    args: NotRequired[list[str]]
    env: NotRequired[dict[str, str]]

class McpSSEServerConfig(TypedDict):
    """MCP SSE server configuration."""
    type: Literal["sse"]
    url: str
    headers: NotRequired[dict[str, str]]

class McpHttpServerConfig(TypedDict):
    """MCP HTTP server configuration."""
    type: Literal["http"]
    url: str
    headers: NotRequired[dict[str, str]]
```

### `McpStatusResponse`

```python
class McpStatusResponse(TypedDict):
    """Response from ClaudeSDKClient.get_mcp_status(). Wraps the list of
    server statuses under the mcpServers key, matching the wire-format
    response shape."""
    mcpServers: list[McpServerStatus]
```

### `SandboxSettings`

Configuration for sandbox behavior. Use this to enable command sandboxing and configure network restrictions programmatically.

```python
class SandboxSettings(TypedDict, total=False):
    enabled: bool
    autoAllowBashIfSandboxed: bool
    excludedCommands: list[str]
    allowUnsandboxedCommands: bool
    network: SandboxNetworkConfig
    ignoreViolations: SandboxIgnoreViolations
    enableWeakerNestedSandbox: bool
```

Defaults: `enabled` `False`, `autoAllowBashIfSandboxed` `False` (Python SDK v0.2.182 or later; earlier versions defaulted to `True`), `excludedCommands` `[]` (commands that bypass the sandbox and run unsandboxed automatically without model involvement, e.g. `["docker *"]`), `allowUnsandboxedCommands` `True` (the model can set `dangerouslyDisableSandbox` in tool input, which falls back to the permissions system and your `can_use_tool`), `enableWeakerNestedSandbox` `False` (weaker nested sandbox for compatibility).

By default, when `enabled` is `True` but the sandbox can't start (it depends on platform support and, on Linux, tools like `bubblewrap` and `socat`), commands run unsandboxed with a warning on stderr. This differs from the TypeScript SDK, where `failIfUnavailable` defaults to `true`. Set `"failIfUnavailable": True` to stop instead: `query()` then reports a `ResultMessage` with `subtype="error_during_execution"` and the reason in `errors`, and (single-shot) raises after yielding it, so wrap the loop in try. The SDK forwards keys such as `failIfUnavailable` and `filesystem`, which the official `SandboxSettings` declaration doesn't list, to Claude Code (the 0.2.203 sdist declares both; see Notes); e.g. `"filesystem": {"denyWrite": ["/home/user/project/.env"]}` blocks sandboxed writes to those absolute paths. With `permission_mode="bypassPermissions"` and `allowUnsandboxedCommands` enabled, the model can run commands outside the sandbox without approval prompts (apart from actions no mode auto-approves).

```python
sandbox_settings: SandboxSettings = {
    "enabled": True,
    "autoAllowBashIfSandboxed": True,
    "excludedCommands": ["docker *"],
    "network": {
        "allowUnixSockets": ["/var/run/docker.sock"],
        "allowLocalBinding": True,
    },
}
```

### Hook types

```python
HookEvent = (
    Literal["PreToolUse"] | Literal["PostToolUse"] | Literal["PostToolUseFailure"]
    | Literal["UserPromptSubmit"] | Literal["Stop"] | Literal["SubagentStop"]
    | Literal["PreCompact"] | Literal["Notification"] | Literal["SubagentStart"]
    | Literal["PermissionRequest"]
)

@dataclass
class HookMatcher:
    matcher: str | None = (
        None  # Tool name or pattern to match (e.g., "Bash", "Write|Edit")
    )
    hooks: list[HookCallback] = field(
        default_factory=list
    )  # List of callbacks to execute
    timeout: float | None = (
        None  # Timeout in seconds. When omitted, the per-event default applies:
        # 600 for most events, 30 for UserPromptSubmit
    )
    on_failure: Literal["continue", "block"] | None = (
        None  # "block" blocks the action when a callback fails
    )
```

`on_failure` (`"continue"` or `"block"`): see the official Hooks guide section "Block the action when a callback fails" for what it covers. `HookContext` is `TypedDict` with `signal: Any | None` (future abort signal support). `HookInput` is the union of `PreToolUseHookInput`, `PostToolUseHookInput`, `PostToolUseFailureHookInput`, `UserPromptSubmitHookInput`, `StopHookInput`, `SubagentStopHookInput`, `PreCompactHookInput`, `NotificationHookInput`, `SubagentStartHookInput`, `PermissionRequestHookInput`, discriminated on `hook_event_name`; all extend `BaseHookInput` (`session_id`, `transcript_path`, `cwd`, optional `permission_mode`).

| Hook input | Extra fields |
|---|---|
| `PreToolUse` | `tool_name`, `tool_input`, `tool_use_id`, optional `agent_id` / `agent_type` (present inside a subagent) |
| `PostToolUse` | `tool_name`, `tool_input`, `tool_response`, `tool_use_id`, optional `agent_id` / `agent_type` |
| `PostToolUseFailure` | `tool_name`, `tool_input`, `tool_use_id`, `error`, optional `is_interrupt` (`True` when the failure reached Claude Code as an abort; cancelling a running tool with `interrupt()` does not fire this hook), optional `agent_id` / `agent_type` |
| `UserPromptSubmit` | `prompt` |
| `Stop` | `stop_hook_active` |
| `SubagentStop` | `stop_hook_active`, `agent_id`, `agent_transcript_path`, `agent_type` |
| `PreCompact` | `trigger` (`"manual"` / `"auto"`), `custom_instructions` (`str \| None`) |
| `Notification` | `message`, optional `title`, `notification_type` |
| `SubagentStart` | `agent_id`, `agent_type` |
| `PermissionRequest` | `tool_name`, `tool_input`, optional `permission_suggestions`, optional `agent_id` / `agent_type` |

The TypeScript SDK supports additional hook events not yet available in Python.

`SyncHookJSONOutput` (common control fields `continue_`/`suppressOutput`/`stopReason`; decision fields `decision`/`systemMessage`/`reason`; and `hookSpecificOutput` for event-specific controls like `permissionDecision` on `PreToolUse` or `additionalContext` on `PostToolUse`) and `AsyncHookJSONOutput` (`async_: Literal[True]`, `asyncTimeout: NotRequired[int]`) are both `TypedDict`s. Field names without underscores (`async`, `continue`) shown in the CLI documentation must be written with a trailing underscore in Python (`async_`, `continue_`), converted automatically for the CLI wire format.

### `McpServerStatus`

Status of a connected MCP server, contained in `McpStatusResponse`.

```python
class McpServerStatus(TypedDict):
    name: str
    status: McpServerConnectionStatus  # "connected" | "failed" | "needs-auth" | "pending" | "disabled"
    serverInfo: NotRequired[McpServerInfo]
    error: NotRequired[str]
    config: NotRequired[McpServerStatusConfig]
    scope: NotRequired[str]
    tools: NotRequired[list[McpToolInfo]]
```

`config` is a `McpServerStatusConfig`: `McpStdioServerConfig | McpSSEServerConfig | McpHttpServerConfig | McpSdkServerConfigStatus | McpClaudeAIProxyServerConfig`. `McpSdkServerConfigStatus` is the serializable `McpSdkServerConfig` with only `type` (`"sdk"`) and `name` (the in-process `instance` is omitted); `McpClaudeAIProxyServerConfig` has `type` (`"claudeai-proxy"`), `url`, and `id` (output-only, for servers proxied through claude.ai). `serverInfo` is `{"name": str, "version": str}`; each `tools` entry has `name`, `description`, and `annotations` fields.

### `SdkPluginConfig`

```python
class SdkPluginConfig(TypedDict):
    type: Literal["local"]
    path: str
```

`type` must be `"local"` (only local plugins currently supported). `path` is an absolute or relative path to the plugin directory.

### `AssistantMessageError`

```python
AssistantMessageError = Literal[
    "authentication_failed",
    "billing_error",
    "rate_limit",
    "invalid_request",
    "server_error",
    "unknown",
]
```

The CLI process can emit error types this Literal doesn't list, such as `max_output_tokens`. The SDK passes the value through unmodified, so treat strings outside this list the way you treat `unknown`.

### `ServerToolUseBlock` and `ServerToolResultBlock`

Members of the `ContentBlock` union above; the official page gives no separate field definitions.

### `TaskNotificationMessage`

Emitted when a background task completes, fails, or is stopped. Background tasks include `run_in_background` Bash commands, Monitor watches, and background subagents.

```python
@dataclass
class TaskNotificationMessage(SystemMessage):
    task_id: str
    status: TaskNotificationStatus  # "completed" | "failed" | "stopped"
    output_file: str
    summary: str
    uuid: str
    session_id: str
    tool_use_id: str | None = None
    usage: TaskUsage | None = None
```

To show how long a shell command ran, read the milliseconds from the notification's `data` dict: `message.data.get("duration_ms")`. The CLI omits the key for a command it couldn't time, such as one that failed to start. Requires Claude Code v2.1.334 or later.

When the CLI moves a long MCP tool call to the background, the call's real result arrives in this message. On a `"completed"` notification the CLI adds a `resource_links` key (requires Python Agent SDK 0.2.150 or later and Claude Code v2.1.257 or later). The dataclass has no field for it; read `message.data.get("resource_links")` and match the notification to the call with `tool_use_id`.

### `HookCallback`

```python
HookCallback = Callable[[HookInput, str | None, HookContext], Awaitable[HookJSONOutput]]
```

Parameters: `input` (strongly typed hook input, discriminated on `hook_event_name`), `tool_use_id` (optional, for tool-related hooks), `context` (hook context). Returns a `HookJSONOutput`.

### `HookSpecificOutput`

A discriminated union of event-specific `TypedDict` output types. The `hookEventName` field determines which fields are valid.

```python
class PreToolUseHookSpecificOutput(TypedDict):
    hookEventName: Literal["PreToolUse"]
    permissionDecision: NotRequired[Literal["allow", "deny", "ask", "defer"]]
    permissionDecisionReason: NotRequired[str]
    updatedInput: NotRequired[dict[str, Any]]
    additionalContext: NotRequired[str]


class PostToolUseHookSpecificOutput(TypedDict):
    hookEventName: Literal["PostToolUse"]
    additionalContext: NotRequired[str]
    updatedToolOutput: NotRequired[Any]
    updatedMCPToolOutput: NotRequired[Any]  # MCP tools only. Prefer updatedToolOutput, which works for all tools


class PostToolUseFailureHookSpecificOutput(TypedDict):
    hookEventName: Literal["PostToolUseFailure"]
    additionalContext: NotRequired[str]


class UserPromptSubmitHookSpecificOutput(TypedDict):
    hookEventName: Literal["UserPromptSubmit"]
    additionalContext: NotRequired[str]


class NotificationHookSpecificOutput(TypedDict):
    hookEventName: Literal["Notification"]
    additionalContext: NotRequired[str]


class SubagentStartHookSpecificOutput(TypedDict):
    hookEventName: Literal["SubagentStart"]
    additionalContext: NotRequired[str]


class PermissionRequestHookSpecificOutput(TypedDict):
    hookEventName: Literal["PermissionRequest"]
    decision: dict[str, Any]


HookSpecificOutput = (
    PreToolUseHookSpecificOutput
    | PostToolUseHookSpecificOutput
    | PostToolUseFailureHookSpecificOutput
    | UserPromptSubmitHookSpecificOutput
    | NotificationHookSpecificOutput
    | SubagentStartHookSpecificOutput
    | PermissionRequestHookSpecificOutput
)
```

### `SandboxNetworkConfig`

Applies to sandboxed Bash commands when `enabled` is `True` in `SandboxSettings`. Does not restrict the WebFetch tool.

```python
class SandboxNetworkConfig(TypedDict, total=False):
    allowedDomains: list[str]
    deniedDomains: list[str]
    allowManagedDomainsOnly: bool
    allowUnixSockets: list[str]
    allowAllUnixSockets: bool
    allowLocalBinding: bool
    allowMachLookup: list[str]
    httpProxyPort: int
    socksProxyPort: int
```

| Property | Type | Default | Description |
|---|---|---|---|
| `allowedDomains` | `list[str]` | `[]` | Domain names that sandboxed processes can access |
| `deniedDomains` | `list[str]` | `[]` | Domain names that sandboxed processes cannot access. Takes precedence over `allowedDomains` |
| `allowManagedDomainsOnly` | `bool` | `False` | Managed-settings only: when set in managed settings, ignores `allowedDomains` and `WebFetch(domain:...)` allow rules from non-managed sources. Has no effect when set via SDK options |
| `allowUnixSockets` | `list[str]` | `[]` | macOS only: Unix socket paths that processes can access. Ignored on Linux |
| `allowAllUnixSockets` | `bool` | `False` | Allow access to all Unix sockets, and on Linux to VM sockets (`AF_VSOCK`) |
| `allowLocalBinding` | `bool` | `False` | Allow processes to bind to local ports |
| `allowMachLookup` | `list[str]` | `[]` | macOS only: XPC/Mach service names to allow. Supports a trailing wildcard |
| `httpProxyPort` | `int` | `None` | HTTP proxy port for network requests |
| `socksProxyPort` | `int` | `None` | SOCKS proxy port for network requests |

`allowUnixSockets` can grant access to system services outside the sandbox; allowing `/var/run/docker.sock` effectively grants full host access through the Docker API. Only allow sockets that are strictly necessary.

The built-in sandbox proxy enforces the allowlist by requested hostname and does not terminate or inspect TLS, so domain fronting can potentially bypass it; see Secure deployment for a TLS-terminating proxy.

### `SandboxIgnoreViolations`

```python
SandboxIgnoreViolations = dict[str, list[str]]
```

Violations to leave out of the sandbox's violation report. Each key matches part of a command, or `*` for every command; each value lists text to match in a violation line: `{"*": ["/etc/hosts"]}` hides violations that mention `/etc/hosts`. A matching access is still blocked.

## Errors

From `claude_agent_sdk._errors` (exported at the package root):

```python
class ClaudeSDKError(Exception):
    """Base exception for all Claude SDK errors."""

class CLIConnectionError(ClaudeSDKError):
    """Raised when unable to connect to Claude Code."""

class CLINotFoundError(CLIConnectionError):
    """Raised when Claude Code is not found or not installed."""
    def __init__(self, message: str = "Claude Code not found", cli_path: str | None = None): ...

class ProcessError(ClaudeSDKError):
    """Raised when the CLI process fails. Carries exit_code and stderr."""
    def __init__(self, message: str, exit_code: int | None = None, stderr: str | None = None): ...

class ResultError(ProcessError):
    """Raised when the process exits because the run ended with an error result message (0.2.140+)."""
    subtype: str | None  # "error_max_turns", "error_during_execution", ...; "success" when the run ended on a failed request
    errors: list[str]
    result: str | None
    api_error_status: int | None
    terminal_reason: str | None  # "max_turns", "api_error", ...; check after data["stop_reason"], before subtype
    session_id: str | None
    data: dict[str, Any]  # the raw result message payload

class CLIJSONDecodeError(ClaudeSDKError):
    """Raised when unable to decode JSON from CLI output. Carries line and original_error."""
    def __init__(self, line: str, original_error: Exception): ...

class MessageParseError(ClaudeSDKError):
    """Raised when unable to parse a message from CLI output. Carries data."""
    def __init__(self, message: str, data: dict[str, Any] | None = None): ...
```

`ResultError` is raised when the CLI reports an error result message (for example a turn-limit or API error), and subclasses `ProcessError`, so an existing `except ProcessError` handler also catches it; catch `ResultError` first. A bare `ProcessError` means the CLI exited without reporting an error result. Before claude-agent-sdk 0.2.140 an error result raised a plain Exception. To tell failures apart, check `data["stop_reason"]` first, then `terminal_reason`, then `subtype`. A declined response has `stop_reason` `"refusal"`, usually with `subtype` `"success"`; its `terminal_reason` doesn't single it out and can read `"completed"` or `"api_error"`. A failed final request has `subtype` `"success"` with the cause in `terminal_reason` (e.g. `"api_error"`); when a limit you set (`max_turns`, `max_budget_usd`) ends the run, it reports an `error_*` subtype. `errors` is an empty list when the result message reported none.

```python
except ResultError as e:
    if e.data.get("stop_reason") == "refusal":
        print(f"Model declined to respond: {e}")
    elif e.terminal_reason == "api_error":
        print(f"API request failed: {e}")
    else:
        print(f"Query ended with an error result ({e.terminal_reason or e.subtype}): {e}")
```

See `../operations/troubleshooting.md` for the specific `CLINotFoundError` and `CLIConnectionError` messages and fixes documented on the official troubleshooting page.

## Notes

- Source: https://code.claude.com/docs/en/agent-sdk/python (fetched 2026-11-14, claude-agent-sdk 0.2.182). Updated 2026-11-14 against this twin: added `fork_session()`, `SystemPromptCustom`, `RateLimitEvent` / `RateLimitInfo`, `ConversationResetMessage`, `TaskStartedMessage` / `TaskProgressMessage` / `TaskUsage`, `ModelUsage`, hook input types, `HookMatcher.on_failure`, `McpSdkServerConfig` / `McpServerStatusConfig`, `MessageOrigin` fields, and sandbox `failIfUnavailable`. `SandboxIgnoreViolations` is now `dict[str, list[str]]` (previously a `file` / `network` TypedDict). The `get_session_messages_from_store()` function and any `SessionStart` / `Setup` hook-event behaviour of `include_hook_events` are not in this twin and are not covered here.
- Not covered: the Tool Input/Output Types section of the official page (per-tool input/output schemas) and the long hook usage example; only the WebFetch `offset` field is noted below.
- Source: the sections from `ThinkingConfig` through `Errors` were cross-checked against `types.py` / `_errors.py` in anthropics/claude-agent-sdk-python. The `Errors` section is placed after the sections added on 2026-10-16.
- Types added on 2026-10-16 (McpServerStatus, SdkPluginConfig, AssistantMessageError, ServerToolUseBlock, ServerToolResultBlock, TaskNotificationMessage, HookCallback, HookSpecificOutput, SandboxNetworkConfig, SandboxIgnoreViolations) were transcribed from the Markdown twin of https://code.claude.com/docs/en/agent-sdk/python (fetched 2026-10-16). They sit at the end of `## Types`, not next to their related sections. `ClaudeAgentOptions` accepts `session_store` / `session_store_flush`; the `SessionStore` protocol is documented in [Session Storage](../sessions-io/session-storage.md), not on this page.
- `ContextUsageResponse` (returned by `get_context_usage()`) is a `TypedDict` with `categories`, `totalTokens`, `maxTokens`, `rawMaxTokens`, `percentage`, `model`, `isAutoCompactEnabled`, `memoryFiles`, `mcpTools`, `agents`, `gridRows` plus optional `autoCompactThreshold`, `deferredBuiltinTools`, `systemTools`, `systemPromptSections`, `slashCommands`, `skills`, `messageBreakdown`, `apiUsage`. Each `ContextUsageCategory` carries `name`, `tokens`, `color`, and an optional `isDeferred`. `apiUsage` is the latest API response's usage, not a running total.
- The WebFetch tool input has an `offset` field (characters to skip from the start of the page; requires Python Agent SDK 0.2.164 or later). Tool input/output types are not otherwise covered on this page.
- Two-way field-name mismatch: `AgentDefinition` uses camelCase; `ClaudeAgentOptions` uses snake_case. This is intentional (wire-format vs. Python convention) — see the `AgentDefinition` section above.
- Re-checked 2026-12-10 against https://code.claude.com/docs/en/agent-sdk/python and PyPI `claude-agent-sdk` 0.2.190 (GitHub releases v0.2.179-v0.2.190; the repository's `CHANGELOG.md` stops at 0.2.178). Changed since the 2026-11-14 pass: the `autoAllowBashIfSandboxed` default is `False` (v0.2.182+) and `TaskNotificationMessage` carries `duration_ms` in `data` (Claude Code v2.1.334+).
- Re-checked 2026-12-23 against https://code.claude.com/docs/en/agent-sdk/python (Markdown twin) and the PyPI `claude-agent-sdk` 0.2.203 sdist (bundled CLI 2.1.356). The newest entry in the repository's `CHANGELOG.md` is now 0.2.194; the GitHub release bodies of 0.2.191, 0.2.192 and 0.2.196-0.2.203 list no features or fixes, and 0.2.193 and 0.2.195 have no GitHub release.
- Reconciled against that twin on 2026-12-23: `ClaudeAgentOptions.ask_when_auto_mode_cannot_check`; `ToolPermissionContext.auto_mode_unchecked`; and, for the statements in these Notes and the sandbox section about what the page declares, `SandboxSettings` and `set_permission_mode()`. The rest of the page was not re-reconciled; the other items in the entries below come from the release notes and sdists.
- Source: https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.194 , https://raw.githubusercontent.com/anthropics/claude-agent-sdk-python/main/CHANGELOG.md and the sdists from https://pypi.org/project/claude-agent-sdk/0.2.203/ and https://pypi.org/project/claude-agent-sdk/0.2.190/ (fetched 2026-12-23).
- From the 0.2.194 release notes and the 0.2.203 sdist, not on the official page: `ClaudeAgentOptions.wait_for_background_agents: bool = False` makes `ClaudeSDKClient.receive_response()` keep yielding past the first `ResultMessage`, including the later turns' results, until Claude reports that it is idle, so background sub-agents are not lost on `disconnect()`. The wait ends early if another prompt is sent after the answer has arrived. It has no time limit while a background sub-agent or workflow that the SDK saw start is running; other between-turn work ends the wait after `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` (milliseconds, read from `env` then the process environment, 10 minutes by default, `0` for no limit). It does not wait for a background `Bash` command, `query()` ignores it, and it needs Claude Code 2.1.284 or later. It has no effect if `CLAUDE_CODE_BG_TASKS_REPORT_RUNNING=0` or `CLAUDE_CODE_SDK_READS_SESSION_STATE=0` is set; `receive_response()` then stops at the first result.
- 0.2.194 also fixed `anyio.ClosedResourceError` when `disconnect()` is called while a `receive_response()` / `receive_messages()` loop is handling a message (release notes).
- In the 0.2.203 sdist and not in the 0.2.190 sdist (release notes don't mention them; not on the official page): `SandboxSettings` also declares `failIfUnavailable`, `filesystem`, `credentials`, `enableWeakerNetworkIsolation`, `allowAppleEvents` and `ripgrep`; `SandboxNetworkConfig` declares `strictAllowlist` and `tlsTerminate`; new `TypedDict`s `SandboxFilesystemConfig`, `SandboxCredentialsConfig`, `SandboxCredentialFileEntry`, `SandboxCredentialEnvVarEntry`, `SandboxAwsPair`, `SandboxSigv4Config`, `SandboxTlsTerminateConfig` and `SandboxRipgrepConfig`. The sdist docstrings say `enableWeakerNetworkIsolation` (macOS; access to the trustd service) reduces security and `allowAppleEvents` (macOS) lets sandboxed commands launch other applications outside the sandbox. `set_permission_mode()` returns `{"mode": ...}` (`SDKControlSetPermissionModeResponse`) or `None`, so keep the returned mode, not the argument (the official page declares `-> None`); `UserMessage.tool_use_result` is typed `Any` (it can be a dict, a list or a string, so check the type before reading keys).

## Related

- [TypeScript SDK reference](../api-reference/typescript.md)
- [Cost Tracking](../operations/cost-tracking.md)
- [Troubleshooting](../operations/troubleshooting.md)
