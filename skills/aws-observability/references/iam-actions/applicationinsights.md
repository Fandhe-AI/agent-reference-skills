---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html
---

# Amazon CloudWatch Application Insights IAM actions, resources and condition keys (`applicationinsights`)

## Signature / Usage

Use `applicationinsights:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `applicationinsights` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/security-iam-awsmanpol-appinsights.html (lines 154-166 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/security-iam-awsmanpol-appinsights.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "applicationinsights:Describe*",
                "applicationinsights:List*"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `applicationinsights:AddWorkload` | Grants permission to add a workload | Write | not listed | not listed |
| `applicationinsights:CreateApplication` | Grants permission to create an application from a resource group | Write | not listed | not listed |
| `applicationinsights:CreateComponent` | Grants permission to create a component from a group of resources | Write | not listed | not listed |
| `applicationinsights:CreateLogPattern` | Grants permission to create log a pattern | Write | not listed | not listed |
| `applicationinsights:DeleteApplication` | Grants permission to delete an application | Write | not listed | not listed |
| `applicationinsights:DeleteComponent` | Grants permission to delete a component | Write | not listed | not listed |
| `applicationinsights:DeleteLogPattern` | Grants permission to delete a log pattern | Write | not listed | not listed |
| `applicationinsights:DescribeApplication` | Grants permission to describe an application | Read | not listed | not listed |
| `applicationinsights:DescribeComponent` | Grants permission to describe a component | Read | not listed | not listed |
| `applicationinsights:DescribeComponentConfiguration` | Grants permission to describe a component's configuration | Read | not listed | not listed |
| `applicationinsights:DescribeComponentConfigurationRecommendation` | Grants permission to describe the recommended application component configuration | Read | not listed | not listed |
| `applicationinsights:DescribeLogPattern` | Grants permission to describe a log pattern | Read | not listed | not listed |
| `applicationinsights:DescribeObservation` | Grants permission to describe an observation | Read | not listed | not listed |
| `applicationinsights:DescribeProblem` | Grants permission to describe a problem | Read | not listed | not listed |
| `applicationinsights:DescribeProblemObservations` | Grants permission to describe the observation in a problem | Read | not listed | not listed |
| `applicationinsights:DescribeWorkload` | Grants permission to describe a workload | Read | not listed | not listed |
| `applicationinsights:ListApplications` | Grants permission to list all applications | List | not listed | not listed |
| `applicationinsights:ListComponents` | Grants permission to list an application's components | List | not listed | not listed |
| `applicationinsights:ListConfigurationHistory` | Grants permission to list configuration history | List | not listed | not listed |
| `applicationinsights:ListLogPatternSets` | Grants permission to list log pattern sets for an application | List | not listed | not listed |
| `applicationinsights:ListLogPatterns` | Grants permission to list log patterns | List | not listed | not listed |
| `applicationinsights:ListProblems` | Grants permission to list the problems in an application | List | not listed | not listed |
| `applicationinsights:ListTagsForResource` | Grants permission to list tags for the resource | Read | not listed | not listed |
| `applicationinsights:ListWorkloads` | Grants permission to list workloads | List | not listed | not listed |
| `applicationinsights:RemoveWorkload` | Grants permission to remove a workload | Write | not listed | not listed |
| `applicationinsights:TagResource` | Grants permission to tag a resource | Tagging, Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `applicationinsights:UntagResource` | Grants permission to untag a resource | Tagging, Write | not listed | `aws:TagKeys` |
| `applicationinsights:UpdateApplication` | Grants permission to update an application | Write | not listed | not listed |
| `applicationinsights:UpdateComponent` | Grants permission to update a component | Write | not listed | not listed |
| `applicationinsights:UpdateComponentConfiguration` | Grants permission to update a component's configuration | Write | not listed | not listed |
| `applicationinsights:UpdateLogPattern` | Grants permission to update a log pattern | Write | not listed | not listed |
| `applicationinsights:UpdateProblem` | Grants permission to update a problem | Write | not listed | not listed |
| `applicationinsights:UpdateWorkload` | Grants permission to update a workload | Write | not listed | not listed |
| `applicationinsights:Link` | Grants permission to share Application Insights resources with a monitoring account | Write | not listed | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddWorkload` | not listed | `applicationinsights:AddWorkload` |
| `CreateApplication` | not listed | `applicationinsights:CreateApplication`, `applicationinsights:TagResource` |
| `CreateComponent` | not listed | `applicationinsights:CreateComponent` |
| `CreateLogPattern` | not listed | `applicationinsights:CreateLogPattern` |
| `DeleteApplication` | not listed | `applicationinsights:DeleteApplication` |
| `DeleteComponent` | not listed | `applicationinsights:DeleteComponent` |
| `DeleteLogPattern` | not listed | `applicationinsights:DeleteLogPattern` |
| `DescribeApplication` | not listed | `applicationinsights:DescribeApplication` |
| `DescribeComponent` | not listed | `applicationinsights:DescribeComponent` |
| `DescribeComponentConfiguration` | not listed | `applicationinsights:DescribeComponentConfiguration` |
| `DescribeComponentConfigurationRecommendation` | not listed | `applicationinsights:DescribeComponentConfigurationRecommendation` |
| `DescribeLogPattern` | not listed | `applicationinsights:DescribeLogPattern` |
| `DescribeObservation` | not listed | `applicationinsights:DescribeObservation` |
| `DescribeProblem` | not listed | `applicationinsights:DescribeProblem` |
| `DescribeProblemObservations` | not listed | `applicationinsights:DescribeProblemObservations` |
| `DescribeWorkload` | not listed | `applicationinsights:DescribeWorkload` |
| `ListApplications` | not listed | `applicationinsights:ListApplications` |
| `ListComponents` | not listed | `applicationinsights:ListComponents` |
| `ListConfigurationHistory` | not listed | `applicationinsights:ListConfigurationHistory` |
| `ListLogPatternSets` | not listed | `applicationinsights:ListLogPatternSets` |
| `ListLogPatterns` | not listed | `applicationinsights:ListLogPatterns` |
| `ListProblems` | not listed | `applicationinsights:ListProblems` |
| `ListTagsForResource` | not listed | `applicationinsights:ListTagsForResource` |
| `ListWorkloads` | not listed | `applicationinsights:ListWorkloads` |
| `RemoveWorkload` | not listed | `applicationinsights:RemoveWorkload` |
| `TagResource` | not listed | `applicationinsights:TagResource` |
| `UntagResource` | not listed | `applicationinsights:UntagResource` |
| `UpdateApplication` | not listed | `applicationinsights:UpdateApplication` |
| `UpdateComponent` | not listed | `applicationinsights:UpdateComponent` |
| `UpdateComponentConfiguration` | not listed | `applicationinsights:UpdateComponentConfiguration` |
| `UpdateLogPattern` | not listed | `applicationinsights:UpdateLogPattern` |
| `UpdateProblem` | not listed | `applicationinsights:UpdateProblem` |
| `UpdateWorkload` | not listed | `applicationinsights:UpdateWorkload` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/security-iam-awsmanpol-appinsights.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/security-iam-awsmanpol-appinsights.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
