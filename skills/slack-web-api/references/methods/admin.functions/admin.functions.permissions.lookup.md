---
source: https://docs.slack.dev/reference/methods/admin.functions.permissions.lookup
---

# admin.functions.permissions.lookup

Looks up the visibility of multiple functions, including the allowed users when limited to named entities.

## Signature / Usage

```http
POST https://slack.com/api/admin.functions.permissions.lookup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.functions.permissions.lookup` |
| JavaScript (Bolt) | `app.client.admin.functions.permissions.lookup` |
| Python (Bolt) | `app.client.admin_functions_permissions_lookup` |
| Java (Bolt) | `app.client().adminFunctionsPermissionsLookup` |

Example success response:

```json
{
  "ok": true,
  "errors": {}
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.workflows:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `function_ids` | array | yes | — | Array of function IDs to look up; between `1` and `1000` items. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `restricted_action` | The user cannot access this API. |

## Notes

- The response maps functions to permissions objects and separately maps any errors hit during the lookup.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.functions methods](./README.md)
- [Scopes](../../scopes/README.md)
