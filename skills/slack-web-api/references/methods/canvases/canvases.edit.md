---
source: https://docs.slack.dev/reference/methods/canvases.edit
---

# canvases.edit

Edits a canvas that the caller has write access to.

## Signature / Usage

```http
POST https://slack.com/api/canvases.edit
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api canvases.edit` |
| JavaScript (Bolt) | `app.client.canvases.edit` |
| Python (Bolt) | `app.client.canvases_edit` |
| Java (Bolt) | `app.client().canvasesEdit` |

Example success response:

```json
{
  "ok": true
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token that authenticates the request. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `canvas_id` | — | yes | — | Encoded canvas ID. Example: `F1234ABCD`. |
| `changes` | array | yes | — | Changes to apply to the canvas; exactly one item is allowed (minimum and maximum `1`). Markdown content per change is capped at 1 MiB (1,048,576 characters). Example: `[{"operation":"insert_before","document_content":{"type":"markdown","markdown":"Example content"},"section_id":"temp:C:AAAAAAAAAAAAAAAAAAAAAAAAAAAA"}]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_disabled_user_team` | The user's team has Canvas disabled. |
| `canvas_editing_failed` | Applying the canvas changes failed. |
| `canvas_editing_locked` | Another edit is underway on this canvas; retry after a brief wait. |
| `canvas_not_found` | The canvas targeted for changes isn't available. |
| `canvas_too_large` | The canvas is too big for these changes; shrink the canvas or the edit and retry. |
| `free_teams_cannot_edit_standalone_canvases` | Free teams are unable to edit standalone canvases. |
| `restricted_action` | The user does not have rights to do this. |
| `use_skills_api` | With the Skills API enabled, update skill canvases via `slackbot.skills.update` (user token with `skills:write`, canvas ID as `skill_id`). `instructions` replaces the whole document (no section edits) and the response holds a skill object; this call changed nothing. |

## Notes

- Each `changes` element has an `operation` plus `document_content`, or `title_content` for `rename`. Only one operation per call is supported.
- `insert_after` and `insert_before` need `section_id` and `document_content`; `insert_at_start` and `insert_at_end` need `document_content`. Get section IDs from `canvases.sections.lookup`.
- `replace` needs `document_content`; without a `section_id` it replaces the whole canvas. `delete` needs `section_id` and removes only a section. Use `canvases.delete` for a whole canvas, which cannot be recovered.
- `rename` takes `title_content` in markdown only (markdown emoji such as `:white_check_mark:` work) and uses no `section_id`.
- `document_content` works as in `canvases.create`: headings h1-h3, lists, checklists, tables, code, quotes, callouts, column layouts, dividers, emoji, links, unfurls and user or channel @ mentions, among others.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [canvases methods](./README.md)
- [Scopes](../../scopes/README.md)
