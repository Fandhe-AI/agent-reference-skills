---
source: https://docs.slack.dev/reference/methods/agents.conversations.setProperties
---

# agents.conversations.setProperties

Sets code channel properties: context bar items and external resource details.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.setProperties
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.setProperties` |
| JavaScript (Bolt) | `app.client.agents.conversations.setProperties` |
| Python (Bolt) | `app.client.agents_conversations_setProperties` |
| Java (Bolt) | `app.client().agentsConversationsSetProperties` |

Example success response:

```json
{
  "ok": true,
  "channel_id": "C9876543210"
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
| `channel_id` | string | yes | — | Code channel to update. |
| `title` | string | no | — | New session display title, up to 200 characters. |
| `status` | string | no | — | New agent session status. Values: `active`, `processing`, `suspended`, `closed`. |
| `code_channel` | object | no | — | Code channel properties to set; only the fields supplied change. |
| `agent_resource` | object | no | — | Agent resource properties to set; only the fields supplied change. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The given `channel_id` doesn't match a valid channel. |
| `invalid_arguments` | Unaccepted fields such as `code_channel.pr_url`, `pr_number`, `pr_title`, `ci_url` or `ci_state` were sent; show a pull request by adding a `pull_request` view via `agents.conversations.setView`. |
| `invalid_pr_status` | `code_channel.pr_status` must be `open`, `draft`, `merged`, `closed`, `blocked`, or empty; nothing from the call was saved. |
| `invalid_status` | The `status` value is not a recognized agent session status. |
| `invalid_title` | The `title` value is not valid. |
| `no_properties_provided` | Supply one or more property fields. |
| `not_agent_channel` | The channel given is not a code channel. |
| `not_authorized` | The caller is not an agent bot authorized for the channel. |
| `pr_link_failed` | Properties were saved (no rollback), but updating the channel's pull request links, which route GitHub activity, failed; repeat the same call. |

### Warnings

| Code | Meaning |
| --- | --- |
| `summary_message_not_found` | `summary_message` was ignored because its `message_ts` matches no message in this channel. |
| `too_many_context_bar_items` | Over 5 context bar items were sent; only the first 5 were applied. |

## Notes

- At least one property field is required. Updates are partial, except `code_channel.context_bar_items`, which replaces the whole bar: resend items to keep. Over 5 items, only the first 5 are kept, with warning `too_many_context_bar_items`.
- An item is either a link (`url`) or an app-dispatched action (`item_type` of `action`). With both, `item_type` is saved as `info`, with warning `action_with_url_overridden_to_info`.
- `status` and `title` are being deprecated in the sessions API unification; use `agents.sessions.setStatus` and `agents.sessions.rename`.
- Show pull requests as `pull_request` views via `agents.conversations.setView`. `code_channel` rejects `ci_state`, `ci_url`, `pr_title`, `pr_number` and `pr_url` with `invalid_arguments`.
- `code_channel.pr_status` is a channel-wide PR rollup that Slack never sets; keep it current yourself. Values: `open`, `draft`, `merged`, `closed`, `blocked`, or empty to clear. Others give `invalid_pr_status` and nothing in the call is saved.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
