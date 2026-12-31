---
source: https://docs.slack.dev/reference/methods/canvases.getContent
---

# canvases.getContent

Returns a canvas's full content as markdown (default) or HTML.

## Signature / Usage

```http
POST https://slack.com/api/canvases.getContent
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api canvases.getContent` |
| JavaScript (Bolt) | `app.client.canvases.getContent` |
| Python (Bolt) | `app.client.canvases_getContent` |
| Java (Bolt) | `app.client().canvasesGetContent` |

Example success response:

```json
{
  "ok": true,
  "content": "# Project plan\n\n- [ ] Draft spec\n- [x] Kickoff meeting\n"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `canvases:read` |
| User token scopes | `canvases:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `canvas_id` | — | yes | — | Encoded canvas ID. Example: `F1234ABCD`. |
| `content_type` | string | no | `markdown` | Output format for the canvas content: `markdown` (default) or `html`. Values: `html`, `markdown`. Example: `markdown`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_disabled_user_team` | The user's team has Canvas disabled. |
| `canvas_not_found` | The canvas is nonexistent or hidden from the calling user. |

## Notes

- The whole canvas comes back in one `content` string with no pagination.
- Requires the `canvases:read` scope; bot and user tokens both work. A missing canvas, or one the caller cannot view, gives `canvas_not_found`.
- The markdown format is the one `canvases.create` and `canvases.edit` accept.
- To edit what you read, find section IDs with `canvases.sections.lookup` and pass them to `canvases.edit`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [canvases methods](./README.md)
- [Scopes](../../scopes/README.md)
