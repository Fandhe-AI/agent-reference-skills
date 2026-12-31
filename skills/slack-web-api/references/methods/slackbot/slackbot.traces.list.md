---
source: https://docs.slack.dev/reference/methods/slackbot.traces.list
---

# slackbot.traces.list

Returns Slackbot activity in an Enterprise organization as OTLP JSON traces, oldest first.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.traces.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.traces.list` |
| JavaScript (Bolt) | `app.client.slackbot.traces.list` |
| Python (Bolt) | `app.client.slackbot_traces_list` |
| Java (Bolt) | `app.client().slackbotTracesList` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `slackbot.metrics:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `since` | integer | yes | — | Inclusive window start in unix seconds (`0` to `9999999999`). On the first page it must fall within the past 30 days; `cursor` pages keep the same `since`. |
| `until` | integer | yes | — | Inclusive window end in unix seconds (`0` to `9999999999`). |
| `limit` | integer | no | `500` | Most spans to return, 1 to 1,000. One trace may be split over pages; OTel tools reassemble it by `traceId`. |
| `cursor` | string | no | — | The previous response's `next_cursor`, to fetch the following page. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | This org does not have the method enabled. |
| `internal_error` | Something unexpected happened; retry shortly. |
| `invalid_cursor` | An unacceptable `cursor` value was given. |
| `invalid_time_range` | `since` must not be later than `until`. |
| `not_allowed_by_admin` | An org admin has not enabled API access to Slackbot feedback and traces in the Slackbot settings. |
| `restricted_action` | The caller must be an org owner. |
| `time_range_out_of_retention` | `since` goes back more than 30 days; older traces are deleted. |

## Notes

- Requires an org-wide install by an org owner and an org owner's user token with `slackbot.metrics:read` (else `restricted_action`). An org admin must enable API access to feedback and traces, off by default (else `not_allowed_by_admin`).
- One trace is one Slackbot turn: an `invoke_agent` span plus an `execute_tool` span per tool call. Prompts and tool inputs or outputs are never included.
- Kept for 30 days, so `since` must be within that range. Traces load daily and may lag a day; for scheduled pulls keep `until` at least a day behind now.
- `traces_data` is an OTLP JSON `TracesData` object with camelCase fields (e.g. `traceId`, `startTimeUnixNano`) that can be posted unchanged to a collector's `/v1/traces`.
- `limit` counts spans, so a trace may span pages (join by `traceId`); `parentSpanId` may point to another page or to a span before `since`.
- To join with `slackbot.feedback.list`: `gen_ai.slack.unique_id` matches `unique_id` (exact turn); `gen_ai.conversation.id` matches `conversation_id` (conversation).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
