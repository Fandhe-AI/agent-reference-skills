---
source: https://docs.slack.dev/reference/methods/admin.analytics.members.metadata
---

# admin.analytics.members.metadata

Lists members of an organization or workspace with their profile details.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.members.metadata
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.members.metadata` |
| JavaScript (Bolt) | `app.client.admin.analytics.members.metadata` |
| Python (Bolt) | `app.client.admin_analytics_members_metadata` |
| Java (Bolt) | `app.client().adminAnalyticsMembersMetadata` |

Example success response:

```json
{
  "ok": true,
  "members": [
    {
      "user_id": "U0123ABCD",
      "team_id": "E0123ABCD",
      "enterprise_id": "E0123ABCD",
      "date_created": 1600000000,
      "username": "jane.doe",
      "real_name": "Jane Doe",
      "display_name": "jane",
      "user_title": "Staff Engineer",
      "email": "jane.doe@example.com",
      "workspaces": {
        "T0123ABCD": "Engineering",
        "T0456EFGH": "Design"
      },
      "department": "Platform",
      "cost_center": "CC-1234",
      "country": "US"
    }
  ],
  "response_metadata": {
    "next_cursor": "Y3Vyc29yX21hcms6QW9JSUtqWTA="
  },
  "total_count": 1250
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.analytics:read` |
| Plan | Enterprise+ plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `include_deactivated_since` | — | no | — | Also include members deactivated on or after this `YYYY-MM-DD` (UTC) day; otherwise only active members are returned. Example: `2026-09-01`. |
| `team_id` | string | no | — | Workspace ID to scope results. Org-level tokens may omit it for org-wide results; workspace-level tokens may pass only their own workspace. Example: `T1234567890`. |
| `member_types` | array | no | — | Comma-separated member types to include (max 9 items); omit for all. Values: `regular_members`, `single_channel_guests`, `multi_channel_guests`, `frontline_members`, `org_owners`, `org_admins`, `workspace_owners`, `workspace_admins`, `invited`. Example: `single_channel_guests,multi_channel_guests`. |
| `query` | string | no | — | Space-delimited terms matched against member names, and emails if the org shows them. If emails (or guest emails) are hidden, email is not matched at all, so hidden addresses cannot be discovered by searching. Max length 256. Example: `jane doe`. |
| `cursor` | string | no | — | Pagination cursor taken from `response_metadata.next_cursor` of an earlier call; omit for the first page. Max length 512. Example: `Y3Vyc29yX21hcms6QW9JSUtqWTA=`. |
| `limit` | integer | no | `100` | Maximum members to return, up to 500. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_analytics_disabled` | Analytics are unavailable for the moment; retry later. |
| `feature_not_available` | Analytics API access is not part of the team's plan. |
| `incomplete_analytics` | Not all results could be retrieved; wait and retry. |
| `invalid_arguments` | Required arguments are missing or invalid, including an `include_deactivated_since` that is in the future or not a real day. |
| `invalid_cursor` | The `cursor` value is invalid. |
| `member_analytics_disabled` | The team has member analytics turned off. |
| `not_an_admin` | The token's user is not an owner or admin and so cannot use the analytics API. |
| `rate_limited` | The organization called this method too often in a short time; wait, then retry. |
| `team_not_on_org` | The token cannot access `team_id`: it is outside the token's organization, or a workspace-level token was used for another workspace. |
| `too_many_search_results` | The search matched too many members; narrow `query`. |

## Notes

- Provides dashboard profile fields: username, names, title, emails, workspaces and mapped SCIM attributes (department, cost center, division, phone, manager, location, etc.). Together with `admin.analytics.members.activity` it replaces the `member` type of `admin.analytics.getFile`.
- Sorted by user ID, `cursor`-paginated; `response_metadata` is omitted at the end. Name and email search via `query` exists only here.
- Join with activity data on `user_id` and pass IDs as `user_ids`, not page by page: with no activity date, this method can include members (e.g. created later) that the activity method omits.
- To cover everyone in an activity response, pass its `date` as `include_deactivated_since` so members deactivated that day or later are included.
- `email` and `alternate_email` are omitted if the organization hides email addresses, or hides guest emails and the member is a guest. Empty fields are left off rows; `workspaces` is returned only for org-level requests.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
