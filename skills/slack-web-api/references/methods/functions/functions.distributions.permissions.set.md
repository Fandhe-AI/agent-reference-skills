---
source: https://docs.slack.dev/reference/methods/functions.distributions.permissions.set
---

# functions.distributions.permissions.set

Sets a custom function's access type and, for `named_entities`, which users, teams or orgs get access.

## Signature / Usage

```http
POST https://slack.com/api/functions.distributions.permissions.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api functions.distributions.permissions.set` |
| JavaScript (Bolt) | `app.client.functions.distributions.permissions.set` |
| Python (Bolt) | `app.client.functions_distributions_permissions_set` |
| Java (Bolt) | `app.client().functionsDistributionsPermissionsSet` |

Example success response:

```json
{
  "ok": true,
  "permission_type": "app_collaborators",
  "users": [
    {
      "user_id": "U01565LTEBD",
      "username": "joe_smith",
      "email": "joesmith@salesforce.com"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Configuration token scopes | `app_configurations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `function_id` | string | no | — | Encoded function ID. Example: `Fn12345`. |
| `function_callback_id` | string | no | — | Callback ID from the function's definition file. Example: `my_function`. |
| `function_app_id` | string | no | — | Encoded ID of the app. Example: `A12345`. |
| `permission_type` | string | no | — | Permission type that determines how the function may be distributed. Values: `everyone`, `app_collaborators`, `named_entities`, `system`. |
| `user_ids` | array | no | — | Encoded IDs of the users. Example: `U1234,U2345,U3456`. |
| `team_ids` | array | no | — | Team IDs allowed under `named_entities` permission. At most `50`. Example: `T00000001,T00000002,T00000003`. |
| `org_ids` | array | no | — | Org IDs allowed under `named_entities` permission. At most `50`. Example: `E00000001,E00000002,E00000003`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_edit_disabled` | Function access can't be changed here because Salesforce manages the app. |
| `app_not_found` | No such app exists. |
| `function_not_found` | No such function exists. |
| `invalid_named_entities` | At least one named entity could not be found. |
| `invalid_permission_type` | For this function, set `permission_type` to `named_entities` before adding users. |
| `permission_type_required` | `permission_type` must be provided. |
| `unknown_method` | No such API method. |
| `user_is_restricted` | Guests cannot call this with an app's user token; use the guest's own session token or the Slack CLI. |
| `user_not_found` | At least one named entity was not found. |

## Notes

- `permission_type` controls how the function can be distributed to other workflows; to limit it to specific people, supply their user IDs.
- Identify the function by its encoded ID, or by callback ID together with the app ID.
- The example response lists `users` while `permission_type` is `app_collaborators`, although the text ties the list to `named_entities`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [functions methods](./README.md)
- [Scopes](../../scopes/README.md)
