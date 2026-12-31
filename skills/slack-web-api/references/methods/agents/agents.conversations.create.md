---
source: https://docs.slack.dev/reference/methods/agents.conversations.create
---

# agents.conversations.create

Creates a dedicated code channel for an agent session.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.create` |
| JavaScript (Bolt) | `app.client.agents.conversations.create` |
| Python (Bolt) | `app.client.agents_conversations_create` |
| Java (Bolt) | `app.client().agentsConversationsCreate` |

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
| `name` | string | yes | — | Display name, 1 to 200 characters. Required without an origin link; with `origin_channel_id` and `origin_message_ts` it is optional, the channel being named from that message and re-titled automatically. Example: `Help me debug auth flow`. |
| `team_id` | string | no | — | Encoded ID of the target workspace. Listed as required for org tokens lacking `origin_channel_id`; if omitted, derived from the origin channel. Example: `T1234567890`. |
| `session_id` | string | no | — | Opaque agent session ID (max 64 characters). If a channel already exists for it, that channel is returned instead of a new one. Example: `ses_abc123`. |
| `is_private` | boolean | no | — | Make the channel private. Unset, it follows the privacy of `origin_channel_id`, or is public when there is no origin. An explicit value always wins. Example: `true`. |
| `origin_channel_id` | string | no | — | Channel where the session started; requires `origin_message_ts`. It must be accessible to the caller and not a Slack Connect channel. With an org token and no `team_id`, its workspace is used. Max length `32`. Example: `C1234567890`. |
| `origin_message_ts` | string | no | — | Timestamp of the message that started the session; requires `origin_channel_id`. Its author is invited automatically. Max length `32`. Example: `1234567890.123456`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_creation_failed` | Creating the code channel failed. |
| `channel_not_viewable` | The session has a channel, but the caller isn't permitted to view it. |
| `feature_disabled` | The caller may not create code channels; that takes a recognized agent session app or a user with the feature enabled. |
| `invalid_agent` | The calling app's agent bot user is not a valid bot. |
| `invalid_origin_link` | Bad origin link: `origin_channel_id` and `origin_message_ts` were not sent together, the channel is missing or inaccessible to the caller, or no message exists at that timestamp. |
| `invite_failed` | Channel creation succeeded, but inviting the agent bot failed. |
| `name_or_origin_required` | Give a name, or an origin link (`origin_channel_id` and `origin_message_ts`) from which the channel name is derived. |
| `no_shared_workspace` | The app and the requesting user share no workspace; an org app needs a grant on at least one of the user's workspaces. |
| `open_failed` | The channel was created, but opening it in the sidebar failed. |
| `origin_channel_externally_shared` | The origin message is in a Slack Connect (externally shared) channel, DM or group DM, from which code channels cannot be created. |
| `origin_channel_is_file_channel` | The origin message is a file or canvas comment, and code channels cannot come from file channels; if the canvas belongs to a code channel, continue that session. |
| `restricted_action` | The caller may not create channels of the requested type in this workspace. |
| `user_not_enabled` | Code channels are not enabled for the author of the origin message. |

## Notes

- Bot tokens only; user tokens are rejected. The calling bot becomes the channel's agent and is invited. Typical trigger: an `app_mention` asking for multi-step work, without the user having to request a channel.
- With `origin_channel_id` and `origin_message_ts`, the origin conversation gets a card linking to the new channel, the message author is invited, and `origin_link` is set. An unresolvable value fails with `invalid_origin_link` and creates nothing.
- With an origin and no `is_private`, privacy matches the origin channel and its members may join (recommended). An explicit `is_private` overrides this, even making a public channel from a private origin.
- With `session_id` the call is idempotent: an existing channel for that session is returned, so agents can reconnect after retries or restarts.
- Enterprise Grid: workspace tokens use their own workspace (a different `team_id` gives `team_not_found`). Org tokens with `team_id` need a workspace in the org (else `team_not_found`) where the app has access (else `app_not_installed_on_team`).
- Org token without `team_id`: tries the origin channel's workspace (recommended), then the creator's default, then any shared by app and user; a fallback needs app access. None qualifying gives no_shared_workspace. Pass `team_id` whenever you know it.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
