---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_swf.html
---

# Amazon Simple Workflow Service IAM actions, resources and condition keys (`swf`)

## Signature / Usage

Use `swf:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `swf` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.policies.html (lines 77-82 of its Markdown twin https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.policies.md, retrieved 2026-12-01, verbatim: a fragment, only the `Condition` element of a policy and not a complete policy, from the service's own documentation):

```text
"Condition" : {
   "StringEquals" : { 
      "swf:workflowType.name" : "workflow1",
      "swf:workflowType.version" : "version2" 
    }
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `swf:CountClosedWorkflowExecutions` | Grants permission to return the number of closed workflow executions within the given domain that meet the specified filtering criteria | Read | domain\* | `aws:ResourceTag/${TagKey}`, `swf:tagFilter.tag`, `swf:typeFilter.name`, `swf:typeFilter.version` |
| `swf:CountOpenWorkflowExecutions` | Grants permission to return the number of open workflow executions within the given domain that meet the specified filtering criteria | Read | domain\* | `aws:ResourceTag/${TagKey}`, `swf:tagFilter.tag`, `swf:typeFilter.name`, `swf:typeFilter.version` |
| `swf:CountPendingActivityTasks` | Grants permission to return the estimated number of activity tasks in the specified task list | Read | domain\* | `aws:ResourceTag/${TagKey}`, `swf:taskList.name` |
| `swf:CountPendingDecisionTasks` | Grants permission to return the estimated number of decision tasks in the specified task list | Read | domain\* | `aws:ResourceTag/${TagKey}`, `swf:taskList.name` |
| `swf:DeleteActivityType` | Grants permission to delete the specified activity type | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:activityType.name`, `swf:activityType.version` |
| `swf:DeleteWorkflowType` | Grants permission to delete the specified workflow type | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:workflowType.name`, `swf:workflowType.version` |
| `swf:DeprecateActivityType` | Grants permission to deprecate the specified activity type | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:activityType.name`, `swf:activityType.version` |
| `swf:DeprecateDomain` | Grants permission to deprecate the specified domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:DeprecateWorkflowType` | Grants permission to deprecate the specified workflow type | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:workflowType.name`, `swf:workflowType.version` |
| `swf:DescribeActivityType` | Grants permission to return information about the specified activity type | Read | domain\* | `aws:ResourceTag/${TagKey}`, `swf:activityType.name`, `swf:activityType.version` |
| `swf:DescribeDomain` | Grants permission to return information about the specified domain, including its description and status | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:DescribeWorkflowExecution` | Grants permission to return information about the specified workflow execution including its type and some statistics | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:DescribeWorkflowType` | Grants permission to return information about the specified workflow type | Read | domain\* | `aws:ResourceTag/${TagKey}`, `swf:workflowType.name`, `swf:workflowType.version` |
| `swf:GetWorkflowExecutionHistory` | Grants permission to return the history of the specified workflow execution | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:ListActivityTypes` | Grants permission to return information about all activities registered in the specified domain that match the specified name and registration status | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:ListClosedWorkflowExecutions` | Grants permission to return a list of closed workflow executions in the specified domain that meet the filtering criteria | List | domain\* | `aws:ResourceTag/${TagKey}`, `swf:tagFilter.tag`, `swf:typeFilter.name`, `swf:typeFilter.version` |
| `swf:ListDomains` | Grants permission to return the list of domains registered in the account | List | not listed | not listed |
| `swf:ListOpenWorkflowExecutions` | Grants permission to return a list of open workflow executions in the specified domain that meet the filtering criteria | List | domain\* | `aws:ResourceTag/${TagKey}`, `swf:tagFilter.tag`, `swf:typeFilter.name`, `swf:typeFilter.version` |
| `swf:ListTagsForResource` | Grants permission to list tags for an AWS SWF resource | List | domain | `aws:ResourceTag/${TagKey}` |
| `swf:ListWorkflowTypes` | Grants permission to return information about workflow types in the specified domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:PollForActivityTask` | Grants permission to workers to get an ActivityTask from the specified activity taskList | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:taskList.name` |
| `swf:PollForDecisionTask` | Grants permission to deciders to get a DecisionTask from the specified decision taskList | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:taskList.name` |
| `swf:RecordActivityTaskHeartbeat` | Grants permission to workers to report to the service that the ActivityTask represented by the specified taskToken is still making progress | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:RegisterActivityType` | Grants permission to register a new activity type along with its configuration settings in the specified domain | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:defaultTaskList.name`, `swf:name`, `swf:version` |
| `swf:RegisterDomain` | Grants permission to register a new domain | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `swf:RegisterWorkflowType` | Grants permission to register a new workflow type and its configuration settings in the specified domain | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:defaultTaskList.name`, `swf:name`, `swf:version` |
| `swf:RequestCancelWorkflowExecution` | Grants permission to record a WorkflowExecutionCancelRequested event in the currently running workflow execution identified by the given domain, workflowId, and runId | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:RespondActivityTaskCanceled` | Grants permission to workers to tell the service that the ActivityTask identified by the taskToken was successfully canceled | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:RespondActivityTaskCompleted` | Grants permission to workers to tell the service that the ActivityTask identified by the taskToken completed successfully with a result (if provided) | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:activityType.name`, `swf:activityType.version`, `swf:tagList.member.0`, `swf:tagList.member.1`, `swf:tagList.member.2`, `swf:tagList.member.3`, `swf:tagList.member.4`, `swf:taskList.name`, `swf:workflowType.name`, `swf:workflowType.version` |
| `swf:RespondActivityTaskFailed` | Grants permission to workers to tell the service that the ActivityTask identified by the taskToken has failed with reason (if specified) | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:RespondDecisionTaskCompleted` | Grants permission to deciders to tell the service that the DecisionTask identified by the taskToken has successfully completed | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:SignalWorkflowExecution` | Grants permission to record a WorkflowExecutionSignaled event in the workflow execution history and create a decision task for the workflow execution identified by the given domain, workflowId and runId | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:StartWorkflowExecution` | Grants permission to start an execution of the workflow type in the specified domain using the provided workflowId and input data | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:tagList.member.0`, `swf:tagList.member.1`, `swf:tagList.member.2`, `swf:tagList.member.3`, `swf:tagList.member.4`, `swf:taskList.name`, `swf:workflowType.name`, `swf:workflowType.version` |
| `swf:TagResource` | Grants permission to tag an AWS SWF resource | Tagging, Write | domain | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `swf:TerminateWorkflowExecution` | Grants permission to record a WorkflowExecutionTerminated event and force closure of the workflow execution identified by the given domain, runId, and workflowId | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:UndeprecateActivityType` | Grants permission to undeprecate a previously deprecated activity type | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:activityType.name`, `swf:activityType.version` |
| `swf:UndeprecateDomain` | Grants permission to undeprecate a previously deprecated domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:UndeprecateWorkflowType` | Grants permission to undeprecate a previously deprecated workflow type | Write | domain\* | `aws:ResourceTag/${TagKey}`, `swf:workflowType.name`, `swf:workflowType.version` |
| `swf:UntagResource` | Grants permission to remove a tag from an AWS SWF resource | Tagging, Write | domain | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `swf:CancelTimer` | Grants permission to cancel a previously started timer and record a TimerCanceled event in the history | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:CancelWorkflowExecution` | Grants permission to close the workflow execution and record a WorkflowExecutionCanceled event in the history | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:CompleteWorkflowExecution` | Grants permission to close the workflow execution and record a WorkflowExecutionCompleted event in the history | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:ContinueAsNewWorkflowExecution` | Grants permission to close the workflow execution and start a new workflow execution of the same type using the same workflow ID and a unique run Id | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:FailWorkflowExecution` | Grants permission to close the workflow execution and record a WorkflowExecutionFailed event in the history | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:RecordMarker` | Grants permission to record a MarkerRecorded event in the history | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:RequestCancelActivityTask` | Grants permission to attempt to cancel a previously scheduled activity task | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:RequestCancelExternalWorkflowExecution` | Grants permission to request that a request be made to cancel the specified external workflow execution | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:ScheduleActivityTask` | Grants permission to schedule an activity task | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:SignalExternalWorkflowExecution` | Grants permission to request a signal to be delivered to the specified external workflow execution and records | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:StartChildWorkflowExecution` | Grants permission to request that a child workflow execution be started | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `swf:StartTimer` | Grants permission to start a timer for a workflow execution | Write | domain\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `domain` | `arn:${Partition}:swf::${Account}:/domain/${DomainName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag of the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag of the resource | String |
| `aws:TagKeys` | Filters access by tag of the key | ArrayOfString |
| `swf:activityType.name` | Filters access by the name of the activity type | String |
| `swf:activityType.version` | Filters access by the version of the activity type | String |
| `swf:defaultTaskList.name` | Filters access by the name of the default task list | String |
| `swf:name` | Filters access by the name of activities or workflows | String |
| `swf:tagFilter.tag` | Filters access by the value of tagFilter.tag | String |
| `swf:tagList.member.0` | Filters access by the specified tag | String |
| `swf:tagList.member.1` | Filters access by the specified tag | String |
| `swf:tagList.member.2` | Filters access by the specified tag | String |
| `swf:tagList.member.3` | Filters access by the specified tag | String |
| `swf:tagList.member.4` | Filters access by the specified tag | String |
| `swf:taskList.name` | Filters access by the name of the tasklist | String |
| `swf:typeFilter.name` | Filters access by the name of the type filter | String |
| `swf:typeFilter.version` | Filters access by the version of the type filter | String |
| `swf:version` | Filters access by the version of activities or workflows | String |
| `swf:workflowType.name` | Filters access by the name of the workflow type | String |
| `swf:workflowType.version` | Filters access by the version of the workflow type | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CountClosedWorkflowExecutions` | not listed | `swf:CountClosedWorkflowExecutions` |
| `CountOpenWorkflowExecutions` | not listed | `swf:CountOpenWorkflowExecutions` |
| `CountPendingActivityTasks` | not listed | `swf:CountPendingActivityTasks` |
| `CountPendingDecisionTasks` | not listed | `swf:CountPendingDecisionTasks` |
| `DeleteActivityType` | not listed | `swf:DeleteActivityType` |
| `DeleteWorkflowType` | not listed | `swf:DeleteWorkflowType` |
| `DeprecateActivityType` | not listed | `swf:DeprecateActivityType` |
| `DeprecateDomain` | not listed | `swf:DeprecateDomain` |
| `DeprecateWorkflowType` | not listed | `swf:DeprecateWorkflowType` |
| `DescribeActivityType` | not listed | `swf:DescribeActivityType` |
| `DescribeDomain` | not listed | `swf:DescribeDomain` |
| `DescribeWorkflowExecution` | not listed | `swf:DescribeWorkflowExecution` |
| `DescribeWorkflowType` | not listed | `swf:DescribeWorkflowType` |
| `GetWorkflowExecutionHistory` | not listed | `swf:GetWorkflowExecutionHistory` |
| `ListActivityTypes` | not listed | `swf:ListActivityTypes` |
| `ListClosedWorkflowExecutions` | not listed | `swf:ListClosedWorkflowExecutions` |
| `ListDomains` | not listed | `swf:ListDomains` |
| `ListOpenWorkflowExecutions` | not listed | `swf:ListOpenWorkflowExecutions` |
| `ListTagsForResource` | not listed | `swf:ListTagsForResource` |
| `ListWorkflowTypes` | not listed | `swf:ListWorkflowTypes` |
| `PollForActivityTask` | not listed | `swf:PollForActivityTask` |
| `PollForDecisionTask` | not listed | `swf:PollForDecisionTask` |
| `RecordActivityTaskHeartbeat` | not listed | `swf:RecordActivityTaskHeartbeat` |
| `RegisterActivityType` | not listed | `swf:RegisterActivityType` |
| `RegisterDomain` | not listed | `swf:RegisterDomain`, `swf:TagResource` |
| `RegisterWorkflowType` | not listed | `swf:RegisterWorkflowType`, `iam:PassRole` |
| `RequestCancelWorkflowExecution` | not listed | `swf:RequestCancelWorkflowExecution` |
| `RespondActivityTaskCanceled` | not listed | `swf:RespondActivityTaskCanceled` |
| `RespondActivityTaskCompleted` | not listed | `swf:RespondActivityTaskCompleted` |
| `RespondActivityTaskFailed` | not listed | `swf:RespondActivityTaskFailed` |
| `RespondDecisionTaskCompleted` | not listed | `swf:RespondDecisionTaskCompleted`, `iam:PassRole` |
| `SignalWorkflowExecution` | not listed | `swf:SignalWorkflowExecution` |
| `StartWorkflowExecution` | not listed | `swf:StartWorkflowExecution`, `iam:PassRole` |
| `TagResource` | not listed | `swf:TagResource` |
| `TerminateWorkflowExecution` | not listed | `swf:TerminateWorkflowExecution` |
| `UndeprecateActivityType` | not listed | `swf:UndeprecateActivityType` |
| `UndeprecateDomain` | not listed | `swf:UndeprecateDomain` |
| `UndeprecateWorkflowType` | not listed | `swf:UndeprecateWorkflowType` |
| `UntagResource` | not listed | `swf:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_swf.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.policies.md). The policy example in Signature / Usage (a fragment, only the `Condition` element of a policy and not a complete policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- No complete policy example: the example above (https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.policies.html) is only the `Condition` element. No page of the Amazon Simple Workflow Service Developer Guide, the AWS Flow Framework for Java Developer Guide and the Amazon Simple Workflow Service API Reference (all pages searched, retrieved 2026-12-24) contains a complete JSON policy example whose `Action` or `NotAction` names `swf:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
