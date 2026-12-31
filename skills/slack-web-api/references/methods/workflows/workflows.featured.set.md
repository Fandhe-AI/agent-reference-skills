---
source: https://docs.slack.dev/reference/methods/workflows.featured.set
---

# workflows.featured.set

Replaces a channel's featured workflows with the given list.

## Signature / Usage

```http
POST https://slack.com/api/workflows.featured.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api workflows.featured.set` |
| JavaScript (Bolt) | `app.client.workflows.featured.set` |
| Python (Bolt) | `app.client.workflows_featured_set` |
| Java (Bolt) | `app.client().workflowsFeaturedSet` |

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
| `channel_id` | string | yes | — | Channel whose featured workflows are being set. |
| `trigger_ids` | array | yes | — | Comma-separated trigger IDs, 1 to 15, that replace the channel's current featured workflows. Example: `["Ft012345", "Ft012346"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | No such channel was found. |
| `error_modifying_workflows` | The workflows could not be modified. |
| `method_not_supported` | The method is not supported yet. |
| `restricted_action` | The user cannot access this method. |

## Notes

- Existing featured workflows are overwritten, and an empty `trigger_ids` array removes them all.
- The official page is inconsistent here: the argument is listed with a minimum of 1 item, while the usage text allows an empty array.
- Only link-triggered workflows can be featured.
- The caller must already be able to feature workflows in the Slack client: "Can manage workflows" plus run permission on the trigger.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
