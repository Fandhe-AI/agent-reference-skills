---
source: https://docs.slack.dev/reference/methods/admin.auth.policy.assignEntities
---

# admin.auth.policy.assignEntities

Assigns entities (currently users) to an authentication policy.

## Signature / Usage

```http
POST https://slack.com/api/admin.auth.policy.assignEntities
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.auth.policy.assignEntities` |
| JavaScript (Bolt) | `app.client.admin.auth.policy.assignEntities` |
| Python (Bolt) | `app.client.admin_auth_policy_assignEntities` |
| Java (Bolt) | `app.client().adminAuthPolicyAssignEntities` |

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
| User token scopes | `admin.users:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `policy_name` | string | yes | — | Name of the authentication policy that receives the entities. Only `email_password` is currently usable here. Example: `email_password`. |
| `entity_type` | — | yes | — | Kind of entity; `USER` is the supported value. |
| `entity_ids` | array | yes | — | Array of 1 to 1000 entity IDs to assign. Example: `['U12345','U27345']`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_unauthorized` | The supplied token lacks permission for session revocation. |
| `entity_not_found` | One or more `entity_id` values could not be found. |
| `feature_not_enabled` | Only Enterprise organizations can use this method. |
| `internal_error` | Processing the request failed internally; please retry. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `not_an_admin` | This method is restricted to Org Owners and Admins. |
| `over_max_entity_limit` | The policy has reached its maximum number of assigned entities. |
| `policy_not_found` | The policy name is not among the existing org policies. |
| `ratelimited` | This endpoint's rate limit has been hit. |
| `unknown_method` | This method cannot currently be used. |

## Notes

- An example policy is email and password sign-in. Arguments, including the `entity_ids` array, may be sent URL-encoded or as a JSON body with the same result.
- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org; a single-workspace install does not grant admin scopes.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.auth methods](./README.md)
- [Scopes](../../scopes/README.md)
