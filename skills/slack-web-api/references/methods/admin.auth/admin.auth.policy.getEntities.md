---
source: https://docs.slack.dev/reference/methods/admin.auth.policy.getEntities
---

# admin.auth.policy.getEntities

Fetches the entities (currently users) assigned to a named authentication policy.

## Signature / Usage

```http
POST https://slack.com/api/admin.auth.policy.getEntities
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.auth.policy.getEntities` |
| JavaScript (Bolt) | `app.client.admin.auth.policy.getEntities` |
| Python (Bolt) | `app.client.admin_auth_policy_getEntities` |
| Java (Bolt) | `app.client().adminAuthPolicyGetEntities` |

Example success response:

```json
{
  "ok": true,
  "entities": [
    {
      "entity_type": "USER",
      "entity_id": "U1234",
      "date_added": 1620836993
    }
  ],
  "entity_total_count": 1
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.users:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `policy_name` | string | yes | — | Name of the policy whose entities are fetched. Only `email_password` is currently usable here. Example: `email_password`. |
| `entity_type` | — | no | — | Kind of entity; `USER` is the supported value. |
| `limit` | integer | no | `1000` | Maximum number of items returned, from 1 to 1000 inclusive. Example: `100`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Only Enterprise organizations can use this method. |
| `internal_error` | Processing the request failed internally; please retry. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `invalid_cursor` | The supplied cursor is invalid. |
| `not_an_admin` | This method is restricted to Org Owners and Admins. |
| `policy_not_found` | No policy matches the given `policy_name`. |
| `ratelimited` | This endpoint's rate limit has been hit. |

## Notes

- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.auth methods](./README.md)
- [Scopes](../../scopes/README.md)
