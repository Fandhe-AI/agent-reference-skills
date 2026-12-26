---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html
---

# AWS CodePipeline IAM actions, resources and condition keys (`codepipeline`)

## Signature / Usage

Use `codepipeline:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codepipeline` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/codepipeline/latest/userguide/security_iam_id-based-policy-examples.html (lines 50-61 of its Markdown twin https://docs.aws.amazon.com/codepipeline/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "codepipeline:GetPipelineState"
            ],
            "Resource": "arn:aws:codepipeline:us-west-2:111222333444:MyFirstPipeline"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codepipeline:AcknowledgeJob` | Grants permission to view information about a specified job and whether that job has been received by the job worker | Write | not listed | not listed |
| `codepipeline:AcknowledgeThirdPartyJob` | Grants permission to confirm that a job worker has received the specified job (partner actions only) | Write | not listed | not listed |
| `codepipeline:CreateCustomActionType` | Grants permission to create a custom action that you can use in the pipelines associated with your AWS account | Write | actiontype\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codepipeline:CreatePipeline` | Grants permission to create a uniquely named pipeline | Write | pipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codepipeline:DeleteCustomActionType` | Grants permission to delete a custom action | Write | actiontype\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:DeletePipeline` | Grants permission to delete a specified pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:DeleteWebhook` | Grants permission to delete a specified webhook | Write | webhook\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:DeregisterWebhookWithThirdParty` | Grants permission to remove the registration of a webhook with the third party specified in its configuration | Write | webhook\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:DisableStageTransition` | Grants permission to prevent revisions from transitioning to the next stage in a pipeline | Write | stage\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:EnableStageTransition` | Grants permission to allow revisions to transition to the next stage in a pipeline | Write | stage\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:GetActionType` | Grants permission to view information about an action type | Read | not listed | not listed |
| `codepipeline:GetJobDetails` | Grants permission to view information about a job (custom actions only) | Read | not listed | not listed |
| `codepipeline:GetPipeline` | Grants permission to retrieve information about a pipeline structure | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:GetPipelineExecution` | Grants permission to view information about an execution of a pipeline, including details about artifacts, the pipeline execution ID, and the name, version, and status of the pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:GetPipelineState` | Grants permission to view information about the current state of the stages and actions of a pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:GetThirdPartyJobDetails` | Grants permission to view the details of a job for a third-party action (partner actions only) | Read | not listed | not listed |
| `codepipeline:ListActionExecutions` | Grants permission to list the action executions that have occurred in a pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:ListActionTypes` | Grants permission to list a summary of all the action types available for pipelines in your account | Read | not listed | not listed |
| `codepipeline:ListDeployActionExecutionTargets` | Grants permission to list the deployment details for deploy action executions that have occurred in a pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:ListPipelineExecutions` | Grants permission to list a summary of the most recent executions for a pipeline | List | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:ListPipelines` | Grants permission to list a summary of all the pipelines associated with your AWS account | List | not listed | not listed |
| `codepipeline:ListRuleExecutions` | Grants permission to list the rule executions that have occurred in a pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:ListRuleTypes` | Grants permission to list a summary of all the rule types available for pipelines in your account | Read | not listed | not listed |
| `codepipeline:ListTagsForResource` | Grants permission to list tags for a CodePipeline resource | Read | actiontype, pipeline, webhook | `aws:ResourceTag/${TagKey}` |
| `codepipeline:ListWebhooks` | Grants permission to list all of the webhooks associated with your AWS account | List | webhook\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:OverrideStageCondition` | Grants permission to resume the pipeline execution by overriding a condition in a stage | Write | stage\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:PollForJobs` | Grants permission to view information about any jobs for CodePipeline to act on | Write | actiontype\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:PollForThirdPartyJobs` | Grants permission to determine whether there are any third-party jobs for a job worker to act on (partner actions only) | Write | not listed | not listed |
| `codepipeline:PutActionRevision` | Grants permission to edit actions in a pipeline | Write | action\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:PutApprovalResult` | Grants permission to provide a response (Approved or Rejected) to a manual approval request in CodePipeline | Write | action\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:PutJobFailureResult` | Grants permission to represent the failure of a job as returned to the pipeline by a job worker (custom actions only) | Write | not listed | not listed |
| `codepipeline:PutJobSuccessResult` | Grants permission to represent the success of a job as returned to the pipeline by a job worker (custom actions only) | Write | not listed | not listed |
| `codepipeline:PutThirdPartyJobFailureResult` | Grants permission to represent the failure of a third-party job as returned to the pipeline by a job worker (partner actions only) | Write | not listed | not listed |
| `codepipeline:PutThirdPartyJobSuccessResult` | Grants permission to represent the success of a third-party job as returned to the pipeline by a job worker (partner actions only) | Write | not listed | not listed |
| `codepipeline:PutWebhook` | Grants permission to create or update a webhook | Write | pipeline\*, webhook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codepipeline:RegisterWebhookWithThirdParty` | Grants permission to register a webhook with the third party specified in its configuration | Write | webhook\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:RetryStageExecution` | Grants permission to resume the pipeline execution by retrying the last failed actions in a stage | Write | stage\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:RollbackStage` | Grants permission to rollback the stage to a previous successful execution | Write | stage\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:StartPipelineExecution` | Grants permission to run the most recent revision through the pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:StopPipelineExecution` | Grants permission to stop an in-progress pipeline execution | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:TagResource` | Grants permission to tag a CodePipeline resource | Tagging, Write | actiontype, pipeline, webhook | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codepipeline:UntagResource` | Grants permission to remove a tag from a CodePipeline resource | Tagging, Write | actiontype, pipeline, webhook | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codepipeline:UpdateActionType` | Grants permission to update an action type | Write | actiontype\* | `aws:ResourceTag/${TagKey}` |
| `codepipeline:UpdatePipeline` | Grants permission to update a pipeline with changes to the structure of the pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `action` | `arn:${Partition}:codepipeline:${Region}:${Account}:${PipelineName}/${StageName}/${ActionName}` | `aws:ResourceTag/${TagKey}` |
| `actiontype` | `arn:${Partition}:codepipeline:${Region}:${Account}:actiontype:${Owner}/${Category}/${Provider}/${Version}` | `aws:ResourceTag/${TagKey}` |
| `pipeline` | `arn:${Partition}:codepipeline:${Region}:${Account}:${PipelineName}` | `aws:ResourceTag/${TagKey}` |
| `stage` | `arn:${Partition}:codepipeline:${Region}:${Account}:${PipelineName}/${StageName}` | `aws:ResourceTag/${TagKey}` |
| `webhook` | `arn:${Partition}:codepipeline:${Region}:${Account}:webhook:${WebhookName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcknowledgeJob` | not listed | `codepipeline:AcknowledgeJob` |
| `AcknowledgeThirdPartyJob` | not listed | `codepipeline:AcknowledgeThirdPartyJob` |
| `CreateCustomActionType` | not listed | `codepipeline:CreateCustomActionType`, `codepipeline:TagResource` |
| `CreatePipeline` | not listed | `codepipeline:CreatePipeline`, `codepipeline:TagResource`, `codeconnections:PassConnection`, `codestar-connections:PassConnection`, `iam:PassRole` |
| `DeleteCustomActionType` | not listed | `codepipeline:DeleteCustomActionType` |
| `DeletePipeline` | not listed | `codepipeline:DeletePipeline` |
| `DeleteWebhook` | not listed | `codepipeline:DeleteWebhook` |
| `DeregisterWebhookWithThirdParty` | not listed | `codepipeline:DeregisterWebhookWithThirdParty` |
| `DisableStageTransition` | not listed | `codepipeline:DisableStageTransition` |
| `EnableStageTransition` | not listed | `codepipeline:EnableStageTransition` |
| `GetActionType` | not listed | `codepipeline:GetActionType` |
| `GetJobDetails` | not listed | `codepipeline:GetJobDetails` |
| `GetPipeline` | not listed | `codepipeline:GetPipeline` |
| `GetPipelineExecution` | not listed | `codepipeline:GetPipelineExecution` |
| `GetPipelineState` | not listed | `codepipeline:GetPipelineState` |
| `GetThirdPartyJobDetails` | not listed | `codepipeline:GetThirdPartyJobDetails` |
| `ListActionExecutions` | not listed | `codepipeline:ListActionExecutions` |
| `ListActionTypes` | not listed | `codepipeline:ListActionTypes` |
| `ListDeployActionExecutionTargets` | not listed | `codepipeline:ListDeployActionExecutionTargets` |
| `ListPipelineExecutions` | not listed | `codepipeline:ListPipelineExecutions` |
| `ListPipelines` | not listed | `codepipeline:ListPipelines` |
| `ListRuleExecutions` | not listed | `codepipeline:ListRuleExecutions` |
| `ListRuleTypes` | not listed | `codepipeline:ListRuleTypes` |
| `ListTagsForResource` | not listed | `codepipeline:ListTagsForResource` |
| `ListWebhooks` | not listed | `codepipeline:ListWebhooks` |
| `OverrideStageCondition` | not listed | `codepipeline:OverrideStageCondition` |
| `PollForJobs` | not listed | `codepipeline:PollForJobs` |
| `PollForThirdPartyJobs` | not listed | `codepipeline:PollForThirdPartyJobs` |
| `PutActionRevision` | not listed | `codepipeline:PutActionRevision` |
| `PutApprovalResult` | not listed | `codepipeline:PutApprovalResult` |
| `PutJobFailureResult` | not listed | `codepipeline:PutJobFailureResult` |
| `PutJobSuccessResult` | not listed | `codepipeline:PutJobSuccessResult` |
| `PutThirdPartyJobFailureResult` | not listed | `codepipeline:PutThirdPartyJobFailureResult` |
| `PutThirdPartyJobSuccessResult` | not listed | `codepipeline:PutThirdPartyJobSuccessResult` |
| `PutWebhook` | not listed | `codepipeline:PutWebhook`, `codepipeline:TagResource`, `codepipeline:UntagResource` |
| `RegisterWebhookWithThirdParty` | not listed | `codepipeline:RegisterWebhookWithThirdParty` |
| `RetryStageExecution` | not listed | `codepipeline:RetryStageExecution` |
| `RollbackStage` | not listed | `codepipeline:RollbackStage` |
| `StartPipelineExecution` | not listed | `codepipeline:StartPipelineExecution` |
| `StopPipelineExecution` | not listed | `codepipeline:StopPipelineExecution` |
| `TagResource` | not listed | `codepipeline:TagResource` |
| `UntagResource` | not listed | `codepipeline:UntagResource` |
| `UpdateActionType` | not listed | `codepipeline:UpdateActionType` |
| `UpdatePipeline` | not listed | `codepipeline:UpdatePipeline`, `codeconnections:PassConnection`, `codestar-connections:PassConnection`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codepipeline.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/codepipeline/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/codepipeline/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
