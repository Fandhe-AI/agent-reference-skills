---
source: https://docs.grok.com/build/agents-window/mcp/install-links
---

# MCP install links

MCP servers can be installed with Grok Build deeplinks, using the same format as `mcp.json` with a name and transport configuration.

## Signature / Usage

```text
cursor://anysphere.cursor-deeplink/mcp/install?name=$NAME&config=$BASE64_ENCODED_CONFIG
```

Single MCP server config to encode:

```json
{
  "postgres": {
    "command": "npx",
    "args": [
      "-y",
      "@modelcontextprotocol/server-postgres",
      "postgresql://localhost/mydb"
    ]
  }
}
```

## Options / Props

| Component | Description |
| :-- | :-- |
| `cursor://` | Protocol scheme |
| `anysphere.cursor-deeplink` | Deeplink handler |
| `/mcp/install` | Path |
| `name` | Query parameter for server name |
| `config` | Query parameter for base64 encoded JSON configuration |

## Notes

- Generate a link: get the name and JSON configuration of the server, `JSON.stringify` the configuration then base64 encode it, and replace `$NAME` and `$BASE64_ENCODED_CONFIG`. Base64-encode with `btoa(JSON.stringify(config))` in a browser, or `base64 -w0` on the command line, then URL-encode the result before putting it in the `config` parameter.
- Install: click the link or paste it into a browser; Grok Build prompts to install the server.
- For sharing MCP servers, rules, and more together, Plugins bundle and distribute everything in one package (Grok Build Marketplace or a team's private marketplace).
- The source text still contains the Cursor deeplink scheme (`cursor://anysphere.cursor-deeplink`).
- Distinct from Claude Code, OpenAI Codex, and OpenCode MCP installation; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/mcp/install-links (retrieved 2026-12-07)

## Related

- [MCP](./mcp.md)
- [Plugins](./plugins.md)
