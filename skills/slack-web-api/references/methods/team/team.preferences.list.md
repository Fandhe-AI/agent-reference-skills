---
source: https://docs.slack.dev/reference/methods/team.preferences.list
---

# team.preferences.list

Returns a few of a workspace's team preferences.

## Signature / Usage

```http
POST https://slack.com/api/team.preferences.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.preferences.list` |
| JavaScript (Bolt) | `app.client.team.preferences.list` |
| Python (Bolt) | `app.client.team_preferences_list` |
| Java (Bolt) | `app.client().teamPreferencesList` |

Example success response:

```json
{
  "ok": true,
  "display_real_names": false,
  "disable_file_uploads": "disable_all",
  "msg_edit_window_mins": 25,
  "who_can_post_general": "everyone"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `team.preferences:read` |
| User token scopes | `team.preferences:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_auth` | The supplied token is invalid. |
| `invalid_team` | No workspace is associated with the token presented. |

## Notes

- `disable_file_uploads` can be `"disallow_all"`, `"allow_all"`, `"type:owner,type:admin"` or `"type:regular"`.
- The official page is inconsistent: its example response shows `"disable_all"`, which is not in that list.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
