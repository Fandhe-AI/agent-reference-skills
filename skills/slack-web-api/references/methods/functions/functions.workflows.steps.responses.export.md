---
source: https://docs.slack.dev/reference/methods/functions.workflows.steps.responses.export
---

# functions.workflows.steps.responses.export

Exports the form responses of a workflow for download.

## Signature / Usage

```http
POST https://slack.com/api/functions.workflows.steps.responses.export
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api functions.workflows.steps.responses.export` |
| JavaScript (Bolt) | `app.client.functions.workflows.steps.responses.export` |
| Python (Bolt) | `app.client.functions_workflows_steps_responses_export` |
| Java (Bolt) | `app.client().functionsWorkflowsStepsResponsesExport` |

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
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `step_id` | string | yes | — | ID of the OpenForm step whose responses are exported. |
| `workflow_id` | string | no | — | Workflow ID, beginning with `Wf`. |
| `workflow` | string | no | — | Encoded workflow ID or workflow reference. Example: `#/workflows/my-workflow`. |
| `workflow_app_id` | string | no | — | ID of the app tied to the workflow reference. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access functions on this team. |
| `invalid_arguments` | The arguments sent are invalid. |
| `unknown_app_id` | The `workflow_app_id` value is invalid. |
| `unknown_method` | No such API method. |
| `unknown_step_id` | The `step_id` value is invalid. |
| `unknown_workflow_id` | The `workflow_id` value is invalid. |
| `workflows_export_csv_not_enabled` | Form response downloads are disallowed until the admin preference is enabled. |

## Notes

- Covers responses to the OpenForm Slack function. The export is built asynchronously and arrives as a direct message from the Slack system user.
- Identify the workflow by workflow ID, or by app ID plus workflow reference.
- Find the `step_id` with `functions.workflows.steps.list`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [functions methods](./README.md)
- [Scopes](../../scopes/README.md)
