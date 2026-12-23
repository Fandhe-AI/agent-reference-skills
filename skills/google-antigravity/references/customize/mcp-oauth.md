---
source: https://antigravity.google/docs/build-mcp-servers#oauth-for-remote-mcp-servers
---

# MCP OAuth: PKCE, CIMD, DCR, redirect URIs, and manual client credentials

How Antigravity authenticates against OAuth-protected remote MCP servers on local surfaces and Remote Agents.

## Signature / Usage

```json
{
  "mcpServers": {
    "oauth-server": {
      "serverUrl": "https://api.example.com/mcp/"
    }
  }
}
```

Manual client credentials:

```json
{
  "mcpServers": {
    "oauth-server": {
      "serverUrl": "https://api.example.com/mcp/",
      "oauth": {
        "clientId": "your-client-id",
        "clientSecret": "your-client-secret"
      }
    }
  }
}
```

Client ID Metadata Document URL:

```text
https://antigravity.google/oauth/client-metadata.json
```

Metadata served at that URL:

```json
{
  "client_id": "https://antigravity.google/oauth/client-metadata.json",
  "client_name": "Google Antigravity",
  "client_uri": "https://antigravity.google",
  "logo_uri": "https://antigravity.google/assets/image/brand/antigravity-icon__full-color.png",
  "redirect_uris": [
    "https://antigravity.google/oauth-callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
}
```

Redirect URIs to register:

```text
# Antigravity App, Antigravity CLI, and Antigravity IDE
https://antigravity.google/oauth-callback

# Antigravity Remote Agents (antigravity.google.com)
https://antigravity.google.com/oauth/callback
```

## Options / Props

| Antigravity surface | OAuth redirect URI | DCR `client_name` | Supported client registration |
| --- | --- | --- | --- |
| **Antigravity App, CLI, and IDE** (local) | `https://antigravity.google/oauth-callback` | `Google Antigravity` | Manual `oauth` credentials, CIMD, or DCR |
| **Remote Agents** (`antigravity.google.com`) | `https://antigravity.google.com/oauth/callback` | `Google Antigravity Remote` | Pre-registered OAuth client or DCR |

## Notes

- Antigravity handles OAuth 2.0 with PKCE automatically for remote MCP servers that support Client ID Metadata Documents (CIMD) or Dynamic Client Registration (DCR, RFC 7591); no extra client configuration is needed.
- Discovery: Antigravity reads the server's Protected Resource Metadata (`/.well-known/oauth-protected-resource`, whose `resource` value must match the MCP server URL) and the first entry in `authorization_servers` (`/.well-known/oauth-authorization-server` or `/.well-known/openid-configuration`), then resolves client credentials in order: (1) manual or pre-registered credentials (`oauth.clientId` and optional `oauth.clientSecret`, or a pre-registered client for a built-in or Marketplace integration); (2) CIMD (local surfaces only; uses the hosted metadata URL as `client_id` if the authorization server metadata includes `"client_id_metadata_document_supported": true`; supported in the App, CLI, and IDE 2.6.0 or later; not used by Remote Agents); (3) DCR if the metadata includes a `registration_endpoint`.
- Open DCR (RFC 7591) with any `https://` redirect URI: no allowlist or pre-registered client needed. DCR with a redirect URI allowlist: allowlist both callback URIs. No DCR: register both redirect URIs on your OAuth client; on local surfaces you can alternatively support CIMD or provide manual `oauth` credentials. Servers without DCR require a pre-registered OAuth client for Remote Agents.
- CIMD server requirements: advertise `"client_id_metadata_document_supported": true`, `"code_challenge_methods_supported": ["S256"]` (PKCE is required), and a non-empty `issuer` in your authorization server metadata. Antigravity sends `client_id=https://antigravity.google/oauth/client-metadata.json`, `redirect_uri=https://antigravity.google/oauth-callback`, an `S256` PKCE challenge, and the RFC 8707 `resource` parameter. The authorization server can fetch and validate the JSON document dynamically, or pre-allowlist that URL as a public client ID.
- If you provide client credentials manually, ensure the matching redirect URI is registered in your OAuth provider (register both if the server is also used with Remote Agents).
- Source: https://antigravity.google/docs/build-mcp-servers (retrieved 2026-12-23); the `mcp_config.json` examples are from https://antigravity.google/docs/mcp (retrieved 2026-12-23).

## Related

- [mcp-authentication.md](./mcp-authentication.md)
- [mcp-config.md](./mcp-config.md)
- [plugin-component-skills-and-mcp.md](./plugin-component-skills-and-mcp.md)
