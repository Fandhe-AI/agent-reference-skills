---
source: https://docs.slack.dev/reference/methods/admin.conversations.setTeams
---

# admin.conversations.setTeams

Sets which workspaces in an Enterprise org a public or private channel is connected to.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.setTeams
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.setTeams` |
| JavaScript (Bolt) | `app.client.admin.conversations.setTeams` |
| Python (Bolt) | `app.client.admin_conversations_setTeams` |
| Java (Bolt) | `app.client().adminConversationsSetTeams` |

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
| Bot token scopes | — |
| User token scopes | `admin.conversations:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | Encoded ID of the channel to add to or remove from workspaces. |
| `team_id` | — | no | — | Workspace owning the channel, for a local workspace channel. Leave out for cross-workspace or org-wide shared channels. |
| `target_team_ids` | array | no | — | Comma-separated workspaces to share the channel with. Not needed when sharing org-wide. Example: `T1234,T5678,T9012,T3456`. |
| `org_channel` | boolean | no | `false` | Set to true if the channel must be converted into an org channel. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_add_legacy_disconnected_channel_to_workspaces` | A legacy disconnected channel can't be added to workspaces. |
| `cannot_move_local_channel` | This API can't move a local channel between workspaces. |
| `channel_cannot_be_unshared` | This workspace can't unshare the channel. |
| `channel_conversion_in_progress` | Workspaces can't be changed while the channel is converting; retry later, and contact Slack support if it persists. |
| `channel_not_found` | The channel is missing or not shared with this workspace. |
| `channel_type_not_supported` | The requested `channel_id` is an unsupported channel type. |
| `could_not_set_teams_for_channel` | The target workspace doesn't have the requested `channel_id` shared with it. |
| `default_org_wide_channel` | A default org wide channel can't be unshared from a workspace. |
| `externally_shared_or_disconnected_channel` | The channel is externally shared now or was previously. |
| `insufficient_permissions_to_share_channel` | The authenticated user, not being an org admin or owner, tried to add or remove an unlisted workspace hidden from them; have an org admin or owner with permission to manage the channel make the change. |
| `invalid_channel_id` | The `channel_id` value is invalid. |
| `invalid_target_team` | The target workspace is not valid. |
| `managed_channel_not_supported` | Managed channels cannot be unshared. |
| `name_taken` | The proposed new channel name is already used in your organization. |
| `not_allowed_for_grid_workspace` | Slack Connect is not permitted for this Enterprise org workspace. |
| `not_enabled` | Your team does not have this API endpoint enabled. |
| `restricted_action` | This API caller may not perform the operation. |
| `too_many_target_teams` | The `target_team_ids` list is too long. |
| `unsupported_arguments` | Some method arguments are unsupported. |

## Notes

- With `team_id`, `channel_id` becomes a regular channel on that workspace; with `target_team_ids`, it becomes a cross-workspace shared channel on all listed workspaces.
- Can both add and remove workspaces, including the one where the channel originated.
- When connecting a workspace to many channels, history appears only after all are processed; a hard refresh is needed to see it sooner. Large requests may take a while.
- Requires an org-wide install by an Enterprise org admin or owner. The installer needs the Channel Management role with Public and Private channel access, else `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
