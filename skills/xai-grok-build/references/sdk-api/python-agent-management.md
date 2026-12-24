---
source: https://docs.grok.com/build/agents-window/sdk/python
---

# Python SDK: Resuming, Listing, Usage and the Cursor Namespace

Reattach to agents, list and fetch agents and runs, manage cloud agent lifecycle, read billed usage, and use account-level reads (`Cursor.me()`, `Cursor.models.list()`, `Cursor.repositories.list()`).

## Signature / Usage

```python
Agent.resume(
    agent_id: str,
    options: AgentOptions | Mapping[str, Any] | None = None,
    *,
    client: CursorClient | None = None,
) -> Agent
```

```python
agent = Agent.resume("bc-abc123")
run = agent.send("Also update the changelog")
run.wait()
```

```python
agent = await client.agents.resume("bc-abc123")
run = await agent.send("Also update the changelog")
await run.wait()
```

### Local persistence

```python
from cursor_sdk import CursorClient

with CursorClient.launch_bridge(workspace="/path/to/repo") as client:
    agents = client.agents.list(runtime="local", cwd="/path/to/repo")
    info = client.agents.get(agents.items[0].agent_id, cwd="/path/to/repo")
```

### Inspecting agents and runs

```python
from cursor_sdk import CursorClient

with CursorClient.launch_bridge(workspace=".") as client:
    agents = client.agents.list(runtime="local", cwd=".")

    for agent_info in agents.auto_paging_iter():
        print(agent_info.agent_id)

    info = client.agents.get(agents.items[0].agent_id)
    runs = client.agents.list_runs(info.agent_id)
    run = client.agents.get_run(runs.items[0].id)
```

```python
agents = await client.agents.list(runtime="local", cwd=".")

async for agent_info in agents.auto_paging_iter():
    print(agent_info.agent_id)

info = await client.agents.get(agents.items[0].agent_id)
runs = await client.agents.list_runs(info.agent_id)
run = await client.agents.get_run(runs.items[0].id)
```

```python
@dataclass(frozen=True)
class AgentMessage:
    type: str
    uuid: str
    agent_id: str
    message: Any = None
```

### SDKAgentInfo

Adapted (not in the official docs): `metadata` defaults to `field(default_factory=dict)` instead of `{}`, which `dataclass` rejects as a mutable default.

```python
@dataclass(frozen=True)
class SDKAgentInfo:
    agent_id: str
    name: str
    summary: str
    last_modified: str | None = None
    status: str | None = None  # "running" | "finished" | "error"
    created_at: str | None = None
    archived: bool = False
    runtime: Literal["local", "cloud"] | None = None
    cwd: str = ""
    env: CloudEnvironment | None = None
    repos: Sequence[str] = ()
    metadata: Mapping[str, str] = field(default_factory=dict)  # from CloudAgentOptions.metadata; empty for local agents
```

### Cloud Agent lifecycle

```python
# By ID, no agent handle required:
Agent.archive(agent_id)
Agent.unarchive(agent_id)
Agent.delete(agent_id)

# Through an explicit client:
client.agents.archive(agent_id)
client.agents.unarchive(agent_id)
client.agents.delete(agent_id)

# On an existing agent handle:
agent.archive()
agent.unarchive()
agent.delete()
```

### agent.get_usage()

```python
usage = agent.get_usage()

print(f"tokens: {usage.usage.total_tokens}")
if usage.cost is not None:
    print(f"charged: ${usage.cost.charged_cents / 100:.2f}")
for run in usage.runs:
    print(run.run_id, run.usage.total_tokens)
```

```python
@dataclass(frozen=True)
class AgentUsage:
    usage: TokenUsage              # total for the agent
    runs: Sequence[RunUsage] = ()
    cost: UsageCost | None = None  # total for the agent

@dataclass(frozen=True)
class RunUsage:
    run_id: str
    usage: TokenUsage
    cost: UsageCost | None = None

@dataclass(frozen=True)
class UsageCost:
    raw_cost_cents: float  # undiscounted model token cost; 0 for request-priced usage
    charged_cents: float   # amount charged, discounts and the Cursor Token Fee included
```

### The Cursor namespace

```python
from cursor_sdk import Cursor

me = Cursor.me()
models = Cursor.models.list()
repositories = Cursor.repositories.list()
```

```python
me = client.me()
models = client.models.list()
repositories = client.repositories.list()
```

```python
from cursor_sdk import AsyncCursor

me = await AsyncCursor.me(client=client)
models = await AsyncCursor.models.list(client=client)
repositories = await AsyncCursor.repositories.list(client=client)
```

```python
models = Cursor.models.list()
composer = next((model for model in models if model.id == "composer-2.5"), None)

print(composer.parameters if composer else [])
# [
#   ModelParameterDefinition(
#       id="fast",
#       display_name="Fast",
#       values=(
#           ModelParameterDefinitionValue(value="false"),
#           ModelParameterDefinitionValue(value="true", display_name="Fast"),
#       ),
#   ),
# ]
```

## Notes

- Runtime is auto-detected from the ID prefix (`bc-` is cloud, anything else is local). `agent.model` is `None` on resume unless you pass `model` again. Inline MCP servers are not persisted across resume; pass them again or use file-based MCP config (`.cursor/mcp.json` plus `local.setting_sources`).
- Local agents persist conversation state and run metadata through the bridge under a per-workspace state root on disk. Cloud agents persist server-side. Local persistence is workspace-scoped: give the bridge the same workspace as the agent and pass `cwd` to the local list and get calls.
- `agent.list_messages()` reads message history; `Agent.messages.list(agent_id)` is a convenience when you only have an ID. `Agent.get_run(run_id)` / `client.agents.get_run(run_id)` fetch a run without an agent handle; cancel with `Agent.cancel_run(run_id, agent_id=...)` or `client.agents.cancel_run(run_id, agent_id=...)`. `AgentMessage` is distinct from a streamed `SDKMessage`.
- List endpoints return `ListResult[T]` (`.items`, `.next_cursor`, iterate the page, or `.auto_paging_iter()`); async endpoints return `AsyncListResult[T]`.
- `client.agents.list(runtime="cloud")` hides archived agents by default; pass `include_archived=True`. Filter by `pr_url` to find the agent that opened a PR. `archive` soft-deletes (transcript stays readable), `unarchive` restores, `delete` is permanent and later reads return `NotFoundError`. Async lifecycle methods use the same names and are awaitable.
- `get_usage`: cloud returns a per-run breakdown, local a per-turn breakdown; `run_id` restricts to one entry. Local-agent usage is enabled per account; until then `get_usage()` returns `403 feature_unavailable`, raised as `InternalServerError` with `feature_unavailable` in the message. For a cloud agent without `run_id`, `usage` and `cost` also count Task subagents and side chats. With `run_id`, `usage`, `cost`, and the run's entry also count subagent and side chat usage from when the run started until the agent's next run started. `cost` is `None` until it settles; `charged_cents` is `0.0` for plan-included, BYOK, and credit-grant usage. In `get_usage()` results `total_tokens` is `input_tokens + output_tokens + cache_read_tokens + cache_write_tokens`. `AgentUsage`, `RunUsage`, and `UsageCost` are exported from `cursor_sdk`.
- `Cursor.*` sync methods take optional `api_key`, otherwise `CURSOR_API_KEY`. `Cursor.me()` returns an `SDKUser` with `api_key_name`, `created_at`, and optional `user_id`, `user_email`, `user_first_name`, `user_last_name`.
- The model catalog is account- and team-specific; preset `variants` already contain valid `params`. `Cursor.repositories.list()` returns SCM repositories (GitHub, GitLab, Bitbucket, Azure DevOps, depending on what's connected) available for cloud agents; use them to populate `CloudAgentOptions.repos`.
- Adapted from the official docs: the source `SDKAgentInfo` declares `metadata: Mapping[str, str] = {}`; `dataclasses` raises `ValueError: mutable default <class 'dict'> for field metadata is not allowed: use default_factory` at class definition (also with `frozen=True`), so the listing uses `field(default_factory=dict)` (from `dataclasses`).
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-24)

## Related

- [Python SDK](./python-sdk.md)
- [Python SDK: Grok Build Router](./python-router.md)
- [Python SDK: runs](./python-runs.md)
