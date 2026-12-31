---
source: https://docs.slack.dev/reference/methods/admin.apps.activities.list
---

# admin.apps.activities.list

Retrieves logs for a given team or organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.activities.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.activities.list` |
| JavaScript (Bolt) | `app.client.admin.apps.activities.list` |
| Python (Bolt) | `app.client.admin_apps_activities_list` |
| Java (Bolt) | `app.client().adminAppsActivitiesList` |

Example success response:

```json
{
  "ok": true,
  "activities": [
    {
      "app_id": "A123456789",
      "level": "info",
      "event_type": "function_execution_started",
      "source": "slack",
      "component_type": "functions",
      "component_id": "Fn123",
      "payload": {
        "function_name": "Reverse",
        "function_type": "app"
      },
      "created": 1650463798824317,
      "trace_id": "Tr123"
    }
  ],
  "response_metadata": {
    "next_cursor": ""
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.app_activities:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | — | no | — | ID of the app whose activities to fetch. Example: `A12345`. |
| `team_id` | string | no | — | Team that owns the log. Example: `T12345`. |
| `cursor` | string | no | — | Cursor for pagination; set it to `next_cursor` from a prior response's `response_metadata`. Example: `bG9nX2lkOjc5NjQ1NA==`. |
| `limit` | integer | no | — | Maximum number of items to return. Example: `100`. |
| `min_log_level` | string | no | — | Lowest log level to return, default `info`. Levels from least to most important: `trace`, `debug`, `info`, `warn`, `error`, `fatal`. Example: `info`. |
| `log_event_type` | string | no | — | Log event type to return. Example: `test_log_event`. |
| `source` | string | no | — | Log source to return: `slack` or `developer`. Example: `slack`. |
| `component_type` | string | no | — | Component type to return: `events_api`, `workflows`, `functions` or `tables`. Example: `workflows`. |
| `component_id` | string | no | — | Component ID to return: `FnXXXXXX` for functions, `WfXXXXXX` for workflows. Example: `Wf013SMGL4V9`. |
| `trace_id` | string | no | — | Trace ID of log events to return. Example: `Tr432f2`. |
| `min_date_created` | integer | no | — | Earliest log timestamp to retrieve, in epoch microseconds. Example: `1646665572336251`. |
| `max_date_created` | integer | no | — | Latest log timestamp to retrieve, in epoch microseconds. Example: `1646665572336299`. |
| `sort_direction` | string | no | — | Sort direction; sorting is always by timestamp. Values: `asc`, `desc`. Example: `asc`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | A Slack-side error occurred; retry. |
| `invalid_app` | The app ID is invalid for this team and user. |
| `invalid_app_id` | The supplied app ID is invalid. |
| `invalid_args` | Required arguments are missing or hold invalid values. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `invalid_team` | The team ID given is not valid. |

## Notes

- Returns all workflow executions for an organization.
- Useful for ingesting logs and monitoring errors, e.g. finding failed executions of an app or tracking a workflow's execution volume over time.
- Multiple filters are combined with logical AND.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
