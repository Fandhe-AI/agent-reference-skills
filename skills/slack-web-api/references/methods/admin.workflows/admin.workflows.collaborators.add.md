---
source: https://docs.slack.dev/reference/methods/admin.workflows.collaborators.add
---

# admin.workflows.collaborators.add

Adds collaborators to workflows in a team or enterprise.

## Signature / Usage

```http
POST https://slack.com/api/admin.workflows.collaborators.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.workflows.collaborators.add` |
| JavaScript (Bolt) | `app.client.admin.workflows.collaborators.add` |
| Python (Bolt) | `app.client.admin_workflows_collaborators_add` |
| Java (Bolt) | `app.client().adminWorkflowsCollaboratorsAdd` |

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
| `workflow_ids` | array | yes | — | IDs of the workflows to edit; minimum `1`, maximum `50`. |
| `collaborator_ids` | array | yes | — | Encoded user IDs to add as collaborators; minimum `1`, maximum `50`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `error_adding_collaborators` | Adding workflow collaborators hit one or more errors. |
| `not_allowed` | This user may not access the method. |

## Notes

- Operates on an array of workflow IDs.
- The usage text speaks of a token with the `admin` scope, while the method's scope listing gives the user scope `admin.workflows:write`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
