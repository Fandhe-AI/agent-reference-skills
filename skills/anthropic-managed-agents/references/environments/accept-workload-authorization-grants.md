<!-- source: https://platform.claude.com/docs/en/managed-agents/accept-workload-authorization-grants / last verified: 2026-12-10 -->

# Accept workload authorization grants

For teams that run an MCP server and its OAuth authorization server: accept the grants that Claude Managed Agents signs and return an access token for the calling agent. Beta.

## Signature / Usage

Anthropic sends the grant in the `assertion` parameter, without a client ID or secret. `resource` holds the value from your protected resource metadata; `scope` might be absent (line breaks added for readability):

```http
POST /token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer
&assertion=eyJhbGciOiJFUzI1NiIs...
&resource=https%3A%2F%2Fmcp.example.com%2Fmcp
&scope=tickets%3Aread
```

If every check passes, return a bearer token whose audience is restricted to `resource`. Always include `expires_in`; do not issue a refresh token (Anthropic signs a new grant to renew):

```json
{
  "access_token": "eyJhbGciOiJSUzI1NiIs...",
  "token_type": "Bearer",
  "expires_in": 300,
  "scope": "tickets:read"
}
```

If a check fails, return a standard OAuth error such as `invalid_grant` or `invalid_scope`. At the MCP server, validate the access token as any other.

## Options / Props

Before you begin: an MCP server implementing MCP authorization over streamable HTTP at a public `https` URL on the default port, and an OAuth authorization server that accepts JWT bearer requests (RFC 7523) without client authentication and lets you inspect the JWT header and claims.

Authorization server metadata to add:

| Field | Value |
|-------|-------|
| `grant_types_supported` | Add `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| `authorization_grant_profiles_supported` (optional) | Add `urn:ietf:params:oauth:grant-profile:wag` |

If your protected resource metadata lists several authorization servers, Anthropic uses the first one.

Checks to run on every grant before issuing a token:

| # | Check | Rule |
|---|-------|------|
| 1 | Issuer | `iss` exactly matches a stored customer issuer |
| 2 | Signature | Verify with the issuer's key identified by `kid`; `alg` must equal that key's `alg` (currently `ES256`). Never accept `none` or an HMAC algorithm |
| 3 | Type | `typ` header is `oauth-wag+jwt` |
| 4 | Audience | `aud` is exactly your server's issuer, as a string or the only item in an array |
| 5 | Time | Now is between `nbf` and `exp`; allow a few seconds of skew if you also check `iat` |
| 6 | Resource | `resource` identifies an MCP server this customer may use |
| 7 | Your identifier | If you use `aud_tenant`, reject a grant without it; check the account belongs to the customer `iss` identifies; issue the token for that account |
| 8 | Caller | Apply the customer's policy to the agent. Checking only the issuer lets every agent in the organization in; narrow by `workspace` or `agent_id`. Identify an agent by `iss` plus `sub`; never authorize on `nickname` |
| 9 | Scope | The caller may have the `scope` requested, or your default if absent |
| 10 | Replay | You have not accepted this `jti` before |

### Grant claims

A grant expires at most 45 seconds after issue. Ignore unrecognized claims. Decoded header:

```json
{
  "alg": "ES256",
  "typ": "oauth-wag+jwt",
  "kid": "key-..."
}
```

Decoded claims:

```json
{
  "iss": "https://identity.anthropic.com/issuers/iss_abcdefghijklmnopqrstuv",
  "sub": "wimse://identity.anthropic.com/issuers/iss_abcdefghijklmnopqrstuv/agent/agent_011CYm1BLqPXpQRk5khsSXrs",
  "aud": ["https://auth.example.com"],
  "iat": 1796745600,
  "nbf": 1796745585,
  "exp": 1796745645,
  "jti": "K7QZ3M2XVBN4WJ5RT6YHCD2PLE",
  "tenant": "iss_abcdefghijklmnopqrstuv",
  "workspace": "wrkspc_01JwQvzr7rXLA5AGx3HKfFUJ",
  "agent_id": "agent_011CYm1BLqPXpQRk5khsSXrs",
  "nickname": "Ticket triage",
  "platform": "managed_agents",
  "scope": "tickets:read"
}
```

| Claim | Set by | Value |
|-------|--------|-------|
| `iss` | Anthropic | The customer's issuer URL; the trailing ID is opaque |
| `sub` | Anthropic | Agent identifier built from `tenant` and `agent_id` |
| `aud` | Your metadata | Array containing only your server's issuer URL, exactly as in your metadata |
| `iat`, `nbf`, `exp`, `jti` | Anthropic | Issue time, not-before, expiry, unique ID |
| `tenant` | Anthropic | The ID at the end of `iss` |
| `workspace` | Anthropic | ID of the workspace the session runs in |
| `agent_id` | Anthropic | The calling agent; for an inline agent or outcome evaluation, the session's agent |
| `platform` | Anthropic | `managed_agents` |
| `nickname` | Customer | Agent name truncated to 64 characters; might be absent |
| `scope` | Customer | Scope configured on the customer's credential, if any |
| `aud_tenant` | Customer | Your identifier for the customer's account, if the credential includes one |

### Signing keys

Fetch signing keys only after `iss` matches a stored customer issuer. Read `/.well-known/openid-configuration` under that URL, check its `issuer` equals the URL, and fetch keys at its `jwks_uri`. Anthropic rotates keys, so refresh regularly and whenever a grant has an unknown `kid`.

## Trust a customer issuer

Once per customer:

1. Tell the customer which scopes to request; if customers can have several accounts, give each an identifier (e.g. `acme-prod`) to set as `aud_tenant`.
2. Get the issuer URL (starts with `https://identity.anthropic.com/issuers/`) through a channel where you can confirm the customer's identity.
3. Store the full URL with that customer's account(s).
4. Give the customer a way to decide what their agents may do: one policy for all agents, or narrowed by workspace or agent ID.

## Notes

- Beta, available by request (request access to test your server). Beta header `managed-agents-2026-04-01`; Claude API only. Not eligible for ZDR (except self-hosted under Legacy ZDR) or HIPAA.
- Covers Claude Managed Agents only. Claude Tag tokens have a different format and do not pass these checks; the official page points to https://claude.com/docs/claude-tag/admins/federated-access/authorization-server for those.
- The page distinguishes the customer issuer (an Anthropic URL identifying the organization running the agents) from your server's issuer (identifying your authorization server).
- Format is based on the Workload Authorization Grant draft specification. For grants signed by a self-hosted deployment, see `../self-hosted/accept-workload-authorization-grants.md`.
- Source: https://platform.claude.com/docs/en/managed-agents/accept-workload-authorization-grants.md (fetched 2026-12-10)

## Related

- [Workload authorization grants](./workload-authorization-grants.md)
- [Vaults](./vaults.md)
- [Self-hosted: accept workload authorization grants](../self-hosted/accept-workload-authorization-grants.md)
- [Self-hosted agent identity](../self-hosted/agent-identity.md)
