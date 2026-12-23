---
source: https://antigravity.google/docs/mcp
---

# MCP authentication: Google credentials, custom headers, and signing in

Authenticate MCP servers with Google Application Default Credentials, custom HTTP headers, or interactive OAuth sign-in.

## Signature / Usage

```json
{
  "mcpServers": {
    "my-gcp-service": {
      "serverUrl": "https://example.googleapis.com/mcp/",
      "authProviderType": "google_credentials"
    }
  }
}
```

```bash
gcloud auth application-default login
```

```bash
gcloud auth application-default set-quota-project {QUOTA_PROJECT}
```

```json
{
  "mcpServers": {
    "my-remote-server": {
      "serverUrl": "https://api.example.com/mcp/",
      "headers": {
        "Authorization": "Bearer YOUR_API_TOKEN"
      }
    }
  }
}
```

## Notes

- Google credentials: set `authProviderType` to `"google_credentials"` to use Google Application Default Credentials (ADC); this requires ADC configured locally. If you previously logged in, ensure your quota project is set. To protect credentials, Antigravity only attaches ADC when `serverUrl` points to a trusted Google domain (such as `*.googleapis.com` or `*.google.com`), `localhost`, or a local `unix://` socket.
- Custom headers: for remote servers that require headers (such as API keys or bearer tokens), add them to the `headers` object.
- OAuth discovery, redirect URIs, CIMD, and manual client credentials are covered in mcp-oauth.md.
- Authenticate a server in the App: **Plugins** (left sidebar) > **Installed** > under **MCP Servers**, click **Authenticate** next to the server; complete authentication in your browser and copy the authorization code; paste it into the **Enter authorization code** field and click **Submit**. Once authenticated, the server reconnects automatically. In the CLI, run `/mcp`, select the server marked `[Auth Needed]`, press Enter, and choose **Authenticate**.
- Access tokens are stored in `~/.gemini/antigravity/mcp_oauth_tokens.json`. Expired tokens are refreshed automatically, and invalid tokens are removed.
- Source: https://antigravity.google/docs/mcp (retrieved 2026-12-23)

## Related

- [mcp.md](./mcp.md)
- [mcp-oauth.md](./mcp-oauth.md)
- [mcp-config.md](./mcp-config.md)
