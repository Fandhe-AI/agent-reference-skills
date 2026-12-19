---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fis.html
---

# AWS Fault Injection Service IAM actions, resources and condition keys (`fis`)

## Signature / Usage

Use `fis:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `fis` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/fis/latest/userguide/security_iam_id-based-policy-examples.html (lines 247-263 of its Markdown twin https://docs.aws.amazon.com/fis/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "fis:DeleteExperimentTemplate"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/Purpose": "Test"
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
| `fis:CreateExperimentTemplate` | Grants permission to create an AWS FIS experiment template | Write | action\*, experiment-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fis:CreateTargetAccountConfiguration` | Grants permission to create an AWS FIS target account configuration | Write | experiment-template\* | `aws:ResourceTag/${TagKey}` |
| `fis:DeleteExperimentTemplate` | Grants permission to delete the AWS FIS experiment template | Write | experiment-template\* | `aws:ResourceTag/${TagKey}` |
| `fis:DeleteTargetAccountConfiguration` | Grants permission to delete an AWS FIS target account configuration | Write | experiment-template\* | `aws:ResourceTag/${TagKey}` |
| `fis:GetAction` | Grants permission to retrieve an AWS FIS action | Read | action\* | `aws:ResourceTag/${TagKey}` |
| `fis:GetExperiment` | Grants permission to retrieve an AWS FIS experiment | Read | experiment\* | `aws:ResourceTag/${TagKey}` |
| `fis:GetExperimentTargetAccountConfiguration` | Grants permission to retrieve an AWS FIS target account configuration for an AWS FIS experiment | Read | experiment\* | `aws:ResourceTag/${TagKey}` |
| `fis:GetExperimentTemplate` | Grants permission to retrieve an AWS FIS Experiment Template | Read | experiment-template\* | `aws:ResourceTag/${TagKey}` |
| `fis:GetSafetyLever` | Grants permission to get information about the safety lever | Read | safety-lever\* | not listed |
| `fis:GetTargetAccountConfiguration` | Grants permission to retrieve an AWS FIS target account configuration for an AWS FIS experiment template | Read | experiment-template\* | `aws:ResourceTag/${TagKey}` |
| `fis:GetTargetResourceType` | Grants permission to get information about the specified resource type | Read | not listed | not listed |
| `fis:ListActions` | Grants permission to list all available AWS FIS actions | List | not listed | not listed |
| `fis:ListExperimentResolvedTargets` | Grants permission to list resolved targets for AWS FIS experiments | List | experiment\* | `aws:ResourceTag/${TagKey}` |
| `fis:ListExperimentTargetAccountConfigurations` | Grants permission to list target account configurations for AWS FIS experiments | List | experiment\* | `aws:ResourceTag/${TagKey}` |
| `fis:ListExperimentTemplates` | Grants permission to list all available AWS FIS experiment templates | List | not listed | not listed |
| `fis:ListExperiments` | Grants permission to list all available AWS FIS experiments | List | not listed | not listed |
| `fis:ListTagsForResource` | Grants permission to list the tags for an AWS FIS resource | Read | action, experiment, experiment-template | `aws:ResourceTag/${TagKey}` |
| `fis:ListTargetAccountConfigurations` | Grants permission to list target account configurations for AWS FIS experiment templates | List | experiment-template\* | `aws:ResourceTag/${TagKey}` |
| `fis:ListTargetResourceTypes` | Grants permission to list the resource types | List | not listed | not listed |
| `fis:StartExperiment` | Grants permission to run an AWS FIS experiment | Write | experiment\*, experiment-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fis:StopExperiment` | Grants permission to stop an AWS FIS experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}` |
| `fis:TagResource` | Grants permission to tag AWS FIS resources | Tagging, Write | action, experiment, experiment-template | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fis:UntagResource` | Grants permission to untag AWS FIS resources | Tagging, Write | action, experiment, experiment-template | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fis:UpdateExperimentTemplate` | Grants permission to update the specified AWS FIS experiment template | Write | action, experiment-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fis:UpdateSafetyLeverState` | Grants permission to update the state of the safety lever | Write | safety-lever\* | not listed |
| `fis:UpdateTargetAccountConfiguration` | Grants permission to update an AWS FIS target account configuration | Write | experiment-template\* | `aws:ResourceTag/${TagKey}` |
| `fis:InjectApiInternalError` | Grants permission to inject an API internal error on the provided AWS service from an FIS Experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `fis:Operations`, `fis:Percentage`, `fis:Service`, `fis:Targets` |
| `fis:InjectApiThrottleError` | Grants permission to inject an API throttle error on the provided AWS service from an FIS Experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `fis:Operations`, `fis:Percentage`, `fis:Service`, `fis:Targets` |
| `fis:InjectApiUnavailableError` | Grants permission to inject an API unavailable error on the provided AWS service from an FIS Experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `fis:Operations`, `fis:Percentage`, `fis:Service`, `fis:Targets` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `action` | `arn:${Partition}:fis:${Region}:${Account}:action/${Id}` | `aws:ResourceTag/${TagKey}` |
| `experiment` | `arn:${Partition}:fis:${Region}:${Account}:experiment/${Id}` | `aws:ResourceTag/${TagKey}` |
| `experiment-template` | `arn:${Partition}:fis:${Region}:${Account}:experiment-template/${Id}` | `aws:ResourceTag/${TagKey}` |
| `safety-lever` | `arn:${Partition}:fis:${Region}:${Account}:safety-lever/${Id}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `fis:Operations` | Filters access by the list of operations on the AWS service that is being affected by the AWS FIS action | ArrayOfString |
| `fis:Percentage` | Filters access by the percentage of calls being affected by the AWS FIS action | Numeric |
| `fis:Service` | Filters access by the AWS service that is being affected by the AWS FIS action | String |
| `fis:Targets` | Filters access by the list of resource ARNs being targeted by the AWS FIS action | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateExperimentTemplate` | not listed | `fis:CreateExperimentTemplate`, `fis:TagResource`, `iam:PassRole` |
| `CreateTargetAccountConfiguration` | not listed | `fis:CreateTargetAccountConfiguration` |
| `DeleteExperimentTemplate` | not listed | `fis:DeleteExperimentTemplate` |
| `DeleteTargetAccountConfiguration` | not listed | `fis:DeleteTargetAccountConfiguration` |
| `GetAction` | not listed | `fis:GetAction` |
| `GetExperiment` | not listed | `fis:GetExperiment` |
| `GetExperimentTargetAccountConfiguration` | not listed | `fis:GetExperimentTargetAccountConfiguration` |
| `GetExperimentTemplate` | not listed | `fis:GetExperimentTemplate` |
| `GetSafetyLever` | not listed | `fis:GetSafetyLever` |
| `GetTargetAccountConfiguration` | not listed | `fis:GetTargetAccountConfiguration` |
| `GetTargetResourceType` | not listed | `fis:GetTargetResourceType` |
| `ListActions` | not listed | `fis:ListActions` |
| `ListExperimentResolvedTargets` | not listed | `fis:ListExperimentResolvedTargets` |
| `ListExperimentTargetAccountConfigurations` | not listed | `fis:ListExperimentTargetAccountConfigurations` |
| `ListExperimentTemplates` | not listed | `fis:ListExperimentTemplates` |
| `ListExperiments` | not listed | `fis:ListExperiments` |
| `ListTagsForResource` | not listed | `fis:ListTagsForResource` |
| `ListTargetAccountConfigurations` | not listed | `fis:ListTargetAccountConfigurations` |
| `ListTargetResourceTypes` | not listed | `fis:ListTargetResourceTypes` |
| `StartExperiment` | not listed | `fis:StartExperiment`, `fis:TagResource` |
| `StopExperiment` | not listed | `fis:StopExperiment` |
| `TagResource` | not listed | `fis:TagResource` |
| `UntagResource` | not listed | `fis:UntagResource` |
| `UpdateExperimentTemplate` | not listed | `fis:UpdateExperimentTemplate`, `iam:PassRole` |
| `UpdateSafetyLeverState` | not listed | `fis:UpdateSafetyLeverState` |
| `UpdateTargetAccountConfiguration` | not listed | `fis:UpdateTargetAccountConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fis.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/fis/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/fis/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 247-263 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{Purpose}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
