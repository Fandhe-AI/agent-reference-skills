---
source: https://docs.slack.dev/reference/methods/admin.workflows.unpublish
---

# admin.workflows.unpublish

Unpublishes workflows in a team or enterprise.

## Signature / Usage

```http
POST https://slack.com/api/admin.workflows.unpublish
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.workflows.unpublish` |
| JavaScript (Bolt) | `app.client.admin.workflows.unpublish` |
| Python (Bolt) | `app.client.admin_workflows_unpublish` |
| Java (Bolt) | `app.client().adminWorkflowsUnpublish` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.workflows:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `workflow_ids` | array | yes | — | IDs of the workflows to unpublish; minimum `1`, maximum `50`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `error_unpublishing_workflows` | Unpublishing workflows hit one or more errors. |
| `not_allowed` | This user may not access the method. |

## Notes

- Works on Workflow Builder workflows. Coded workflows cannot be unpublished; uninstall the underlying app instead.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
