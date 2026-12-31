---
source: https://docs.slack.dev/reference/methods/slackbot.feedback.list
---

# slackbot.feedback.list

Returns the feedback that people in an Enterprise organization gave Slackbot, newest first.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.feedback.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.feedback.list` |
| JavaScript (Bolt) | `app.client.slackbot.feedback.list` |
| Python (Bolt) | `app.client.slackbot_feedback_list` |
| Java (Bolt) | `app.client().slackbotFeedbackList` |

Example success response:

```json
{
  "ok": true,
  "feedback": [
    {
      "rating": "negative",
      "date_created": 1791221500,
      "team_id": "T0123ABCD",
      "user_id": "U0123ABCD",
      "user_comments": "It used last quarter's numbers.",
      "unique_id": "aQ3x7Kp2mZ9vB4nL8cR1tY6w",
      "conversation_id": "1791221475379849",
      "messages_status": "shared",
      "messages": [
        {
          "role": "user",
          "text": "What were our Q3 sales numbers?"
        },
        {
          "role": "assistant",
          "text": "Q3 sales were $4.2M, up 8% from Q2."
        }
      ],
      "feedback_selections": [
        "inaccurate_information"
      ]
    }
  ],
  "response_metadata": {
    "next_cursor": "dGVhbTpDMDYxRkE1UEI="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `slackbot.metrics:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `since` | integer | yes | — | Inclusive window start in unix seconds (`0` to `9999999999`). On the first page it must fall within the past 30 days; `cursor` pages keep the same `since`. |
| `until` | integer | yes | — | Inclusive window end in unix seconds (`0` to `9999999999`). |
| `limit` | integer | no | `100` | Most feedback items to return, from 1 to 200. |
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
| `time_range_out_of_retention` | `since` goes back more than 30 days; older feedback is deleted. |

## Notes

- Requires an org-wide install by an org owner and an org owner's user token with `slackbot.metrics:read`; other users' tokens get `restricted_action`.
- An org admin must enable API access to Slackbot feedback and traces (off by default), otherwise `not_allowed_by_admin`.
- Feedback is retained for 30 days. Items carry the rating, any reasons and comments, and the conversation if shared; survey responses are excluded.
- `messages_status`: `shared` means `messages` holds the conversation; with `not_shared` (no consent) or `unavailable` (shared but unreadable) `messages` is `null`.
- `messages` always includes the rated turn, but only the first 100 messages of a thread are read, so turns between those and the rated one are missing in longer threads.
- To join with `slackbot.traces.list`: `unique_id` matches `gen_ai.slack.unique_id` (exact turn) and `conversation_id` matches `gen_ai.conversation.id` (whole conversation, possibly many turns).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
