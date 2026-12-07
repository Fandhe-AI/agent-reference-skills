---
source: https://geminicli.com/docs/cli/tutorials/mcp-setup
---

# MCP: GitHub Server via Docker

Connect the GitHub MCP server (Docker container) to Gemini CLI and use it in natural language.

## Signature / Usage

Store the token in your environment:

```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="github_pat_..."
```

Add to `~/.gemini/settings.json` (or project `.gemini/settings.json`):

```json
{
  "mcpServers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "ghcr.io/github/github-mcp-server:latest"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_PERSONAL_ACCESS_TOKEN}"
      }
    }
  }
}
```

Restart Gemini CLI and verify:

```text
/mcp list
```

Force a re-query if tools are missing:

```text
/mcp reload
```

## Notes

- Use a fine-grained PAT: Read on Metadata and Contents, Read/Write on Issues and Pull Requests.
- The environment variable is mapped into the container so the secret is not hardcoded in the config.
- If the server is `Disconnected`, check that Docker is running and the token is valid; run the docker command manually to see errors.
- Gemini CLI MCP configuration (`mcpServers` in `settings.json`) differs from Claude Code `.mcp.json` and Codex `config.toml`.
- Source: https://geminicli.com/docs/cli/tutorials/mcp-setup (v0.72.1)

## Related

- [MCP setup tutorial](../references/tutorials/mcp-setup.md)
- [MCP server configuration](../references/mcp-models-agents/mcp-server-configuration.md)
