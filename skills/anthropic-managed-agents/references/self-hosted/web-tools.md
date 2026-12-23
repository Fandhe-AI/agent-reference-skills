<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/web-tools / last verified: 2026-12-23 -->

# Web tools

The `web_search` and `web_fetch` tools let agents search the web and read pages through your inference provider. On a self-hosted server both are off by default.

## Signature / Usage

```yaml
web_tools:
  enabled: true
```

Check that your inference provider supports the tools, add the setting, and apply the change. With a model gateway, ask its owner to confirm it forwards both tool definitions unchanged to a provider that runs them; if it rejects them, every turn fails for agents with the default toolset. Each agent's own web search and web fetch restrictions then apply.

## Options / Props

| Setting | What it does |
| --- | --- |
| `web_tools.allowed_domains` | Limits agents to the listed domains and their subdomains. |
| `web_tools.blocked_domains` | Blocks the listed domains. Can't be combined with allowed domains. |
| `web_tools.max_content_tokens` | Limits how many tokens of each fetched page the model reads. |

Adding any of these also turns on web tools. The server refuses to save an agent that conflicts with these limits; update existing agents before you start sessions with them.

## Notes

- Search queries and fetched URLs can carry session text to the search service your inference provider uses and to the sites an agent reads. If they must stay under your control, give agents web access through your own MCP server instead.
- Domain lists don't limit search queries.
- Your inference provider runs each search and fetch, so sandbox network rules don't apply to them.
- Agents fetch only URLs that come from a user message, a custom tool result, a search result, or a fetched page; a URL that appears only in a system prompt, a file, or an MCP tool result must be sent in a user message.
- Each fetch adds a model request that your provider bills.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/web-tools.md (fetched 2026-12-23).

## Related

- [Permission policies](../sessions/permission-policies.md)
- [Inference provider](./inference-provider.md)
- [MCP servers](./mcp-servers.md)
