---
source: https://docs.slack.dev/reference/methods/admin.conversations.search
---

# admin.conversations.search

Searches public or private channels across an Enterprise organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.search
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.search` |
| JavaScript (Bolt) | `app.client.admin.conversations.search` |
| Python (Bolt) | `app.client.admin_conversations_search` |
| Java (Bolt) | `app.client().adminConversationsSearch` |

Example success response:

```json
{
  "ok": true,
  "conversations": [
    {
      "id": "GSEV0B5PY",
      "name": "privacy-channel",
      "purpose": "Group messaging with: @rita @nwhere @meanie",
      "member_count": -1,
      "created": 1578423973,
      "creator_id": "WPQ65MVKK",
      "is_private": true,
      "is_archived": true,
      "is_general": false,
      "last_activity_ts": 1583198954000200,
      "is_ext_shared": false,
      "is_global_shared": true,
      "is_org_default": false,
      "is_org_mandatory": false,
      "is_org_shared": true,
      "is_frozen": false,
      "connected_team_ids": [],
      "internal_team_ids_count": 4,
      "internal_team_ids_sample_team": "T013F30DBAB",
      "pending_connected_team_ids": [],
      "is_pending_ext_shared": false
    },
    {
      "id": "C013JDPD6CR",
      "name": "proj-decomposed-monolith",
      "purpose": "",
      "member_count": 1,
      "created": 1588786531,
      "creator_id": "WPQ65MVKK",
      "is_private": false,
      "is_archived": false,
      "is_general": false,
      "last_activity_ts": 1589854024000200,
      "is_ext_shared": false,
      "is_global_shared": false,
      "is_org_default": false,
      "is_org_mandatory": false,
      "is_org_shared": true,
      "is_frozen": false,
      "connected_team_ids": [],
      "internal_team_ids_count": 1,
      "internal_team_ids_sample_team": "TPQ67R81F",
      "pending_connected_team_ids": [],
      "is_pending_ext_shared": false
    }
  ],
  "next_cursor": "aWQ6Mw==",
  "total_count": 14823
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_ids` | array | no | — | Comma-separated IDs of the internal workspaces to search. Example: `T00000000,T00000001`. |
| `connected_team_ids` | array | no | — | Array of encoded team IDs for the external orgs to search. Example: `['T00000000','T00000001']`. |
| `query` | string | no | — | Channel name to search for. Example: `announcement`. |
| `limit` | integer | no | `10` | Maximum items returned, from 1 to 20 inclusive; defaults to 10. Example: `20`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `dXNlcjpVMEc5V0ZYTlo=`. |
| `search_channel_types` | array | no | — | Channel types to include or exclude, e.g. `private` to search private channels or `private_exclude` to leave them out. Example: `private,archived`. |
| `sort` | string | no | `member_count` | Sort key: `relevant` (closest match ranking), `name` (alphabetical), `member_count` (number of members) or `created` (creation date). Combine with `sort_dir` to control direction. Example: `name`. |
| `sort_dir` | string | no | `desc` | Sort direction: `asc` (ascending, 1 to 3 or a to c) or `desc` (descending). Example: `asc`. |
| `total_count_only` | boolean | no | — | Return just `total_count`, with no channel data. This also lets admins lacking channel manager permissions call the method. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `connected_team_passed_in_is_not_top_level_team` | An org in the external connected teams filter isn't top level; pass the connected org's top-level ID. |
| `external_team_not_connected_to_this_org` | The filter for externally connected teams names at least one team with no connection to this org. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `invalid_auth` | The token is not from an Enterprise organization, or a specified workspace is outside this Enterprise. |
| `invalid_cursor` | Bad cursor value; a common cause is query parameters that were not URL-encoded. |
| `invalid_search_channel_type` | Bad `search_channel_types`; use only the listed enum options with no spaces between them. |
| `invalid_sort` | The `sort` value is not valid. |
| `invalid_sort_dir` | The `sort_dir` value is not valid. |
| `not_allowed` | The user lacks channel management or admin rights on the searched scope (the token's team, or the org for an org-level token), even for `total_count_only`; without channel management there, only `total_count_only` is permitted, not channel data. |
| `not_an_admin` | The token is not tied to an Org Admin or Owner. |
| `not_an_enterprise` | `team_ids` is accepted only with an Enterprise org-level token or from an Enterprise+ workspace that has Admin API access. |
| `target_team_not_on_org` | `target_team` is outside the organization. |
| `team_not_found` | A workspace in `team_ids` was not found and is listed in `invalid_team_ids`; on an Enterprise+ workspace outside an Enterprise organization, only the calling workspace is allowed. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- `search_channel_types` accepts: `private`, `private_exclude`, `archived`, `exclude_archived`, `private_exclude_archived`.
- Further `search_channel_types` values: `org_wide`, `multi_workspace`, `exclude_org_shared`, `external_shared`, `external_shared_exclude`, `external_shared_private`, `external_shared_archived`.
- With several types, channels matching any one of them are searched. The names for externally shared and archived channels follow the same pattern as `private` and `private_exclude`.
- Searching private channels requires the token's user to have org permission to manage private channels (by default only the primary owner); lacking it causes `not_allowed`.
- In results, `member_count` is `-1` for archived channels; `0` or more is the current membership.
- An Enterprise org admin or owner must install the app org-wide. The installer needs the Channel Management role with Public and Private channel access, else `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
