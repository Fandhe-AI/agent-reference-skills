---
source: https://docs.slack.dev/reference/methods/apps.datastore.query
---

# apps.datastore.query

Queries a datastore and returns matching items.

## Signature / Usage

```http
POST https://slack.com/api/apps.datastore.query
```

Example success response:

```json
{
  "ok": true,
  "datastore": "good_tunes",
  "items": [
    {
      "artist": "Whitney Houston",
      "song": "I Will Always Love You",
      "id": "4"
    },
    {
      "artist": "Fred Rogers",
      "song": "Won't You Be My Neighbor?",
      "id": "5"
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
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `datastore` | string | yes | — | Datastore name. |
| `expression` | string | no | — | Filter expression for the query. Example: `#artist = :artist_name`. |
| `expression_attributes` | object | no | — | Map of the attributes the expression references. Example: `{ "#artist": "artist" }`. |
| `expression_values` | object | no | — | Map of the values the expression references. Example: `{ ":artist_name": "Fred Rogers" }`. |
| `app_id` | — | no | — | App ID, required when calling with a user token. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `5c3e53d5`. |
| `limit` | integer | no | `100` | Maximum items evaluated per request, not the number of matches. Over 1 MB of data may return fewer. A `next_cursor` is provided whenever more items remain. Example: `100`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | Datastore access is not authorized. |
| `app_not_hosted` | The developer isn't using a Slack-hosted environment; app datastores are only for Slack-hosted apps. |
| `datastore_error` | A datastore error occurred. |
| `datastore_migration_in_progress` | An Enterprise org migration in progress makes the datastore unavailable for now. |
| `free_team_not_allowed` | Free teams cannot perform datastore query. |
| `invalid_app_id` | The `app_id` is invalid for this team and user. |
| `invalid_arguments` | Required arguments are missing from the request. |
| `invalid_auth` | Access to datastore items is not authorized. |
| `invalid_datastore` | The datastore given is not valid. |
| `restricted_plan_level` | The team does not have this feature. |
| `team_quota_exceeded` | The team's request quota has been exceeded. |

## Notes

- Workflow apps only.
- Queries use DynamoDB-style expression syntax.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
