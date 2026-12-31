---
source: https://docs.slack.dev/reference/methods/admin.usergroups.addTeams
---

# admin.usergroups.addTeams

Links one or more default workspaces to an organization-wide IdP group.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.addTeams
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.addTeams` |
| JavaScript (Bolt) | `app.client.admin.usergroups.addTeams` |
| Python (Bolt) | `app.client.admin_usergroups_addTeams` |
| Java (Bolt) | `app.client().adminUsergroupsAddTeams` |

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
| `team_ids` | array | yes | — | Comma-separated encoded workspace IDs; each must belong to the token's organization. Example: `T12345678,T98765432`. |
| `auto_provision` | boolean | no | `false` | If `true`, new workspace accounts are created automatically for the IdP group members. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `auto_provision_failure` | Assigning IDP group members to a particular workspace failed; the `errors` element lists failed team IDs. |
| `auto_provision_required` | `auto_provision` must be `true` because the IDP group requires a mandatory workspace link. |
| `internal_error` | An unexpected error happened. |
| `invalid_team_ids` | Some team IDs are invalid; the response's `errors` field lists them. |
| `multi_workspace_restriction` | Some IDP group members cannot be linked to more than one workspace. |
| `no_team_ids_given` | `team_ids` was empty. |
| `restricted_action` | The caller may not update the given usergroup. |
| `team_limit_exceeded` | The org group would end up with more teams than its limit allows. |
| `usergroup_not_found` | `usergroup_id` was not found. |
| `workspace_not_eligible` | The workspace is not on the org's eligible-workspace allow-list, so it cannot be linked to this IdP group. |

## Notes

- Linking a workspace automatically adds the IdP group's members to it.
- Enterprise organizations only, and only for IdP user groups that span the organization.
- Some workspaces can succeed while others fail; an `errors` element lists the `team_ID` values that were not linked.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
