---
source: https://geminicli.com/docs/core/subagents
---

# Subagents

Subagents are specialized agents that operate within your main Gemini CLI session to handle specific, complex tasks without cluttering the main agent's context or toolset.

## Signature / Usage

Subagents are exposed to the main agent as a tool of the same name. When the main agent calls the tool, it delegates the task to the subagent, which reports back with its findings. Each subagent has its own system prompt and persona, can have a restricted or specialized set of tools, and runs in an independent context window.

### Forcing a subagent (@ syntax)

Use the `@` symbol followed by the subagent's name at the beginning of your prompt to bypass the main agent's decision-making and go straight to a specialist. The CLI injects a system note that nudges the primary model to use that specific subagent tool immediately.

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
@codebase_investigator Map out the relationship between the AgentRegistry and the LocalAgentExecutor.
```

### Built-in subagents

- **`codebase_investigator`:** Analyze the codebase, reverse engineer, and understand complex dependencies. Enabled by default. Override its settings in `settings.json` under `agents.overrides`, for example forcing a specific model and increasing turns:

  ```json
  {
    "agents": {
      "overrides": {
        "codebase_investigator": {
          "modelConfig": { "model": "gemini-3-flash-preview" },
          "runConfig": { "maxTurns": 50 }
        }
      }
    }
  }
  ```

- **`cli_help`:** Get expert knowledge about Gemini CLI itself, its commands, configuration, and documentation (for example, "How do I configure a proxy?", "What does the `/rewind` command do?"). Enabled by default.
- **`generalist`:** A general, all-purpose subagent that uses the inherited tool access and configurations from the main agent. Useful for executing broad, resource-heavy subtasks in an isolated conversation, returning only the final result. Ideal for multi-file modifications, high-volume execution (commands or tests with extensive output), and action-oriented research. Invoke it explicitly using `@generalist`. Enabled by default.
- **`browser_agent`:** Automates web browser tasks using the accessibility tree. Disabled by default; see the browser agent page.

### Creating custom subagents

Custom agents are defined as Markdown files (`.md`) with YAML frontmatter, placed in:

1. **Project-level:** `.gemini/agents/*.md` (shared with your team)
2. **User-level:** `~/.gemini/agents/*.md` (personal agents)

The file must start with YAML frontmatter enclosed in triple-dashes `---`. The body of the markdown file becomes the agent's System Prompt.

Example: `.gemini/agents/security-auditor.md`

```markdown
---
name: security-auditor
description: Specialized in finding security vulnerabilities in code.
kind: local
tools:
  - read_file
  - grep_search
model: gemini-3-flash-preview
temperature: 0.2
max_turns: 10
---

You are a ruthless Security Auditor. Your job is to analyze code for potential
vulnerabilities.

Focus on:

1.  SQL Injection
2.  XSS (Cross-Site Scripting)
3.  Hardcoded credentials
4.  Unsafe file operations

When you find a vulnerability, explain it clearly and suggest a fix. Do not fix
it yourself; just report it.
```

### Subagent tool isolation

Tool isolation moves Gemini CLI away from a single global tool registry. You can specify tool access with a `tools` list, define inline MCP servers in the subagent's frontmatter, maintain state isolation, and apply subagent-specific policies. Add an `mcpServers` object to define inline MCP servers that are unique to the agent:

Adapted (not in the official docs): the required `description` field (see Agent definition frontmatter below) is added so the definition can be used as an agent file as written.

```yaml
---
name: my-isolated-agent
description: Searches and reads project files with an isolated MCP server.
tools:
  - grep_search
  - read_file
mcpServers:
  my-custom-server:
    command: 'node'
    args: ['path/to/server.js']
---
```

To restrict a policy rule to a specific subagent, add the `subagent` property to the `[[rule]]` block in your `policy.toml` file:

Adapted (not in the official docs): the table is renamed from `[[rules]]` to `[[rule]]` and `action = "allow"` to `decision = "allow"`, the `name` and `description` keys (not policy rule fields) are removed, and the required `priority = 100` is added.

```toml
[[rule]]
subagent = "pr-creator"
decision = "allow"
toolName = "run_shell_command"
commandPrefix = "git push"
priority = 100
```

In this configuration, the policy rule only triggers if the executing subagent's name matches `pr-creator`. Rules without the `subagent` property apply universally to all agents.

### Managing subagents

In an interactive session, the `/agents` command lets you enable, disable, or re-configure agents on the fly (see the `/agents` command reference in the Gemini CLI commands documentation). For persistent global overrides, use `settings.json`.

`agents.overrides` enables or disables specific agents or overrides their run configurations:

```json
{
  "agents": {
    "overrides": {
      "security-auditor": {
        "enabled": false,
        "runConfig": {
          "maxTurns": 20,
          "maxTimeMinutes": 10
        }
      }
    }
  }
}
```

`modelConfigs.overrides` targets specific subagents with custom model settings using the `overrideScope` field:

```json
{
  "modelConfigs": {
    "overrides": [
      {
        "match": { "overrideScope": "security-auditor" },
        "modelConfig": {
          "generateContentConfig": {
            "temperature": 0.1
          }
        }
      }
    ]
  }
}
```

Subagents are treated as virtual tool names for policy matching purposes. To deny a subagent, create a `.toml` file in your policy directory (e.g., `~/.gemini/policies/`):

Adapted (not in the official docs): the deprecated `deny_message` key is replaced with `denyMessage`, and the required `priority = 500` is added (the value used by the same example in the policy engine reference).

```toml
[[rule]]
toolName = "codebase_investigator"
decision = "deny"
priority = 500
denyMessage = "Deep codebase analysis is restricted for this session."
```

### Disabling subagents

Subagents are enabled by default. To disable them, set `enableAgents` to `false` in your `settings.json`:

```json
{
  "experimental": { "enableAgents": false }
}
```

## Options / Props

### Agent definition frontmatter

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string | Yes | Unique identifier (slug) used as the tool name for the agent. Only lowercase letters, numbers, hyphens, and underscores. |
| `description` | string | Yes | Short description of what the agent does. This is visible to the main agent to help it decide when to call this subagent. |
| `kind` | string | No | `local` (default) or `remote`. |
| `tools` | array | No | List of tool names this agent can use. Supports wildcards: `*` (all tools), `mcp_*` (all MCP tools), `mcp_server_*` (all tools from a server). If omitted, it inherits all tools from the parent session. |
| `mcpServers` | object | No | Configuration for inline Model Context Protocol (MCP) servers isolated to this specific agent. |
| `model` | string | No | Specific model to use (for example, `gemini-3-preview`). Defaults to `inherit` (uses the main session model). |
| `temperature` | number | No | Model temperature (0.0 - 2.0). Defaults to `1`. |
| `max_turns` | number | No | Maximum number of conversation turns allowed for this agent before it must return. Defaults to `30`. |
| `timeout_mins` | number | No | Maximum execution time in minutes. Defaults to `10`. |

### Tool wildcards

| Pattern | Description |
| --- | --- |
| `*` | Grant access to all available built-in and discovered tools. |
| `mcp_*` | Grant access to all tools from all connected MCP servers. |
| `mcp_my-server_*` | Grant access to all tools from a specific MCP server named `my-server`. |

## Notes

- Recursion protection: subagents cannot call other subagents. If a subagent is granted the `*` tool wildcard, it will still be unable to see or invoke other agents.
- Each subagent runs in its own isolated context loop: its history does not bloat the main agent's context, and it only has access to the tools you explicitly grant.
- Optimizing: the main agent decides whether an agent is a relevant expert based on the agent's description. Improve reliability by making the description clearly indicate its area of expertise, when it should be used, and some example scenarios. For tuning, select the model with `/model` and ask the model why it did not think your subagent was called for a given prompt and description.
- Remote subagents (Agent2Agent) are covered by the remote subagents page. Extensions can bundle and distribute subagents (see the Extensions documentation).
- The `/model` command (and `--model` flag) does not override the model used by sub-agents.
- Gemini CLI subagents are distinct from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex subagents (openai-codex), and OpenCode agents (opencode-usage); formats, directories, and frontmatter differ.
- Adapted from the official docs: the subagent policy example in the source uses `[[rules]]`, `name`, `description` and `action = "allow"`, and both policy examples omit `priority`. The policy engine reference (https://geminicli.com/docs/reference/policy-engine) documents `[[rule]]` tables with `decision` and a `priority` of 0 to 999. In v0.72.1 the TOML loader (`packages/core/src/policy/toml-loader.ts`, `PolicyFileSchema` / `PolicyRuleSchema`) reads only `rule` and `safety_checker` tables, requires `toolName`, `decision` and `priority` (a file that fails schema validation is skipped with a "Schema validation failed" error and the suggestion "Ensure all required fields (decision, priority) are present with correct types"), and silently drops unknown keys, so a `[[rules]]` table would load no rules.
- Adapted from the official docs: the tool isolation example in the source has no `description`, which the frontmatter table marks as required; the example adds one.
- Corrected from the official docs: `deny_message` is accepted by the v0.72.1 loader only as a deprecated snake_case alias of `denyMessage` (`toml-loader.ts`: `deny_message: z.string().optional(), // deprecated snake_case for backward compatibility`); the examples use the documented `denyMessage`.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/core/subagents (v0.72.1, retrieved 2026-12-07)

## Related

- [Browser agent](./browser-agent.md)
- [Remote subagents](./remote-agents.md)
- [Plan Mode](./plan-mode.md)
- [Model selection](./model-selection.md)
