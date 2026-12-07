---
source: https://docs.grok.com/build/agents-window/cloud-agent/identity
---

# OIDC tokens

Cloud Agents can mint short-lived OIDC JWTs from the machine where the agent runs and use them to assume cloud roles or call internal services without long-lived credentials in Secrets. Agents call this API with their terminal tools.

## Signature / Usage

To have an agent mint tokens, include this in your prompt (the path is a relative docs path in the source):

```text
To mint OIDC tokens, follow the instructions at
/build/agents-window/cloud-agent/identity
```

Mint a token over the Unix socket at the path in `CURSOR_AGENT_SOCKET` (on a managed VM always `/run/cursor/api.sock`; on a self-hosted worker the path changes per claimed agent):

```bash
curl --unix-socket "${CURSOR_AGENT_SOCKET}" \
  -H 'Content-Type: application/json' \
  -d '{"aud":"sts.amazonaws.com"}' \
  http://cursor-agent/v1/tokens/oidc
```

With an optional `nonce`:

```bash
curl --unix-socket "${CURSOR_AGENT_SOCKET}" \
  -H 'Content-Type: application/json' \
  -d '{"aud":"https://oidc.example.com","nonce":"unpredictable-value"}' \
  http://cursor-agent/v1/tokens/oidc
```

Response:

```json
{
  "token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6Ii4uLiJ9...",
  "expires_at": 1785500000
}
```

## Options / Props

Request: `POST /v1/tokens/oidc` over the Unix socket. `Content-Type: application/json` is required. Maximum body size is 4 KB.

| Field | Required | Description |
| :--- | :--- | :--- |
| `aud` | Yes | Audience string your verifier checks. Printable ASCII, no whitespace, up to 512 characters. Examples: `sts.amazonaws.com`, `https://oidc.example.com`. |
| `nonce` | No | Opaque string echoed into the JWT `nonce` claim. Up to 512 characters. |
| `sub_claim` | No | Claim name to put in `sub` as `<name>:<value>`, for verifiers that only match `sub` and `aud`. Up to 64 characters. Discovery lists the supported names in `x_cursor_sub_claims_supported`; currently `team_id`, `organization_id`, and `environment_id`. Unsupported names are rejected. If the claim has no value for this agent, such as `team_id` on a personal account, the mint fails instead of falling back to the default subject. |

Response fields:

| Field | Description |
| :--- | :--- |
| `token` | Signed JWT. |
| `expires_at` | Expiration as Unix seconds. Matches the JWT `exp` claim. |

Verification endpoints (managed tokens):

| Endpoint | URL |
| :--- | :--- |
| Issuer | `https://api.cursor.com` |
| Discovery | `https://api.cursor.com/.well-known/openid-configuration` |
| JWKS | `https://api.cursor.com/keys` |

Claim token endpoints:

| Endpoint | URL |
| :--- | :--- |
| Issuer | `https://api.cursor.com/self-hosted/claims` |
| Discovery | `https://api.cursor.com/self-hosted/claims/.well-known/openid-configuration` |
| JWKS | `https://api.cursor.com/keys` |

JWT claims (header: `alg=RS256`, `typ=JWT`, plus `kid`):

| Claim | Always present | Description |
| :--- | :--- | :--- |
| `iss` | Yes | `https://api.cursor.com`, or `https://api.cursor.com/self-hosted/claims` on claim tokens. |
| `sub` | Yes | Stable owner subject: `user:<id>` or `service_account:<id>` by default, or `<claim>:<value>` (for example `team_id:123`) when the mint request set `sub_claim`. Not an email. |
| `aud` | Yes | Audience from the mint request. |
| `iat` | Yes | Issued-at, Unix seconds. |
| `nbf` | Yes | Not-before (`iat - 5`). |
| `exp` | Yes | Expiration (`iat + 300`). |
| `jti` | Yes | Unique id per mint. |
| `cloud_agent_id` | Yes | Cloud Agent id (`bcId`). |
| `nonce` | No | Present only when the mint request included one. |
| `agent_runtime` | Yes | `managed` on managed Cloud Agent VMs, `self_hosted` on Self-Hosted Machines workers. |
| `worker_id` | Self-hosted only | Id of the self-hosted worker: the worker serving the socket, or the `workerId` of a claim. |
| `owner_email` | When known | Lowercased user email. Prefer `sub` or `owner_user_id` for allowlists; email can change. |
| `owner_user_id` | When known | Grok Build user id, as a decimal string. |
| `owner_service_account_id` | When known | Service account id when a service account owns the agent. |
| `team_id` | When known | Owning team id, as a decimal string. |
| `turn_id` | When a turn is active | Id of this coding turn. Different from `cloud_agent_id`. |
| `turn_start` | When a turn is active | Run start, Unix seconds. |
| `repo_url` | When known | Primary repository in `host/path` form, such as `github.com/acme/widgets`. Hostname is lowercased, with no scheme, credentials, port, query, or `.git` suffix. On a multi-repo agent, this is only the primary repository. |
| `repo_urls` | When known | Every repository in the workspace, same form as `repo_url`. Primary repository first, then the rest sorted. Present only when the set is known complete. Missing means the set isn't known, not that there is only one repo. |
| `repo_count` | When known | Number of entries in `repo_urls`. Present exactly when `repo_urls` is. |
| `branch_name` | When known | Current branch. |
| `environment_id` | When known | Id of the Grok Build environment this run used. |
| `source` | When known | How the agent was started, such as `WEBSITE`, `API`, `SLACK`, or `AUTOMATIONS`. |
| `automation_id` | For automations | Automation id when `source` is automations. |

Errors (rate limit: at most 30 tokens per minute per claimed agent; managed VM bursts up to 5 then 25 per minute; self-hosted burst up to 10; socket accepts at most 8 connections, shared with agent metadata on a managed VM):

| HTTP | `error` | When |
| :--- | :--- | :--- |
| 400 | `invalid_json`, `invalid_aud`, `invalid_nonce`, or `invalid_sub_claim` | Bad request body |
| 404 | `not_found` | Wrong path |
| 405 | `method_not_allowed` | Not `POST` |
| 413 | `body_too_large` | Body over 4 KB |
| 415 | `invalid_content_type` | Missing or non-JSON `Content-Type` |
| 429 | `rate_limited` | Over the per-agent mint budget; honor `Retry-After` |
| 503 | `saturated` | Too many connections; honor `Retry-After` |
| 500 | `host_error` | Internal error; retry |
| 502 / 504 | `backend_unreachable` | Grok Build couldn't mint the token; retry |
| Other | `backend_error` | Grok Build rejected the mint. `400` means fix the request. `403` is fatal. `503` is retryable. |

## Notes

- Adapted from the official docs: the source trust policy allows `"api.cursor.com:sub": "user:*"` with `StringLike`, which trusts every Grok Build user whose token carries the `sts.amazonaws.com` audience; the source then says to "tighten this with an exact `sub`, such as `user:42` for one user or `service_account:<id>`" (or mint with `"sub_claim":"team_id"` to scope to a team), so the example uses the exact `sub`. Replace `user:42` with your own user, service account, or `team_id:<id>` subject.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/identity (retrieved 2026-12-07)
- This API is local to the machine running the agent and unrelated to the Cloud Agents API (which uses Grok Build API keys). It is a Grok Build feature, separate from Claude Code or Codex cloud identity features (skills `anthropic-claude-code-surfaces`, `openai-codex`).
- Tokens are valid for 5 minutes; there is no refresh endpoint. Grok Build doesn't allowlist audiences; your verifier must reject unexpected `aud`. Cache a token until it expires. Retry `429`, `503`, `500`, `502`, `504` with backoff; treat `403` as fatal. If the socket is missing right after boot, retry the connection. Claims appear only when they have a value (`turn_id` / `turn_start` absent until a coding turn starts, `branch_name` until a branch is recorded).
- Verify at least: RS256 signature with the JWKS `kid`; `iss`; `aud`; `nbf` / `exp` with small clock skew (`nbf` is 5 seconds before `iat`); `sub` or other claims your policy uses. Discovery includes `x_cursor_audience_bound: true`; it has no `authorization_endpoint` or `token_endpoint`. The older issuer document at `https://api2.cursor.sh/cloud-agent/identity` is still served, but minted tokens no longer carry that issuer.
- Error bodies carry a machine-readable code; invalid-request errors (400, 404, 405, 413, 415) also include a `usage` string.
- Self-hosted workers serve the same API when started with `--identity-socket` (`cursor-agent worker --pool gpu --identity-socket start`; omit `--pool` on My Machines workers). The flag is off by default and goes before `start`. Their tokens carry `agent_runtime: self_hosted`; the worker does not serve agent metadata.
- Claim tokens: a pool controller can get a token when it claims a pending request (before any worker starts) by adding `identityToken` (`audience` required, plus a fresh `nonce` per claim) to the claim body at `https://api.cursor.com/v0/private-workers/claim`, authenticated with its service account API key. The response carries `identityToken.token` and `identityToken.expiresAt`. Claim tokens are valid 5 minutes; if Grok Build can't issue the token, nothing is claimed. Verifiers set up for `https://api.cursor.com` reject claim tokens. Also verify `nonce`, `cloud_agent_id` = claimed `id`, `worker_id` = claimed `workerId`, `team_id`. Store `jti` or your nonce to make each token single-use.
- Trust model: the token identifies the Cloud Agent run, not a process; any process that can reach the socket can mint a token (agent, code it runs, hooks). On a self-hosted worker, any process running as the worker's OS user can mint. Anyone holding the pool's service account key can claim the team's pending requests and get tokens naming the teammate who started each one.
- AWS IAM: create an IAM OIDC identity provider with URL `https://api.cursor.com`, audience `sts.amazonaws.com`, and trust the role only for intended subjects and teams. Tighten with an exact `sub` such as `user:42` or `service_account:<id>`; to scope to a team, mint with `"sub_claim":"team_id"` and match `team_id:123`. A trust policy sees the same `aud` and `sub` on managed and self-hosted tokens. If you use network allowlists, allow `sts.amazonaws.com` (and any regional STS host). Other verifiers: GCP Workload Identity Federation, Azure federated credentials / Entra ID, Vault JWT/OIDC auth, internal APIs that validate RS256 JWTs. To confine an agent to specific repositories, pin the complete set with `repo_urls`.

Example AWS trust policy:

Adapted (not in the official docs): the trust policy matches an exact `sub` (`user:42`, the example the source gives for one user) with `StringEquals` instead of `StringLike` on `user:*`, so tokens of other users cannot assume the role.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::123456789012:oidc-provider/api.cursor.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "api.cursor.com:aud": "sts.amazonaws.com",
          "api.cursor.com:sub": "user:42"
        }
      }
    }
  ]
}
```

## Related

- [agent-metadata.md](./agent-metadata.md)
- [security-network.md](./security-network.md)
- [setup-secrets-iam.md](./setup-secrets-iam.md)
- [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)
