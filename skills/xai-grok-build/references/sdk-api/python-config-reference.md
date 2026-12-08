---
source: https://docs.grok.com/build/agents-window/sdk/python
---

# Python SDK: Configuration Reference

Option tables and dataclasses for `AgentOptions`, `LocalAgentOptions`, `CloudAgentOptions`, `AgentDefinition`, `CustomTool`, `ModelSelection`, `McpServerConfig`, `UserMessage`, `SDKImage`, `SettingSource` and `ListResult`.

## Signature / Usage

```python
@dataclass
class CustomTool:
    execute: Callable[[Mapping[str, Any], CustomToolContext], Any]
    description: str | None = None
    input_schema: Mapping[str, Any] | None = None
    output_schema: Mapping[str, Any] | None = None

class CustomToolContext:
    tool_call_id: str | None = None
```

```python
@dataclass(frozen=True)
class ModelSelection:
    id: str
    params: Sequence[ModelParameterValue] = ()

@dataclass(frozen=True)
class ModelParameterValue:
    id: str
    value: str
```

```python
from cursor_sdk.types import McpServerConfig

@dataclass(frozen=True)
class HttpMcpServerConfig:
    url: str
    type: Literal["http", "sse"] | str = "http"
    headers: Mapping[str, str] | None = None
    auth: McpAuth | Mapping[str, Any] | None = None

@dataclass(frozen=True)
class SseMcpServerConfig(HttpMcpServerConfig):
    type: Literal["sse"] = "sse"

@dataclass(frozen=True)
class StdioMcpServerConfig:
    command: str
    args: Sequence[str] | None = None
    env: Mapping[str, str] | None = None
    cwd: str | os.PathLike | None = None  # local only; cloud rejects this field

@dataclass(frozen=True)
class McpAuth:
    client_id: str
    client_secret: str | None = None
    scopes: Sequence[str] = ()
```

```python
@dataclass(frozen=True)
class UserMessage:
    text: str
    images: Sequence[SDKImage | Mapping[str, Any]] | None = None
```

```python
@dataclass(frozen=True)
class SDKImage:
    url: str | None = None
    data: str | None = None
    mime_type: str | None = None
    dimension: SDKImageDimension | Mapping[str, Any] | None = None

    @classmethod
    def from_url(cls, url: str, dimension=None) -> SDKImage: ...

    @classmethod
    def from_data(cls, data: bytes | str, mime_type: str, dimension=None) -> SDKImage: ...

    @classmethod
    def url_image(cls, url: str, dimension=None) -> SDKImage: ...

    @classmethod
    def data_image(cls, data: str, mime_type: str, dimension=None) -> SDKImage: ...

    @classmethod
    def from_file(cls, path, *, mime_type=None, dimension=None) -> SDKImage: ...
```

```python
from cursor_sdk.types import SettingSource
```

```python
@dataclass(frozen=True)
class ListResult(Generic[T]):
    items: list[T]
    next_cursor: str = ""

    def to_dict(self) -> dict[str, Any]: ...
    def has_next_page(self) -> bool: ...
    def next_page_info(self) -> dict[str, str]: ...
    def get_next_page(self) -> ListResult[T]: ...
    def auto_paging_iter(self) -> Iterator[T]: ...
```

## Options / Props

### AgentOptions

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `model` | `str \| ModelSelection \| Mapping[str, Any]` | Required for local; cloud falls back to the server-resolved default | Model to use. See `ModelSelection`. |
| `api_key` | `str` | `CURSOR_API_KEY` env | User API key or service account key. Team Admin keys are not yet supported. |
| `name` | `str` | Auto-generated | Human-readable agent name surfaced in `client.agents.list()` / `client.agents.get()`. |
| `local` | `LocalAgentOptions \| Mapping[str, Any]` | `None` | Local agent config. Pass to create a local agent. |
| `cloud` | `CloudAgentOptions \| Mapping[str, Any]` | `None` | Cloud agent config. Pass to create a cloud agent. |
| `mcp_servers` | `Mapping[str, McpServerConfig]` | `None` | Inline MCP server definitions. |
| `agents` | `Mapping[str, AgentDefinition \| Mapping[str, Any]]` | `None` | Subagent definitions. |
| `tools` | `Sequence[str]` | Default toolset | Only the listed built-in tools are offered to the model. `[]` means no built-in tools; the model can only respond with text. Local agents only. |
| `disallowed_tools` | `Sequence[str]` | `None` | Removes the listed built-in tools; everything else stays available. Deny wins when combined with `tools`. Local agents only. |
| `agent_id` | `str` | Auto-generated | Durable agent ID. Pass to keep a stable ID across invocations. |
| `idempotency_key` | `str` | Auto-generated for cloud | Optional client-generated idempotency key. Cloud only. |
| `mode` | `"agent" \| "plan"` | `None` | Initial conversation mode for the agent's first run. When omitted, the server starts in agent mode. See Conversation mode. |

### LocalAgentOptions

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `cwd` | `str \| os.PathLike` | `None` | Primary working directory. Multi-entry lists are rejected; use `dirs` for multi-root. |
| `dirs` | `Sequence[str \| os.PathLike]` | `None` | Additional workspace folders for multi-root setups. Merged with `cwd` so rules, skills, and workspace context load from every path. |
| `setting_sources` | `Sequence[SettingSource]` | `None` | Ambient settings layers: `"project"`, `"user"`, `"team"`, `"mdm"`, `"plugins"`, or `"all"`. |
| `sandbox_options` | `SandboxOptions \| Mapping[str, Any]` | `None` | Local sandbox options. |
| `store` | `LocalAgentStoreConfig \| Mapping[str, Any]` | `None` | Local store config passed to the bridge. |
| `auto_review` | `bool` | `None` | Route local tool calls through Auto-review when the connected backend supports it. |
| `custom_tools` | `Mapping[str, CustomTool \| Mapping[str, Any]]` | `None` | Custom tools exposed to local agents. |

### CloudAgentOptions

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `env` | `CloudEnvironment \| Mapping[str, Any]` | `None` | Execution environment. When omitted, the server uses Grok Build-hosted cloud VMs. `pool` and `machine` target self-hosted workers you run. |
| `repos` | `Sequence[CloudRepository \| Mapping[str, Any]]` | `None` | Repositories to clone into the VM. Omit or pass `[]` for a no-repo agent with an empty workspace. Pass `pr_url` on a repo to attach the agent to an existing PR. |
| `work_on_current_branch` | `bool` | `None` | Push commits to the existing branch instead of a new one. The server treats an omitted value as `False`. |
| `auto_create_pr` | `bool` | `None` | Open a PR when the run finishes. The server treats an omitted value as `False`. |
| `open_as_cursor_github_app` | `bool` | `True` for service-account keys, `False` for user keys | Open PRs as the Cursor GitHub App instead of the API key's owner. The resolved value is echoed on create, get, and list. |
| `skip_reviewer_request` | `bool` | `None` | Skip requesting the calling user as a reviewer on the PR. The server treats an omitted value as `False`. |
| `env_vars` | `Mapping[str, str]` | `None` | Session-scoped environment variables for cloud agents. |
| `metadata` | `Mapping[str, str]` | `None` | Caller-owned string tags persisted on the cloud agent. See Agent metadata. |

### AgentDefinition

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `description` | `str` | required | When to use this subagent. Shown to the parent agent so it knows when to spawn. |
| `prompt` | `str` | required | System prompt for the subagent. |
| `model` | `str \| ModelSelection \| Mapping[str, Any] \| "inherit"` | `None` | Model override. `None` and `"inherit"` both use the parent's selection. |
| `mcp_servers` | `Sequence[str \| AgentDefinitionMcpServer \| Mapping[str, Any]]` | `None` | MCP servers available to this subagent. Names reference servers from the parent's `mcp_servers`. |

### SettingSource values

| Value | Source |
| :--- | :--- |
| `"project"` | `.cursor/` in the workspace |
| `"user"` | `~/.cursor/` |
| `"team"` | Team settings synced from the dashboard |
| `"mdm"` | MDM-managed enterprise settings |
| `"plugins"` | Plugin-provided settings |
| `"all"` | Shorthand for all of the above |

## Notes

- The Python SDK accepts helper dataclasses and raw dictionaries; dataclasses use `snake_case` fields and are preferred.
- `ModelSelection.id` is the model identifier (for example, `"composer-2.5"` or `"auto-smart"`); `params` carries per-model parameters such as reasoning effort or Router's `optimize_for`. Use `Cursor.models.list()` to discover valid values.
- For HTTP MCP servers running in the cloud, `headers` and `auth` are handled by Grok Build's backend and sensitive fields are redacted before the VM sees them; for stdio servers in the cloud, `env` values are passed into the VM.
- `UserMessage` is the structured form of `agent.send()`'s message argument. For `SDKImage` pass either a remote `url` or base64 `data` with a `mime_type`; `from_data()` accepts bytes or a base64 string; `from_file()` reads and base64-encodes a file.
- `SettingSource` controls which on-disk settings layers a local agent loads; cloud agents always load `project`, `team`, and `plugins` and ignore it.
- `ListResult` is returned by `client.agents.list()`, `client.agents.list_runs()`, and `Agent.list()`; `next_cursor` is empty when there are no more pages. Async list endpoints return `AsyncListResult[T]`.
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-07)

## Related

- [Python SDK](./python-sdk.md)
- [Python SDK: MCP servers, subagents, tools](./python-extensions.md)
- [TypeScript SDK: configuration reference](./typescript-config-reference.md)
