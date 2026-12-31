---
source: https://docs.slack.dev/reference/methods/conversations.canvases.create
---

# conversations.canvases.create

Creates the channel canvas for a channel.

## Signature / Usage

```http
POST https://slack.com/api/conversations.canvases.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.canvases.create` |
| JavaScript (Bolt) | `app.client.conversations.canvases.create` |
| Python (Bolt) | `app.client.conversations_canvases_create` |
| Java (Bolt) | `app.client().conversationsCanvasesCreate` |

Example success response:

```json
{
  "ok": true,
  "canvas_id": "F1234ABCD"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `canvases:write` |
| User token scopes | `canvases:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token that authenticates the request. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | ID of the channel in which the canvas will appear as a tab. |
| `document_content` | — | no | — | Structure giving the type and value of the initial content; markdown is limited to 1 MiB (1,048,576 characters). Example: `{"type": "markdown", "markdown": "> channel canvas!"}`. |
| `title` | string | no | — | Title of the new canvas. Example: `The Coolest Title Ever`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_creation_failed` | The canvas couldn't be created. |
| `canvas_disabled_user_team` | The user's team has Canvas disabled. |
| `canvas_tab_creation_failed` | The canvas tab couldn't be created. |
| `channel_canvas_already_exists` | The channel already has a channel canvas. |
| `channel_canvas_creation_failed` | Creating the channel canvas failed. |
| `channel_not_found` | An invalid `channel_id` was passed. |
| `free_team_canvas_tab_already_exists` | A canvas tab already exists for this channel and team tier. |
| `posting_to_channel_denied` | Posting to the channel is not permitted. |
| `restricted_action` | The user does not have rights to do this. |
| `team_tier_cannot_create_channel_canvases` | The team's plan tier does not allow creating channel canvases. |

### Warnings

| Code | Meaning |
| --- | --- |
| `failed_adding_canvas_to_tab` | The canvas exists but could not be added as a channel tab, so no channel contains it; `response_metadata.messages` gives the reason, e.g. `too_many_tabs`. |

## Notes

- Success returns the canvas ID. With `document_content`, a canvas icon appears at the upper right of the channel switch; without content the canvas is empty and no icon change occurs.
- A channel that already has a canvas yields `channel_canvas_already_exists`; its ID is under `channel.properties.canvas` in `conversations.info`.
- The app needs permission to create it: the channel is public, or the app/user has been invited to the private channel. No separate sharing is needed, since access follows channel access.
- For a canvas not tied to a channel, use `canvases.create`.
- `document_content` formatting: blockquote, quote block, bold, italic, strikethrough, headings h1-h3, paragraph, hard line break, divider, bulleted and ordered lists, checklist, callout, code block, code span, markdown table, column layout (flexbox).
- Also supported: standard and custom emojis, inline links, link references, @ mentions of users and channels, and canvas, file, message, user and website unfurls.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
