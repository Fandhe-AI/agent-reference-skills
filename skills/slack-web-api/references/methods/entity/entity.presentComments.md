---
source: https://docs.slack.dev/reference/methods/entity.presentComments
---

# entity.presentComments

Sends per-user comment data for a Work Object flexpane.

## Signature / Usage

```http
POST https://slack.com/api/entity.presentComments
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api entity.presentComments` |
| JavaScript (Bolt) | `app.client.entity.presentComments` |
| Python (Bolt) | `app.client.entity_presentComments` |
| Java (Bolt) | `app.client().entityPresentComments` |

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
| `comments` | array | yes | — | Comments to show the user (at most `100`), following the comment schema. |
| `trigger_id` | string | yes | — | Reference to the user action that started the request. |
| `cursor` | string | no | — | App-supplied pagination cursor, sent back on the next comments request. |
| `can_post_comment` | boolean | no | — | Whether the user may post comments. |
| `delete_action_id` | string | no | — | Block action ID sent when deletion of a comment is requested. |
| `user_auth_required` | boolean | no | `0` | Set `true` (or `1`) when the user must authenticate before seeing comment data. |
| `user_auth_url` | string | no | — | Custom URL where users are sent to authenticate, if required. Example: `https://example.com/onboarding?user_id=xxx`. |
| `error` | — | no | — | Error argument; the source gives no description. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_app_id` | The app ID is badly formatted. |
| `invalid_auth` | The supplied token is invalid. |
| `invalid_trigger_id` | The trigger ID is not valid. |
| `method_not_found` | The API is not available to this caller. |
| `missing_delete_action_id` | `delete_action_id` must be set if any comment has `can_delete`. |
| `user_auth_url_missing` | When `user_auth_required` is true, a user auth URL must be given. |

## Notes

- Call in response to the `entity_comments_requested` event to fill the flexpane comments tab. `comments` and `trigger_id` are required. For `can_post_comment` (`false` hides the composer) the source disagrees with itself: the comment schema marks it required, the argument list optional.
- Each comment needs `id` (unique, from your app; used for edits), `sender` (Work Object User type), `timestamp` (epoch seconds) and `comment` with either `blocks` (rich text block) or `value` (used without `blocks`; markdown if `comment.format` is `"markdown"`).
- Optional per comment: `can_edit`, `can_reply`, `can_delete`, `cursor`, `url`. `can_delete` shows a delete button that does nothing without `delete_action_id`; empty strings are not supported.
- Threading fields: `thread_root_id` (parent `id`, marking a reply), `reply_count`, `latest_reply_ts` and `last_edit_ts` (epoch seconds), and `reply_users` (up to two, same User type as `sender`).
- `delete_action_id` arrives in the `block_actions` payload on delete, with `comment.id` as the value. `user_auth_required` defaults to `false`; when `true`, `user_auth_url` is required.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [entity methods](./README.md)
- [Scopes](../../scopes/README.md)
