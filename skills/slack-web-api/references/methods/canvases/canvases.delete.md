---
source: https://docs.slack.dev/reference/methods/canvases.delete
---

# canvases.delete

Deletes a canvas.

## Signature / Usage

```http
POST https://slack.com/api/canvases.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api canvases.delete` |
| JavaScript (Bolt) | `app.client.canvases.delete` |
| Python (Bolt) | `app.client.canvases_delete` |
| Java (Bolt) | `app.client().canvasesDelete` |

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
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `canvas_id` | — | yes | — | Encoded canvas ID. Example: `F1234ABCD`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_deleting_disabled` | This feature is turned off. |
| `canvas_not_found` | The canvas is nonexistent or hidden from the calling user. |
| `restricted_action` | The user does not have rights to do this. |
| `use_skills_api` | With the Skills API enabled, delete skill canvases via `slackbot.skills.delete` (user token with `skills:write`, canvas ID as `skill_id`); the success response stays `ok: true`. Nothing was deleted by this call. |

## Notes

- Deletion is permanent; the canvas cannot be recovered.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [canvases methods](./README.md)
- [Scopes](../../scopes/README.md)
