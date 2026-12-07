---
source: https://geminicli.com/docs/tools/mcp-server
---

# MCP OAuth and authentication

Gemini CLI supports OAuth 2.0 authentication for remote MCP servers using SSE or HTTP transports, plus Google credentials and service account impersonation providers.

## Signature / Usage

For servers that support OAuth discovery, omit the OAuth configuration and let the CLI discover it automatically:

```json
{
  "mcpServers": {
    "discoveredServer": {
      "url": "https://api.example.com/sse"
    }
  }
}
```

The CLI will automatically:

- Detect when a server requires OAuth authentication (401 responses)
- Discover OAuth endpoints from server metadata
- Perform dynamic client registration if supported
- Handle the OAuth flow and token management

### Authentication flow

1. **Initial connection attempt** fails with 401 Unauthorized
2. **OAuth discovery** finds authorization and token endpoints
3. **Browser opens** for user authentication (requires local browser access)
4. **Authorization code** is exchanged for access tokens
5. **Tokens are stored** securely for future use
6. **Connection retry** succeeds with valid tokens

### Managing OAuth authentication

Use the `/mcp auth` command to manage OAuth authentication:

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
# List servers requiring authentication
/mcp auth

# Authenticate with a specific server
/mcp auth serverName

# Re-authenticate if tokens expire
/mcp auth serverName
```

### Configuration example with explicit issuer

If your remote MCP server uses an authorization server with a known issuer URL:

```json
{
  "mcpServers": {
    "secureRemoteServer": {
      "url": "https://mcp.example.com/sse",
      "oauth": {
        "enabled": true,
        "issuer": "https://auth.example.com",
        "authorizationUrl": "https://auth.example.com/oauth/authorize",
        "tokenUrl": "https://auth.example.com/oauth/token",
        "clientId": "gemini-cli-client",
        "scopes": ["mcp:read", "mcp:write"]
      }
    }
  }
}
```

With this configuration, Gemini CLI requires the `iss` parameter in the authorization callback. If the authorization server doesn't return `iss` in its redirects, add `"authorizationResponseIssParameterSupported": false` to the `oauth` block. Gemini CLI then accepts callbacks without `iss` while still rejecting any `iss` value that doesn't match the configured `issuer`.

### Authorization callback (RFC 9207)

When the authorization server declares `authorization_response_iss_parameter_supported: true`, the redirect URI must include the `iss` parameter:

```http
HTTP/1.1 302 Found
Location: http://localhost:<port>/oauth/callback?code=AUTH_CODE&state=STATE&iss=https%3A%2F%2Fauth.example.com
```

- **Valid response (accepted):** `iss` matches the configured or discovered issuer (`https://auth.example.com`), or `iss` is omitted when the discovered metadata doesn't set `authorization_response_iss_parameter_supported` to `true`.
- **Missing `iss` when required (rejected):** `http://localhost:<port>/oauth/callback?code=AUTH_CODE&state=STATE` when `authorization_response_iss_parameter_supported` is `true`, or when `issuer` is configured explicitly without discovered metadata (fails with HTTP 400: `Missing issuer parameter in response`).
- **Mismatched `iss` (rejected):** `iss` points to a different domain or includes userinfo (fails with HTTP 400: `Issuer mismatch`).

### Google credentials

```json
{
  "mcpServers": {
    "googleCloudServer": {
      "httpUrl": "https://my-gcp-service.run.app/mcp",
      "authProviderType": "google_credentials",
      "oauth": {
        "scopes": ["https://www.googleapis.com/auth/userinfo.email"]
      }
    }
  }
}
```

### Service account impersonation

To authenticate with a server using Service Account Impersonation, set `authProviderType` to `service_account_impersonation` and provide `targetAudience` and `targetServiceAccount`. The CLI will use your local Application Default Credentials (ADC) to generate an OIDC ID token for the specified service account and audience. This token will then be used to authenticate with the MCP server.

```json
{
  "mcpServers": {
    "myIapProtectedServer": {
      "url": "https://my-iap-service.run.app/sse",
      "authProviderType": "service_account_impersonation",
      "targetAudience": "YOUR_IAP_CLIENT_ID.apps.googleusercontent.com",
      "targetServiceAccount": "your-sa@your-project.iam.gserviceaccount.com"
    }
  }
}
```

Setup instructions:

1. [Create](https://cloud.google.com/iap/docs/oauth-client-creation) or use an existing OAuth 2.0 client ID. To use an existing OAuth 2.0 client ID, follow the steps in [How to share OAuth Clients](https://cloud.google.com/iap/docs/sharing-oauth-clients).
2. Add the OAuth ID to the allowlist for [programmatic access](https://cloud.google.com/iap/docs/sharing-oauth-clients#programmatic_access) for the application. Since Cloud Run is not yet a supported resource type in gcloud iap, you must allowlist the Client ID on the project.
3. Create a service account. [Documentation](https://cloud.google.com/iam/docs/service-accounts-create#creating), [Cloud Console Link](https://console.cloud.google.com/iam-admin/serviceaccounts)
4. Add both the service account and users to the IAP Policy in the "Security" tab of the Cloud Run service itself or via gcloud.
5. Grant all users and groups who will access the MCP Server the necessary permissions to [impersonate the service account](https://cloud.google.com/docs/authentication/use-service-account-impersonation) (for example, `roles/iam.serviceAccountTokenCreator`).
6. [Enable](https://console.cloud.google.com/apis/library/iamcredentials.googleapis.com) the IAM Credentials API for your project.

## Options / Props

### OAuth configuration properties (`oauth`)

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `enabled` | boolean | — | Enable OAuth for this server. |
| `clientId` | string | — | OAuth client identifier (optional with dynamic registration). |
| `clientSecret` | string | — | OAuth client secret (optional for public clients). |
| `authorizationUrl` | string | auto-discovered | OAuth authorization endpoint (auto-discovered if omitted). |
| `issuer` | string | auto-discovered | Authorization server issuer URL (auto-discovered if omitted; validated per RFC 9207). |
| `authorizationResponseIssParameterSupported` | boolean | auto-discovered | Whether the authorization server returns the `iss` parameter in authorization responses (RFC 9207). Auto-discovered from the authorization server metadata; defaults to `true` when `issuer` is configured explicitly without discovered metadata. Set to `false` to accept callbacks without `iss` for such a server. |
| `tokenUrl` | string | auto-discovered | OAuth token endpoint (auto-discovered if omitted). |
| `scopes` | string[] | — | Required OAuth scopes. |
| `redirectUri` | string | OS-assigned random port, e.g., `http://localhost:<random-port>/oauth/callback` | Custom redirect URI. |
| `tokenParamName` | string | — | Query parameter name for tokens in SSE URLs. |
| `audiences` | string[] | — | Audiences the token is valid for. |
| `allowPrivateNetwork` | boolean | `false` | Allow OAuth discovery, registration, authorization, and token endpoints that resolve to private enterprise network addresses (RFC 1918, RFC 6598 Carrier-Grade NAT, RFC 4193 IPv6 Unique Local, and `.internal` or `.local` domains). HTTPS is still required for non-loopback endpoints, and link-local (`169.254.0.0/16`, `fe80::/10`) and loopback (`127.0.0.0/8`, `::1`) addresses remain restricted. |

### Authentication provider type (`authProviderType`)

| Value | Description |
| --- | --- |
| `dynamic_discovery` (default) | The CLI will automatically discover the OAuth configuration from the server. |
| `google_credentials` | The CLI will use the Google Application Default Credentials (ADC) to authenticate with the server. When using this provider, you must specify the required scopes. |
| `service_account_impersonation` | The CLI will impersonate a Google Cloud Service Account to authenticate with the server. This is useful for accessing IAP-protected services (this was specifically designed for Cloud Run services). |

## Notes

- Browser redirect requirements: OAuth authentication requires that your local machine can open a web browser for authentication and receive redirects on `http://localhost:<random-port>/oauth/callback` (or a specific port if configured via `redirectUri`). It will not work in headless environments without browser access, remote SSH sessions without X11 forwarding, or containerized environments without browser support.
- Gemini CLI validates the `iss` (issuer) parameter in OAuth authorization responses per RFC 9207 (https://www.rfc-editor.org/rfc/rfc9207) and the MCP specification:
  - Whenever the `iss` parameter is present in the callback redirect and an expected `issuer` is discovered or configured, `iss` must match the expected issuer URL.
  - When the authorization server metadata sets `authorization_response_iss_parameter_supported: true`, the callback redirect must include the `iss` parameter.
  - When the discovered authorization server metadata omits `authorization_response_iss_parameter_supported` or sets it to `false`, callbacks without `iss` are accepted.
  - When you configure `issuer` explicitly in `settings.json` and Gemini CLI doesn't discover authorization server metadata, the callback redirect must include the `iss` parameter. To accept callbacks without `iss` for such a server, set `authorizationResponseIssParameterSupported` to `false` in the `oauth` configuration.
- Token management: OAuth tokens are stored securely in `~/.gemini/mcp-oauth-tokens.json`, refreshed when expired (if refresh tokens are available), validated before each connection attempt, and cleaned up when invalid or expired.
- This is the Gemini CLI MCP client; OAuth handling for MCP in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage) is documented separately.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1, retrieved 2026-12-07)

## Related

- [MCP server configuration](./mcp-server-configuration.md)
- [MCP status and troubleshooting](./mcp-status-troubleshooting.md)
