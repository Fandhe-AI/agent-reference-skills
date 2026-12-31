---
source: https://docs.slack.dev/reference/methods/admin.roles.addAssignments
---

# admin.roles.addAssignments

Adds members to a role with the specified scopes, granting them that role's permissions.

## Signature / Usage

```http
POST https://slack.com/api/admin.roles.addAssignments
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.roles.addAssignments` |
| JavaScript (Bolt) | `app.client.admin.roles.addAssignments` |
| Python (Bolt) | `app.client.admin_roles_addAssignments` |
| Java (Bolt) | `app.client().adminRolesAddAssignments` |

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
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `role_id` | string | yes | — | ID of the role the users are assigned to. Example: `R0001`. |
| `entity_ids` | array | yes | — | Entity IDs to assign the role on; these may be org, team or channel IDs. Example: `['T00000001', 'E00000002']`. |
| `user_ids` | array | yes | — | IDs of the users to add to the role. Example: `['U00000001', 'U00000002', 'U00000003']`. |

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
| `not_permitted` | Users cannot be assigned to a permission set directly; assign a user group using `admin.roles.addUsergroups`. |
| `too_many_entities` | No more than 10 role scopes may be passed. |
| `too_many_users` | The user list is limited to 10. |

## Notes

- All user, team and org IDs passed are processed. Invalid ones are rejected, with reasons, in `rejected_users` and/or `rejected_entities`.
- Team or Org scope roles: Analytics `Rl0L`, Audit Logs `Rl0C`, Channel Admin `Rl01`, Channel Manager `Rl0A`, Conversation `Rl05`, Role Admin `Rl02`, Slack Platform Developer `Rl0B`, User Admin `Rl03`.
- Org-only scope roles: DLP `Rl09`, Exports `Rl0F`, Integrations Manager `Rl0D`, Legal Holds `Rl04`, Message Activity Manager `Rl0E`, Sales `Rl0G`, Security `Rl0J`, Workflow Admin `Rl0K`. Org Owners and Org Admins on Enterprise plans can assign these roles.
- The app must be installed by an Enterprise admin or owner on the whole organization, not one workspace; Admin API calls reach across the entire org.
- An installing Org Admin or Owner needs the Channel Management role with access to both public and private channels, or installation fails with `not_allowed`.
- Per the error list, one call takes at most 10 user IDs and 10 role scopes.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.roles methods](./README.md)
- [Scopes](../../scopes/README.md)
