---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html
---

# AWS Step Functions IAM actions, resources and condition keys (`states`)

## Signature / Usage

Use `states:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `states` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/step-functions/latest/dg/auth-version-alias.html (lines 12-21 of its Markdown twin https://docs.aws.amazon.com/step-functions/latest/dg/auth-version-alias.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "states:CreateStateMachineAlias",
      "Resource": "arn:aws:states:us-east-1:123456789012:stateMachine:myStateMachine"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `states:CreateActivity` | Grants permission to create an activity | Write | activity\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `states:CreateStateMachine` | Grants permission to create a state machine | Write | statemachine\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `states:CreateStateMachineAlias` | Grants permission to create a state machine alias | Write | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:DeleteActivity` | Grants permission to delete an activity | Write | activity\* | `aws:ResourceTag/${TagKey}` |
| `states:DeleteStateMachine` | Grants permission to delete a state machine | Write | statemachine\* | `aws:ResourceTag/${TagKey}` |
| `states:DeleteStateMachineAlias` | Grants permission to delete a state machine alias | Write | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:DeleteStateMachineVersion` | Grants permission to delete a state machine version | Write | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:DescribeActivity` | Grants permission to describe an activity | Read | activity\* | `aws:ResourceTag/${TagKey}` |
| `states:DescribeExecution` | Grants permission to describe an execution | Read | execution\*, express\* | `aws:ResourceTag/${TagKey}` |
| `states:DescribeMapRun` | Grants permission to describe a map run | Read | maprun\* | not listed |
| `states:DescribeStateMachine` | Grants permission to describe a state machine | Read | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:DescribeStateMachineAlias` | Grants permission to describe a state machine alias | Read | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:DescribeStateMachineForExecution` | Grants permission to describe the state machine for an execution | Read | execution\* | `aws:ResourceTag/${TagKey}` |
| `states:GetActivityTask` | Grants permission to be used by workers to retrieve a task (with the specified activity ARN) which has been scheduled for execution by a running state machine | Write | activity\* | `aws:ResourceTag/${TagKey}` |
| `states:GetExecutionHistory` | Grants permission to return the history of the specified execution as a list of events | Read | execution\* | `aws:ResourceTag/${TagKey}` |
| `states:ListActivities` | Grants permission to list the existing activities | List | not listed | not listed |
| `states:ListExecutions` | Grants permission to list the executions of a state machine | List | maprun\*, statemachine\* | `states:StateMachineQualifier`, `aws:ResourceTag/${TagKey}` |
| `states:ListMapRuns` | Grants permission to list the map runs of an execution | List | execution\* | `aws:ResourceTag/${TagKey}` |
| `states:ListStateMachineAliases` | Grants permission to list the aliases of a state machine | List | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:ListStateMachineVersions` | Grants permission to list the versions of a state machine | List | statemachine\* | `aws:ResourceTag/${TagKey}` |
| `states:ListStateMachines` | Grants permission to lists the existing state machines | List | not listed | not listed |
| `states:ListTagsForResource` | Grants permission to list tags for an AWS Step Functions resource | List | activity, statemachine | `aws:ResourceTag/${TagKey}` |
| `states:PublishStateMachineVersion` | Grants permission to publish a state machine version | Write | statemachine\* | `aws:ResourceTag/${TagKey}` |
| `states:RedriveExecution` | Grants permission to redrive an execution | Write | execution\* | `aws:ResourceTag/${TagKey}` |
| `states:SendTaskFailure` | Grants permission to report that the task identified by the taskToken failed | Write | not listed | not listed |
| `states:SendTaskHeartbeat` | Grants permission to report to the service that the task represented by the specified taskToken is still making progress | Write | not listed | not listed |
| `states:SendTaskSuccess` | Grants permission to report that the task identified by the taskToken completed successfully | Write | not listed | not listed |
| `states:StartExecution` | Grants permission to start a state machine execution | Write | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:StartSyncExecution` | Grants permission to start a Synchronous Express state machine execution | Write | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:StopExecution` | Grants permission to stop an execution | Write | execution\* | `aws:ResourceTag/${TagKey}` |
| `states:TagResource` | Grants permission to tag an AWS Step Functions resource | Tagging, Write | activity, statemachine | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `states:TestState` | Grants permission to test a state machine definition | Write | not listed | not listed |
| `states:UntagResource` | Grants permission to remove a tag from an AWS Step Functions resource | Tagging, Write | activity, statemachine | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `states:UpdateMapRun` | Grants permission to update a map run | Write | maprun\* | not listed |
| `states:UpdateStateMachine` | Grants permission to update a state machine | Write | statemachine\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `states:UpdateStateMachineAlias` | Grants permission to update a state machine alias | Write | statemachine\* | `aws:ResourceTag/${TagKey}`, `states:StateMachineQualifier` |
| `states:ValidateStateMachineDefinition` | Grants permission to validate a state machine definition | Read | not listed | not listed |
| `states:InvokeHTTPEndpoint` | Grants permission to invoke the HTTP Task state | Write | not listed | not listed |
| `states:RevealSecrets` | Grants permission to reveal sensitive data from an execution | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `activity` | `arn:${Partition}:states:${Region}:${Account}:activity:${ActivityName}` | `aws:ResourceTag/${TagKey}` |
| `execution` | `arn:${Partition}:states:${Region}:${Account}:execution:${StateMachineName}:${ExecutionId}` | `aws:ResourceTag/${TagKey}` |
| `express` | `arn:${Partition}:states:${Region}:${Account}:express:${StateMachineName}:${ExecutionId}:${ExpressId}` | not listed |
| `labelled execution` | `arn:${Partition}:states:${Region}:${Account}:execution:${StateMachineName}/${MapRunLabel}:${ExecutionId}` | not listed |
| `labelled express` | `arn:${Partition}:states:${Region}:${Account}:express:${StateMachineName}/${MapRunLabel}:${ExecutionId}:${ExpressId}` | not listed |
| `maprun` | `arn:${Partition}:states:${Region}:${Account}:mapRun:${StateMachineName}/${MapRunLabel}:${MapRunId}` | not listed |
| `statemachine` | `arn:${Partition}:states:${Region}:${Account}:stateMachine:${StateMachineName}` | `aws:ResourceTag/${TagKey}` |
| `statemachinealias` | `arn:${Partition}:states:${Region}:${Account}:stateMachine:${StateMachineName}:${StateMachineAliasName}` | `aws:ResourceTag/${TagKey}` |
| `statemachineversion` | `arn:${Partition}:states:${Region}:${Account}:stateMachine:${StateMachineName}:${StateMachineVersionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `states:HTTPEndpoint` | Filters access by the endpoint that the HTTP Task state allows in the request | String |
| `states:HTTPMethod` | Filters access by the method that the HTTP Task state allows in the request | String |
| `states:StateMachineQualifier` | Filters access by the qualifier of a state machine ARN | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateActivity` | not listed | `states:CreateActivity`, `states:TagResource` |
| `CreateStateMachine` | not listed | `states:CreateStateMachine`, `states:PublishStateMachineVersion`, `states:TagResource`, `iam:PassRole` |
| `CreateStateMachineAlias` | not listed | `states:CreateStateMachineAlias` |
| `DeleteActivity` | not listed | `states:DeleteActivity` |
| `DeleteStateMachine` | not listed | `states:DeleteStateMachine` |
| `DeleteStateMachineAlias` | not listed | `states:DeleteStateMachineAlias` |
| `DeleteStateMachineVersion` | not listed | `states:DeleteStateMachineVersion` |
| `DescribeActivity` | not listed | `states:DescribeActivity` |
| `DescribeExecution` | not listed | `states:DescribeExecution` |
| `DescribeMapRun` | not listed | `states:DescribeMapRun` |
| `DescribeStateMachine` | not listed | `states:DescribeStateMachine` |
| `DescribeStateMachineAlias` | not listed | `states:DescribeStateMachineAlias` |
| `DescribeStateMachineForExecution` | not listed | `states:DescribeStateMachineForExecution` |
| `GetActivityTask` | not listed | `states:GetActivityTask` |
| `GetExecutionHistory` | not listed | `states:GetExecutionHistory` |
| `ListActivities` | not listed | `states:ListActivities` |
| `ListExecutions` | not listed | `states:ListExecutions` |
| `ListMapRuns` | not listed | `states:ListMapRuns` |
| `ListStateMachineAliases` | not listed | `states:ListStateMachineAliases` |
| `ListStateMachineVersions` | not listed | `states:ListStateMachineVersions` |
| `ListStateMachines` | not listed | `states:ListStateMachines` |
| `ListTagsForResource` | not listed | `states:ListTagsForResource` |
| `PublishStateMachineVersion` | not listed | `states:PublishStateMachineVersion` |
| `RedriveExecution` | not listed | `states:RedriveExecution` |
| `SendTaskFailure` | not listed | `states:SendTaskFailure` |
| `SendTaskHeartbeat` | not listed | `states:SendTaskHeartbeat` |
| `SendTaskSuccess` | not listed | `states:SendTaskSuccess` |
| `StartExecution` | not listed | `states:DescribeExecution`, `states:StartExecution` |
| `StartSyncExecution` | not listed | `states:StartSyncExecution` |
| `StopExecution` | not listed | `states:StopExecution` |
| `TagResource` | not listed | `states:TagResource` |
| `TestState` | not listed | `states:RevealSecrets`, `states:TestState`, `iam:PassRole` |
| `UntagResource` | not listed | `states:UntagResource` |
| `UpdateMapRun` | not listed | `states:UpdateMapRun` |
| `UpdateStateMachine` | not listed | `states:PublishStateMachineVersion`, `states:UpdateStateMachine`, `iam:PassRole` |
| `UpdateStateMachineAlias` | not listed | `states:UpdateStateMachineAlias` |
| `ValidateStateMachineDefinition` | not listed | `states:ValidateStateMachineDefinition` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/step-functions/latest/dg/auth-version-alias.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/step-functions/latest/dg/auth-version-alias.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 12-21 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
