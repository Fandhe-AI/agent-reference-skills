---
source: https://docs.slack.dev/reference/methods/workflows.featured.remove
---

# workflows.featured.remove

Removes featured workflows from a channel.

## Signature / Usage

```http
POST https://slack.com/api/workflows.featured.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api workflows.featured.remove` |
| JavaScript (Bolt) | `app.client.workflows.featured.remove` |
| Python (Bolt) | `app.client.workflows_featured_remove` |
| Java (Bolt) | `app.client().workflowsFeaturedRemove` |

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
| Bot token scopes | `bookmarks:write` |
| User token scopes | `bookmarks:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | Channel to remove featured workflows from. |
| `trigger_ids` | array | yes | — | Comma-separated trigger IDs to remove, 1 to 15. Example: `["Ft012345", "Ft012346"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | No such channel was found. |
| `error_modifying_workflows` | The workflows could not be modified. |
| `method_not_supported` | The method is not supported yet. |
| `restricted_action` | The user cannot access this method. |

## Notes

- The caller must already be able to feature workflows in the Slack client: "Can manage workflows" plus run permission on the trigger.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
