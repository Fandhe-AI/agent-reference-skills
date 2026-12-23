<!-- source: https://platform.claude.com/docs/en/manage-claude/academy-enrollments / last verified: 2026-12-23 -->

# Claude Academy enrollments (Claude Enterprise)

List your organization's Claude Academy course enrollments (who took which course, completion, badges) with the Admin API. No beta header.

## Signature / Usage

List enrollments, least recently changed first:

```bash
# Returns one page. For the next page, send the same request with `page` set to the response's `next_page`. On the last page, `next_page` is `null`.
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/organizations/academy/enrollments" \
  -d "order_by=updated_at" \
  -d "order=asc" \
  -d "limit=1000" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21"
```

On later runs, filter by the largest `updated_at` you have read:

```bash
# Returns one page. For the next page, send the same request with `page` set to the response's `next_page`. On the last page, `next_page` is `null`.
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/organizations/academy/enrollments" \
  -d "updated_at[gte]=2026-10-08T18:04:10.250000Z" \
  -d "order_by=updated_at" \
  -d "order=asc" \
  -d "limit=1000" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

`GET /v1/organizations/academy/enrollments` (all parameters optional):

| Parameter | Description |
|-----------|-------------|
| `order_by` | `created_at` (default) or `updated_at` |
| `order` | `desc` (default) or `asc` |
| `limit` | 1 to 1,000; default 20 |
| `page` | Previous response's `next_page`, with the same filters and order |
| `updated_at[gte]` / `[gt]` / `[lte]` / `[lt]` | Require `order_by=updated_at` and a time with a time zone; `gte` / `gt` can also return enrollments changed slightly earlier |

| Field | Description |
|-------|-------------|
| `type` | `academy_enrollment` |
| `id` | Enrollment ID; a member has at most one per course |
| `actor.type` | `user_actor` (check it before reading `actor.user_id` / `actor.email_address`; more types may be added) |
| `course_id` / `course_title` | Course ID; English title, or `null` if the course is not offered to the organization |
| `status.type` | `enrolled`, `in_progress`, `completed` (final, with `status.completed_at`), `withdrawn`; treat unknown values as not completed |
| `created_at` / `updated_at` / `badge_issued_at` | First enrollment; latest status / badge / move change; badge time or `null` |

## Notes

- Claude Enterprise only; not available to organizations with HIPAA readiness enabled. Requires an Enterprise Admin API key with `read:academy` (created by the primary owner; reads only its own organization). A Console Admin API key or Developer API key does not work.
- Anyone who has the key can read members' email addresses and course records; store it in a secrets manager.
- Check completion with `status.type`, not the badge (some courses have none, and badges can be deleted or revoked). Scores, quiz attempts, and progress are not included.
- The `updated_at` filter does not report enrollments that leave the list (member left, data deleted).
- Errors: `400` (not a Claude Enterprise organization), `401`, `403` (missing scope), `404` (parent-organization key, or HIPAA readiness), `429` (this endpoint has its own limit; send one request at a time).
- Source: https://platform.claude.com/docs/en/manage-claude/academy-enrollments, https://platform.claude.com/docs/en/manage-claude/academy-enrollments/fields-and-rules (retrieved 2026-12-23)

## Related

- [enterprise-admin-api-key-scopes](./enterprise-admin-api-key-scopes.md)
- [admin-api](./admin-api.md)
