---
source: https://geminicli.com/docs/core/remote-agents
---

# Remote agent authentication

Add an `auth` block to a remote subagent's frontmatter to authenticate with API key, HTTP (Bearer / Basic / raw scheme), Google Application Default Credentials, or OAuth 2.0.

## Signature / Usage

Gemini CLI supports several authentication methods aligned with the [A2A security specification](https://a2a-protocol.org/latest/specification/#451-securityscheme).

API key (`apiKey`), sent as an HTTP header on every request:

```yaml
---
kind: remote
name: my-agent
agent_card_url: https://example.com/agent-card
auth:
  type: apiKey
  key: $MY_API_KEY
---
```

HTTP Bearer token:

```yaml
auth:
  type: http
  scheme: Bearer
  token: $MY_BEARER_TOKEN
```

HTTP Basic authentication:

```yaml
auth:
  type: http
  scheme: Basic
  username: $MY_USERNAME
  password: $MY_PASSWORD
```

Raw scheme (for any other IANA-registered scheme, for example Digest or HOBA):

```yaml
auth:
  type: http
  scheme: Digest
  value: $MY_DIGEST_VALUE
```

Google Application Default Credentials (`google-credentials`):

```yaml
---
kind: remote
name: my-gcp-agent
agent_card_url: https://my-agent-xyz.run.app/.well-known/agent.json
auth:
  type: google-credentials
---
```

Cloud Run agent:

```yaml
---
kind: remote
name: cloud-run-agent
agent_card_url: https://my-agent-xyz.run.app/.well-known/agent.json
auth:
  type: google-credentials
---
```

Google API with custom scopes:

```yaml
---
kind: remote
name: vertex-agent
agent_card_url: https://us-central1-aiplatform.googleapis.com/.well-known/agent.json
auth:
  type: google-credentials
  scopes:
    - https://www.googleapis.com/auth/cloud-platform
    - https://www.googleapis.com/auth/compute
---
```

OAuth 2.0 (`oauth`), an interactive Authorization Code flow with PKCE:

```yaml
---
kind: remote
name: oauth-agent
agent_card_url: https://example.com/.well-known/agent.json
auth:
  type: oauth
  client_id: my-client-id.apps.example.com
---
```

## Options / Props

### Supported auth types

| Type | Description |
| --- | --- |
| `apiKey` | Send a static API key as an HTTP header. |
| `http` | HTTP authentication (Bearer token, Basic credentials, or any IANA-registered scheme). |
| `google-credentials` | Google Application Default Credentials (ADC). Automatically selects access or identity tokens. |
| `oauth` | OAuth 2.0 Authorization Code flow with PKCE. Opens a browser for interactive sign-in. |

### Dynamic values

For `apiKey` and `http` auth types, secret values (`key`, `token`, `username`, `password`, `value`) support dynamic resolution:

| Format | Description | Example |
| --- | --- | --- |
| `$ENV_VAR` | Read from an environment variable. | `$MY_API_KEY` |
| `!command` | Execute a shell command and use the trimmed output. | `!gcloud auth print-access-token` |
| literal | Use the string as-is. | `sk-abc123` |
| `$$` / `!!` | Escape prefix. `$$FOO` becomes the literal `$FOO`. | `$$NOT_AN_ENV_VAR` |

### `apiKey` fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Must be `apiKey`. |
| `key` | string | Yes | The API key value. Supports dynamic values. |
| `name` | string | No | Header name to send the key in. Default: `X-API-Key`. |

### `http` Bearer fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Must be `http`. |
| `scheme` | string | Yes | Must be `Bearer`. |
| `token` | string | Yes | The bearer token. Supports dynamic values. |

### `http` Basic fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Must be `http`. |
| `scheme` | string | Yes | Must be `Basic`. |
| `username` | string | Yes | The username. Supports dynamic values. |
| `password` | string | Yes | The password. Supports dynamic values. |

### `http` raw scheme fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Must be `http`. |
| `scheme` | string | Yes | The scheme name (for example, `Digest`). |
| `value` | string | Yes | Raw value sent as `Authorization: <scheme> <value>`. Supports dynamic values. |

### `google-credentials` fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Must be `google-credentials`. |
| `scopes` | string[] | No | OAuth scopes. Defaults to `https://www.googleapis.com/auth/cloud-platform`. |

### `google-credentials` token selection

| Host pattern | Token type | Use case |
| --- | --- | --- |
| `*.googleapis.com` | Access token | Google APIs (Agent Engine, Vertex AI, etc.) |
| `*.run.app` | Identity token | Cloud Run services |

### `oauth` fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Must be `oauth`. |
| `client_id` | string | Yes\* | OAuth client ID. Required for interactive auth. |
| `client_secret` | string | No\* | OAuth client secret. Required by most authorization servers (confidential clients). Can be omitted for public clients that don't require a secret. |
| `scopes` | string[] | No | Requested scopes. Can also be discovered from the agent card. |
| `authorization_url` | string | No | Authorization endpoint. Discovered from the agent card if omitted. |
| `token_url` | string | No | Token endpoint. Discovered from the agent card if omitted. |

## Notes

- Corrected from the official docs: the dynamic-values table shows `!gcloud auth print-token`, but gcloud has no `auth print-token` command; the example uses `gcloud auth print-access-token` (use `gcloud auth print-identity-token` when the remote agent expects an ID token).
- Security tip: prefer `$ENV_VAR` or `!command` over embedding secrets directly in agent files, especially for project-level agents checked into version control.
- `google-credentials` is the recommended auth method for agents hosted on Google Cloud infrastructure. Access tokens are scoped (default: `cloud-platform`) and fetched via `GoogleAuth.getClient()`; identity tokens set the audience to the target host and are fetched via `GoogleAuth.getIdTokenClient()`. Both token types are cached and automatically refreshed before expiry.
- ADC setup: for local development run `gcloud auth application-default login`; for CI / Cloud environments use a service account and set `GOOGLE_APPLICATION_CREDENTIALS` to the key file path, or use workload identity on GKE / Cloud Run.
- Allowed hosts: `google-credentials` only sends tokens to `*.googleapis.com` and `*.run.app`; requests to any other host are rejected with an error. For other domains use `apiKey`, `http`, or `oauth`.
- OAuth: if the agent card advertises an `oauth2` security scheme with `authorizationCode` flow, `authorization_url`, `token_url`, and `scopes` are discovered automatically; you only need `client_id` (and `client_secret` if required). Tokens are persisted to disk and refreshed automatically.
- Auth validation: when loading a remote agent, Gemini CLI validates your auth configuration against the agent card's declared `securitySchemes`; if the agent requires authentication you haven't configured, an error describes what's needed. `google-credentials` is treated as compatible with `http` Bearer security schemes.
- Auth retry: all auth providers retry on `401` and `403` responses by re-fetching credentials (up to 2 retries). For `apiKey` with `!command` values, the command is re-executed on retry.
- Agent card fetching: the card is first fetched without authentication; if the endpoint returns `401` or `403`, the fetch is retried with the configured auth headers.
- This is Gemini CLI's remote agent authentication; it is distinct from authentication in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/core/remote-agents (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)

## Related

- [Remote subagents](./remote-agents.md)
