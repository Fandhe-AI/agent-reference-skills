---
source: https://docs.slack.dev/messaging/work-objects-comments
---

# Work Object bidirectional comments

Show and manage external resource comments in the flexpane; Slack does not store them.

## Signature / Usage

Entry point in flexpane metadata (for unfurls, put `entity_comments` inside each `entities[]` item):

```jsonc
{
  "metadata": {
    "entity_type": "slack#/entities/file",
    "entity_payload": {}, // entity schema
    "entity_comments": {
      "count": 5,
      "latest_timestamp": 1741165000
    }
  }
}
```

`entity.presentComments` response body:

```jsonc
{
  "comments": [
    {
      "id": "comment-unique-id-002",
      "sender": {
        "user_id": "U234567890"
      },
      "timestamp": 1741164800,
      "thread_root_id": "comment-unique-id-001", // the id of the parent comment
      "comment": {
        "value": "On it, taking a look now.",
        "format": "markdown"
      }
    }
  ],
  "can_post_comment": true,
  "trigger_id": "1234567890123.1234567890123.abcdef01234567890abcdef012345689"
}
```

## Options / Props

| Component | Role |
| --- | --- |
| `entity_comments_requested` | Comments tab opened, refreshed or paged; has `cursor`, `limit`, optional `thread_root_id` |
| [`entity.presentComments`](https://docs.slack.dev/reference/methods/entity.presentcomments) | Return comments; accepts `user_auth_required`, `user_auth_url` |
| `view_submission` (view type `entity_comment`) | Post (`work-object-post-comment`) or edit (`work-object-edit-comment`) |
| `block_actions` | Delete, using your `delete_action_id` |
| [`entity.acknowledgeCommentAction`](https://docs.slack.dev/reference/methods/entity.acknowledgecommentaction) | Confirm or reject an action |

| `acknowledgeCommentAction` field | Type | Required | Description |
| --- | --- | --- | --- |
| `trigger_id` | string | Yes | From the interaction payload |
| `comment` | Comment | For successful post/edit | Persisted comment |
| `error` | string | No | Failure message; send `comment` or `error`, not both |

| Comment capability | Description |
| --- | --- |
| `can_reply`, `reply_count` | Offer a thread |
| `reply_users`, `latest_reply_ts` | Optional preview (up to two users) |
| `can_edit`, `can_delete`, `can_post_comment` | Which controls Slack renders |

## Notes

- Add `entity_comments` only if the entity supports comments; `count: 0` still links to the comment tab. It goes in both unfurl and flexpane metadata.
- Security: authorize every view, post, edit and delete against your own system. `external_ref`, `entity_url` and comment IDs are caller-supplied and untrusted; `can_*` flags are UI only. Return empty `comments` to unauthorized viewers and an `error` for unauthorized changes.
- Top-level requests return only parents (with thread previews); replies are sent only for a `thread_root_id` request, each pointing to its parent.
- When authentication is required, answer with `user_auth_required: true` plus `user_auth_url` and no `comments`; use the same logic as the flexpane.
- Acknowledge the interaction request or users see an error. New comments have an empty `external_id`; edits carry your comment ID.
- `can_delete` without `delete_action_id` shows a button that does nothing.

## Related

- [Implementing Work Objects](./work-objects-implementation.md)
- [Overview](./work-objects-overview.md)
