---
source: https://docs.slack.dev/reference/methods/admin.emoji.list
---

# admin.emoji.list

Lists the custom emoji of an Enterprise organization.

## Signature / Usage

```http
GET https://slack.com/api/admin.emoji.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.emoji.list` |
| JavaScript (Bolt) | `app.client.admin.emoji.list` |
| Python (Bolt) | `app.client.admin_emoji_list` |
| Java (Bolt) | `app.client().adminEmojiList` |

Example success response:

```json
{
  "ok": true,
  "emoji": {
    "workflow": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/workflow/530de66adccc59c5.png",
      "date_created": 1591720632,
      "uploaded_by": "WLWLQDAL9"
    },
    "welcome": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/welcome/763d3659699d2ef7.gif",
      "date_created": 1593383451,
      "uploaded_by": "WPU7MCTFH"
    },
    "person": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/person/81295a4f69d8b122.png",
      "date_created": 1593383817,
      "uploaded_by": "WPU7MCTFH"
    },
    "people": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/people/0b40796ab677b47f.png",
      "date_created": 1593383822,
      "uploaded_by": "WPU7MCTFH"
    },
    "slackbot": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/slackbot/561d6e545263d92b.png",
      "date_created": 1593383989,
      "uploaded_by": "WPU7MCTFH"
    },
    "plus1": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/plus1/42b92e57a79eb27e.png",
      "date_created": 1593724572,
      "uploaded_by": "WPU7MCTFH"
    },
    "bc": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/bc/fb3dfdea697528b9.png",
      "date_created": 1594854289,
      "uploaded_by": "WPU7MCTFH"
    },
    "wf": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/wf/04dad3aa28b57cd3.png",
      "date_created": 1594854443,
      "uploaded_by": "WPU7MCTFH"
    },
    "kb": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/kb/bab417c375703f7b.png",
      "date_created": 1598467537,
      "uploaded_by": "WPU7MCTFH"
    },
    "ignore": {
      "url": "https://emoji.slack-edge.com/TM315QLU8/ignore/9506cda43addbad8.png",
      "date_created": 1598467835,
      "uploaded_by": "WPU7MCTFH"
    }
  },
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
| User token scopes | `admin.teams:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `5c3e53d5`. |
| `limit` | integer | no | `100` | Maximum items to return, from 1 to 1000 inclusive. Example: `100`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |

## Notes

- Only custom emoji are listed. For one workspace use `emoji.list`; its `include_categories` flag also shows Slack's standard emoji.
- The response's `cache_ts` is when the emoji set last changed and can be used for caching; the sample response does not include it.
- An Enterprise org admin or owner must install the app org-wide; without the Channel Management role and Public and Private channel access, they get `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.emoji methods](./README.md)
- [Scopes](../../scopes/README.md)
