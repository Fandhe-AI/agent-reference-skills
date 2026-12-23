<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-errors / last verified: 2026-12-23 -->

# Handle Compliance API errors

Every Compliance API error response, organized by HTTP status code, with cause and fix. Errors follow the standard Anthropic error format: non-2xx status, `request-id` header, JSON body with `error.type` and `error.message`. Match on `error.type`, not the message string.

## Signature / Usage

```json
{
  "error": {
    "type": "permission_error",
    "message": "Missing required scopes. Got: ['read:compliance_activities'] Needed: ['read:compliance_user_data']"
  }
}
```

## Options / Props

| Status | Retry? | When |
| --- | --- | --- |
| 400 Bad Request | No | Fix the request and resend |
| 401 Unauthorized | No | Fix or rotate the key |
| 403 Forbidden | No | Add the missing scope or use the right key type |
| 404 Not Found | Usually no | Resource deleted or never existed; exception: `pending` remote session |
| 409 Conflict | No | Resolve the conflict (e.g. detach chats) then retry |
| 429 Too Many Requests | Yes, after `retry-after` | Do not advance cursor |
| 500 Internal Server Error | Depends on `x-should-retry` header | |
| 502/503/504/529 | Yes, with backoff | Transient |

## Notes

- 400: invalid timestamp (must be RFC 3339), invalid `limit`, or invalid pagination cursor (treat cursors as opaque; never construct from object IDs).
- 401: missing/invalid/revoked `x-api-key`.
- 403: scope mismatch — message lists `Got:` vs `Needed:`. Common causes: Compliance Access Key created without the needed scope, or an Admin API key (fixed `read:compliance_activities` only) used against a content/org/delete endpoint. Scopes are immutable; create a new key.
- 404: chat/file/project/project-document/remote-session/organization/role/group not found, or organization settings not yet enabled for the parent. Remote session messages 404 transiently while `status` is `pending`.
- 400 (sessions): the local session list (`GET /v1/compliance/apps/sessions/local`) returns 400 `invalid_request_error` when a lower bound (`created_at.gte` / `created_at.gt`) and an upper bound (`created_at.lt` / `created_at.lte`) are both supplied and the upper bound is not after the lower one (equal bounds allowed only for `created_at.gte` with `created_at.lte`). The transcript endpoints (local and remote `.../messages`) accept `tool_use_input_max_bytes` and `tool_result_max_bytes` as a positive byte count or `-1` (server maximum); `0` returns 400. "Transcript page too large": a page of a very large session can return 400 from the local session messages endpoint only even when every parameter is valid; identify it by error code, do not retry; if `order=desc`, re-read oldest first (omit `order` and `page`, follow `next_page`, dedupe on message `id`).
- 404 (sessions): local session endpoints return `Local sessions are not available.` while they are unavailable to your parent organization (can be temporary); `Local session not found.` / `Remote session not found.` otherwise. A remote session that no longer appears in the list was deleted.
- 409: project delete blocked while chats remain attached; for a new-projects-experience project, when it has sessions this API cannot delete (for example a thread connected to the owner's computer, a thread session another user owns or started, or more than 5,000 sessions). Nothing is deleted.
- 429: shared budget of 600 req/min per parent organization across all keys and endpoints; remote session endpoints carry an additional budget. Honor `retry-after`; do not advance cursor on 429 (failed request returned no data).
- 429 (sessions): on a very large session the local session messages endpoint can return "Server busy reading large transcripts" (not a rate limit; retry after the `retry-after` seconds).
- 500: check `x-should-retry` header before retrying; a value of `false` means the failure is deterministic.
- 503 (local sessions, `overloaded_error`): three bodies are told apart by message text. `The local-sessions index is temporarily unavailable. Try again shortly.` (transient); `Captured content is temporarily unavailable. Try again shortly.` (usually transient; with a customer-managed encryption key that cannot decrypt, it recurs on the messages endpoint for as long as the key is unusable); `The local-sessions index cannot currently evaluate retention overrides for this page. Try again later.` (non-transient, depends on the organization's data and settings; "for this session" on retrieve/messages). Retry the two "Try again shortly" bodies with backoff without advancing `page`; for "Try again later" do not hold a walk open: restart the list without `page` later, narrow the `created_at` window, or skip that session ID and retry on a later run. Messages page cursors expire 24 hours after the walk's first page.

### Additional errors (2026-12)

- 400 Compliance API not enabled (`invalid_request_error`, `Compliance API is not enabled for this organization`): every endpoint returns it until the API is enabled, and again if an admin turns it off.
- 400 Missing or invalid version header: `anthropic-version: header is required` (only some endpoints, such as the Security posture endpoint) or `anthropic-version: "2026-10" is not a valid version` (every endpoint). Send a version listed in API versions on every request.
- 400 Unknown query parameter (for example `Unknown query parameter: 'created_at[gte]'. Did you mean 'created_at.gte'?`): unrecognized parameters are rejected. Range filters use dot notation (`created_at.gte`), arrays take `[]` (`activity_types[]`); the Safety Cases API is the exception (`updated_at[gte]`).
- 400 Invalid project filter on `GET /v1/compliance/apps/sessions/remote` with `project_ids[]`: not a valid project ID; the ID is a classic project (the filter takes only new-experience `chan_` projects); combined with `user_ids[]`; not exactly one `organization_ids[]` value; or the projects hold more than 5,000 sessions (list without the filter and match each session's `claude_project_id`).
- 400 Invalid remote session order or filter: `order_by=updated_at` requires `updated_at.gte` or `updated_at.gt` within the last 30 days, allows no other filter except `organization_ids[]`, and `updated_at` filters require `order_by=updated_at`. Upper bounds (`updated_at.lt` / `.lte`) are not available; list in the default order for older sessions.
- 400 Invalid file ID (`Invalid claude_gen_file_id format: ...` / `Invalid claude_file_id format: ...`): generated-file endpoints accept only `claude_gen_file_...` IDs; file endpoints accept `claude_file_...` and new-experience `claude_proj_file_...` IDs. Pick the endpoint by ID prefix, not by the array it came from (`generated_files` can hold both).
- 401 covers deactivated or expired keys as well as invalid ones. A request with no key, or a key of another type (for example `sk-ant-api03-...`), returns 404 `not_found_error` with the bare message `Not found` on every endpoint except organization settings and Security posture; check the `x-api-key` header and prefix (`sk-ant-api01-` / `sk-ant-admin01-`). On Google Cloud (Anthropic managed) and Claude Platform on AWS, use the platform's credentials.
- 404 Project not found: `No project is found with the provided id.` (detail, attachments, collaborators) or `No project found with provided id, or it has already been deleted.` (DELETE). Reconcile against `claude_project_created` / `claude_project_deleted` activities (retention-policy deletions record none).
- Delete not run (503 `overloaded_error`, `error.details.error_code` = `deletion_not_run`, `The delete was not run, and nothing was deleted.`): a Delete project on a new-experience project, or Delete file on one of its files, could not run; with `x-should-retry: false` do not retry. A 503 with no error code on these deletes means the delete might have run in part or in full: retry as after a timeout.
- 403 Delete refused by organization settings (`permission_error`, `organization_requires_own_api_key` or `organization_compliance_restricted`) on these two deletes: for `organization_requires_own_api_key`, use a Compliance Access Key that covers only the project's organization; for `organization_compliance_restricted`, do not retry and contact your Anthropic representative. A 403 without an error code starting `Your API key can delete this kind of` also means to use a key of the project's own organization. A key created in claude.ai after June 2026 deletes these projects only in its own organization.
- 400 `api_key_not_restricted_to_organization`: the key was created in a linked Console organization with Enterprise Frontier Safeguards before the Compliance API turned on for that organization alone; create a new key.
- Flagged message reads use an access token, not a key: 401 for an invalid, expired or revoked token; 403 / 404 causes are in the Safety Cases API troubleshooting page.
- Transcript page too large carries `error.details.error_code` = `transcript_page_read_limit_exceeded`.
- Source: https://platform.claude.com/docs/en/manage-claude/compliance-errors (retrieved 2026-12-23)

## Related

- [compliance-api-access.md](./compliance-api-access.md)
- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [compliance-faq.md](./compliance-faq.md)
