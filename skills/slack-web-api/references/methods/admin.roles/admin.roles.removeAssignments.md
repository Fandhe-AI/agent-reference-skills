---
source: https://docs.slack.dev/reference/methods/admin.roles.removeAssignments
---

# admin.roles.removeAssignments

Revokes a role from a set of users for the given scopes and entities.

## Signature / Usage

```http
POST https://slack.com/api/admin.roles.removeAssignments
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.roles.removeAssignments` |
| JavaScript (Bolt) | `app.client.admin.roles.removeAssignments` |
| Python (Bolt) | `app.client.admin_roles_removeAssignments` |
| Java (Bolt) | `app.client().adminRolesRemoveAssignments` |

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
| User token scopes | `admin.roles:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `role_id` | string | yes | — | ID of the role the users are assigned to. Example: `R0001`. |
| `entity_ids` | array | yes | — | Entity IDs to revoke the role on; these may be org, team or channel IDs. Example: `['T00000001', 'E00000002']`. |
| `user_ids` | array | yes | — | IDs of the users losing the role. Example: `['U00000001', 'U00000002', 'U00000003']`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_role_admin` | The user lacks permission to change the admin role. |
| `failed_for_some_entities` | One or more role scope IDs are invalid. |
| `failed_for_some_users` | One or more user IDs are invalid. |
| `failed_for_some_users_and_entities` | One or more role scope IDs are invalid. |
| `feature_not_enabled` | The API is not currently enabled. |
| `invalid_actor` | Only Admins and Owners can use this API. |
| `invalid_role_id` | The given role type does not exist. |
| `no_valid_entities` | None of the supplied entities is valid. |
| `no_valid_users` | All of the supplied users were invalid. |
| `not_permitted` | Permission sets do not allow adding or removing users. |
| `too_many_entities` | No more than 10 role scopes may be passed. |
| `too_many_users` | The user list is limited to 10. |

## Notes

- Removes the assignments of every ID in `user_ids` for all listed org, team or channel entities, anywhere in the organization.
- Invalid user or entity IDs are rejected, with reasons, under `rejected_users` and/or `rejected_entities`.
- The app must be installed by an Enterprise admin or owner on the whole organization, not an individual workspace.
- An installing Org Admin or Owner needs the Channel Management role with access to public and private channels, or `not_allowed` is returned at install time.
- Per the error list, one call takes at most 10 user IDs and 10 role scopes.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.roles methods](./README.md)
- [Scopes](../../scopes/README.md)
