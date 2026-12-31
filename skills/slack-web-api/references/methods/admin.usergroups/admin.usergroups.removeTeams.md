---
source: https://docs.slack.dev/reference/methods/admin.usergroups.removeTeams
---

# admin.usergroups.removeTeams

Unlinks one or more default workspaces from an org-wide IdP group or Admin group.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.removeTeams
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.removeTeams` |
| JavaScript (Bolt) | `app.client.admin.usergroups.removeTeams` |
| Python (Bolt) | `app.client.admin_usergroups_removeTeams` |
| Java (Bolt) | `app.client().adminUsergroupsRemoveTeams` |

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
| User token scopes | `admin.teams:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `usergroup_id` | string | yes | — | Encoded ID of the usergroup (IdP group). Example: `S12345678`. |
| `team_ids` | array | yes | — | Comma-separated encoded workspace IDs, at most `100`; each must belong to the token's organization. Example: `T12345678,T98765432`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | An unexpected error happened. |
| `invalid_team_ids` | Some team IDs are invalid; the response's `errors` field lists them. |
| `no_team_ids_given` | `team_ids` was empty. |
| `restricted_action` | The caller may not update the given usergroup. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so removing workspaces from usergroups is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `usergroup_not_found` | `usergroup_id` was not found. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
