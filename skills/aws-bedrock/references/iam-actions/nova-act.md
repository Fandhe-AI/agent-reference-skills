---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_nova-act.html
---

# Amazon Nova Act IAM actions, resources and condition keys (`nova-act`)

## Signature / Usage

Use `nova-act:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `nova-act` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/nova-act/latest/userguide/security-iam-awsmanpol.html (lines 33-56 of its Markdown twin https://docs.aws.amazon.com/nova-act/latest/userguide/security-iam-awsmanpol.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "nova-act:*"
            ],
            "Resource": [
                "*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": "iam:CreateServiceLinkedRole",
            "Resource": "*",
            "Condition": {
                "StringLike": {
                    "iam:AWSServiceName": "nova-act.amazonaws.com"
                 }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `nova-act:CreateAct` | Grants permission to create a new AI task (act) within a session that can interact with tools and perform specific actions | Write | workflow-definition\*, workflow-run\* | not listed |
| `nova-act:CreateSession` | Grants permission to create a new session context within a workflow run to manage conversation state and acts | Write | workflow-definition\*, workflow-run\* | not listed |
| `nova-act:CreateWorkflowDefinition` | Grants permission to create a new workflow definition template that can be used to execute multiple workflow runs | Write | workflow-definition\* | not listed |
| `nova-act:CreateWorkflowRun` | Grants permission to create a new execution instance of a workflow definition with specified parameters | Write | workflow-definition\* | not listed |
| `nova-act:DeleteWorkflowDefinition` | Grants permission to delete a workflow definition and all associated resources | Write | workflow-definition\* | not listed |
| `nova-act:DeleteWorkflowRun` | Grants permission to terminate and clean up a workflow run, stopping all associated acts and sessions | Write | workflow-definition\*, workflow-run\* | not listed |
| `nova-act:GetWorkflowDefinition` | Grants permission to retrieve details and configuration of a specific workflow definition | Read | workflow-definition\* | not listed |
| `nova-act:GetWorkflowRun` | Grants permission to retrieve the current state, configuration, and execution details of a workflow run | Read | workflow-definition\*, workflow-run\* | not listed |
| `nova-act:InvokeActStep` | Grants permission to execute the next step of an act, processing tool call results and returning new tool calls if needed | Write | workflow-definition\*, workflow-run\* | not listed |
| `nova-act:ListActs` | Grants permission to list all acts within a specific session with their current status and execution details | Read | workflow-definition\* | not listed |
| `nova-act:ListModels` | Grants permission to list all available AI models that can be used for workflow execution, including their status and compatibility information | Read | not listed | not listed |
| `nova-act:ListSessions` | Grants permission to list all sessions within a specific workflow run | Read | workflow-definition\*, workflow-run\* | not listed |
| `nova-act:ListWorkflowDefinitions` | Grants permission to list all workflow definitions in your account with optional filtering and pagination | List | not listed | not listed |
| `nova-act:ListWorkflowRuns` | Grants permission to list all workflow runs for a specific workflow definition with optional filtering and pagination | List | workflow-definition\* | not listed |
| `nova-act:UpdateAct` | Grants permission to update an existing act's configuration, status, or error information | Write | workflow-definition\*, workflow-run\* | not listed |
| `nova-act:UpdateWorkflowRun` | Grants permission to update the configuration or state of an active workflow run | Write | workflow-definition\*, workflow-run\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `workflow-definition` | `arn:${Partition}:nova-act:${Region}:${Account}:workflow-definition/${WorkflowDefinitionName}` | not listed |
| `workflow-run` | `arn:${Partition}:nova-act:${Region}:${Account}:workflow-definition/${WorkflowDefinitionName}/workflow-run/${WorkflowRunId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAct` | not listed | `nova-act:CreateAct` |
| `CreateSession` | not listed | `nova-act:CreateSession` |
| `CreateWorkflowDefinition` | not listed | `nova-act:CreateWorkflowDefinition` |
| `CreateWorkflowRun` | not listed | `nova-act:CreateWorkflowRun` |
| `DeleteWorkflowDefinition` | not listed | `nova-act:DeleteWorkflowDefinition` |
| `DeleteWorkflowRun` | not listed | `nova-act:DeleteWorkflowRun` |
| `GetWorkflowDefinition` | not listed | `nova-act:GetWorkflowDefinition` |
| `GetWorkflowRun` | not listed | `nova-act:GetWorkflowRun` |
| `InvokeActStep` | not listed | `nova-act:InvokeActStep` |
| `ListActs` | not listed | `nova-act:ListActs` |
| `ListModels` | not listed | `nova-act:ListModels` |
| `ListSessions` | not listed | `nova-act:ListSessions` |
| `ListWorkflowDefinitions` | not listed | `nova-act:ListWorkflowDefinitions` |
| `ListWorkflowRuns` | not listed | `nova-act:ListWorkflowRuns` |
| `UpdateAct` | not listed | `nova-act:UpdateAct` |
| `UpdateWorkflowRun` | not listed | `nova-act:UpdateWorkflowRun` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_nova-act.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/nova-act/latest/userguide/security-iam-awsmanpol.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/nova-act/latest/userguide/security-iam-awsmanpol.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/nova-act/latest/userguide/security-iam-awsmanpol.html): it allows `nova-act:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
