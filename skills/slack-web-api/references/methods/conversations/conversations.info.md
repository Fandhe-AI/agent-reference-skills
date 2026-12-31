---
source: https://docs.slack.dev/reference/methods/conversations.info
---

# conversations.info

Returns information about a conversation.

## Signature / Usage

```http
GET https://slack.com/api/conversations.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.info` |
| JavaScript (Bolt) | `app.client.conversations.info` |
| Python (Bolt) | `app.client.conversations_info` |
| Java (Bolt) | `app.client().conversationsInfo` |

Example success response:

```json
{
  "ok": true,
  "channel": {
    "id": "C012AB3CD",
    "name": "general",
    "is_channel": true,
    "is_group": false,
    "is_im": false,
    "is_mpim": false,
    "is_private": false,
    "created": 1654868334,
    "is_archived": false,
    "is_general": true,
    "unlinked": 0,
    "name_normalized": "general",
    "is_shared": false,
    "is_frozen": false,
    "is_org_shared": false,
    "is_pending_ext_shared": false,
    "pending_shared": [],
    "context_team_id": "T123ABC456",
    "updated": 1723130875818,
    "parent_conversation": null,
    "creator": "U123ABC456",
    "is_ext_shared": false,
    "shared_team_ids": [
      "T123ABC456"
    ],
    "pending_connected_team_ids": [],
    "topic": {
      "value": "For public discussion of generalities",
      "creator": "W012A3BCD",
      "last_set": 1449709364
    },
    "purpose": {
      "value": "This part of the workspace is for fun. Make fun here.",
      "creator": "W012A3BCD",
      "last_set": 1449709364
    },
    "properties": {
      "tabs": [
        {
          "id": "workflows",
          "label": "",
          "type": "workflows"
        },
        {
          "id": "files",
          "label": "",
          "type": "files"
        },
        {
          "id": "bookmarks",
          "label": "",
          "type": "bookmarks"
        }
      ]
    },
    "previous_names": []
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `groups:read`, `im:read`, `mpim:read`, `channels:read` |
| User token scopes | `groups:read`, `im:read`, `mpim:read`, `channels:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the conversation to look up. |
| `include_locale` | boolean | no | — | When `true`, the response includes the conversation's locale. Default `false`. |
| `include_num_members` | boolean | no | `false` | When `true`, the response includes the member count as `num_members`. Default `false`. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_is_limited_access` | The user can't access the channel; applies only to Salesforce limited access channels. |
| `channel_not_found` | An invalid `channel` was passed. |
| `external_channel_migrating` | The externally shared channel is migrating; retry later. |
| `missing_scope` | The calling token lacks required scopes for the operation. |

## Notes

- Returns a conversation object for a public or private channel, DM or multi-person DM, depending on the `channel` ID and token permissions.
- `unread_count` and `unread_count_display` appear only for DMs.
- An empty `properties.tabs` set is left out of the channel object.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
