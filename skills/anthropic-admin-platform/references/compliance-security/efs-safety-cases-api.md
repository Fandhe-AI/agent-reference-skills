<!-- source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-cases-api / last verified: 2026-12-23 -->

# Safety Cases API (EFS, beta)

HTTP API (part of the Compliance API, Claude Platform only) for reading and responding to Safety Cases and Safety Notices from Enterprise Frontier Safeguards (EFS). Beta. Send the `anthropic-version` header on every request; retry later after a 429 or 503.

## Signature / Usage

Poll for Safety Cases (store the largest `updated_at` you read and send it as `updated_at[gte]` next run; leave it out on the first run):

```bash
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/review/cases" \
  --data-urlencode "updated_at[gte]=2026-11-23T18:15:34Z" \
  -d "order_by=updated_at" \
  -d "order=asc" \
  -d "limit=100" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

| Endpoint | Purpose |
| --- | --- |
| `GET /v1/compliance/review/cases` | List Safety Cases (filter `updated_at[gte]`, `order_by`, `order`, `limit`, `page`); returns cases opened, closed, or given a Safety Notice since that time |
| `GET /v1/compliance/review/cases/{case_id}` | Read one Safety Case |
| `GET /v1/compliance/review/notices` | List Safety Notices (send `created_at[gte]` and `order=asc`; no `updated_at` / `order_by`; notices never change) |
| `GET /v1/compliance/review/items/{item_id}` | Read a flagged message (`item_id` from `transcripts[]`) with an access token; read and save it by `content_expires_at` (at most 28 days after `created_at`) |
| `POST /v1/compliance/review/cases/{case_id}/respond` | Respond within 7 calendar days of `created_at` |

Scopes (granted automatically to a Console Admin API key created while the API is available to your organization): `read:compliance_review_cases` (list and read cases and notices, never prompts or responses) and `write:compliance_review_cases` (respond).

Reading a flagged message (Claude API) needs an access token with the `flagged_messages:read` scope and the Console admin role: get it with `ant auth login --profile flagged-messages --scope flagged_messages:read` (this makes it the active profile) or Workload Identity Federation with that scope. An access token cannot read a message sent with a user profile (404). Message reads are limited to 40 per minute on Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed), and only messages listed by your Safety Cases can be read.

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/review/items/msg_01XFDUDYJgAACzvnptvVoYEL" \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21"
```

Respond body: `determination` (required, `violation` or `no_violation`), `policy_categories` (required with `violation`: one to four categories such as `cyber`, or `other`; `benign` and `undetermined` return 400; omit or empty with `no_violation`), `verdicts` (optional per-message list: `item_id`, `determination`, `policy_category`).

| `status.reason.type` (closed case) | Meaning |
| --- | --- |
| `responded` | Anthropic has your response |
| `window_ended` | No valid response within 7 calendar days of `created_at` |
| `ended_by_anthropic` | Anthropic ended the case earlier |

| Safety Notice `kind.type` | Meaning |
| --- | --- |
| `response_requested` | Respond to the Safety Case (`respond_by` is `null` if no deadline) |
| `warning` | A warning |
| `question` | Answer through your Anthropic account team |

## Notes

- Get access: turn on the Compliance API, then create a Console Admin API key (organization admin, no scopes to select) while the API is available to your organization; earlier keys never gain access. The key reaches only its own organization's Safety Cases (even under a parent organization; reading a flagged message needs an access token) and is a full Console Admin API key, so limit who can create and hold them. Test: list cases; 200 (even empty) = works, 401/403/404 = recreate key. You get Safety Cases only for workspaces without Anthropic Human Review.
- Without a Case bucket (Safety Case and Transcript storage) you get no Safety Cases for messages with a user profile. An access token can't read such a message (404); some Enterprise Admin API keys can in some organizations, with the `anthropic-user-profile-id` header.
- Other keys: `read:org_audit` reads only the key's own organization's Safety Cases and Safety Notices, and only if that organization has a parent organization; flagged messages are readable in some organizations with `read:org_audit` or `read:compliance_user_data` (some of these reach every organization under the parent). A Compliance Access Key therefore does not reach all Safety Cases API endpoints. Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-cases-api (retrieved 2026-12-23)
- Polling: read every page via `next_page` -> `page` until `null` (pages can be short or empty); don't keep `next_page` between runs (400 if filters differ); update your copy by `id`; filter on `updated_at`, not `created_at`. Accept unknown fields, `policy_categories`, `enforcement_action` types, and close reasons.
- A response closes the case and can't be changed; the same response again returns 200 (safe retry); any other valid response to a closed case returns 400 `case_closed`. Anthropic counts the first response whether it arrives via the API or as a file.
- Read-message errors: 404 (expired, no longer flagged, or message reads not enabled; may be temporary), 503 (retry; check the customer-managed key), 400 with `error.details.error_code` `cmek_key_disabled` / `storage_bucket_unreadable` / `customer_storage_refusal_unattributed`. A message with `details.content` `null` has `content_unavailable_reason.type` `not_captured` or `stored_copy_unavailable`. `actor` is `user_actor`, `api_actor`, `service_account_actor`, or `null`.
- The same Safety Cases can be written as Safety Case files to your bucket (differences: no `type` / `organization_id`, adds `schema_version` and object keys, whole-second times).
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-cases-api (retrieved 2026-12-23)
- Not collected here (see the official pages): `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/flagged-cases` (review process), `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-case-files` (file formats). The page also gives CLI (`ant beta:compliance:review:cases ...`) and SDK examples.

## Related

- [efs-overview.md](./efs-overview.md)
- [efs-customer-owned-storage.md](./efs-customer-owned-storage.md)
- [compliance-api.md](./compliance-api.md)
- <https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/flagged-cases>
- <https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-case-files>
