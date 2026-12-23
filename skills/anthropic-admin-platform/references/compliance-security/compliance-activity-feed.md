<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-activity-feed / last verified: 2026-12-23 -->

# Query the Activity Feed

Retrieve, filter, and paginate your organization's Compliance API Activity Feed. Records every authentication, chat, file, project, administrative, and platform action, in reverse chronological order. Queryable within 1 minute of occurring; retained for 6 years. Required scope: `read:compliance_activities`.

## Signature / Usage

```bash
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/activities" \
  --data-urlencode "activity_types[]=claude_file_uploaded" \
  --data-urlencode "activity_types[]=claude_chat_created" \
  --data-urlencode "created_at.gte=2026-04-01T00:00:00Z" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21"
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `activity_types[]` | string (repeatable) | Filter by activity type; hundreds of distinct values (see API reference) |
| `actor_ids[]` | string (repeatable) | Filter by actor (user) ID |
| `organization_ids[]` | string (repeatable) | Filter by organization |
| `created_at.gte` / `.gt` / `.lte` / `.lt` | RFC 3339 timestamp | Time window bounds |
| `limit` | integer | Default 100, max 5,000 |
| `after_id` / `before_id` | string (opaque cursor) | Cursor pagination; only one may be set per request |

## Notes

- Newest first, ties broken by activity ID. Two pagination schemes exist across the Compliance API: Activities and chats use cursor (`after_id`/`before_id`); organizations/users/roles/groups/projects/sessions use page token (`page`/`next_page`). Local and remote session list endpoints return sessions newest first and messages oldest first by default; they return `next_page` without `has_more`, so stop when `next_page` is `null`.
- Pass `last_id` as `after_id` to advance to older entries; pass `first_id` as `before_id` to return to newer entries. Stop when `has_more` is `false`.
- Cursors are safe to reuse on retry: a failed request (5xx/timeout) does not advance your position.
- The `actor` field is a discriminated union (`user_actor`, `api_actor`, `admin_api_key_actor`, `unauthenticated_user_actor`, `anthropic_actor`, `system_actor`, `scim_directory_sync_actor`); build forward-compatible handlers that pass through unrecognized `type`/`actor.type` values.

### Activities copied to each organization

- Sign-ins, sign-outs, and some setting changes are recorded once for the parent organization; the feed also records a copy (own `id`, `organization_id` = the linked organization) for each linked organization the activity applies to. A key restricted to one organization reads its copies; a key for the parent organization never returns copies, even with `organization_ids[]` (leave that filter out to read originals). The feed does not backfill copies: activities from before December 2026 have none.
- To read an organization's sign-ins and sign-outs, use a key restricted to it; activities recorded for a member on a domain you have not verified have placeholders (`ip_address` `0.0.0.0`, `user_agent` `UNKNOWN`, `null` previous / current values in `claude_user_settings_updated`).
- A page can hold fewer than `limit` activities while `has_more` is `true`; keep paging until `has_more` is `false`.

| Activity | Types | Organizations that get a copy |
| --- | --- | --- |
| Sign-in or sign-out | `sso_login_succeeded`, `magic_link_login_succeeded`, `social_login_succeeded`, `user_logged_out` | The member's organizations |
| Failed sign-in | `sso_login_failed`, `magic_link_login_failed` | The organizations of the member with that email address |
| Security setting change | `org_sso_toggled`, `org_domain_sso_enforcement_updated`, `org_connector_domain_guard_updated`, `org_compliance_api_settings_updated` | Every organization the setting applies to |

### Activities that belong to an account

- Activities tied to a member's account (`organization_id` is `null`) are recorded only for members whose email address is on a domain the parent organization has verified: `magic_link_login_succeeded`, `social_login_succeeded`, `user_logged_out`, `account_deleted`, `trusted_device_enrolled` / `_credential_rotated` / `_revoked`, `step_up_authentication_succeeded` / `_failed`, `step_up_credential_enrolled`, `claude_user_settings_updated`. SSO sign-ins (`sso_login_*`) are unaffected. Until about 17:00 UTC on November 13, 2026 the feed recorded them for all members; earlier activities stay.
- Only a key for the parent organization returns them. Each subdomain is verified separately (`example.com` does not cover `eu.example.com`); recording starts when a domain is verified, with no backfill. Verifying a domain on a parent that requires SSO makes that domain require SSO too.

### Other notes

- `filename` and `title` fields on file, project document, and artifact activities are always `null`, an empty string, or omitted (as of September 24, 2026, including earlier activities). Look names up by ID via the metadata endpoints in `compliance-content-data.md` with `read:compliance_user_data`; not possible after deletion.
- Consent activities (`user_consent_recorded`, `user_consent_revoked`) are returned only when they have an `organization_id`, whenever they were recorded.
- `platform_telemetry_destination_created` / `_updated` record only the scheme, host and port of each destination URL (activities recorded before this change keep the whole URL; Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview).
- On the `platform_memory_*` activities an `ip_address` of `0.0.0.0` means no client address was recorded; it does not show whether the user or Anthropic acted.
- `system_actor` (field `service`, nullable) denotes automated Anthropic processing; `user_actor` can also appear for processes Anthropic runs on a user's behalf. Memory activities from the bulk memory migration carry `system_actor` with `service` `memory-migration`.
- Activities show Microsoft Purview sensitivity labels (MIP labels) of files members upload to a chat or project (beta); see `compliance-content-data.md`.
- `ccr_session_deleted` can arrive hours or days late (re-query older windows and deduplicate on `id`). Retention-policy deletions of chats, projects, and published artifacts record no `*_deleted` activity; `claude_*_viewed` means an app loaded content, not that a person viewed it.
- Source: https://platform.claude.com/docs/en/manage-claude/compliance-activity-feed (retrieved 2026-12-23)

## Related

- [compliance-api.md](./compliance-api.md)
- [compliance-content-data.md](./compliance-content-data.md)
- [compliance-integration-patterns.md](./compliance-integration-patterns.md)
- [compliance-errors.md](./compliance-errors.md)
