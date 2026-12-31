---
source: https://docs.slack.dev/reference/methods/functions.distributions.permissions.remove
---

# functions.distributions.permissions.remove

Revokes users' access to a custom function whose `permission_type` is `named_entities`.

## Signature / Usage

```http
POST https://slack.com/api/functions.distributions.permissions.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api functions.distributions.permissions.remove` |
| JavaScript (Bolt) | `app.client.functions.distributions.permissions.remove` |
| Python (Bolt) | `app.client.functions_distributions_permissions_remove` |
| Java (Bolt) | `app.client().functionsDistributionsPermissionsRemove` |

Example success response:

```json
{
  "ok": true,
  "permission_type": "named_entities",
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
| `function_app_id` | string | no | — | Encoded app ID. Example: `A12345`. |
| `user_ids` | array | no | — | Encoded IDs of the users. Example: `U1234,U2345,U3456`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_not_found` | No such app exists. |
| `function_not_found` | No such function exists. |
| `invalid_permission_type` | For this function, set `permission_type` to `named_entities` before removing users. |
| `unknown_method` | No such API method. |
| `user_is_restricted` | Guests cannot call this with an app's user token; use the guest's own session token or the Slack CLI. |
| `user_not_found` | At least one named entity was not found. |

## Notes

- Withdraws permission previously granted to individual users to use the distributed function in workflows.
- Identify the function by its encoded ID, or by callback ID together with the app ID.
- Corrected from the official docs: the text of `invalid_permission_type` says "before adding users", copied from the opposite method.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [functions methods](./README.md)
- [Scopes](../../scopes/README.md)
