---
source: https://docs.grok.com/build/agents-window/security/workload-identity
---

# Workload identity

Workload identity lets a machine prove who it is with a short-lived, signed OIDC token in place of a stored secret. Grok Build supports it in two directions: Cloud Agents to your systems, and your systems to Grok Build (a self-hosted pool controller).

## Signature / Usage

Point the pool controller at a file that holds the identity token:

```bash
cursor-agent worker controller \
  --spawn ./spawn.sh \
  --identity-token-file /var/run/secrets/tokens/cursor \
  --team-id YOUR_TEAM_ID \
  --pool my-pool \
  --repository https://github.com/your-org/your-repo
```

A custom controller can call the exchange endpoint directly:

```bash
curl -X POST https://api.cursor.com/v0/private-workers/federated-token \
  -H "Content-Type: application/json" \
  -d '{
    "identityToken": "YOUR_OIDC_TOKEN",
    "teamId": 12345,
    "poolName": "my-pool"
  }'
```

Response:

```json
{
  "token": "POOL_CONTROLLER_TOKEN",
  "expiresAt": "2026-06-01T12:00:00.000Z"
}
```

## Options / Props

| Direction | Who presents the token | Who verifies it | Use it to |
| --- | --- | --- | --- |
| Grok Build to your systems | A Cloud Agent | Your cloud or service | Give agents access to AWS, GCP, Azure, Vault, or an internal API without storing cloud keys in Secrets |
| Your systems to Grok Build | Your workload | Grok Build | Run a self-hosted pool controller without a service account API key |

### Identity token requirements

| Property | Requirement |
| --- | --- |
| Format | A JWT signed with `RS256` by the issuer named in the trusted identity |
| `iss` and `sub` | Exactly match a trusted identity for the pool |
| `aud` | `https://cursor.com/private-workers`, as the only audience |
| Lifetime | `exp` minus `iat` is 1 hour at most; both claims required |
| Reuse | Each token is exchanged once; mint a new one for each exchange |

### Choosing a credential

| You need | Use |
| --- | --- |
| A script or service to call Grok Build's APIs | An API key with only the permissions it needs |
| Shared automation not tied to a person | A service account |
| Your application to act for users who approve it | An OAuth application |
| Your own backend to mint short-lived tokens for your team and members | A trusted issuer |
| Agents to reach your cloud | OIDC tokens (Cloud Agent identity) |
| A pool controller with no stored key | A trusted identity |

## Notes

- Cloud Agents to your systems: a Cloud Agent mints an OIDC token from its machine; Grok Build signs it with claims about the agent's owner, team, and run; your cloud verifies it against Grok Build's OIDC discovery document. Require the `cloud_agent_id` claim in policies meant for a running Cloud Agent, and match the full `repo_urls` set rather than `repo_url` alone.
- A trusted identity belongs to the team that adds it and lets one pool controller run one named pool, acting as one of that team's agent service accounts, for listed repositories. The token works only for that pool's controller requests. It is not a trusted issuer.
- Add under Trusted identities in the self-hosted pool settings of the Grok Dashboard (https://grok.com/dashboard/cloud-agents/machines/pools); a worker must already run in the named pool, an agent service account must exist, and the pool must be bound to repositories. Issuer and subject are matched exactly (no wildcards); the issuer must be an `https` URL on a public DNS name with lowercase host and no port, credentials, query, or fragment; its OpenID discovery document at `/.well-known/openid-configuration` must name the same issuer, and `jwks_uri` must be `https` on the issuer's host, reachable without redirects. The `default` pool can't be used. A new identity admits no repositories until listed. Editing an identity invalidates earlier tokens.
- `--identity-token-file` needs `--team-id` and exactly one named `--pool`, plus `--repository`; it can't be combined with `--api-key`, `--all-pools`, or `--warm-idle`. On Kubernetes, a projected service account token with the `https://cursor.com/private-workers` audience and expiry of 1 hour or less keeps the file fresh.
- A pool-controller token expires at the earlier of the identity token's `exp` and 1 hour. The exchange endpoint is rate limited (`429` carries `Retry-After`); a refused token returns `401` with the same message for every cause.
- Revoke by deleting the identity under Trusted identities. Archiving or suspending the service account revokes access. Changes to trusted identities don't appear in audit logs yet.
- Require trusted identities (under Pool credentials) makes Grok Build refuse pool workers and controllers signing in with a service account API key or a token made from one; move every controller first, since `--warm-idle` and `--all-pools` controllers can't use a trusted identity.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/workload-identity (retrieved 2026-12-07)

## Related

- [Trusted issuers](./trusted-issuers.md)
- [API keys and service tokens](./api-keys.md)
- Service accounts (https://docs.grok.com/build/agents-window/account/enterprise/service-accounts; added to this skill in a later split PR)
- [Security overview](./overview.md)
