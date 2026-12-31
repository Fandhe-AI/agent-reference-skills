---
source: https://docs.slack.dev/reference/methods/agents.conversations.setCanvasContent
---

# agents.conversations.setCanvasContent

Replaces the whole markdown of a canvas attached to a code channel while keeping comment threads on unchanged sections.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.setCanvasContent
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.setCanvasContent` |
| JavaScript (Bolt) | `app.client.agents.conversations.setCanvasContent` |
| Python (Bolt) | `app.client.agents_conversations_setCanvasContent` |
| Java (Bolt) | `app.client().agentsConversationsSetCanvasContent` |

Example success response:

```json
{
  "ok": true,
  "canvas_id": "F1234567890",
  "sections_changed_count": 2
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
| `channel` | string | yes | — | Agent session channel the canvas is attached to. |
| `canvas_id` | — | yes | — | Encoded ID of the target canvas. |
| `content` | string | yes | — | Complete new canvas text in markdown, 1 to 1048576 characters; only sections that differ are changed. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_content_fetch_failed` | The current canvas content couldn't be read, so no diff could be computed. |
| `canvas_content_update_failed` | Updating the canvas content failed. |
| `canvas_not_found` | The provided `canvas_id` isn't a canvas within your access. |
| `channel_not_found` | The specified value isn't a valid channel. |
| `content_too_large` | The content is bigger than the maximum canvas size. |
| `not_agent_channel` | The channel given is not an agent session channel. |
| `not_authorized` | The caller is not an agent bot authorized for the channel. |
| `too_many_sections` | The new or existing canvas has too many sections to diff; use fewer distinct blocks (paragraphs, headings, code fences). |

## Notes

- Slack diffs your full document against the current sections and applies minimal section-level edits, so unchanged sections keep their IDs and anchored comments.
- Comment-only loop: attach via `agents.conversations.setView` (`type` of `canvas`, `access_level` of `comment`) so members can comment but only the agent edits; read with `agents.conversations.getCanvas`; write back here.
- Sending content identical to the current one is a no-op: `sections_changed_count` is `0` and the canvas version is unchanged.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
