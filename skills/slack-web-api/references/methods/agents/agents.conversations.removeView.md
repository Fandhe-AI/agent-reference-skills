---
source: https://docs.slack.dev/reference/methods/agents.conversations.removeView
---

# agents.conversations.removeView

Removes a view from a code channel.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.removeView
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.removeView` |
| JavaScript (Bolt) | `app.client.agents.conversations.removeView` |
| Python (Bolt) | `app.client.agents_conversations_removeView` |
| Java (Bolt) | `app.client().agentsConversationsRemoveView` |

Example success response:

```json
{
  "ok": true,
  "channel_id": "C9876543210",
  "view_id": "T1234567890"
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
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Auth token with the `code_channels:manage` scope; it has to be a granular bot token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | Code channel that holds the view. |
| `view_key` | string | no | — | Agent-assigned view key, 1 to 256 characters; use the canvas or list ID for those views. It never removes the Code tab diff. Supply this or `view_id`, not both. |
| `view_id` | string | no | — | Encoded tab ID as returned by `agents.conversations.setView` or `agents.conversations.listViews` (`code` for the Code tab diff). Supply this or `view_key`, not both. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `ambiguous_view_key` | Several views in the channel share this `view_key` (unique only per view type), so nothing was removed; use the view's `view_id`. |
| `channel_not_found` | The specified value isn't a valid channel. |
| `invalid_arguments` | Send exactly one of `view_key` and `view_id`. |
| `not_agent_channel` | The channel given is not a code channel. |
| `not_authorized` | The caller is neither an authorized agent bot nor a member of the channel. |
| `not_view_owner` | Only the creating agent bot may remove this view; the Code tab diff, `canvas` or `list` views, and ownerless views can be removed by any of the channel's agent bots. |
| `view_not_found` | The channel has no agent view matching the given `view_key` or `view_id`. |
| `view_remove_failed` | Updating the view's tab or channel properties failed; retrying is safe. |

## Notes

- Give exactly one of `view_key` or `view_id`. A key shared by views of different types returns `ambiguous_view_key` and removes nothing. The Code tab diff is removable only by `view_id` `code`; a `canvas` or `list` by `view_id` or its own ID as key.
- Only the creating agent bot may remove a view (others get `not_view_owner`), keyed diffs included. Any channel agent bot may remove the Code tab diff, `canvas` or `list` views, or unowned views.
- Removes the tab and `code_channel` entry. `html`, `diff`, `block_kit` backing files are deleted, but not for `html` attached by `file_id` (still shared; delete it yourself). After removing the Code tab diff, that tab is hidden until the next unkeyed `diff` call; stop sending diffs once a PR tab exists.
- Removing a `pull_request` view stops routing that PR's GitHub activity to the channel unless another view links the same PR. A `canvas` itself is never deleted.
- Removing a `list` keeps the list and drops only the tracked tab. A channel share that `setView` created is withdrawn unless another tab of the list remains; a member-pinned tab's share is kept.
- `view_remove_failed` means the tab or channel properties could not be updated; retrying is safe.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
