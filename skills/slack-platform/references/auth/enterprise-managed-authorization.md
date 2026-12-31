---
source: https://docs.slack.dev/authentication/enterprise-managed-authorization
---

# Enterprise-managed authorization (EMA)

Enterprise Grid only: an MCP extension where IdP admins grant Slack MCP server access, replacing per-user OAuth consent with an ID-JAG exchange.

## Signature / Usage

Enable it in app settings (**OAuth and Permissions**) or in the manifest:

```yaml
oauth_config:
  is_enterprise_managed_auth_supported: true
```

1. Get an identity credential from the IdP (OIDC ID token, or a refresh token; SAML 2.0 sign-ins exchange the assertion for a refresh token).
2. Exchange it for an ID-JAG at the IdP token endpoint (if not configured, the endpoint URL may be listed in `/.well-known/oauth-authorization-server`):

Adapted (not in the official docs): the sample token, client ID and client secret are replaced with placeholders.

```http
POST /oauth2/token HTTP/1.1
Host: acme.idp.example
Content-Type: application/x-www-form-urlencoded

grant_type=urn:ietf:params:oauth:grant-type:token-exchange
&requested_token_type=urn:ietf:params:oauth:token-type:id-jag
&audience=https://mcp.slack.com/
&scope=chat:write+reactions:read
&subject_token=<id-token>
&subject_token_type=urn:ietf:params:oauth:token-type:id_token
&client_id=<client-id>
&client_secret=<client-secret>
```

3. Send the ID-JAG to `oauth.v2.user.access` as `assertion`:

```http
POST /api/oauth.v2.user.access HTTP/1.1
Host: slack.com

grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer
&assertion=eyJhbGciOiJIUzI1NiIsI…
&client_id=1234567890.2345678901
&client_secret=foobarbaz…
```

```json
{
    "token_type": "Bearer",
    "access_token": "xoxp-foo-bar-…",
    "expires_in": 3600,
    "scope": "chat:write"
}
```

## Options / Props

| IdP request parameter | Value |
| --- | --- |
| `grant_type` | `urn:ietf:params:oauth:grant-type:token-exchange` |
| `requested_token_type` | `urn:ietf:params:oauth:token-type:id-jag` |
| `audience` | `https://mcp.slack.com/` |
| `subject_token` | The identity credential |
| `subject_token_type` | `urn:ietf:params:oauth:token-type:id_token` or `urn:ietf:params:oauth:token-type:refresh_token` |
| `scope` | Optional but likely wanted; space-separated requested scopes |
| Client authentication | `client_id` / `client_secret`, or a signed `client_assertion` JWT |

| Behavior | Authorization code flow | EMA |
| --- | --- | --- |
| Tokens | Bot and user, API and MCP | User only, MCP server |
| Granting | User consents in a web form | IdP admin policy per MCP server |
| Installs | Workspace and organization | Organization only |

## Notes

- The form bodies above are wrapped for reading. Send each as one line, with every value URL-encoded.
- The sample credentials in the token exchange request are replaced with placeholders.
- Do not modify the ID-JAG; Slack rejects altered ones. The IdP response returns it in `access_token`.
- The granted scopes may differ from those requested, per IdP policy.
- Access tokens are short-lived (an hour at time of writing, may change). The IdP credential is long-lived, so re-fetch tokens with it regularly.
- Apps without SSO must first add IdP configuration and user login.
- Admin setup is covered in the Slack Help Center article on managing MCP server access through your identity provider.

## Related

- [Installing via OAuth](./oauth-installation.md)
- [Standardized app authentication](./standardized-auth.md)
