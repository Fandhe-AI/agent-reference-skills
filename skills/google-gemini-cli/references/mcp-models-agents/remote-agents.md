---
source: https://geminicli.com/docs/core/remote-agents
---

# Remote subagents (A2A)

Gemini CLI can delegate tasks to remote subagents over the Agent-to-Agent (A2A) protocol; they are defined as Markdown files with YAML frontmatter.

## Signature / Usage

Gemini CLI can connect to any compliant A2A agent. Samples of A2A agents: [ADK Samples (Python)](https://github.com/google/adk-samples/tree/main/python) and [ADK Python Contributing Samples](https://github.com/google/adk-python/tree/main/contributing/samples).

Remote subagents are defined as Markdown files (`.md`) with YAML frontmatter, placed in:

1. **Project-level:** `.gemini/agents/*.md` (shared with your team)
2. **User-level:** `~/.gemini/agents/*.md` (personal agents)

Single-subagent example:

```markdown
---
kind: remote
name: my-remote-agent
agent_card_url: https://example.com/agent-card
---
```

The loader explicitly supports multiple remote subagents defined in a single Markdown file:

```markdown
---
- kind: remote
  name: remote-1
  agent_card_url: https://example.com/1
- kind: remote
  name: remote-2
  agent_card_url: https://example.com/2
---
```

### Inline Agent Card JSON

If you don't have an endpoint serving the agent card, provide the A2A card directly as a JSON string using `agent_card_json`. When providing a JSON string in YAML, format it as a string scalar: single quotes, a block scalar, or double quotes (which require escaping internal double quotes).

Using single quotes (useful for shorter, single-line JSON strings):

```markdown
---
kind: remote
name: single-quotes-agent
agent_card_json:
  '{ "protocolVersion": "0.3.0", "name": "Example Agent", "version": "1.0.0",
  "url": "dummy-url" }'
---
```

Using a block scalar (recommended for multiline JSON; the literal block scalar `|` preserves line breaks and avoids quote escaping):

```markdown
---
kind: remote
name: block-scalar-agent
agent_card_json: |
  {
    "protocolVersion": "0.3.0",
    "name": "Example Agent Name",
    "description": "An example agent description for documentation purposes.",
    "version": "1.0.0",
    "url": "dummy-url",
    "preferredTransport": "HTTP+JSON",
    "capabilities": {
      "streaming": true,
      "extendedAgentCard": false
    },
    "defaultInputModes": [
      "text/plain"
    ],
    "defaultOutputModes": [
      "application/json"
    ],
    "skills": [
      {
        "id": "ExampleSkill",
        "name": "Example Skill Assistant",
        "description": "A description of what this example skill does.",
        "tags": [
          "example-tag"
        ],
        "examples": [
          "Show me an example."
        ]
      }
    ]
  }
---
```

Using double quotes (internal double quotes must be escaped with a backslash). The official page shows the same single-quoted example under this heading:

```markdown
---
kind: remote
name: double-quotes-agent
agent_card_json:
  '{ "protocolVersion": "0.3.0", "name": "Example Agent", "version": "1.0.0",
  "url": "dummy-url" }'
---
```

### Proxy support

Gemini CLI routes traffic to remote agents through an HTTP/HTTPS proxy if one is configured. It uses the `general.proxy` setting in your `settings.json` file or standard environment variables (`HTTP_PROXY`, `HTTPS_PROXY`).

```json
{
  "general": {
    "proxy": "http://my-proxy:8080"
  }
}
```

### Managing and disabling

Remote subagents are enabled by default. To disable them, set `enableAgents` to `false` in your `settings.json`:

```json
{
  "experimental": {
    "enableAgents": false
  }
}
```

## Options / Props

### Configuration schema

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `kind` | string | Yes | Must be `remote`. |
| `name` | string | Yes | A unique name for the agent. Must be a valid slug (lowercase letters, numbers, hyphens, and underscores only). |
| `agent_card_url` | string | Yes\* | The URL to the agent's A2A card endpoint. Required if `agent_card_json` is not provided. |
| `agent_card_json` | string | Yes\* | The inline JSON string of the agent's A2A card. Required if `agent_card_url` is not provided. |
| `auth` | object | No | Authentication configuration (see the remote agent authentication page). |

### `/agents` subcommands

| Command | Description |
| --- | --- |
| `/agents list` | Displays all available local and remote subagents. |
| `/agents reload` | Reloads the agent registry. Use this after adding or modifying agent definition files. |
| `/agents enable <agent_name>` | Enables a specific subagent. |
| `/agents disable <agent_name>` | Disables a specific subagent. |

## Notes

- Mixed local and remote agents, or multiple local agents, are not supported in a single file; the list format is currently remote-only.
- You can use the `@cli_help` agent within Gemini CLI for assistance with configuring subagents.
- A2A remote agents here are Gemini CLI's own mechanism; they are distinct from subagents in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- The settings tables in the configuration reference (https://geminicli.com/docs/reference/configuration) and the settings page (https://geminicli.com/docs/cli/settings) do not list `general.proxy`; it is reproduced as written on this page.
- Source: https://geminicli.com/docs/core/remote-agents (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)

## Related

- [Remote agent authentication](./remote-agents-auth.md)
