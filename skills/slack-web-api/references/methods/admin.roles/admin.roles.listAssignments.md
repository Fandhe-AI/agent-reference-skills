---
source: https://docs.slack.dev/reference/methods/admin.roles.listAssignments
---

# admin.roles.listAssignments

Lists role assignments across entities, optionally filtered by roles, entities or both.

## Signature / Usage

```http
GET https://slack.com/api/admin.roles.listAssignments
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.roles.listAssignments` |
| JavaScript (Bolt) | `app.client.admin.roles.listAssignments` |
| Python (Bolt) | `app.client.admin_roles_listAssignments` |
| Java (Bolt) | `app.client().adminRolesListAssignments` |

Example success response:

```json
{
  "ok": true,
  "role_assignments": [
    {
      "role_id": "Rl0C",
      "entity_id": "T123ABC456",
      "user_id": "U123ABC456",
      "date_create": 1677038902
    },
    {
      "role_id": "Rl0C",
      "entity_id": "T123ABC456",
      "user_id": "U123ABC456",
      "date_create": 1677038902
    },
    {
      "role_id": "Rl0A",
      "entity_id": "C123ABC456",
      "user_id": "U123ABC456",
      "date_create": 1666624374
    },
    {
      "role_id": "Rl03",
      "entity_id": "E123ABC456",
      "user_id": "U123ABC456",
      "date_create": 1663617026
    },
    {
      "role_id": "Rl01",
      "entity_id": "E123ABC456",
      "user_id": "U123ABC456",
      "date_create": 1643231331
    }
  ],
  "response_metadata": {
    "next_cursor": "dXNlcl9pZDozMDA1NjIwNTc0MjYyO2VudGl0eV90eXBlOjE7ZW50aXR5X2lkOjMwMDUxODcyMTczNjY7ZGF0ZV9jcmVhdGU6MTY0MzIzMTMzMQ=="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.roles:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `5c3e53d5`. |
| `limit` | integer | no | `200` | Maximum number of items returned, from 1 to 200 inclusive. Example: `50`. |
| `role_ids` | array | no | — | Role IDs used to restrict the results. Example: `['Rl01', 'Rl0A']`. |
| `entity_ids` | array | no | — | Entities the roles apply to. Example: `['T12345', 'C12345']`. |
| `sort_dir` | string | no | — | Sort direction, `ASC` or `DESC`. The default is descending by `date_create`. Example: `DESC`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | The API is not currently enabled. |
| `invalid_actor` | Only Admins and Owners can use this API. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `invalid_cursor` | An invalid cursor was sent. |
| `invalid_role_id` | Validation failed for at least one role ID. |
| `invalid_sort` | The sort parameters are not valid. |

## Notes

- By default every assignment in the whole org is returned. Narrow to roles with `role_ids` and page with `limit` and `cursor`.
- The response gives `role_id`, `entity_id`, `user_id` and the assignment's creation date.
- Needs a token from an app that an Enterprise admin or owner installed on the entire organization, not on a single workspace.
- An installing Org Admin or Owner needs the Channel Management role with access to public and private channels, otherwise the install is refused with `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.roles methods](./README.md)
- [Scopes](../../scopes/README.md)
