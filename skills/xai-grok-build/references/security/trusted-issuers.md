---
source: https://docs.grok.com/build/agents-window/security/trusted-issuers
---

# Trusted issuers

A trusted issuer is your own identity provider or backend, registered with Grok Build by an admin. Use one to sign your members in to the legacy CLI (`cursor-agent`) and the SDK on machines you run, without storing an API key. For each access token, your issuer signs one JWT (valid at most 60 seconds) that Grok Build exchanges for a short-lived access token.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/security/trusted-issuers/token-exchange (the page links to Token exchange for the request; placeholders, not real credentials):

```bash
curl -X POST https://api2.cursor.sh/auth/authority/token \
  -d grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer \
  -d client_id=authority_client_EXAMPLE \
  -d assertion=SIGNED_ASSERTION_JWT \
  -d expires_in=900
```

Flow: (1) an admin creates the issuer, scopes, lifetimes, and registers a public key; (2) your backend authenticates the member, then signs one assertion naming the member, scopes, and mint mode; (3) it posts the assertion to the token endpoint and receives an access token; (4) the member's CLI or SDK uses the token as its API key and your backend exchanges again before expiry.

## Options / Props

### Mint modes

| Mode | The token acts as | Scopes it can carry |
| --- | --- | --- |
| On behalf of a member | One active member of the team or organization that owns the issuer | Team scopes, organization scopes on an organization's issuer, and `cli:session` on a team's issuer |
| Team-level | A team that is the owner, or that belongs to the owning organization | Team API key scopes |
| Admin-owned service token | A team service account inside the owner | Team API key scopes |

### Issuer settings

| Setting | Default | Rules |
| --- | --- | --- |
| Name | None | Identifies the issuer in the dashboard |
| Allowed mint modes | None | At least one |
| Maximum token lifetime | 3,600 seconds | Set for each mode, in seconds; at most 3,600 |
| Scopes | None | 1 to 32 for each mode |
| Issue refresh tokens | Off | Member mode only |
| Maximum refresh token lifetime | 2,592,000 seconds (30 days) | Shown when refresh tokens are on; at most 30 days |
| Grant lifetime | 7,776,000 seconds (90 days) | How long Grok Build keeps the record that lets the issuer act for one member; renewed by an exchange close to expiry; at most 365 days |
| Public keys | None | Up to 5 active keys; required before the first exchange |

### Disable or delete

| Action | Effect on the issuer | Effect on existing tokens |
| --- | --- | --- |
| Disable issuer | Exchanges refused; keys kept; Enable issuer turns it back on | Tokens stop working while disabled |
| Revoke grants | Issuer stays enabled; the next exchange starts a new grant | Every access token and refresh token is revoked |
| Revoke key | The key stops verifying JWTs | Every access token and refresh token is revoked, including those from other keys |
| Revoke issuer | Permanent (this is how you delete); can't be edited or enabled again | Every access token and refresh token is revoked |

### Limits

| Limit | Value |
| --- | --- |
| Access token lifetime | 1 hour at most; set `expires_in` in the request to ask for less |
| Refresh token lifetime | 30 days at most; member mode only; off by default |
| Active signing keys | 5 per issuer |
| Scopes never available | `agent:*`, Cloud Agent scopes, `grok-bot:connect`, and `grok-bot:session` (a request returns `invalid_scope`) |

### Comparison

| | Trusted issuer | OAuth application | Trusted identity |
| --- | --- | --- | --- |
| Best for | Your backend minting tokens for your team and its members | An app any team's users can connect | A self-hosted pool controller with no stored key |
| Who approves | An admin, once | Each user, on a consent page | An admin, once |
| Acts as | A member, a team, or a service account of the owner | Any user who approves the app | One service account, for one pool controller |
| Proof | JWTs signed with a key you register | A client secret | An OIDC token from your platform |

## Notes

- Three rules: same tenant only (an issuer belongs to one team or organization), no consent step (setup is the approval), admin-set limits (no token lasts over one hour). Grok Build holds only your public keys; it doesn't fetch keys from a JWKS URL and has no issuer URL or claim mapping to configure. Register a new key before you stop signing with the old one.
- Member mode is the only mode that can sign in to the CLI and SDK and issue refresh tokens; it needs an issuer a team owns (an organization's issuer can't mint `cli:session`). The member must belong to the issuer's team (or be an admin of its organization), or to the organization for an organization's issuer; a team's issuer always works in that team. If a team the member belongs to turns off Allow personal API key creation, the issuer can't mint tokens for that member.
- Setup: Trusted issuers section of the API Keys page (https://grok.com/dashboard/api-keys); Create issuer, enter a Name, select mint modes and lifetimes, scopes (`cli:session` for CLI and SDK sign-in), copy the Client key (starts with `authority_client_`), then Manage keys or Register key to paste one public JWK. You need API key management permission for the owner. Members are named by their `user_...` ID returned as `id` by the Admin API Get Team Members endpoint.
- Edits: removing team-level or service token mode or a scope refuses tokens at next use; turning off refresh tokens or removing member mode refuses refreshes (re-enabling restores unexpired refresh tokens; Revoke grants ends them); removing a member scope drops it at the next refresh. Already-issued member-mode access tokens keep working up to an hour unless you Revoke grants. A disabled or revoked issuer can take up to 30 seconds to stop a running CLI session.
- Operate safely: keep the private key in a KMS or HSM; authenticate the member first; allow only needed modes and scopes; keep tokens short; treat refresh tokens as secrets; make your backend's egress addresses part of IP allowlists (exchanges are checked); review audit logs (each exchange and refresh is recorded; changes to trusted identities are not audited yet).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/trusted-issuers (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Token exchange](./trusted-issuers-token-exchange.md)
- [CLI sign-in](./trusted-issuers-cli.md)
- [OAuth applications](./oauth-applications.md)
- [API keys and service tokens](./api-keys.md)
- [Workload identity](./workload-identity.md)
- [Network controls](./network-controls.md)
- [Security overview](./overview.md)
