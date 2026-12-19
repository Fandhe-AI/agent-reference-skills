---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mwaa-serverless.html
---

# AWS MWAA Serverless IAM actions, resources and condition keys (`airflow-serverless`)

## Signature / Usage

Use `airflow-serverless:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `airflow-serverless` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `airflow-serverless:CreateAirflowUiUrl` | Grants permission to create a URL with access to the Airflow UI | Read | not listed | not listed |
| `airflow-serverless:CreateWorkflow` | Grants permission to create a new workflow | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `airflow-serverless:DeleteWorkflow` | Grants permission to delete a workflow | Write | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:GetTaskInstance` | Grants permission to retrieve the task details for a workflow run | Read | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:GetWorkflow` | Grants permission to retrieve details about a workflow | Read | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:GetWorkflowRun` | Grants permission to retrieve details about a workflow run | Read | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:ListTagsForResource` | Grants permission to list the tags for the specified resource | Read | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:ListTaskInstances` | Grants permission to list the tasks for a workflow run | List | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:ListWorkflowRuns` | Grants permission to list the workflow runs of a workflow | List | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:ListWorkflowVersions` | Grants permission to list the workflow versions | List | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:ListWorkflows` | Grants permission to list the workflows | List | not listed | not listed |
| `airflow-serverless:StartWorkflowRun` | Grants permission to start an on-demand workflow run for the workflow | Write | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:StopWorkflowRun` | Grants permission to stop a workflow run | Write | Workflow\* | `aws:ResourceTag/${TagKey}` |
| `airflow-serverless:TagResource` | Grants permission to tag the specified resource | Tagging, Write | Workflow\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `airflow-serverless:UntagResource` | Grants permission to untag the specified resource | Tagging, Write | Workflow\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `airflow-serverless:UpdateWorkflow` | Grants permission to update an existing workflow | Write | Workflow\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Workflow` | `arn:${Partition}:airflow-serverless:${Region}:${Account}:workflow/${WorkflowId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs that are attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAirflowUiUrl` | not listed | `airflow-serverless:CreateAirflowUiUrl` |
| `CreateWorkflow` | not listed | `airflow-serverless:CreateWorkflow`, `airflow-serverless:TagResource`, `iam:PassRole` |
| `DeleteWorkflow` | not listed | `airflow-serverless:DeleteWorkflow` |
| `GetTaskInstance` | not listed | `airflow-serverless:GetTaskInstance` |
| `GetWorkflow` | not listed | `airflow-serverless:GetWorkflow` |
| `GetWorkflowRun` | not listed | `airflow-serverless:GetWorkflowRun` |
| `ListTagsForResource` | not listed | `airflow-serverless:ListTagsForResource` |
| `ListTaskInstances` | not listed | `airflow-serverless:ListTaskInstances` |
| `ListWorkflowRuns` | not listed | `airflow-serverless:ListWorkflowRuns` |
| `ListWorkflowVersions` | not listed | `airflow-serverless:ListWorkflowVersions` |
| `ListWorkflows` | not listed | `airflow-serverless:ListWorkflows` |
| `StartWorkflowRun` | not listed | `airflow-serverless:StartWorkflowRun` |
| `StopWorkflowRun` | not listed | `airflow-serverless:StopWorkflowRun` |
| `TagResource` | not listed | `airflow-serverless:TagResource` |
| `UntagResource` | not listed | `airflow-serverless:UntagResource` |
| `UpdateWorkflow` | not listed | `airflow-serverless:UpdateWorkflow`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mwaa-serverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `airflow-serverless:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
