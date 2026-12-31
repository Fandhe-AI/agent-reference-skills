---
source: https://docs.slack.dev/reference/methods/admin.conversations.restrictAccess.addGroup
---

# admin.conversations.restrictAccess.addGroup

Adds an IDP group to a private channel's access allowlist.

## Signature / Usage

```http
GET https://slack.com/api/admin.conversations.restrictAccess.addGroup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.restrictAccess.addGroup` |
| JavaScript (Bolt) | `app.client.admin.conversations.restrictAccess.addGroup` |
| Python (Bolt) | `app.client.admin_conversations_restrictAccess_addGroup` |
| Java (Bolt) | `app.client().adminConversationsRestrictAccessAddGroup` |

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
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `group_id` | — | yes | — | ID of the IDP group to allowlist for the private channel. |
| `channel_id` | — | yes | — | ID of the channel to link the group to. |
| `team_id` | — | no | — | Workspace containing the channel. Required when the channel is tied to only one workspace; optional for channels shared across the organization. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_add_more_channels_to_group` | The group already has the maximum number of linked channels. |
| `cannot_add_more_groups_to_channel` | The channel already has the maximum number of linked groups. |
| `channel_is_not_private` | The channel is public, an MPDM, a DM, or externally shared. |
| `channel_not_found` | No channel was found for `channel_id`. |
| `default_channel_restricted` | The channel is one of the workspace's default channels. |
| `feature_not_enabled` | The feature is not enabled. |
| `group_already_linked_to_channel` | The channel already has this IdP group linked. |
| `group_must_not_be_empty` | The IdP group has no members at present. |
| `group_not_found` | No `group_id` match was found. |
| `invalid_auth` | Either the token is not from an enterprise or the supplied team ID is outside this enterprise. |
| `invalid_channel` | This channel cannot be linked to an IdP group, i.e. it is public or externally shared. |
| `invalid_channel_type` | The channel is public, externally shared, a DM or a multi-party DM. |
| `no_channel_memberships` | There are no members in the channel. |
| `not_an_admin` | The token is not an Org Admin's or Owner's. |
| `team_not_found` | No team can be found for `team_id`. |
| `unable_to_link_idp_group_and_channel` | Linking the IdP group to the channel is not possible. |

## Notes

- After this, only members of an allowlisted IDP group can access the channel.
- If this is the first group linked to the channel, everyone outside the group is removed, including bot users of apps and integrations.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
