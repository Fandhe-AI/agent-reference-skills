---
source: https://docs.slack.dev/reference/methods/admin.auth.policy.removeEntities
---

# admin.auth.policy.removeEntities

Removes specified entities from an authentication policy.

## Signature / Usage

```http
POST https://slack.com/api/admin.auth.policy.removeEntities
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.auth.policy.removeEntities` |
| JavaScript (Bolt) | `app.client.admin.auth.policy.removeEntities` |
| Python (Bolt) | `app.client.admin_auth_policy_removeEntities` |
| Java (Bolt) | `app.client().adminAuthPolicyRemoveEntities` |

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
| `policy_name` | string | yes | — | Name of the policy to remove entities from. Only `email_password` is currently usable here. Example: `email_password`. |
| `entity_type` | — | yes | — | Kind of entity; `USER` is the supported value. |
| `entity_ids` | array | yes | — | Encoded IDs (1 to 1000) of the entities to remove from the policy. Example: `['U1234']`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `entity_not_found` | One or more `entity_id` values could not be found. |
| `feature_not_enabled` | Only Enterprise customers can use this method. |
| `internal_error` | Processing the request failed internally; please retry. |
| `invalid_arguments` | Required arguments are missing or invalid; Org Owners and the Primary Owner cannot be removed from the `email_password` policy, so drop them from `entity_ids` and retry. |
| `invalid_auth` | The supplied token has no access to this endpoint. |
| `no_perms` | Nothing was removed because some users in `entity_ids` outrank the caller; drop them or call as a user with an equal or higher role. |
| `not_an_admin` | This method is restricted to Org Owners and Admins. |
| `policy_not_found` | No policy matches the given `policy_name`. |
| `ratelimited` | This endpoint's rate limit has been hit. |

## Notes

- Removed entities (currently users) fall back to the organization's default policy, which might be something like Single Sign-On.
- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.auth methods](./README.md)
- [Scopes](../../scopes/README.md)
