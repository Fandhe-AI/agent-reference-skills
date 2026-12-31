---
source: https://docs.slack.dev/reference/methods/admin.usergroups.removeChannels
---

# admin.usergroups.removeChannels

Takes default channels (one or several) off an org-level IdP group.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.removeChannels
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.removeChannels` |
| JavaScript (Bolt) | `app.client.admin.usergroups.removeChannels` |
| Python (Bolt) | `app.client.admin_usergroups_removeChannels` |
| Java (Bolt) | `app.client().adminUsergroupsRemoveChannels` |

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
| User token scopes | `admin.usergroups:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `usergroup_id` | string | yes | — | ID of the IdP group. Example: `S00000000`. |
| `channel_ids` | array | yes | — | Channel IDs as a comma-separated string. Example: `C00000000,C00000001`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | One or more channel IDs couldn't be found, or one of those channels has an unsupported type. |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `internal_error` | Processing the request failed internally; please retry. |
| `invalid_auth` | The given workspace does not belong to this Enterprise organization. |
| `invalid_channels_limit` | More than 100 channel IDs were passed. |
| `not_an_admin` | The caller may not update this usergroup. |
| `not_an_enterprise` | The supplied token is outside any Enterprise organization. |
| `usergroup_not_found` | The given IdP group does not exist or was not found. |

## Notes

- Partial success is possible: `invalid_channels` lists channels not removed, due to insufficient permission to manage them, invalid IDs or unsupported channel types.
- A token not tied to an Org Admin or Owner gets an error response.
- The sample partial-success response is `ok: false` with a channel-not-found error, so check `invalid_channels` to see what failed.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
