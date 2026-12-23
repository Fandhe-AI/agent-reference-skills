---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguruprofiler.html
---

# Amazon CodeGuru Profiler IAM actions, resources and condition keys (`codeguru-profiler`)

## Signature / Usage

Use `codeguru-profiler:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codeguru-profiler` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/codeguru/latest/profiler-ug/setting-up-long.html (lines 50-62 of its Markdown twin https://docs.aws.amazon.com/codeguru/latest/profiler-ug/setting-up-long.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "codeguru-profiler:ConfigureAgent",
                   "codeguru-profiler:PostAgentProfile"
               ],
               "Resource": "arn:aws:codeguru-profiler:us-east-1:123456789012:profilingGroup/profilingGroupName"
           }
       ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codeguru-profiler:AddNotificationChannels` | Grants permission to add up to 2 topic ARNs of existing AWS SNS topics to publish notifications | Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:BatchGetFrameMetricData` | Grants permission to get the frame metric data for a Profiling Group | List | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:ConfigureAgent` | Grants permission to register with the orchestration service and retrieve profiling configuration information, used by agents | Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:CreateProfilingGroup` | Grants permission to create a profiling group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codeguru-profiler:DeleteProfilingGroup` | Grants permission to delete a profiling group | Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:DescribeProfilingGroup` | Grants permission to describe a profiling group | Read | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:GetFindingsReportAccountSummary` | Grants permission to get a summary of recent recommendations for each profiling group in the account | Read | not listed | not listed |
| `codeguru-profiler:GetNotificationConfiguration` | Grants permission to get the notification configuration | Read | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:GetPolicy` | Grants permission to get the resource policy associated with the specified Profiling Group | Read | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:GetProfile` | Grants permission to get aggregated profiles for a specific profiling group | Read | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:GetRecommendations` | Grants permission to get recommendations | Read | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:ListFindingsReports` | Grants permission to list the available recommendations reports for a specific profiling group | List | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:ListProfileTimes` | Grants permission to list the start times of the available aggregated profiles for a specific profiling group | List | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:ListProfilingGroups` | Grants permission to list profiling groups in the account | List | not listed | not listed |
| `codeguru-profiler:ListTagsForResource` | Grants permission to list tags for a Profiling Group | List | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:PostAgentProfile` | Grants permission to submit a profile collected by an agent belonging to a specific profiling group for aggregation | Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:PutPermission` | Grants permission to update the list of principals allowed for an action group in the resource policy associated with the specified Profiling Group | Permissions management, Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:RemoveNotificationChannel` | Grants permission to delete an already configured SNStopic arn from the notification configuration | Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:RemovePermission` | Grants permission to remove the permission of specified Action Group from the resource policy associated with the specified Profiling Group | Permissions management, Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:SubmitFeedback` | Grants permission to submit user feedback for useful or non useful anomaly | Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-profiler:TagResource` | Grants permission to add or overwrite tags to a Profiling Group | Tagging, Write | ProfilingGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeguru-profiler:UntagResource` | Grants permission to remove tags from a Profiling Group | Tagging, Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeguru-profiler:UpdateProfilingGroup` | Grants permission to update a specific profiling group | Write | ProfilingGroup\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `ProfilingGroup` | `arn:${Partition}:codeguru-profiler:${Region}:${Account}:profilingGroup/${ProfilingGroupName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddNotificationChannels` | not listed | `codeguru-profiler:AddNotificationChannels` |
| `BatchGetFrameMetricData` | not listed | `codeguru-profiler:BatchGetFrameMetricData` |
| `ConfigureAgent` | not listed | `codeguru-profiler:ConfigureAgent` |
| `CreateProfilingGroup` | not listed | `codeguru-profiler:CreateProfilingGroup`, `codeguru-profiler:TagResource` |
| `DeleteProfilingGroup` | not listed | `codeguru-profiler:DeleteProfilingGroup` |
| `DescribeProfilingGroup` | not listed | `codeguru-profiler:DescribeProfilingGroup` |
| `GetFindingsReportAccountSummary` | not listed | `codeguru-profiler:GetFindingsReportAccountSummary` |
| `GetNotificationConfiguration` | not listed | `codeguru-profiler:GetNotificationConfiguration` |
| `GetPolicy` | not listed | `codeguru-profiler:GetPolicy` |
| `GetProfile` | not listed | `codeguru-profiler:GetProfile` |
| `GetRecommendations` | not listed | `codeguru-profiler:GetRecommendations` |
| `ListFindingsReports` | not listed | `codeguru-profiler:ListFindingsReports` |
| `ListProfileTimes` | not listed | `codeguru-profiler:ListProfileTimes` |
| `ListProfilingGroups` | not listed | `codeguru-profiler:ListProfilingGroups` |
| `ListTagsForResource` | not listed | `codeguru-profiler:ListTagsForResource` |
| `PostAgentProfile` | not listed | `codeguru-profiler:PostAgentProfile` |
| `PutPermission` | not listed | `codeguru-profiler:PutPermission` |
| `RemoveNotificationChannel` | not listed | `codeguru-profiler:RemoveNotificationChannel` |
| `RemovePermission` | not listed | `codeguru-profiler:RemovePermission` |
| `SubmitFeedback` | not listed | `codeguru-profiler:SubmitFeedback` |
| `TagResource` | not listed | `codeguru-profiler:TagResource` |
| `UntagResource` | not listed | `codeguru-profiler:UntagResource` |
| `UpdateProfilingGroup` | not listed | `codeguru-profiler:UpdateProfilingGroup` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguruprofiler.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/codeguru/latest/profiler-ug/setting-up-long.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/codeguru/latest/profiler-ug/setting-up-long.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 50-62 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
