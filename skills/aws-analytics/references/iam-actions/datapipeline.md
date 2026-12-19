---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datapipeline.html
---

# AWS Data Pipeline IAM actions, resources and condition keys (`datapipeline`)

## Signature / Usage

Use `datapipeline:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `datapipeline` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-example-tag-policies.html (lines 28-49 of its Markdown twin https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-example-tag-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "datapipeline:Describe*",
        "datapipeline:GetPipelineDefinition",
        "datapipeline:ValidatePipelineDefinition",
        "datapipeline:QueryObjects"
      ],
      "Resource": [
        "*"
      ],
      "Condition": {
        "StringEquals": {
          "datapipeline:Tag/environment": "production"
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
| `datapipeline:ActivatePipeline` | Grants permission to validate the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass validation, activation fails | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}`, `datapipeline:workerGroup` |
| `datapipeline:AddTags` | Grants permission to add or modify tags for the specified pipeline | Tagging, Write | pipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:CreatePipeline` | Grants permission to create a new, empty pipeline | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:DeactivatePipeline` | Grants permission to Deactivate the specified running pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}`, `datapipeline:workerGroup` |
| `datapipeline:DeletePipeline` | Grants permission to delete a pipeline, its pipeline definition, and its run history | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:DescribeObjects` | Grants permission to get the object definitions for a set of objects associated with the pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:DescribePipelines` | Grants permission to retrieves metadata about one or more pipelines | Read | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:EvaluateExpression` | Grants permission to task runners to call EvaluateExpression, to evaluate a string in the context of the specified object | Read | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:GetPipelineDefinition` | Grants permission to gets the definition of the specified pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}`, `datapipeline:workerGroup` |
| `datapipeline:ListPipelines` | Grants permission to list the pipeline identifiers for all active pipelines that you have permission to access | List | not listed | not listed |
| `datapipeline:PollForTask` | Grants permission to task runners to call PollForTask, to receive a task to perform from AWS Data Pipeline | Write | not listed | `datapipeline:workerGroup` |
| `datapipeline:PutPipelineDefinition` | Grants permission to add tasks, schedules, and preconditions to the specified pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}`, `datapipeline:workerGroup` |
| `datapipeline:QueryObjects` | Grants permission to query the specified pipeline for the names of objects that match the specified set of conditions | Read | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:RemoveTags` | Grants permission to remove existing tags from the specified pipeline | Tagging, Write | pipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:ReportTaskProgress` | Grants permission to task runners to call ReportTaskProgress, when they are assigned a task to acknowledge that it has the task | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `datapipeline:ReportTaskRunnerHeartbeat` | Grants permission to task runners to call ReportTaskRunnerHeartbeat every 15 minutes to indicate that they are operational | Write | not listed | not listed |
| `datapipeline:SetStatus` | Grants permission to requests that the status of the specified physical or logical pipeline objects be updated in the specified pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}` |
| `datapipeline:SetTaskStatus` | Grants permission to task runners to call SetTaskStatus to notify AWS Data Pipeline that a task is completed and provide information about the final status | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `datapipeline:ValidatePipelineDefinition` | Grants permission to validate the specified pipeline definition to ensure that it is well formed and can be run without error | Read | pipeline\* | `aws:ResourceTag/${TagKey}`, `datapipeline:PipelineCreator`, `datapipeline:Tag/${TagKey}`, `datapipeline:workerGroup` |
| `datapipeline:GetAccountLimits` | Grants permission to call GetAccountLimits | List | not listed | not listed |
| `datapipeline:PutAccountLimits` | Grants permission to call PutAccountLimits | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `pipeline` | `arn:${Partition}:datapipeline:${Region}:${Account}:pipeline/${PipelineId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `datapipeline:PipelineCreator` | Filters access by the IAM user that created the pipeline | ArrayOfString |
| `datapipeline:Tag/${TagKey}` | Filters access by customer-specified key/value pair that can be attached to a resource | String |
| `datapipeline:workerGroup` | Filters access by the name of a worker group for which a Task Runner retrieves work | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ActivatePipeline` | not listed | `datapipeline:ActivatePipeline`, `iam:PassRole` |
| `AddTags` | not listed | `datapipeline:AddTags` |
| `CreatePipeline` | not listed | `datapipeline:AddTags`, `datapipeline:CreatePipeline` |
| `DeactivatePipeline` | not listed | `datapipeline:DeactivatePipeline` |
| `DeletePipeline` | not listed | `datapipeline:DeletePipeline` |
| `DescribeObjects` | not listed | `datapipeline:DescribeObjects` |
| `DescribePipelines` | not listed | `datapipeline:DescribePipelines` |
| `EvaluateExpression` | not listed | `datapipeline:EvaluateExpression` |
| `GetPipelineDefinition` | not listed | `datapipeline:GetPipelineDefinition` |
| `ListPipelines` | not listed | `datapipeline:ListPipelines` |
| `PollForTask` | not listed | `datapipeline:PollForTask` |
| `PutPipelineDefinition` | not listed | `datapipeline:PutPipelineDefinition`, `iam:PassRole` |
| `QueryObjects` | not listed | `datapipeline:QueryObjects` |
| `RemoveTags` | not listed | `datapipeline:RemoveTags` |
| `ReportTaskProgress` | not listed | `datapipeline:ReportTaskProgress` |
| `ReportTaskRunnerHeartbeat` | not listed | `datapipeline:ReportTaskRunnerHeartbeat` |
| `SetStatus` | not listed | `datapipeline:SetStatus` |
| `SetTaskStatus` | not listed | `datapipeline:SetTaskStatus` |
| `ValidatePipelineDefinition` | not listed | `datapipeline:ValidatePipelineDefinition`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datapipeline.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-example-tag-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-example-tag-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
