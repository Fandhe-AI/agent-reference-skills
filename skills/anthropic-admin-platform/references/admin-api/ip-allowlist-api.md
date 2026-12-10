<!-- source: https://platform.claude.com/docs/en/manage-claude/ip-allowlist-api / last verified: 2026-12-10 -->

# Manage the IP allowlist with the Admin API (beta)

Read and replace an organization's IP allowlist from your own systems. The API changes the same list as the settings page; it cannot turn the allowlist on or off (that is done in settings).

## Signature / Usage

Every request needs `anthropic-version` and `anthropic-beta: admin-ip-allowlist-2026-10-22`. Read first, then send the full list with the `ip_ranges_version` from the read (both fields required; a write replaces the whole list).

```bash
curl "https://api.anthropic.com/v1/organizations/ip_allowlist" \
  -H "authorization: Bearer $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: admin-ip-allowlist-2026-10-22"
```

```bash
curl "https://api.anthropic.com/v1/organizations/ip_allowlist" \
  -H "authorization: Bearer $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: admin-ip-allowlist-2026-10-22" \
  -H "content-type: application/json" \
  -d '{
    "ip_ranges": ["198.51.100.0/24", "203.0.113.0/24", "2001:db8::/48"],
    "ip_ranges_version": "09b7842f4c2732d8848f1d4c2fa72b037903aaa8568c48d3db55a3c7bed395a8"
  }'
```

Response shape:

```json
{
  "type": "ip_allowlist",
  "ip_ranges": ["198.51.100.0/24", "203.0.113.0/24"],
  "ip_ranges_version": "09b7842f4c2732d8848f1d4c2fa72b037903aaa8568c48d3db55a3c7bed395a8",
  "enforcement": {
    "type": "enabled",
    "admin_access": { "type": "any_address" }
  }
}
```

`enforcement` is `{ "type": "disabled" }` when the allowlist is off. The CLI equivalents are `ant beta:organization:ip-allowlist retrieve` and `ant beta:organization:ip-allowlist update --ip-range ... --ip-ranges-version ...`; SDKs expose `client.beta.organization.ip_allowlist.retrieve()` / `.update(ip_ranges=..., ip_ranges_version=...)` and send the beta header for you.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `GET /v1/organizations/ip_allowlist` | endpoint | Read the list |
| `POST /v1/organizations/ip_allowlist` | endpoint | Replace the list (`ip_ranges`, `ip_ranges_version`; all-or-nothing) |
| `enforcement.admin_access.type` | `any_address` \| `listed_addresses_only` | Where admins/owners can open the settings page to fix a bad write |

Credentials:

| Organization | Credential |
|--------------|------------|
| Claude Console | Access token with `org:admin` scope, a personal or service account key not scoped to a workspace (account has the admin role), or a Console Admin API key |
| Claude Enterprise | Enterprise Admin API key (created by the primary owner) with `read:ip_allowlist` (read), `write:ip_allowlist` (read and replace), or `read:org_audit` (read) |

Limits:

| Limit | Value |
|-------|-------|
| Ranges in the list | 1,000 |
| Ranges added plus removed in one request | 450 |
| Broadest range you can add | `/8` IPv4, `/32` IPv6 |
| Reads | 300 requests per minute per organization |
| Writes | 60 requests per minute per organization |

Errors (code in `error.details.error_code`):

| Status and code | Cause |
|-----------------|-------|
| 400 `ip_allowlist_would_lock_out` | Allowlist is on and the new list omits your address (see `current_ip`) |
| 400 `ip_allowlist_cannot_remove_last_range` | Allowlist is on and the new list is empty |
| 400 `ip_allowlist_duplicate_range` | Two entries are the same network |
| 400 `ip_allowlist_range_too_broad` | Added range broader than the limit |
| 400 `ip_allowlist_too_many_ranges` / `ip_allowlist_too_many_changes` | List or change count over the limit |
| 400 `organization_type_not_supported` | Organization type not served by these endpoints |
| 403 `ip_not_in_allowed_range` | Request address is not on the list |
| 403 `ip_allowlist_changes_disabled` | Anthropic sets this list; read-only |
| 403 `sandbox_egress_restricted` | Sent from a restricted-network Claude sandbox |
| 409 `ip_allowlist_version_mismatch` | Version no longer matches; re-read, reapply, resend |
| 409 `ip_allowlist_busy` | Another change in progress; retry after a few seconds |
| 404 | Missing beta header, wrong credential type or scope, individual Console account, or not available |
| 429 / 503 | Rate limited (`retry-after`) / list not read or saved; re-read before retrying |

## Notes

- Beta. Console organizations with an individual account must first set up an organization.
- The API only checks that the list keeps the address you send from, and only while the allowlist is on. A range you leave out is removed.
- Changes (including removals) can take up to 15 minutes to reach traffic. When moving to a new range, keep both until done: add the new one, wait about 15 minutes and confirm, move traffic, then remove the old one from an address that stays listed.
- For more than 450 changes, send several lists (add before remove, keep your own address in each).
- Ranges are normalized: `203.0.113.5/24` becomes `203.0.113.0/24`, `203.0.113.5` becomes `203.0.113.5/32`, IPv6 is lowercased and compressed. The response list is sorted as text; `ip_ranges_version` depends only on the ranges.
- After a timeout, 503 or automatic retry, an earlier attempt might have been saved: wait a few seconds and read the list before retrying.
- A write credential can admit every IPv4 address or block every covered system; store it in a secrets manager, give `read:ip_allowlist` to read-only tools, and review the list before turning the allowlist on. Console Admin API keys can all replace the list. The Compliance API Activity Feed records each range added or removed.
- Source: https://platform.claude.com/docs/en/manage-claude/ip-allowlist-api (retrieved 2026-12-10)

## Related

- [ip-allowlist.md](./ip-allowlist.md)
- [admin-api.md](./admin-api.md)
- [admin-api-keys.md](./admin-api-keys.md)
