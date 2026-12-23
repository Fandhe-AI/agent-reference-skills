---
source: https://docs.grok.com/build/agents-window/sdk/python
---

# Python SDK: Installation, Agents and Clients

The `cursor-sdk` package lets you call Grok Build's agent from Python with sync and async clients, typed dataclasses, and ordinary iteration for streams and pages.

## Signature / Usage

```bash
pip install cursor-sdk
```

```bash
export CURSOR_API_KEY="your-key"
```

### Quick start

```python
import os

from cursor_sdk import Agent, LocalAgentOptions

with Agent.create(
    model="composer-2.5",
    api_key="crsr_key",
    local=LocalAgentOptions(cwd=os.getcwd()),
) as agent:
    print(agent.send("Summarize what this repository does").text())
```

### Cloud quick start

```python
from cursor_sdk import Agent, CloudAgentOptions, CloudRepository

with Agent.create(
    model="composer-2.5",
    api_key="crsr_key",
    cloud=CloudAgentOptions(
        repos=[CloudRepository(url="https://github.com/your-org/your-repo", starting_ref="main")],
        auto_create_pr=True,
    ),
) as agent:
    print(agent.send("Add structured logging to the auth middleware").text())
```

### Async usage

```python
import asyncio
import os

from cursor_sdk import AsyncClient, LocalAgentOptions

async def main():
    async with await AsyncClient.launch_bridge(workspace=os.getcwd()) as client:
        async with await client.agents.create(
            model="composer-2.5",
            api_key="crsr_key",
            local=LocalAgentOptions(cwd=os.getcwd()),
        ) as agent:
            run = await agent.send("Summarize what this repository does")
            print(await run.text())

asyncio.run(main())
```

### Creating agents

```python
from cursor_sdk import Agent, CloudAgentOptions, CloudRepository, LocalAgentOptions

agent = Agent.create(
    model="composer-2.5",
    local=LocalAgentOptions(cwd="."),
)

cloud_agent = Agent.create(
    model="composer-2.5",
    cloud=CloudAgentOptions(
        repos=[CloudRepository(url="https://github.com/your-org/your-repo", starting_ref="main")],
        auto_create_pr=True,
    ),
)
```

```python
from cursor_sdk import Agent, CloudAgentOptions

with Agent.create(cloud=CloudAgentOptions(repos=[])) as agent:
    run = agent.send("Research the top 3 Python testing frameworks and summarize.")
    print(run.wait().result)
```

```python
import os

agent = Agent.create(
    model="composer-2.5",
    cloud=CloudAgentOptions(
        repos=[CloudRepository(url="https://github.com/your-org/your-repo")],
        env_vars={
            "STAGING_API_TOKEN": os.environ["STAGING_API_TOKEN"],
        },
    ),
)
```

```python
from cursor_sdk import Agent, CloudAgentOptions, CloudRepository

with Agent.create(
    model="composer-2.5",
    cloud=CloudAgentOptions(
        repos=[CloudRepository(url="https://github.com/your-org/your-repo")],
        metadata={
            "end_user_id": "user-123",
            "ticket_id": "ENG-456",
        },
    ),
) as agent:
    print(agent.agent_id)
```

```python
from cursor_sdk import Agent, LocalAgentOptions, ModelParameterValue, ModelSelection

agent = Agent.create(
    model=ModelSelection(
        id="composer-2.5",
        params=[ModelParameterValue(id="fast", value="true")],
    ),
    local=LocalAgentOptions(cwd="."),
)
```

```python
from cursor_sdk import Agent

with Agent.create(
    {
        "api_key": "crsr_key",
        "model": {"id": "composer-2.5"},
        "local": {"cwd": "."},
    }
) as agent:
    ...
```

### Agent

```python
class Agent:
    agent_id: str
    model: ModelSelection | None
    client: CursorClient

    def send(
        self,
        message: str | Mapping[str, Any] | UserMessage,
        options: SendOptions | Mapping[str, Any] | None = None,
        *,
        idempotency_key: str | None = None,
    ) -> Run: ...

    def reload(self) -> None: ...
    def close(self) -> None: ...

    def list_messages(
        self, options: Mapping[str, Any] | None = None
    ) -> list[AgentMessage]: ...
    def list_artifacts(self) -> list[SDKArtifact]: ...
    def download_artifact(self, path: str) -> bytes: ...
    def get_usage(self, *, run_id: str | None = None) -> AgentUsage: ...

    def archive(self, options: Mapping[str, Any] | None = None) -> None: ...
    def unarchive(self, options: Mapping[str, Any] | None = None) -> None: ...
    def delete(self, options: Mapping[str, Any] | None = None) -> None: ...
```

```python
from cursor_sdk import close_default_client

close_default_client()
```

### Agent.prompt()

```python
Agent.prompt(
    message: str | Mapping[str, Any] | UserMessage,
    options: AgentOptions | Mapping[str, Any] | None = None,
    *,
    client: CursorClient | None = None,
) -> RunResult
```

```python
from cursor_sdk import Agent, AgentOptions, LocalAgentOptions

result = Agent.prompt(
    "What does the auth middleware do?",
    AgentOptions(model="composer-2.5", local=LocalAgentOptions(cwd=".")),
)
print(result.result)
```

```python
from cursor_sdk import AgentOptions, AsyncAgent, LocalAgentOptions

result = await AsyncAgent.prompt(
    "What does the auth middleware do?",
    AgentOptions(model="composer-2.5", local=LocalAgentOptions(cwd=".")),
    client=client,
)
```

### CursorClient

```python
from cursor_sdk import CursorClient, LocalAgentOptions

with CursorClient.launch_bridge(workspace=".") as client:
    with client.agents.create(
        model="composer-2.5",
        api_key="crsr_key",
        local=LocalAgentOptions(cwd="."),
    ) as agent:
        print(agent.send("Summarize what this repository does").text())
```

```python
from cursor_sdk import CursorClient

with CursorClient.connect("http://127.0.0.1:43210", auth_token=bridge_token) as client:
    print(client.ping(), client.get_version()["bridgeVersion"])
```

```python
from cursor_sdk import CursorClient, DefaultHttpxClient

with CursorClient.launch_bridge(
    workspace=".",
    http_client=DefaultHttpxClient(proxy="http://proxy.example.com"),
) as client:
    ...
```

```python
short = client.with_options(timeout=5.0, max_retries=2)
agent = short.agents.create(model="composer-2.5", local=LocalAgentOptions(cwd="."))
```

## Options / Props

### Runtimes

| Runtime | What it does | When to use |
| :--- | :--- | :--- |
| **Local** | Runs the agent against local files on disk. | Dev scripts and CI checks against a working tree. |
| **Cloud (Grok Build-hosted)** | Runs in an isolated VM with your repo cloned in. Grok Build runs the VMs. | When the caller doesn't have the repo, you want many agents in parallel, or runs need to survive the caller disconnecting. |

### Core concepts

| Concept | Description |
| :--- | :--- |
| **Agent** | Durable handle that holds conversation state, workspace config, model selection, and settings. Survives across multiple prompts. |
| **Run** | One prompt submission. Owns its own stream, status, result, conversation, and cancellation. |
| **SDKMessage** | Typed stream message yielded during a run. Same shape across local and cloud runtimes. |
| **CursorClient** | Explicit client for lifecycle control, custom HTTP options, or multiple workspaces in one process. `Client` is an alias. |
| **AsyncClient** | Async-mirror client. Required for all async operations. |

### Sync vs async classes

| Sync | Async |
| :--- | :--- |
| `CursorClient` / `Client` | `AsyncClient` / `AsyncCursorClient` |
| `Agent` | `AsyncAgent` |
| `Run` | `AsyncRun` |
| `Cursor` | `AsyncCursor` |
| `ListResult` | `AsyncListResult` |
| `DefaultHttpxClient` | `DefaultAsyncHttpxClient` |

### Agent members

| Member | Description |
| :--- | :--- |
| `agent_id` | Stable agent identifier. `agent-<uuid>` for local, `bc-<uuid>` for cloud. |
| `model` | Current typed model selection. Updates after a successful send with a model override. |
| `send` | Start a new run with the given prompt. Returns a `Run` handle. |
| `reload` | Re-read filesystem config (hooks, project MCP, subagents) without disposing. |
| `close` | Close the agent and release resources. On a local agent, also stops the [background commands](./background-commands.md) its runs started, which otherwise keep running after each run ends. |
| `list_messages` | List message history for the agent. |
| `list_artifacts` | List files produced by the agent (cloud only; local returns empty). |
| `download_artifact` | Download a file by path (cloud only; local raises). |
| `get_usage` | Fetch billed token usage and dollar cost for the agent. Local agents need usage access enabled per account. |
| `archive` / `unarchive` / `delete` | Manage cloud agent lifecycle. |

### Client resources

| Resource | Sync method examples | Async method examples |
| :--- | :--- | :--- |
| `agents` | `client.agents.create(...)`, `client.agents.list(...)`, `client.agents.get(...)` | `await client.agents.create(...)`, `await client.agents.list(...)` |
| `models` | `client.models.list()` | `await client.models.list()` |
| `repositories` | `client.repositories.list()` | `await client.repositories.list()` |

## Notes

- Requires Python 3.10 or later. Set `CURSOR_API_KEY` or pass `api_key`. User API keys and service account API keys work for both runtimes; Team Admin API keys are not yet supported.
- The package, its modules and its environment variables keep their published names (`cursor-sdk`, `cursor_sdk`, `CursorClient`, `CURSOR_API_KEY`, `.cursor/`). SDK runs follow the same pricing, request pools, and Privacy Mode rules as the IDE and Cloud Agents; spend shows up under the SDK tag.
- Cloud agents started by the SDK are filtered out of the default agent list. To view them in Grok Build Web or the Agents Window, click **Filter > Source > SDK**.
- `agent.agent_id` is populated immediately (`agent-<uuid>` local, `bc-<uuid>` cloud). `agent.model` is a typed `ModelSelection`.
- No-repo cloud agents: pass `cloud` with an empty `repos` list, or omit `repos`; omitting `cloud` selects local. They must be enabled for your account or team and repository-scoped API keys can't create them.
- `env_vars` values are encrypted at rest, injected into the cloud agent's shell, and deleted with the agent. They can't be used with a caller-supplied `agent_id`, and names can't start with `CURSOR_`. For single-run values pass them on `agent.send()`.
- Agent metadata: up to 50 key-value pairs; keys non-empty and at most 255 characters; values strings of at most 4096 bytes; empty string values are allowed and an empty mapping is treated as no metadata. If metadata isn't enabled for the account, creating an agent with a non-empty map returns `403 feature_unavailable`. These tags are not the in-VM agent metadata API.
- Typed dataclasses are preferred; plain dictionaries are accepted for short scripts (snake-case keys are normalized).
- There is no global async default client. Instantiate `AsyncClient` explicitly, or use `AsyncClient.launch_bridge(...)` as an async context manager. Do not mix sync and async clients in the same code path. Direct `AsyncAgent` class methods require `client=`. `AsyncAgent`, `AsyncClient`, `AsyncRun`, and `AsyncCursor` are exported from both `cursor_sdk` and `cursor_sdk.asyncio`.
- Without `client=`, the sync `Agent.*` / `Cursor.*` helpers start or reuse a module-level default client, closed automatically at process exit.
- If your platform already runs `cursor-sdk-bridge`, attach with `CursorClient.connect(base_url, auth_token)`; `client.ping()` and `client.get_version()` report health and version. `AsyncClient.connect(...)` mirrors the sync form. `DefaultHttpxClient` and `DefaultAsyncHttpxClient` keep the SDK's default timeout and redirect behavior; plain `httpx` clients use httpx defaults. `with_options(...)` returns a shallow copy: use `timeout` for all requests, or `unary_timeout` and `stream_timeout` separately; `max_retries` controls client retries.
- Top-level methods such as `client.create_agent(...)` and `client.list_agents(...)` remain available, but resource namespaces are preferred.
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-24)

## Related

- [Overview](./overview.md)
- [Python SDK: runs and streaming](./python-runs.md)
- [Python SDK: Grok Build Router](./python-router.md)
- [Python SDK: managing agents](./python-agent-management.md)
- [SDK Bridge](./sdk-bridge.md)
