---
source: https://docs.slack.dev/reference/methods/entity.acknowledgeCommentAction
---

# entity.acknowledgeCommentAction

Confirms that an app has processed a comment post, edit or delete on a Work Object.

## Signature / Usage

```http
POST https://slack.com/api/entity.acknowledgeCommentAction
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api entity.acknowledgeCommentAction` |
| JavaScript (Bolt) | `app.client.entity.acknowledgeCommentAction` |
| Python (Bolt) | `app.client.entity_acknowledgeCommentAction` |
| Java (Bolt) | `app.client().entityAcknowledgeCommentAction` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `trigger_id` | string | yes | — | Reference to the user action that started the comment change. |
| `comment` | object | no | — | Full comment data, following the comment schema; required for edit and post actions. |
| `error` | string | no | — | Error message when the action failed in the app; its presence signals the change could not be completed. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_action` | The comment data conflicts with the original trigger context, e.g. a different `comment_id` or `thread_root_id`. |
| `invalid_app_id` | The app ID is badly formatted. |
| `invalid_auth` | The supplied token is invalid. |
| `invalid_sender_schema` | The sender field could not be converted into a valid user schema. |
| `invalid_trigger_id` | The trigger ID is not valid. |
| `method_not_found` | The API is not available to this caller. |
| `missing_comment_data` | Comment fields required for this action type are missing. |

## Notes

- Call it after processing, to show the user the result in the flexpane.
- Pass the `trigger_id` from the `view_submission` or `block_actions` payload, plus the saved comment (post or edit) or an `error` message.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [entity methods](./README.md)
- [Scopes](../../scopes/README.md)
