---
source: https://docs.slack.dev/reference/methods/workflows.featured.list
---

# workflows.featured.list

Returns the featured workflow trigger IDs for the given channels.

## Signature / Usage

```http
POST https://slack.com/api/workflows.featured.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api workflows.featured.list` |
| JavaScript (Bolt) | `app.client.workflows.featured.list` |
| Python (Bolt) | `app.client.workflows_featured_list` |
| Java (Bolt) | `app.client().workflowsFeaturedList` |

Example success response:

```json
{
  "ok": true,
  "featured_workflows": [
    {
      "channel_id": "C012345678",
      "triggers": [
        {
          "id": "Ft1234",
          "title": "Tabby workflow"
        },
        {
          "id": "Ft5678",
          "title": "Tortoise workflow"
        }
      ]
    },
    {
      "channel_id": "C987654321",
      "triggers": [
        {
          "id": "Ft1234",
          "title": "Ragdoll workflow"
        },
        {
          "id": "Ft5678",
          "title": "Calico workflow"
        }
      ]
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `bookmarks:read` |
| User token scopes | `bookmarks:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_ids` | array | yes | — | Comma-separated channel IDs to query, 1 to 100. Example: `["C012345678", "C987654321"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | No such channel was found. |
| `error_invalid_channels` | The supplied channels are invalid. |
| `method_not_supported` | The method is not supported yet. |
| `restricted_action` | The user cannot access this method. |

## Notes

- Any user who can view the channel may call it.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
