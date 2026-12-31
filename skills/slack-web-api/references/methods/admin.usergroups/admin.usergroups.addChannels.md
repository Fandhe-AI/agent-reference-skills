---
source: https://docs.slack.dev/reference/methods/admin.usergroups.addChannels
---

# admin.usergroups.addChannels

Adds up to 100 default channels to an IdP group.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.addChannels
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.addChannels` |
| JavaScript (Bolt) | `app.client.admin.usergroups.addChannels` |
| Python (Bolt) | `app.client.admin_usergroups_addChannels` |
| Java (Bolt) | `app.client().adminUsergroupsAddChannels` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.usergroups:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `usergroup_id` | string | yes | — | IdP group that receives the default channels. Example: `S00000000`. |
| `channel_ids` | array | yes | — | Channel IDs as a comma-separated string. Example: `C00000000,C00000001`. |
| `team_id` | string | no | — | Workspace in which to add the default channels. Example: `T00000000`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | A provided channel ID wasn't found, or one of the channels is of an unsupported type. |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `invalid_auth` | The given workspace does not belong to this organization. |
| `invalid_channels_limit` | More than 100 channel IDs were passed. |
| `not_an_admin` | The caller may not update this usergroup. |
| `not_an_enterprise` | The supplied token is outside any Enterprise organization. |
| `team_not_found` | The provided workspace could not be found. |
| `user_channel_limit_exceeded` | Adding these channels would push at least one member over their channel limit. |
| `usergroup_not_found` | The given IdP group does not exist or was not found. |
| `usergroup_not_linked_to_team` | The IdP group is not linked to that workspace. |
| `usergroup_team_not_provisioned` | The IdP group's linked workspace has auto-provision turned off. |

## Notes

- Org-wide default channels, which everyone already belongs to, cannot be set as IdP group defaults here.
- Re-adding an already linked channel changes nothing; for instance, users who left it are not added back.
- Partial success is possible: `invalid_channels` lists channels not added, due to insufficient permission to manage them, invalid IDs or unsupported channel types.
- The sample partial-success response is `ok: false` with a channel-not-found error, so check `invalid_channels` to see what failed.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
