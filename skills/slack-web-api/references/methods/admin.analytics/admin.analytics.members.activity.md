---
source: https://docs.slack.dev/reference/methods/admin.analytics.members.activity
---

# admin.analytics.members.activity

Returns one day of per-member activity metrics for an organization or workspace.

## Signature / Usage

```http
GET https://slack.com/api/admin.analytics.members.activity
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.analytics.members.activity` |
| JavaScript (Bolt) | `app.client.admin.analytics.members.activity` |
| Python (Bolt) | `app.client.admin_analytics_members_activity` |
| Java (Bolt) | `app.client().adminAnalyticsMembersActivity` |

Example success response:

```json
{
  "ok": true,
  "date": "2026-09-30",
  "available_date_range": {
    "start_date": "2025-11-01",
    "end_date": "2026-09-30"
  },
  "members": [
    {
      "user_id": "U0123ABCD",
      "team_id": "E0123ABCD",
      "enterprise_id": "E0123ABCD",
      "date_created": 1600000000,
      "account_type": "member",
      "is_admin": false,
      "is_owner": false,
      "is_primary_owner": false,
      "is_restricted": false,
      "is_ultra_restricted": false,
      "date_last_active": 1760054400,
      "active_day_count": 1,
      "message_count": 14,
      "reaction_count": 3,
      "ai_usage_count": 2
    }
  ],
  "total_count": 1250,
  "response_metadata": {
    "next_cursor": "Y3Vyc29yX21hcms6QW9JSUtqWTA="
  }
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
| `date` | — | no | — | Reporting day in `YYYY-MM-DD` (UTC); metrics count that day's activity. Defaults to the latest day with data; `available_date_range` in the response gives the requestable span. Example: `2026-09-30`. |
| `team_id` | string | no | — | Workspace ID to scope results. Org-level tokens may omit it for org-wide results; workspace-level tokens may pass only their own workspace. Example: `T1234567890`. |
| `member_types` | array | no | — | Comma-separated member types to include (max 9 items); omit for all. Values: `regular_members`, `single_channel_guests`, `multi_channel_guests`, `frontline_members`, `org_owners`, `org_admins`, `workspace_owners`, `workspace_admins`, `invited`. Example: `single_channel_guests,multi_channel_guests`. |
| `user_ids` | array | no | — | Up to 500 comma-separated user IDs; omit for all. Find IDs with `admin.analytics.members.metadata` (name and email search), since this method never returns names or emails. Deactivated members may be included. Example: `U0123ABCD,U0456EFGH`. |
| `cursor` | string | no | — | Pagination cursor taken from `response_metadata.next_cursor` of an earlier call; omit for the first page. Max length 512. Example: `Y3Vyc29yX21hcms6QW9JSUtqWTA=`. |
| `limit` | integer | no | `100` | Maximum members to return, up to 500. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_analytics_disabled` | Analytics are unavailable for the moment; retry later. |
| `analytics_unavailable` | No analytics were found for the team. |
| `data_not_available_for_date` | No analytics exist for `date`; call without it and read `available_date_range` for supported days. |
| `date_before_created_date` | `date` is earlier than the creation of the team or organization. |
| `feature_not_available` | Analytics API access is not part of the team's plan. |
| `incomplete_analytics` | Not all results could be retrieved; wait and retry. |
| `invalid_arguments` | Required arguments are missing or invalid, including a `date` that is not an actual calendar day. |
| `invalid_cursor` | The `cursor` value is invalid. |
| `member_analytics_disabled` | The team has member analytics turned off. |
| `not_an_admin` | The token's user is not an owner or admin and so cannot use the analytics API. |
| `rate_limited` | The organization called this method too often in a short time; wait, then retry. |
| `team_not_on_org` | The token cannot access `team_id`: it is outside the token's organization, or a workspace-level token was used for another workspace. |

## Notes

- Mirrors the member analytics dashboard (activity, messages, reactions, files, huddles, searches, canvas, list, clip, workflow, app and AI usage) and replaces the `member` type of `admin.analytics.getFile`. One day per call; sorted by user ID, paginated by `cursor`; `response_metadata` is omitted on the last page.
- Rows carry user IDs but nothing from the profile, such as names or emails. Fetch those with `admin.analytics.members.metadata` by joining on `user_id` (pass its IDs as `user_ids`); pages of the two methods do not line up.
- The response's `date` is the covered day and `available_date_range` the days with data (out of range: `data_not_available_for_date`). A day's data is usually ready early the next day UTC. Counts keep dashboard names (`active_day_count`, `message_count`) to allow date ranges later.
- Metrics available to the plan and token appear on every row (`0` if inactive; `active_day_count` is `0` or `1`), based on the token's team, not `team_id`. A paid or Slack AI plan is required for AI metrics, which enterprise workspace tokens never receive (scope an org token with `team_id` instead); canvas, list, clip, Slackbot skill and app metrics are org-level requests only.
- Renames from `getFile`: `messages_posted_count` to `message_count`, `channel_messages_posted_count` to `channel_message_count`, `reactions_added_count` to `reaction_count`; `is_active`, `is_active_desktop`/`_android`/`_ios`/`_slack_connect` become `active_day_count` and `active_on_desktop_day_count`, `active_on_android_day_count`, `active_on_ios_day_count` and `active_on_slack_connect_day_count` (`0`/`1`). `is_active_apps` maps to `messages_read_from_apps_count`, `actions_taken_with_apps_count`, `automations_executed_with_apps_count`; `is_active_workflows` to `workflow_run_count`.
- `account_type`, `is_restricted` and `is_ultra_restricted` stand in for `is_guest`; `email_address` and `enterprise_employee_number` turn into `email` and `employee_number` on the metadata method; `total_calls_count`, `slack_calls_count` and `is_billable_seat` are gone. If a member never signed in, or was never active on some platform, `date_claimed` and the corresponding `date_last_active*` field are left out rather than reported as `0`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.analytics methods](./README.md)
- [Scopes](../../scopes/README.md)
