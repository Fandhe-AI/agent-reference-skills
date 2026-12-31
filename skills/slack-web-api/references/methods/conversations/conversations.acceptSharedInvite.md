---
source: https://docs.slack.dev/reference/methods/conversations.acceptSharedInvite
---

# conversations.acceptSharedInvite

Accepts a Slack Connect channel invitation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.acceptSharedInvite
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.acceptSharedInvite` |
| JavaScript (Bolt) | `app.client.conversations.acceptSharedInvite` |
| Python (Bolt) | `app.client.conversations_acceptSharedInvite` |
| Java (Bolt) | `app.client().conversationsAcceptSharedInvite` |

Example success response:

```json
{
	"ok": true,
	"implicit_approval": true,
	"channel_id": "C0001111",
	"invite_id": "I00043221"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `conversations.connect:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_name` | string | yes | — | Channel name, applied if the channel does not yet exist in your workspace. Example: `puppies-r-us`. |
| `is_private` | boolean | no | — | Whether the channel should be private. Example: `true`. |
| `free_trial_accepted` | boolean | no | — | Whether to use the workspace's free trial to start using Slack Connect. |
| `invite_id` | — | no | — | ID of the invite to accept; provide this or `channel_id`. See the `shared_channel_invite_received` event payload for how to get it. |
| `channel_id` | — | no | — | ID of the channel to accept; provide this or `invite_id`. |
| `team_id` | — | no | — | Workspace in which to accept the channel; required with an org-level token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `accepter_email_not_verified` | The email address of the accepting user is still unverified; verification is required before acceptance. |
| `channel_conversion_in_progress` | No channel connection can be created during an ongoing channel conversion. |
| `connection_limit_exceeded` | The channel has reached its external connection limit. |
| `email_does_not_match` | The user's email differs from the invite's email. |
| `failed_to_start_trial` | A trial could not be started on shared invite acceptance. |
| `has_already_connected_to_org` | A team on a workspace of the org is already in the channel. |
| `invalid_arguments` | The API arguments are invalid; specify either `sig` or `invite_id`. |
| `invalid_emoji_not_allowed` | The requested name includes an emoji. |
| `invalid_host_team` | The host workspace is not valid. |
| `invalid_link` | No invite matches the given ID. |
| `invalid_name` | The `channel_name` value is not valid. |
| `invalid_name_maxlength` | `channel_name` is over the maximum length. |
| `invalid_name_punctuation` | `channel_name` consisted solely of punctuation. |
| `invalid_name_required` | `channel_name` was empty. |
| `invalid_name_specials` | `channel_name` has disallowed special characters or uppercase letters. |
| `invalid_privacy` | The channel privacy value is not valid. |
| `invalid_recipient_team` | The team accepting is not the intended recipient. |
| `invalid_target_team` | An invalid target workspace was specified. |
| `invite_from_same_org` | Invites from your own org or workspace cannot be accepted. |
| `invite_not_found` | No Slack Connect channel invite matches the given ID. |
| `invite_used` | The invite was already accepted. |
| `is_pending_connected_to_org` | A team already pending for the channel belongs to the same org as the accepting team. |
| `legacy_connection_invalid_org` | Teams that were not previously connected to this legacy channel cannot connect. |
| `legacy_connection_limit_exceeded` | A legacy ESC channel cannot be shared with a third team. |
| `name_taken` | Your workspace already has a channel with the desired name. |
| `not_allowed_for_grid_workspace` | This workspace is not permitted to accept. |
| `not_paid` | The feature is not accessible to this workspace. |
| `restricted_action` | A team preference blocks the authenticated user from creating private channels. |
| `team_not_found` | The team in the `team_id` argument does not exist. |
| `user_cannot_create_channel` | The user may not create channels. |
| `user_is_restricted` | A restriction on this user prevents accepting the invite. |
| `user_not_found` | The user accepting the invite does not belong to the team given in `team_id`. |
| `user_required_to_accept_as_private_but_cannot` | The user is unable to accept a private channel invitation. |

## Notes

- If your workspace lacks the channel, it is created and named there.
- For a workspace not on a paid plan, a free trial is also started if it qualifies and `free_trial_accepted` is used; a previous trial can prevent acceptance.
- After acceptance, admins of your workspace or the host organization may still have to approve the channel (`conversations.approveSharedInvite`).
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
