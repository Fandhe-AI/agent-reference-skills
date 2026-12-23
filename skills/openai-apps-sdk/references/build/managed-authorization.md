# Managed authorization

ChatGPT supports the MCP Enterprise-Managed Authorization (EMA) extension: members use a plugin without a separate sign-in, because ChatGPT sends your OAuth token endpoint an Identity Assertion JWT Authorization Grant (ID-JAG) signed by OpenAI or Okta. Beta for selected plugins in eligible ChatGPT Business and Enterprise workspaces.

## Signature / Usage

Authorization server metadata (`/.well-known/oauth-authorization-server`):

```json
{
  "issuer": "https://auth.example.com",
  "token_endpoint": "https://auth.example.com/token",
  "grant_types_supported": [
    "authorization_code",
    "refresh_token",
    "urn:ietf:params:oauth:grant-type:jwt-bearer"
  ],
  "client_id_metadata_document_supported": true,
  "token_endpoint_auth_methods_supported": ["private_key_jwt"]
}
```

Token request (`application/x-www-form-urlencoded` POST, decoded, with `private_key_jwt`):

```text
grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer
assertion=<signed ID-JAG>
resource=https://mcp.example.com/mcp
client_id=https://chatgpt.com/oauth/client.json
client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
client_assertion=<signed OAuth client assertion>
```

Decoded payload of an OpenAI-issued assertion:

```json
{
  "iss": "https://auth.openai.com/issuers/ws_example",
  "sub": "u_7f83b2e1",
  "email": "user@example.com",
  "email_verified": true,
  "aud": "https://auth.example.com",
  "client_id": "https://chatgpt.com/oauth/client.json",
  "resource": "https://mcp.example.com/mcp",
  "aud_tenant": "org_123",
  "scope": "read",
  "iat": 1800000000,
  "exp": 1800000300,
  "jti": "f107521a5c674b9ea0d3c0cbee35e502"
}
```

Token response:

```json
{
  "access_token": "<access_token>",
  "token_type": "Bearer",
  "expires_in": 3600,
  "scope": "read"
}
```

## Options / Props

| OAuth configuration | What ChatGPT sends to the token endpoint |
|------|-------------|
| Client secret | Registered client ID and secret, `client_secret_basic` or `client_secret_post` |
| `private_key_jwt`, or `none` with both CIMD and signed assertions | `https://chatgpt.com/oauth/client.json` as client ID plus a signed `client_assertion` |
| `none` with CIMD but no signed assertions | `https://chatgpt.com/oauth/public-client.json` as client ID |
| `none` without CIMD (`false` or omitted) | The client ID your server issued at registration, including DCR IDs |

| Identity source | Admin setup |
|------|-------------|
| OpenAI-issued | Copy the workspace Issuer URL (`https://auth.openai.com/issuers/{workspace_id}`) from ChatGPT into your app's organization settings; signs with or without SSO |
| Okta-issued | For members signing in through Okta SAML SSO: link the ChatGPT AI agent to the SAML app, configure your resource in Okta Cross App Access, register the Okta issuer in your app |

## Notes

- Setup: start from a remote MCP server that supports OAuth over HTTPS (managed authorization is used for tools that require OAuth). Set Protected Resource Metadata `resource` to the server's canonical URL and list your issuer in `authorization_servers`; publish `issuer` and `token_endpoint` with the same URLs as in the plugin configuration (including paths and trailing slashes); add `urn:ietf:params:oauth:grant-type:jwt-bearer` to `grant_types_supported` alongside existing flows.
- `assertion` audience is your issuer URL; `client_assertion` (verified with `jwks_uri` from ChatGPT's client metadata) audience is your token endpoint.
- OpenAI signing keys: `https://auth.openai.com/.well-known/jwks.json`; issuer discovery documents are available per workspace. Match the discovery `issuer` exactly to the registered URL.
- Verify every ID-JAG and return `invalid_grant` if any check fails: (1) match `iss` to the registered issuer before fetching keys, require `typ` `oauth-id-jag+jwt` and `alg` `RS256`, verify with the key for `kid`; (2) `aud` contains only your issuer URL and `resource` matches the requested MCP server; (3) authenticate the client (secret or `client_assertion` signature) and match `client_id`; (4) check `iat` / `exp` (OpenAI assertions last five minutes) and accept each `iss` + `jti` pair only once; (5) find exactly one organization that trusts `iss`, including `aud_tenant` when present or required; (6) match `iss` and `sub` to a single active account, and require `email_verified` to be `true` when matching by email.
- Okta-issued assertions: use the customer's registered Okta issuer keys and apply the same audience, resource, client, lifetime, and reuse checks.
- Grant only the scopes allowed by the signed `scope` claim, the member's permissions, and organization policy; set `expires_in` to a positive number of seconds.
- Changes to OAuth metadata can change which client ID ChatGPT uses; update allowlists and Okta resource connections.
- Publish an admin setup article (issuers and plans, roles, domain/SSO requirements, where to register and revoke trust, whether a Tenant ID is needed). If the issuer alone identifies the organization, admins can leave Tenant ID blank and `aud_tenant` is omitted.
- Beta access request: https://openai.com/form/managed-authorization-waitlist/
- Source: https://developers.openai.com/plugins/build/managed-authorization (retrieved 2026-12-23).

## Related

- [Authentication](./auth.md)
- [Package your plugin](./package-plugin.md)
