---
source: https://dev.meta.ai/docs/muse-code/extending
---

# Sign in to remote MCP servers

A remote MCP server can require an OAuth 2.1 sign-in. Authenticate in the browser or headless, and Muse Code keeps and refreshes the tokens for you.

## Signature / Usage

```bash
muse mcp login <server>
muse mcp logout <server>
```

## Options / Props

| Setting | Description |
| --- | --- |
| `"mcp_oauth_dynamic_client_registration": false` | In your [settings file](https://dev.meta.ai/docs/muse-code/configuration#settings-file); turns off automatic client registration. |

## Notes

- A sign-in done in another terminal is picked up without a restart, and a startup or mid-session 401 tells you the exact `muse mcp login` command to run.
- Muse Code is a separate product from Claude Code, OpenAI Codex and OpenCode; their MCP login commands differ.
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-07)

## Related

- [mcp-servers.md](./mcp-servers.md)
