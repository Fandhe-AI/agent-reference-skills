---
source: https://docs.slack.dev/reference/methods/admin.workflows.permissions.lookup
---

# admin.workflows.permissions.lookup

Looks up which users are authorized to run a set of workflows in the org.

## Signature / Usage

```http
POST https://slack.com/api/admin.workflows.permissions.lookup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.workflows.permissions.lookup` |
| JavaScript (Bolt) | `app.client.admin.workflows.permissions.lookup` |
| Python (Bolt) | `app.client.admin_workflows_permissions_lookup` |
| Java (Bolt) | `app.client().adminWorkflowsPermissionsLookup` |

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
| Bot token scopes | — |
| User token scopes | `admin.workflows:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `workflow_ids` | array | yes | — | IDs of the workflows to check; minimum `1`, maximum `50`. |
| `max_workflow_triggers` | integer | no | `100` | Cap on triggers fetched per workflow to work out overall run permissions; at most `1000`. |

## Notes

- The execution rule lives on a workflow's trigger, not on the workflow. Workflow Builder workflows map 1:1 to a trigger.
- For coded apps, permissions of all triggers are merged and the most permissive set is returned.
- With many triggers, only a subset (bounded by `max_workflow_triggers`) is checked, and the response reports `complete` as `false`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
