---
source: https://docs.slack.dev/reference/methods/admin.functions.list
---

# admin.functions.list

Looks up the functions installed by a set of apps.

## Signature / Usage

```http
POST https://slack.com/api/admin.functions.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.functions.list` |
| JavaScript (Bolt) | `app.client.admin.functions.list` |
| Python (Bolt) | `app.client.admin_functions_list` |
| Java (Bolt) | `app.client().adminFunctionsList` |

Example success response:

```json
{
  "ok": true,
  "functions": [
    {
      "id": "123ABC456DE",
      "callback_id": "sample_function",
      "title": "Sample function",
      "description": "A sample function.",
      "type": "app",
      "input_parameters": [
        {
          "type": "string",
          "name": "message",
          "description": "Message to be posted.",
          "title": "Message",
          "is_required": true
        },
        {
          "type": "slack#/reference/objects/user-object_id",
          "name": "user",
          "description": "The user invoking the workflow.",
          "title": "User",
          "is_required": false
        }
      ],
      "output_parameters": [
        {
          "type": "string",
          "name": "updatedMsg",
          "description": "Updated message to be posted.",
          "title": "Updated Msg",
          "is_required": true
        }
      ],
      "app_id": "789FGH1011IJ",
      "date_created": 1692283027,
      "date_updated": 1692725035,
      "date_deleted": 0
    }
  ],
  "response_metadata": {
    "next_cursor": "aWQ6MTE3MDk1NTIzNDAxOQ=="
  }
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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_ids` | array | yes | — | Comma-separated app IDs whose functions to fetch; at most `50`. Example: `A02,A1234`. |
| `team_id` | — | no | — | Team context from which functions are retrieved. Example: `T00000001`. |
| `include_non_distributed_functions` | boolean | no | — | Also list functions not yet distributed to any user. Admins approving an app request need this; it only works if the team owns the app. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | `100` | Number of results per call, from 1 to 1000 inclusive. Example: `20`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `not_allowed` | Access to this API method is denied for the user. |
| `restricted_action` | The user is barred from this API method. |

## Notes

- Returns an array of function objects.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.functions methods](./README.md)
- [Scopes](../../scopes/README.md)
