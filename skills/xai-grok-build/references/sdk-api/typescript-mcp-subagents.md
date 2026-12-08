---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: MCP Servers and Subagents

Configuration sources for MCP servers, subagents and hooks, inline MCP server definitions for local and cloud agents, and inline subagent definitions.

## Signature / Usage

### Local MCP servers

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "auto" },
  local: { cwd: process.cwd() },
  mcpServers: {
    docs: {
      type: "http",
      url: "https://example.com/mcp",
      auth: {
        CLIENT_ID: "client-id",
        scopes: ["read", "write"],
      },
    },
    filesystem: {
      type: "stdio",
      command: "npx",
      args: ["-y", "@modelcontextprotocol/server-filesystem", process.cwd()],
      cwd: process.cwd(),
    },
  },
});
```

### Cloud MCP servers

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  cloud: {
    repos: [{ url: "https://github.com/your-org/your-repo", startingRef: "main" }],
  },
  mcpServers: {
    linear: {
      type: "http",
      url: "https://mcp.linear.app/sse",
      headers: {
        Authorization: `Bearer ${process.env.LINEAR_API_KEY!}`,
      },
    },
    figma: {
      type: "http",
      url: "https://api.figma.com/mcp",
      auth: {
        CLIENT_ID: process.env.FIGMA_CLIENT_ID!,
        CLIENT_SECRET: process.env.FIGMA_CLIENT_SECRET!,
        scopes: ["file_content:read"],
      },
    },
    github: {
      type: "stdio",
      command: "npx",
      args: ["-y", "@modelcontextprotocol/server-github"],
      env: {
        GITHUB_TOKEN: process.env.GITHUB_TOKEN!,
      },
    },
  },
});
```

### McpServerConfig

```typescript
type McpServerConfig =
  // stdio
  | {
      type?: "stdio";
      command: string;
      args?: string[];
      env?: Record<string, string>;
      cwd?: string;       // local only; cloud rejects this field
    }
  // HTTP / SSE
  | {
      type?: "http" | "sse";
      url: string;
      headers?: Record<string, string>;   // passed through; Authorization here works
      auth?: {
        CLIENT_ID: string;
        CLIENT_SECRET?: string;
        scopes?: string[];
      };
    };
```

### Subagents

```typescript
const agent = await Agent.create({
  model: { id: "composer-2.5" },
  apiKey: process.env.CURSOR_API_KEY!,
  local: { cwd: process.cwd() },
  agents: {
    "code-reviewer": {
      description: "Expert code reviewer for quality and security.",
      prompt: "Review code for bugs, security issues, and proven approaches.",
      model: "inherit",
    },
    "test-writer": {
      description: "Writes tests for code changes.",
      prompt: "Write comprehensive tests for the given code.",
    },
  },
});
```

## Options / Props

### Configuration sources at a glance

| Feature | Inline option | Local file (project) | Local file (user) | Cloud / dashboard | Precedence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MCP servers** | `mcpServers` on `Agent.create()` and `agent.send()` | `.cursor/mcp.json` (gated by `local.settingSources` including `"project"`) | `~/.cursor/mcp.json` (gated by `"user"`) | Servers configured at [cursor.com/agents](https://cursor.com/agents) (cloud only) | Send > create > plugins > project > user (local); Send > create > dashboard (cloud) |
| **Subagents** | `agents` on `Agent.create()` | `.cursor/agents/*.md` (frontmatter: `name`, `description`, `model?`) | n/a | Cloud picks up the same project files when the agent runs against the cloned repo | Inline overrides file-based with the same name |
| **Hooks** | None (file-based only) | `.cursor/hooks.json` (+ scripts) | `~/.cursor/hooks.json` | Cloud runs project hooks. On Enterprise plans, also team and enterprise-managed hooks. | File-based; project layered with user / team / enterprise per [Hooks](https://docs.grok.com/build/agents-window/hooks) |
| **Settings sources** | `local.settingSources` selects which on-disk layers to load | `.cursor/` | `~/.cursor/` | n/a | Cloud always loads `project` / `team` / `plugins` and ignores `local.settingSources`. |

### AgentDefinition

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `description` | `string` | required | When to use this subagent. Shown to the parent agent so it knows when to spawn. |
| `prompt` | `string` | required | System prompt for the subagent. |
| `model` | `ModelSelection \| "inherit"` | `"inherit"` | Model override. Pass `"inherit"` to use the parent's selection. |
| `mcpServers` | `Array<string \| Record<string, McpServerConfig>>` | | Accepted for forward compatibility. String references are ignored and inline configs throw a `ConfigurationError`; subagents inherit the parent's MCP servers. |

## Notes

- Grok Build's MCP and subagent features are distinct from MCP / subagents in Claude Code (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill).
- Inline values are good for secrets that should never touch disk. File-based config is good for policy: hooks especially are a project boundary, not a per-run knob.
- Local agents load MCP servers from up to five sources with first-match-wins precedence on conflicting names: (1) `mcpServers` on `agent.send()` (fully replaces creation-time servers for that run, not merged); (2) `mcpServers` on `Agent.create()`; (3) plugin servers if `local.settingSources` includes `"plugins"`; (4) project servers from `.cursor/mcp.json` if it includes `"project"`; (5) user servers from `~/.cursor/mcp.json` if it includes `"user"`. Without `local.settingSources`, only inline servers are loaded.
- If a local MCP server requires OAuth login, the SDK can't prompt you to sign in; it only works if you've already signed in from the Grok Build app, in which case the SDK reuses that saved login.
- Cloud agents load servers from `mcpServers` on `agent.send()`, `mcpServers` on `Agent.create()`, then your user and team MCP servers from cursor.com/agents. If an inline server doesn't include `auth` or `headers` and you've previously authorized that URL on cursor.com/agents, runs authenticated with a personal API token reuse those OAuth tokens automatically; service account API keys cannot fall back to user auth. `local.settingSources` does not apply to cloud agents.
- Use `headers` for static API keys or Bearer tokens (passed through on every request). Use `auth` for OAuth-protected servers: for cloud, Grok Build runs the OAuth flow once server-side and reuses the token across runs. HTTP `headers` and `auth` are handled by Grok Build's backend and sensitive fields are redacted before the VM sees them. Stdio `env` values are passed into the VM because the server runs there; treat them like any runtime secret. OAuth for MCP servers configured on cursor.com/agents stays per-user, even for team-level servers.
- See MCP (https://docs.grok.com/build/agents-window/mcp) for the full config format and Cloud Agent capabilities (https://docs.grok.com/build/agents-window/cloud-agent/capabilities) for cloud-specific behavior.
- Subagents committed to the repo at `.cursor/agents/*.md` (with `name`, `description`, and optional `model` frontmatter) are also picked up. Inline definitions override file-based ones with the same name.
- Nested subagents: the top-level agent and its direct subagents can launch subagents, but a subagent launched by another subagent can't launch further ones. Each level reaches the same set of named subagents and custom tools.
- Background subagents: the subagent's result returns to the parent as a follow-up turn on the same run; `run.stream()` keeps yielding events through those turns and `run.wait()` resolves after them with the last turn's text as `result`. Local agents only.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- [Tools: restricting and custom](./typescript-tools.md)
- [Sandbox, auto-review and hooks](./typescript-safety.md)
- [Configuration reference](./typescript-config-reference.md)
