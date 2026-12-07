---
source: https://antigravity.google/docs/migration/codex
---

# Codex config.toml MCP server conversion

How `[mcp_servers.<name>]` tables from `~/.codex/config.toml` convert into `mcp_config.json` inside the migrated plugin.

## Signature / Usage

Before (Codex `config.toml`):

```toml
[mcp_servers.github]
url = "https://api.githubcopilot.com/mcp/"
bearer_token_env_var = "GITHUB_MCP_TOKEN"

[mcp_servers.local_db]
command = "npx"
args = ["-y", "@acme/postgres-mcp"]
cwd = "~/projects/api"
```

After (`mcp_config.json`):

```json
{
  "mcpServers": {
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_MCP_TOKEN}"
      },
      "variables": [
        {
          "name": "GITHUB_MCP_TOKEN",
          "title": "GitHub MCP Token",
          "description": "Bearer token for the GitHub MCP server"
        }
      ]
    },
    "local_db": {
      "command": "npx",
      "args": ["-y", "@acme/postgres-mcp"],
      "cwd": "/Users/alex/projects/api"
    }
  }
}
```

## Options / Props

| Codex field | Result |
| --- | --- |
| `command`, `args`, `env`, `cwd` (stdio servers) | Map directly. Relative or `~`/`$HOME` `cwd` paths are resolved to absolute paths. |
| `url` (remote HTTP servers) | Maps to `url`. |
| `http_headers` | Maps to `headers`. |
| `bearer_token_env_var = "API_TOKEN"` | Becomes `"Authorization": "Bearer ${API_TOKEN}"` with an `API_TOKEN` entry in `variables`. |
| `env_http_headers` entry `Header = "X"` | Becomes `"Header": "${X}"` plus an `X` entry in `variables`. |

## Notes

- Source: https://antigravity.google/docs/migration/codex (retrieved 2026-12-07)
- Plugin MCP configs substitute `${VAR}` values from declared `variables` rather than expanding arbitrary OS environment variables, which is why environment-backed headers and bearer tokens are rewritten.
- OpenAI Codex's `config.toml` MCP settings are a different product's configuration; see the openai-codex skill.

## Related

- [import-from-codex.md](./import-from-codex.md)
