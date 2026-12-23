<!-- source: https://platform.claude.com/docs/en/manage-claude/admin-api / last verified: 2026-12-23 -->

# Admin API

Manage organization members, workspaces, invites, and API keys programmatically with the Admin API, using an Admin API key, an `org:admin` OAuth token, or a personal or service account key.

## Signature / Usage

```bash
# Accessing organization info (Admin API key)
curl --fail-with-body -sS "https://api.anthropic.com/v1/organizations/me" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21"
```

```bash
# Same call with an org:admin OAuth token
curl --fail-with-body -sS "https://api.anthropic.com/v1/organizations/me" \
  -H "authorization: Bearer $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2026-10-21"

# CLI equivalent
ant organization retrieve
```

```json
{
  "id": "12345678-1234-5678-1234-567812345678",
  "type": "organization",
  "name": "Organization Name"
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Admin API key | credential | `sk-ant-admin...`, sent in `x-api-key` or `authorization: Bearer`. Only members with the admin role can provision one |
| OAuth bearer token | credential | `org:admin` scope, sent in `authorization: Bearer`. Only admin/owner/primary owner roles can obtain one; required for service-account, federation-issuer, and federation-rule endpoints |
| Personal key / service account key | credential | Scoped to the organization, sent in `x-api-key` or `authorization: Bearer`; has the permissions of its linked account |

## Notes

- Unavailable for individual accounts; requires an organization set up in Console → Settings → Organization
- Claude Enterprise (claude.ai) organizations use the Admin API too, with an Enterprise Admin API key created in claude.ai; from the Admin API page only members, invites, and organization info apply. They can also call the Usage and Cost Analytics API (beta, `read:analytics`), groups / custom-role reads, Claude Academy enrollments (not for HIPAA-readiness organizations), project tags (beta), the Spend Limits API, the Plugins API, the Claude Tag API, the Claude Code Managed Settings API (Enterprise-only, beta), and the IP allowlist endpoints (beta; also available to Console organizations)
- The Admin API is not available to claude.ai Team plan organizations
- Admin API requests in the official examples send `anthropic-version: 2026-10-21`
- SDK: `client.organization` (Go/C#: `client.Organization`, Java: `client.organization()`, PHP: `$client->organization`); CLI: `ant organization`
- For CI and other non-interactive workloads, mint the `org:admin` token with Workload Identity Federation (see `wif-admin-api`) instead of logging in interactively
- Source: https://platform.claude.com/docs/en/manage-claude/admin-api (retrieved 2026-12-23)
- Claude Platform on AWS: only workspace create/get/list/update/archive endpoints are available; members, invites, API keys, usage/cost reports, and rate limit reports are not
- Five organization roles: `user`, `claude_code_user`, `developer`, `billing`, `admin` (owners/primary owners have all admin permissions plus can manage admins)
- New API keys can only be created through the Claude Console, not the Admin API
- Organization invites expire after 21 days with no way to modify the expiration period
- Members holding the admin role cannot be removed through the API

## Related

- [admin-api-keys](./admin-api-keys.md)
- [enterprise-admin-api-key-scopes](./enterprise-admin-api-key-scopes.md)
- [user-management](./user-management.md)
- [project-tags](./project-tags.md)
- [academy-enrollments](./academy-enrollments.md)
- [workspaces](./workspaces.md)
- [usage-cost-api](../usage-cost/usage-cost-api.md)
- [rate-limits-api](../usage-cost/rate-limits-api.md)
