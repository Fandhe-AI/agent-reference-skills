---
source: https://docs.slack.dev/reference/methods/functions.workflows.steps.list
---

# functions.workflows.steps.list

Lists the steps that use a specific function across a workflow's versions.

## Signature / Usage

```http
POST https://slack.com/api/functions.workflows.steps.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api functions.workflows.steps.list` |
| JavaScript (Bolt) | `app.client.functions.workflows.steps.list` |
| Python (Bolt) | `app.client.functions_workflows_steps_list` |
| Java (Bolt) | `app.client().functionsWorkflowsStepsList` |

Example success response:

```json
{
  "ok": true,
  "steps_versions": [
    {
      "title": "Send a greeting",
      "workflow_id": "Wf014H7FCWG2",
      "step_id": "0",
      "is_deleted": false,
      "workflow_version_created": "1677282339978193"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `function_id` | string | yes | — | ID of the function to search for. |
| `workflow_id` | string | no | — | Workflow ID, beginning with `Wf`. |
| `workflow` | string | no | — | Encoded workflow ID or workflow reference. Example: `#/workflows/my-workflow`. |
| `workflow_app_id` | string | no | — | ID of the app tied to the workflow reference. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access functions on this team. |
| `cannot_fetch_versions` | An unexpected error occurred while fetching versions. |
| `invalid_arguments` | The arguments sent are invalid. |
| `missing_step_ids` | The supplied workflow lacks step IDs. |
| `unknown_app_id` | The `workflow_app_id` value is invalid. |
| `unknown_function_id` | The `function_id` value is invalid. |
| `unknown_method` | No such API method. |
| `unknown_workflow_id` | The `workflow_id` value is invalid. |

## Notes

- Mostly used to find OpenForm steps (its `function_id` is always `Fn010N`) before exporting responses with `functions.workflows.steps.responses.export`.
- Identify the workflow by workflow ID, or by the containing app's ID plus the workflow reference.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [functions methods](./README.md)
- [Scopes](../../scopes/README.md)
