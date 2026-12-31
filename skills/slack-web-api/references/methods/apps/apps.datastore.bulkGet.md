---
source: https://docs.slack.dev/reference/methods/apps.datastore.bulkGet
---

# apps.datastore.bulkGet

Fetches multiple datastore items in one call.

## Signature / Usage

```http
POST https://slack.com/api/apps.datastore.bulkGet
```

Example success response:

```json
{
  "ok": true,
  "datastore": "delicious_meals",
  "items": [
    {
      "id": "12462",
      "meal": "Shawarma"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `datastore:read` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `datastore` | string | yes | — | Datastore name. |
| `ids` | array | yes | — | IDs of the items to fetch, 1 to 25. Example: `["7c6dd137", "c7d6d731"]`. |
| `app_id` | — | no | — | App ID; no further description is given. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | Datastore access is not authorized. |
| `app_not_hosted` | The developer isn't using a Slack-hosted environment; app datastores are only for Slack-hosted apps. |
| `datastore_error` | A datastore error occurred. |
| `datastore_migration_in_progress` | An Enterprise org migration in progress makes the datastore unavailable for now. |
| `free_team_not_allowed` | Free teams cannot perform datastore put. |
| `invalid_app_id` | The `app_id` is invalid for this team and user. |
| `invalid_arguments` | Required arguments are missing from the request. |
| `invalid_auth` | Creating datastore items is not authorized. |
| `invalid_datastore` | The datastore given is not valid. |
| `partial_failure` | Some items could not be retrieved. |
| `restricted_plan_level` | The team does not have this feature. |
| `team_quota_exceeded` | The team's request quota has been exceeded. |
| `unknown_method` | The method does not exist. |

## Notes

- Workflow apps only.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
