---
source: https://docs.grok.com/build/agents-window/sdk/python
---

# Python SDK: MCP Servers, Subagents, Tools, Hooks and Artifacts

Inline MCP servers, subagent definitions, toolset restriction, custom Python tools, file-based hooks, artifacts and resource management.

## Signature / Usage

### MCP servers

```python
from cursor_sdk import (
    Agent,
    AgentOptions,
    HttpMcpServerConfig,
    LocalAgentOptions,
    McpAuth,
    StdioMcpServerConfig,
)

agent = Agent.create(
    AgentOptions(
        model="composer-2.5",
        local=LocalAgentOptions(cwd="."),
        mcp_servers={
            "docs": HttpMcpServerConfig(
                url="https://example.com/mcp",
                auth=McpAuth(client_id="client-id", scopes=["read", "write"]),
            ),
            "filesystem": StdioMcpServerConfig(
                command="npx",
                args=["-y", "@modelcontextprotocol/server-filesystem", "."],
            ),
        },
    )
)
```

```python
from cursor_sdk import (
    Agent,
    AgentOptions,
    CloudAgentOptions,
    CloudRepository,
    HttpMcpServerConfig,
    StdioMcpServerConfig,
)

agent = Agent.create(
    AgentOptions(
        model="composer-2.5",
        cloud=CloudAgentOptions(
            repos=[CloudRepository(url="https://github.com/your-org/your-repo")],
        ),
        mcp_servers={
            "linear": HttpMcpServerConfig(
                url="https://mcp.linear.app/mcp",
                headers={"Authorization": "Bearer linear_pat_xxx"},
            ),
            "github": StdioMcpServerConfig(
                command="npx",
                args=["-y", "@modelcontextprotocol/server-github"],
                env={"GITHUB_TOKEN": "ghp_xxx"},
            ),
        },
    )
)
```

### Subagents

```python
from cursor_sdk import Agent, AgentDefinition, AgentOptions, LocalAgentOptions

agent = Agent.create(
    AgentOptions(
        model="composer-2.5",
        local=LocalAgentOptions(cwd="."),
        agents={
            "code-reviewer": AgentDefinition(
                description="Expert code reviewer for quality and security.",
                prompt="Review code for bugs, security issues, and proven approaches.",
                model="inherit",
            ),
            "test-writer": AgentDefinition(
                description="Writes tests for code changes.",
                prompt="Write comprehensive tests for the given code.",
            ),
        },
    )
)
```

### Restricting the toolset

```python
from cursor_sdk import Agent, AgentOptions, LocalAgentOptions

# Read-only agent: only these tools are offered.
reader = Agent.create(
    AgentOptions(
        model="composer-2.5",
        tools=["read", "grep", "glob", "ls"],
        local=LocalAgentOptions(cwd="."),
    )
)

# Everything except shell access.
no_shell = Agent.create(
    AgentOptions(
        model="composer-2.5",
        disallowed_tools=["shell"],
        local=LocalAgentOptions(cwd="."),
    )
)
```

### Custom tools

```python
from cursor_sdk import Agent, CustomTool, CustomToolContext, LocalAgentOptions

def get_deployment_status(args, context: CustomToolContext):
    service = args["service"]
    return f"Service {service} is healthy."

with Agent.create(
    model="composer-2.5",
    local=LocalAgentOptions(
        cwd=".",
        custom_tools={
            "get_deployment_status": CustomTool(
                description="Look up the current deployment status for a service.",
                input_schema={
                    "type": "object",
                    "properties": {
                        "service": {"type": "string", "description": "Service name"},
                    },
                    "required": ["service"],
                },
                execute=get_deployment_status,
            ),
        },
    ),
) as agent:
    agent.send("Is the checkout service healthy?").wait()
```

### Artifacts

```python
@dataclass(frozen=True)
class SDKArtifact:
    path: str
    size_bytes: int = 0
    updated_at: str = ""
```

```python
from pathlib import Path

artifacts = agent.list_artifacts()

for artifact in artifacts:
    print(artifact.path, artifact.size_bytes)

# Download a single artifact to disk.
content = agent.download_artifact(artifacts[0].path)
Path("review.md").write_bytes(content)
```

### Resource management

```python
from cursor_sdk import Agent, LocalAgentOptions

with Agent.create(model="composer-2.5", local=LocalAgentOptions(cwd=".")) as agent:
    agent.send("Summarize the repository").wait()
```

```python
agent.close()
```

```python
from cursor_sdk import AsyncClient, LocalAgentOptions

async with await AsyncClient.launch_bridge(workspace=".") as client:
    async with await client.agents.create(
        model="composer-2.5",
        local=LocalAgentOptions(cwd="."),
    ) as agent:
        run = await agent.send("Summarize the repository")
        await run.wait()
```

```python
await agent.close()
await client.aclose()
```

## Notes

- Grok Build's MCP, subagents and hooks are distinct from the same-named features in Claude Code (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill). Flat dictionaries (`{"type": "http", "url": ...}` and `{"type": "stdio", "command": ...}`) are also accepted for MCP servers.
- Local agents load MCP servers from up to five sources, first-match-wins: `mcp_servers` on `agent.send()` (fully replaces creation-time servers for that run), `mcp_servers` on `Agent.create()`, plugin servers (`local.setting_sources` includes `"plugins"`), project `.cursor/mcp.json` (`"project"`), user `~/.cursor/mcp.json` (`"user"`). Without `local.setting_sources`, only inline servers load. The SDK can reuse a saved OAuth login from the Grok Build app but cannot open a browser.
- Cloud agents load servers from `mcp_servers` on `send()`, then on `create()`, then your user and team MCP servers from cursor.com/agents (https://cursor.com/agents). Inline servers without `auth` / `headers` reuse previously authorized OAuth tokens for personal API tokens; service account keys cannot fall back to user auth. `local.setting_sources` does not apply to cloud agents. Cloud MCP supports HTTP and stdio transports; HTTP `headers` / `auth` are handled by Grok Build's backend with sensitive fields redacted before the VM; stdio `env` values enter the VM. OAuth for servers configured on cursor.com/agents stays per-user.
- Subagents committed at `.cursor/agents/*.md` (frontmatter `name`, `description`, optional `model`) are also picked up; inline definitions override file-based ones with the same name. Nested: the top-level agent and its direct subagents can launch subagents, but a subagent launched by another subagent can't. Background subagents return their result to the parent as a follow-up turn on the same run (local agents only); `run.messages()` keeps yielding and `run.wait()` returns after them.
- `tools` allowlists built-in tools; `disallowed_tools` removes tools and keeps the rest. Both local-only and not persisted (pass again on resume). Omitting `tools` offers the standard toolset; `tools=[]` offers none (text only). Both accept public names (`"read"`, `"edit"`, `"task"`, `"webSearch"`, ...) and groups `"shell"` and `"mcp"`; unknown names raise `BadRequestError`. Deny wins. Disallowing `"mcp"` also removes custom tools; disallowing `"task"` prevents subagents.
- Custom tools are exposed to local agents via `LocalAgentOptions.custom_tools` without a separate MCP server. `execute` receives the parsed arguments and a `CustomToolContext` (`tool_call_id` when available) and can return a string, a JSON-compatible value, or a mapping with a `content` list. `output_schema` is advertised as the MCP `outputSchema` but results are not validated. Local agents only.
- Hooks are file-based only; no programmatic hook callback. Local: `.cursor/hooks.json` in the repo passed as `local.cwd` or `~/.cursor/hooks.json`. Cloud: commit `.cursor/hooks.json` and scripts to the repo in `cloud.repos`; SDK-created cloud agents load project hooks automatically, and on Enterprise plans also team and enterprise-managed hooks. See Hooks (https://docs.grok.com/build/agents-window/hooks) and Cloud Agents hooks support (https://docs.grok.com/build/agents-window/cloud-agent).
- Artifacts: local SDK agents return an empty list from `list_artifacts()` and raise from `download_artifact()`. Async agents expose `await agent.list_artifacts()` and `await agent.download_artifact(path)`.
- Always close agents; the module-level sync default client is closed automatically at process exit, and long-running processes can call `close_default_client()`.
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-07)

## Related

- [Python SDK](./python-sdk.md)
- [Python SDK: configuration reference](./python-config-reference.md)
- TypeScript SDK: MCP servers and subagents (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
