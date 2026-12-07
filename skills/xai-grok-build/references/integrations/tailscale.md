---
source: https://docs.grok.com/build/agents-window/integrations/tailscale
---

# Tailscale

Lets Rollouts reach MCP servers that are only reachable on your tailnet. Grok Build joins your tailnet as a tagged, ephemeral device. Beta on Teams and Enterprise plans.

## Signature / Usage

Tailnet policy allowing the Grok Build tag to reach the MCP server:

```json
{
  "tagOwners": {
    "tag:cursor": ["autogroup:admin"],
    "tag:mcp": ["autogroup:admin"]
  },
  "acls": [
    { "action": "accept", "src": ["tag:cursor"], "dst": ["tag:mcp:443"] }
  ]
}
```

## Notes

- Set up the tailnet in the Tailscale admin console: pick a tag (`tag:cursor` unless you choose another) and add it to `tagOwners`; create an OAuth client with the `auth_keys` scope that can assign the tag; add one rule from the Grok Build tag to your MCP server's tag and port (no subnet routes, exit node, or `autogroup:internet` needed).
- The MCP server must serve `https` with a certificate for its URL hostname; on a MagicDNS name `tailscale serve --https=443` provides it. Only remote `https` MCP servers can use a connection; stdio servers cannot.
- An auth key can be used instead of an OAuth client (reusable, ephemeral, pre-approved, tagged); an OAuth client is recommended.
- In the dashboard (https://grok.com/dashboard/integrations/tailscale) select Manage next to Tailscale > Add Connection with a Display Name, Tailnet Name (for example `acme.ts.net`), Tag (must start with `tag:`), and credential. A team can have two connections. Choose the connection per MCP server in Rollouts under Transport; No connection keeps the public path.
- Deleting a connection makes servers using it fail closed (no fallback to the public internet).
- Device behavior: OAuth mints a single-use, pre-approved, ephemeral key that expires in 10 minutes; devices log out after 15 minutes without an open connection; names are `cursor-external-tsnet-proxy-` plus a random suffix; secrets are encrypted and write-only.
- Troubleshooting: check the OAuth client scope and tag ownership, policy rules and port (443 when the URL has none), posture rules such as `defaultSrcPosture` or `srcPosture`, and Tailnet Lock signing.
- Distinct from Claude Code, OpenAI Codex, and OpenCode MCP networking; this connection applies to Grok Build Rollouts MCP servers. Grok Bot private networks are a separate setup.
- Cursor names (tag, device names) appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/tailscale (retrieved 2026-12-07)

## Related

- [Xcode](./xcode.md)
