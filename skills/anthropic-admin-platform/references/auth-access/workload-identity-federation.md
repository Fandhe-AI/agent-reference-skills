<!-- source: https://platform.claude.com/docs/en/manage-claude/workload-identity-federation / last verified: 2026-12-10 -->

# Workload Identity Federation

WIF lets your workloads authenticate to the Claude API with short-lived OIDC tokens instead of long-lived `sk-ant-...` API keys, exchanged from an identity provider (IdP) you already operate.

## Signature / Usage

```bash
# 1. Acquire your IdP's JWT.
JWT=$(cat /var/run/secrets/anthropic.com/token)

# 2. Exchange it for a short-lived Anthropic access token.
RESPONSE=$(curl -sS https://api.anthropic.com/v1/oauth/token \
  -H "content-type: application/json" \
  -d @- <<JSON
{
  "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
  "assertion": "$JWT",
  "federation_rule_id": "fdrl_...",
  "organization_id": "00000000-0000-0000-0000-000000000000",
  "service_account_id": "svac_...",
  "workspace_id": "wrkspc_..."
}
JSON
)
ACCESS_TOKEN=$(jq -r .access_token <<<"$RESPONSE")

# 3. Call the API with the access token.
curl -sS https://api.anthropic.com/v1/messages \
  -H "authorization: Bearer $ACCESS_TOKEN" \
  -H "anthropic-version: 2026-10-21" \
  -H "content-type: application/json" \
  -d '{"model": "claude-opus-5-5", "max_tokens": 1024, "messages": [{"role": "user", "content": "Hello, Claude"}]}'
```

## Options / Props

| Concept | ID prefix | Description |
|---------|-----------|--------------|
| Service account | `svac_...` | Non-human identity a federated token acts as; org-level, every service account is a member of the default workspace; add it to any other workspace to act there |
| Federation issuer | `fdis_...` | Registers an OIDC IdP: `issuer_url` (exact `iss` claim) + `jwks` source (`discovery` / `explicit_url` / `inline`) |
| Federation rule | `fdrl_...` | Bridges issuer to service account: `match` (subject_prefix / audience / claims / CEL condition), `target`, `oauth_scope` (default `workspace:developer`), `token_lifetime_seconds` (60–86400, default 3600) |

## Notes

- This is the Claude API's own WIF surface (`POST /v1/oauth/token`, `sk-ant-oat01-...` tokens, `fdrl_`/`fdis_`/`svac_` resource IDs on `platform.claude.com`), distinct from OpenAI's separate Workload Identity Federation implementation under `openai-platform-ops`.
- How it works: (1) IdP issues JWT to workload, (2) SDK exchanges JWT at `POST /v1/oauth/token` (RFC 7523 jwt-bearer grant) for `sk-ant-oat01-...` token, (3) SDK sends token on every request and refreshes before expiry.
- Setup uses the **Connect workload** wizard in Claude Console (Settings → Workload identity): choose provider, fill guided fields, optionally verify issuer, then test the connection (15-minute window).
- Credential precedence (highest to lowest): constructor args → `ANTHROPIC_API_KEY`/`ANTHROPIC_AUTH_TOKEN` → `ANTHROPIC_PROFILE` → federation env vars → active profile. `ANTHROPIC_API_KEY` shadows federation entirely — unset it when migrating.
- Migration path: configure federation in parallel with the API key, confirm via `ant auth status` which credential wins, unset `ANTHROPIC_API_KEY` everywhere, then revoke the key.
- Token lifetime is the lesser of the rule's `token_lifetime_seconds` and twice the remaining IdP JWT lifetime (never less than 60s). SDKs refresh on a two-tier schedule: advisory refresh at expiry−120s, mandatory refresh at expiry−30s.
- Each federated token is scoped to one workspace. If the rule is enabled for one workspace, the token is scoped to it; if enabled for all workspaces or more than one, the exchange request must set `workspace_id` (CLI: `ANTHROPIC_PROFILE` pointing at a federation profile that sets `workspace_id`); the exchange also fails if the service account is not a member of that workspace. Tokens follow the workspace's rate limits and usage attribution
- Issuer and JWKS URLs Anthropic fetches must be `https`, port 443, public DNS hostname resolving to public IPs (no IP literals). In `explicit_url` and `inline` modes the `issuer_url` is compared as a string and may be an internal hostname
- A rule's `match` needs at least one of `subject_prefix`, `claims`, or `condition`; all configured matchers must pass. `subject_prefix` is exact or a prefix with trailing `*`. Rules are evaluated by ID (the client names the rule; no implicit search)
- Some product flows lock the rule scope (the MCP tunnels create-tunnel modal creates rules scoped to `workspace:manage_tunnels`)
- Connect workload wizard (Console > Workload identity): tiles for GitHub Actions, AWS, Google Cloud, Microsoft Entra ID, Kubernetes, or **Custom OIDC** (SPIFFE, Okta); prefills `oauth_scope=workspace:developer` and `token_lifetime_seconds=600`; the API default when omitted is 3,600
- Single-use tokens: identity tokens that carry a `jti` claim are single-use by default; a repeated JWT fails with `jti_reused` on the authentication history page. Mint a fresh JWT per exchange and rotate the token file before each refresh
- Zero-argument SDK clients are recommended for production: inject `ANTHROPIC_FEDERATION_RULE_ID`, `ANTHROPIC_ORGANIZATION_ID`, `ANTHROPIC_SERVICE_ACCOUNT_ID`, `ANTHROPIC_WORKSPACE_ID`, and `ANTHROPIC_IDENTITY_TOKEN_FILE`
- Source: https://platform.claude.com/docs/en/manage-claude/workload-identity-federation (retrieved 2026-12-10)
- Identity providers with dedicated guides: AWS, Google Cloud, Microsoft Entra ID, GitHub Actions, Kubernetes, SPIFFE, Okta.

## Related

- [authentication.md](./authentication.md)
- [wif-admin-api.md](./wif-admin-api.md)
- [wif-reference.md](./wif-reference.md)
- [wif-aws.md](./wif-aws.md)
- [wif-azure.md](./wif-azure.md)
- [wif-gcp.md](./wif-gcp.md)
- [wif-github-actions.md](./wif-github-actions.md)
- [wif-kubernetes.md](./wif-kubernetes.md)
- [wif-okta.md](./wif-okta.md)
- [wif-spiffe.md](./wif-spiffe.md)
