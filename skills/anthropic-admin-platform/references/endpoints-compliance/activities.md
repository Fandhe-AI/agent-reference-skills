<!-- source: https://platform.claude.com/docs/en/api/compliance/activities/list, https://platform.claude.com/docs/en/manage-claude/compliance-api, https://platform.claude.com/docs/en/manage-claude/compliance-api-access / last verified: 2026-12-10 -->

# Activities Compliance API

Organization-wide Activity Feed: a paginated, filterable stream of compliance events (chat/project/file/artifact/admin actions, auth events, etc.) for the authenticated tenant.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/compliance/activities` | List compliance activities for the tenant (parent org or standalone org), filterable by type, actor, org, and time range |

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/activities?limit=10&order=desc&organization_ids=org_12345" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `activity_types[]` | array\<string\> | Filter by activity type (670+ types, e.g. `admin_api_key_created`, `claude_chat_created`, `org_user_invite_sent`). Cannot combine with `exclude_activity_types[]` |
| `exclude_activity_types[]` | array\<string\> | Exclude activity types. Cannot combine with `activity_types[]` |
| `actor_ids[]` | array\<string\> | Filter by actor (`user_...` IDs only). Enumerate via `GET /v1/compliance/organizations/{org_uuid}/users` |
| `user_ids[]` | array\<string\> | Alias for `actor_ids[]`; merged if both provided |
| `organization_ids[]` | array\<string\> | Filter by org ID (`org_...` or UUID, up to 20). Enumerate via `GET /v1/compliance/organizations` |
| `created_at.gt` / `gte` / `lt` / `lte` | string (RFC 3339) | Filter by creation timestamp |
| `after_id` / `before_id` | string | Pagination cursors (`last_id`/`first_id` from previous response) |
| `limit` | number | Max results (default 100, max 5000) |
| `order` | `"desc"` \| `"asc"` | Sort by `created_at`; `desc` (default) newest-first, `asc` for incremental sync |
| `x-api-key` | header, string | API key |
| **Response** `data[]` | array\<Activity\> | Each record's `type` field identifies the activity and which extra fields are present |
| `data[].id` | string | Unique activity ID, e.g. `activity_abcd1234` |
| `data[].type` | string | Activity type |
| `data[].created_at` | string | Timestamp |
| `data[].organization_id` / `organization_uuid` | string | Associated organization (UUID null for non-org-tied activities) |
| `data[].actor` | object | Discriminated union: `UserActor`, `APIActor`, `UnauthenticatedUserActor`, `AnthropicActor`, `SystemActor`, `AdminAPIKeyActor`, `ServiceAccountActor`, `ScimDirectorySyncActor`, `FederatedIdentityActor`, `FederatedActor` (external identity asserted by a cloud-provider gateway or customer-registered issuer: `provider` is `aws` / `azure` / `gcp` / `oidc`, plus `subject`), `AttestedDeviceActor` (mobile device authenticated via Apple App Attest: `external_client_id`, `kid_hash`) |
| `has_more` / `first_id` / `last_id` | boolean / string | Pagination metadata |

## Notes

- Any key with the `read:compliance_activities` scope can call this endpoint — both Compliance Access Keys and Admin API keys carrying that scope work (Admin API keys are Activity-Feed-only).
- Base URL for all Compliance API calls is `https://api.anthropic.com`; auth header is `x-api-key` (Bearer-style `Authorization: Bearer $KEY` also accepted per examples in this section).
- Rate limit: 600 requests/minute per parent organization (per organization for standalone Claude Console orgs).
- To audit a leaked key, filter `activity_types[]=compliance_api_accessed` and inspect `actor.api_key_id`.

- Some sign-in, failed sign-in and sign-out activities, and some changes to the parent organization's security settings, apply to several organizations. The feed records a copy per organization (each with its own `id`; `organization_id` / `organization_uuid` identify the organization it was copied to). A key restricted to one organization returns that organization's copies; a key for the parent organization never returns copies, even when filtering by `organization_ids[]`.
- A page can hold fewer than `limit` activities while `has_more` is `true`; keep paging until `has_more` is `false`. Activities become queryable after a short asynchronous ingestion delay: with `order=asc` and `after_id`, late-arriving rows with timestamps behind the cursor are skipped, so for at-least-once delivery re-poll an overlap window via `created_at.gte` and deduplicate by `id`.
- Source: https://platform.claude.com/docs/en/api/compliance/activities/list (retrieved 2026-12-10)

## Related

- [apps-chats.md](./apps-chats.md), [apps-projects.md](./apps-projects.md), [code.md](./code.md), [groups.md](./groups.md), [organizations.md](./organizations.md) — Compliance Access Key required for these; Activity Feed accepts Admin API keys too
