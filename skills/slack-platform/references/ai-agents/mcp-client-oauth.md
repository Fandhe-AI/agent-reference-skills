---
source: https://docs.slack.dev/ai/slackbot-mcp-client
---

# MCP client OAuth

Configure manual OAuth or Dynamic Client Registration (DCR) for a server Slackbot connects to.

## Signature / Usage

Manual OAuth manifest (GitHub example):

```json
{
  "external_auth_providers": {
    "oauth2": {
      "mcp_github": {
        "provider_type": "CUSTOM",
        "options": {
          "client_id": "YOUR_GITHUB_CLIENT_ID",
          "scope": ["repo"],
          "provider_name": "GitHub",
          "authorization_url": "https://github.com/login/oauth/authorize",
          "token_url": "https://github.com/login/oauth/access_token",
          "identity_config": {
            "url": "https://api.github.com/user",
            "account_identifier": "$.login"
          },
          "use_pkce": false,
          "token_url_config": {
            "use_basic_auth_scheme": false
          }
        }
      }
    }
  },
  "mcp_servers": {
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "auth_type": "manual_auth",
      "auth_provider_key": "mcp_github"
    }
  }
}
```

DCR needs no `external_auth_providers` block:

```json
{
  "mcp_servers": {
    "notion": {
      "url": "https://mcp.notion.com/mcp",
      "auth_provider_key": "mcp_dcr_notion",
      "auth_type": "dynamic_client_registration"
    }
  }
}
```

Register this redirect URI with your provider:

```
https://oauth2.slack.com/external/auth/callback
```

Supply the client secret outside the manifest (CLI or **MCP Servers** in app settings):

```sh
slack external-auth add-secret
```

## Options / Props

### `external_auth_providers.oauth2.<provider_key>`

| Field | Required | Description |
| --- | --- | --- |
| `provider_type` | Yes | `CUSTOM` only |
| `options` | Yes | OAuth configuration object |

### `options`

| Field | Required | Description |
| --- | --- | --- |
| `client_id` | Yes | From the provider |
| `provider_name` | Yes | Shown to users, 2 to 255 characters |
| `scope` | Yes | Array; `[]` if the server scopes internally |
| `authorization_url` | Yes | `https://` only |
| `token_url` | Yes | `https://` only |
| `identity_config` | Conditional | Required for `CUSTOM`; may be `null` if the key starts with `mcp_` |
| `identity_config.url` | With `identity_config` | `https://` identity endpoint |
| `identity_config.account_identifier` | With `identity_config` | JSONPath to a unique account ID, e.g. `$.login` |
| `identity_config.headers` | No | Extra request headers |
| `identity_config.body` | No | Body params, only with `POST` |
| `identity_config.http_method_type` | No | `GET` (default) or `POST` |
| `use_pkce` | No | Default `false`; `mcp_` providers using PKCE need no secret |
| `token_url_config.use_basic_auth_scheme` | No | Default `false` (`client_secret_post`); `true` for `client_secret_basic` |

### App settings form (manual OAuth)

| Field | Notes |
| --- | --- |
| Client ID / Client Secret | Secret optional with PKCE |
| Authorization URL / Token request URL | Provider endpoints |
| Use HTTP Basic Authentication | Sends credentials in the header instead of the POST body |
| Use PKCE | If the provider requires it |
| OAuth scopes | Optional |
| Identity URL / Account Identifier | Optional |
| HTTP method / Custom headers | Identity request; default `GET`; `Authorization` is set by Slack |

### Errors

| Error | Cause and fix |
| --- | --- |
| "Unexpected error" on authorize page | Redirect URI mismatch with the callback above |
| `access_token_exchange_failed` | Token auth method mismatch; check `use_basic_auth_scheme` |
| "Not able to connect this account" | Missing or wrong client secret; add it again |
| `invalid_client` (DCR) | Server forgot the registered `client_id`, typically after a restart with in-memory storage |

## Notes

- The provider key must equal `auth_provider_key`, contain no spaces or periods, and be at most 100 characters. Renaming it (or changing `client_id` in place) invalidates existing user tokens.
- If the provider requires client identification, Slack publishes a Client ID Metadata Document at `https://slack.com/.well-known/oauth-client-metadata`. Check `token_endpoint_auth_methods_supported` in the provider's `/.well-known/oauth-authorization-server` when unsure about basic auth.
- DCR servers configured through app settings allow editing only identity URL and account identifier in the UI; change the rest in the manifest. The DCR form also offers these two optional fields.
- For `invalid_client`, reconnecting does not re-register. Change the server URL and save (even temporarily) to force it, and persist client registrations and tokens durably.
- After configuring, install the app (**OAuth & Permissions** > **Install to Workspace**) and connect the server in Slackbot to verify.

## Related

- [Slackbot MCP client](./mcp-client.md)
- [MCP server implementation](./mcp-client-server.md)
