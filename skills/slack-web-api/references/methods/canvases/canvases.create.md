---
source: https://docs.slack.dev/reference/methods/canvases.create
---

# canvases.create

Creates a standalone canvas owned by the acting user.

## Signature / Usage

```http
POST https://slack.com/api/canvases.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api canvases.create` |
| JavaScript (Bolt) | `app.client.canvases.create` |
| Python (Bolt) | `app.client.canvases_create` |
| Java (Bolt) | `app.client().canvasesCreate` |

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
| `title` | string | no | — | Title of the new canvas. Example: `Your Brilliant Title`. |
| `document_content` | — | no | — | Structure giving the type and value of the initial content; markdown is limited to 1 MiB (1,048,576 characters). Example: `{"type": "markdown", "markdown": "> standalone canvas!"}`. |
| `channel_id` | string | no | — | Channel in which to tab the canvas; required for free teams. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_creation_failed` | The canvas couldn't be created. |
| `canvas_disabled_user_team` | The user's team has Canvas disabled. |
| `channel_not_found` | `channel_id` is invalid or the caller lacks access to that channel. |
| `free_team_canvas_tab_already_exists` | On free teams, each channel may have only one canvas tab. |
| `free_teams_cannot_create_standalone_canvases` | Free teams are unable to create standalone canvases. |
| `restricted_action` | The user does not have rights to do this. |

### Warnings

| Code | Meaning |
| --- | --- |
| `failed_adding_canvas_to_tab` | The canvas exists but could not be added as a channel tab, so no channel contains it; `response_metadata.messages` gives the reason, e.g. `too_many_tabs`. |

## Notes

- With no optional arguments the canvas is untitled and empty; the response returns its ID. Passing `channel_id` adds it as a channel tab with `write` access. Change access later with `canvases.access.set`.
- `document_content` supports headings h1-h3, bold, italic, strikethrough, links and link references, ordered and bulleted lists, checklists, paragraphs, hard line breaks, blockquotes, quote blocks, code spans and blocks, dividers, tables, callouts.
- It also supports column (flexbox) layout, standard and custom emoji, @ mentions of users and channels, and unfurls of canvases, files, messages, SFDC records, users and websites.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [canvases methods](./README.md)
- [Scopes](../../scopes/README.md)
