---
source: https://docs.slack.dev/reference/methods/agents.conversations.getCanvas
---

# agents.conversations.getCanvas

Fetches a canvas attached to an agent session channel, with its comment threads, in one call.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.getCanvas
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.getCanvas` |
| JavaScript (Bolt) | `app.client.agents.conversations.getCanvas` |
| Python (Bolt) | `app.client.agents_conversations_getCanvas` |
| Java (Bolt) | `app.client().agentsConversationsGetCanvas` |

Example success response:

```json
{
  "ok": true,
  "canvas_id": "F1234567890",
  "title": "Migration plan",
  "content": "# Migration plan\n\n1. Inventory cron jobs…",
  "comments": [
    {
      "id": "An12345",
      "ts": "1717180000.000100",
      "user_id": "U2345678901",
      "text": "Can we do the billing jobs last?",
      "quoted_text": "1. Inventory cron jobs",
      "is_resolved": false,
      "replies": [
        {
          "ts": "1717180100.000200",
          "user_id": "U3456789012",
          "text": "+1, those are the riskiest"
        }
      ],
      "has_more_replies": false
    }
  ],
  "has_more_comments": false
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `code_channels:manage` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Auth token with the `code_channels:manage` scope; it has to be a granular bot token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Agent session channel that owns the canvas. |
| `canvas_id` | — | yes | — | Encoded canvas ID to fetch. |
| `content_format` | string | no | `markdown` | Rendering format of the content; markdown by default. Values: `markdown`. |
| `include_resolved` | boolean | no | — | Also return resolved comment threads. Default `false`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_content_fetch_failed` | Fetching or rendering the canvas content failed. |
| `canvas_not_found` | No accessible canvas matches the given `canvas_id`. |
| `channel_not_found` | The specified value isn't a valid channel. |
| `comments_fetch_failed` | Fetching the canvas comment threads failed. |
| `not_agent_channel` | The channel given is not an agent session channel. |
| `not_authorized` | The caller is not an agent bot authorized for the channel. |

## Notes

- Returns the content as markdown plus open comment threads, each with the highlighted text it is anchored to and its replies.
- Capped at the 100 newest threads and the 100 newest replies per thread (the top-level comment is always kept), ordered oldest first. `has_more_comments` and `has_more_replies` signal dropped items.
- Comment-only plan loop: attach with `agents.conversations.setView` (`type` of `canvas`, `access_level` of `comment`), read comments here each turn, then write back with `agents.conversations.setCanvasContent`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
