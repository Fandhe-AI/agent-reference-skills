---
source: https://docs.slack.dev/reference/methods/functions.distributions.permissions.list
---

# functions.distributions.permissions.list

Returns a custom function's access type and, for `named_entities`, the users, teams or orgs with access.

## Signature / Usage

```http
POST https://slack.com/api/functions.distributions.permissions.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api functions.distributions.permissions.list` |
| JavaScript (Bolt) | `app.client.functions.distributions.permissions.list` |
| Python (Bolt) | `app.client.functions_distributions_permissions_list` |
| Java (Bolt) | `app.client().functionsDistributionsPermissionsList` |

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
| Configuration token scopes | `app_configurations:read` |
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

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_not_found` | No such app exists. |
| `function_not_found` | No such function exists. |
| `unknown_method` | No such API method. |
| `user_not_found` | At least one named entity was not found. |

## Notes

- Identify the function by its encoded ID, or by callback ID together with the app ID.
- The example response lists `users` while `permission_type` is `app_collaborators`, although the text ties the list to `named_entities`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [functions methods](./README.md)
- [Scopes](../../scopes/README.md)
