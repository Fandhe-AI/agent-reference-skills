---
source: https://docs.slack.dev/reference/methods/team.externalTeams.list
---

# team.externalTeams.list

Lists all connected external teams with connection details.

## Signature / Usage

```http
GET https://slack.com/api/team.externalTeams.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.externalTeams.list` |
| JavaScript (Bolt) | `app.client.team.externalTeams.list` |
| Python (Bolt) | `app.client.team_externalTeams_list` |
| Java (Bolt) | `app.client().teamExternalTeamsList` |

Example success response:

```json
{
  "ok": true,
  "organizations": [
    {
      "team_id": "T123ABC456",
      "team_name": "Sandra Inc.",
      "team_domain": "sandra",
      "public_channel_count": 1,
      "private_channel_count": 1,
      "im_channel_count": 1,
      "mpim_channel_count": 1,
      "connected_workspaces": {
        "workspace_id": "Jesse Inc",
        "workspace_name": "E123ABC456"
      },
      "slack_connect_prefs": {},
      "connection_status": "CONNECTED",
      "last_active_timestamp": 1718656058,
      "is_sponsored": false,
      "canvas": {
        "total_count": 1,
        "ownership_details": [
          {
            "team_id": "T123ABC456"
          },
          {
            "count": 1
          }
        ]
      },
      "lists": {
        "total_count": 1,
        "ownership_details": [
          {
            "team_id": "T123ABC456"
          },
          {
            "count": 1
          }
        ]
      }
    }
  ],
  "total_count": 1,
  "response_metadata": {
    "next_cursor": "T123ABC999"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `conversations.connect:manage`, `team:read` |
| User token scopes | — |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `limit` | integer | no | `20` | Maximum items per page, from 1 to 25. |
| `cursor` | string | no | — | Pagination cursor: the team ID returned as `next_cursor` in a previous response's `response_metadata`; omit for the first page. Example: `T123ABC456`. |
| `sort_field` | string | no | `team_name` | Name of the field to sort on. Values: `team_name`, `last_active_timestamp`, `connection_status`. |
| `sort_direction` | string | no | `asc` | Sort order, asc or desc. Values: `asc`, `desc`. |
| `slack_connect_pref_filter` | array | no | — | Filter by Slack Connect pref overrides. Values: `approved_orgs_only`, `allow_sc_file_uploads`, `profile_visibility`, `away_team_sc_invite_permissions`, `accept_sc_invites`, `sc_mpdm_to_private`, `external_awareness_context_bar`, `interact_with_externally_owned_workflows`, `external_teams_interact_with_locally_owned_workflows`. |
| `workspace_filter` | array | no | — | Encoded workspace ID; shows only orgs connected on that workspace. |
| `connection_status_filter` | string | no | — | Filter on the connected team's status. Values: `CONNECTED`, `DISCONNECTED`, `BLOCKED`, `IN_REVIEW`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | The request hit an internal processing error. |
| `invalid_arguments` | At least one API argument is invalid. |
| `invalid_workspace_filter` | The workspace specified is invalid. |
| `not_allowed` | The user may not perform this action. |
| `restricted_action` | The user is not allowed to carry out the action. |
| `user_cannot_manage_workspace` | The caller cannot manage the workspace named in the workspace filter. |

## Notes

- Enterprise plan only.
- Covers teams connected through Slack Connect.
- Corrected from the official docs: the `cursor` text names a `team_id` attribute in `response_metadata`, while the example response returns `next_cursor` there.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
