# security

| Name | Description | Path |
| --- | --- | --- |
| Security overview | The four access control questions (identity, credentials, origin, and audit) and where admins manage them | [overview.md](./overview.md) |
| API keys and service tokens | Owners, permissions, expiry, and rotation of API keys for scripts and integrations | [api-keys.md](./api-keys.md) |
| Session management | Viewing and ending sessions, and signing members out | [sessions.md](./sessions.md) |
| Network controls | The IP allowlist and network access settings that limit where members and agents can reach | [network-controls.md](./network-controls.md) |
| OAuth applications | Registering OAuth 2.0 authorization code and PKCE applications, and their consent and tokens | [oauth-applications.md](./oauth-applications.md) |
| Trusted issuers | Letting your own backend mint short-lived tokens through JWTs signed for Grok Build | [trusted-issuers.md](./trusted-issuers.md) |
| Trusted issuer token exchange | Signing assertions, the token endpoint's JWT bearer and refresh grants, and their errors | [trusted-issuers-token-exchange.md](./trusted-issuers-token-exchange.md) |
| Sign in to the CLI with a trusted issuer | Signing members in to the CLI through a trusted issuer and refreshing its tokens | [trusted-issuers-cli.md](./trusted-issuers-cli.md) |
| Workload identity | Secret-free authentication with short-lived OIDC tokens, in both directions | [workload-identity.md](./workload-identity.md) |
