<!-- source: https://platform.claude.com/docs/en/manage-claude/admin-api-keys, https://platform.claude.com/docs/en/manage-claude/enterprise-admin-api-key-scopes / last verified: 2026-12-10 -->

# Admin API keys and tokens

Get the credential a program uses to manage a Claude Console or Claude Enterprise organization: an Admin API key or a token with the `org:admin` scope.

## Signature / Usage

```bash
# Console: token with the org:admin scope (person at a terminal)
ant profile list
unset ANTHROPIC_API_KEY
ant auth login --profile admin --admin
export ANTHROPIC_AUTH_TOKEN=$(ant auth print-credentials \
  --profile admin --access-token)
```

```text
# Claude Console: Admin keys (key starts with sk-ant-admin01-)
https://platform.claude.com/keys/admin-keys

# Claude Enterprise: Organization settings > API (key starts with sk-ant-api01-)
https://claude.ai/admin-settings/api-access

# Centralized Management (parent organization): Identity and access > API keys
https://admin.claude.com/api-keys
```

Install the `ant` CLI (latest version required) on Linux/WSL:

Adapted (not in the official docs): the official one-line `curl ... | sudo tar -xz -C /usr/local/bin` is split into download, inspect, and run, installs to the user directory without `sudo`, and stops on an unsupported architecture.

```bash
VERSION=2.18.0
OS=$(uname -s | tr '[:upper:]' '[:lower:]')
case $(uname -m) in
  x86_64) ARCH=amd64 ;;
  aarch64) ARCH=arm64 ;;
  *) echo "unsupported architecture: $(uname -m)" >&2; exit 1 ;;
esac
TMP=$(mktemp -d)
curl -fsSL -o "${TMP}/ant.tar.gz" "https://github.com/anthropics/anthropic-cli/releases/download/v${VERSION}/ant_${VERSION}_${OS}_${ARCH}.tar.gz"
tar -tzf "${TMP}/ant.tar.gz"
mkdir -p "${HOME}/.local/bin"
tar -xzf "${TMP}/ant.tar.gz" -C "${HOME}/.local/bin" ant
```

macOS: `brew install anthropics/tap/ant`. From source: `go install github.com/anthropics/anthropic-cli/v2/cmd/ant@latest` (Go 1.26.10 or later).

## Options / Props

| Organization | Credential | What it reaches |
|------|------|------|
| Claude Console | Console Admin API key (`sk-ant-admin01-...`) | Whole organization; no scopes to choose |
| Claude Console | Token with the `org:admin` scope | Whole organization; short-lived; acts as a person or service account; cannot call Claude with only this scope |
| Claude Enterprise | Enterprise Admin API key (`sk-ant-api01-...`) | What its scopes allow (see [enterprise-admin-api-key-scopes](./enterprise-admin-api-key-scopes.md)) |

| Key kind | Works with |
|------|------|
| Developer API key | APIs that call Claude (Messages, Files, Managed Agents) |
| Admin API key | APIs that manage/report on an organization (Admin API, Compliance API); cannot call Claude |

| API a Console Admin API key can call | Use it to |
|------|------|
| Admin API | Manage members, invites, workspaces, Developer API keys |
| Usage and Cost Analytics API / Usage and Cost API (legacy) | Report token usage and cost |
| Rate Limits API | Read organization rate limits and set workspace limits |
| Claude Code Analytics API | Report Claude Code productivity |
| Compliance API Activity Feed | Read organization-wide activity events (key only, not a token) |
| IP allowlist endpoints (beta) | Read and replace the IP allowlist |

## Notes

- Only a Console Admin API key (not a token) reads the Compliance API Activity Feed; only a token with the `org:admin` scope manages service accounts and federation
- Enable the Compliance API before creating a Console key that must read the Activity Feed; a key created earlier cannot read it and must be replaced
- Console key creation: **Create admin key**, name, select a key expiration, **Add**; the full secret is shown only once. A Console Admin API key created while the Safety Cases API is available to the organization can also read flagged messages and respond to Safety Cases, and that access cannot be left out, so limit who can create and hold a key
- `org:admin` token: needs the admin role (service accounts: see the WIF reference permission boundaries). For automated jobs on a platform with an identity provider, use Workload Identity Federation with a federation rule that grants `org:admin`. `--admin` adds the `org:admin` scope to the scopes a sign-in already requests; the sign-in also makes the `admin` profile the active profile in all shells
- Renew: the token in `ANTHROPIC_AUTH_TOKEN` is not renewed automatically. On 401, rerun the `export`; if it still fails, rerun `ant auth login` and `export`. Clean up with `ant profile activate default` (if another profile exists), `ant auth logout --profile admin`, or `ant auth logout --all` (removes every profile)
- Organization webhooks need an `org:admin` token scoped to the default workspace or no workspace: use `--scope "org:admin"` instead of `--admin` and another profile name such as `webhooks`
- Enterprise keys: created by the primary owner (any scope) or an organization owner (Compliance API scopes only, own organization); scopes are chosen at creation and cannot be added later; Enterprise keys do not expire. Creating a key with `delete:compliance_user_data` needs **Confirm and create key**. A key with only Compliance scopes is also called a Compliance Access Key, and one with only `read:analytics` an Analytics API key
- Enable the Compliance API (for Compliance scopes) or get Claude Enterprise Analytics API access (for `read:analytics`) before creating the key
- A key created in one organization cannot manage a different organization; a key created in claude.ai is for that organization only
- `read:compliance_user_data` covers Compliance API chat, file, project, session transcript, and organization users endpoints; Console Admin API keys cannot call the Compliance API session endpoints (403) and need a Compliance Access Key
- A call exceeding the key's scopes returns `403 Forbidden` and the message names the scopes the endpoint accepts
- Send a key or token as `Authorization: Bearer <credential>`; a key also works in `x-api-key`
- Replace a key: create a new one, switch the program and check calls succeed, then delete the old one (Console: Admin keys page; Enterprise: API settings in claude.ai)
- On Claude Models on Google Cloud (Anthropic managed) or Claude Platform on AWS, use that platform's credentials instead of an Admin API key
- Source: https://platform.claude.com/docs/en/manage-claude/admin-api-keys (retrieved 2026-12-10)

### Keys under Centralized Management

- A key that works across all organizations under a parent organization needs a parent organization enrolled in Centralized Management that includes a Claude Enterprise organization; otherwise create a key in each organization. Existing cross-organization keys from claude.ai or the Claude Console keep that access
- Create and delete them on admin.claude.com > Identity and access > API keys. Roles: Compliance API scopes need a parent organization owner; group scopes only need a parent organization owner or admin
- To replace a `read:org_audit` key, select `read:compliance_activities`, `read:compliance_user_data`, `read:compliance_org_data`, and `read:rbac_groups`; to read members, invites, or custom roles also create a `read:members` key in each organization
- A `read:analytics` key at the parent organization level is only available with Centralized Management and needs at least one organization on the Claude Enterprise plan; it reports usage and cost across the parent organization

## Related

- [enterprise-admin-api-key-scopes](./enterprise-admin-api-key-scopes.md)
- [ip-allowlist](./ip-allowlist.md)
- [admin-api](./admin-api.md)
- [user-management](./user-management.md)
- [spend-limits-api](../usage-cost/spend-limits-api.md)
- https://platform.claude.com/docs/en/manage-claude/admin-api-keys
