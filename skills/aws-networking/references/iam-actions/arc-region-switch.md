---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-region-switch.html
---

# Amazon ARC Region switch IAM actions, resources and condition keys (`arc-region-switch`)

## Signature / Usage

Use `arc-region-switch:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `arc-region-switch` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_region_switch_manual_approval.html (lines 13-24 of its Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_region_switch_manual_approval.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "arc-region-switch:ApprovePlanExecutionStep"
      ],
      "Resource": "arn:aws:arc-region-switch::123456789012:plan/sample-plan:0123abc"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `arc-region-switch:ApprovePlanExecutionStep` | Grants permission to approve a plan execution step | Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:CancelPlanExecution` | Grants permission to cancel a plan execution | Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:CreatePlan` | Grants permission to create a plan | Write | plan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `arc-region-switch:DeletePlan` | Grants permission to delete a plan | Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:GetPlan` | Grants permission to get information about plans in all AWS Regions using a control plane | Read | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:GetPlanEvaluationStatus` | Grants permission to get a plan's evaluation status | Read | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:GetPlanExecution` | Grants permission to get plan execution details and setup information | Read | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:GetPlanInRegion` | Grants permission to get information about a plan in a specific AWS Region using the Region switch Regional data plane | Read | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:ListPlanExecutionEvents` | Grants permission to list plan execution events | List | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:ListPlanExecutions` | Grants permission to list plan executions | List | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:ListPlans` | Grants permission to list plans in all AWS Regions using a control plane | List | not listed | not listed |
| `arc-region-switch:ListPlansInRegion` | Grants permission to list plans in a specific AWS Region using the Region switch Regional data plane | List | not listed | not listed |
| `arc-region-switch:ListRoute53HealthChecks` | Grants permission to list Route 53 health checks | List | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:ListRoute53HealthChecksInRegion` | Grants permission to list Route 53 health checks in a specific AWS Region using the Region switch Regional data plane | List | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:ListServiceQuotaWarnings` | Grants permission to list service quota warnings for plans that have opted in to the feature | List | not listed | not listed |
| `arc-region-switch:ListTagsForResource` | Grants permission to list tags for a resource | Read | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:StartPlanExecution` | Grants permission to start a plan execution | Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:TagResource` | Grants permission to tag a resource | Tagging, Write | plan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `arc-region-switch:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | plan\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `arc-region-switch:UpdatePlan` | Grants permission to update a plan | Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:UpdatePlanExecution` | Grants permission to update a plan execution | Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:UpdatePlanExecutionStep` | Grants permission to update a plan execution step | Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:DeleteResourcePolicy` | Grants permission to delete the RAM access control policy for a plan | Permissions management, Write | not listed | not listed |
| `arc-region-switch:GetResourcePolicy` | Grants permission to get the resource policy of a plan | Permissions management, Write | plan\* | `aws:ResourceTag/${TagKey}` |
| `arc-region-switch:PutResourcePolicy` | Grants permission to define the RAM access control policy for a plan | Permissions management, Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `plan` | `arn:${Partition}:arc-region-switch::${Account}:plan/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ApprovePlanExecutionStep` | not listed | `arc-region-switch:ApprovePlanExecutionStep` |
| `CancelPlanExecution` | not listed | `arc-region-switch:CancelPlanExecution` |
| `CreatePlan` | not listed | `arc-region-switch:CreatePlan`, `arc-region-switch:GetPlan`, `arc-region-switch:TagResource`, `iam:PassRole` |
| `DeletePlan` | not listed | `arc-region-switch:DeletePlan` |
| `GetPlan` | not listed | `arc-region-switch:GetPlan` |
| `GetPlanEvaluationStatus` | not listed | `arc-region-switch:GetPlanEvaluationStatus` |
| `GetPlanExecution` | not listed | `arc-region-switch:GetPlanExecution` |
| `GetPlanInRegion` | not listed | `arc-region-switch:GetPlanInRegion` |
| `ListPlanExecutionEvents` | not listed | `arc-region-switch:ListPlanExecutionEvents` |
| `ListPlanExecutions` | not listed | `arc-region-switch:ListPlanExecutions` |
| `ListPlans` | not listed | `arc-region-switch:ListPlans` |
| `ListPlansInRegion` | not listed | `arc-region-switch:ListPlansInRegion` |
| `ListRoute53HealthChecks` | not listed | `arc-region-switch:ListRoute53HealthChecks` |
| `ListRoute53HealthChecksInRegion` | not listed | `arc-region-switch:ListRoute53HealthChecksInRegion` |
| `ListServiceQuotaWarnings` | not listed | `arc-region-switch:ListServiceQuotaWarnings` |
| `ListTagsForResource` | not listed | `arc-region-switch:ListTagsForResource` |
| `StartPlanExecution` | not listed | `arc-region-switch:StartPlanExecution` |
| `TagResource` | not listed | `arc-region-switch:TagResource` |
| `UntagResource` | not listed | `arc-region-switch:UntagResource` |
| `UpdatePlan` | not listed | `arc-region-switch:GetPlan`, `arc-region-switch:UpdatePlan`, `iam:PassRole` |
| `UpdatePlanExecution` | not listed | `arc-region-switch:UpdatePlanExecution` |
| `UpdatePlanExecutionStep` | not listed | `arc-region-switch:UpdatePlanExecutionStep` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-region-switch.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_region_switch_manual_approval.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_region_switch_manual_approval.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
