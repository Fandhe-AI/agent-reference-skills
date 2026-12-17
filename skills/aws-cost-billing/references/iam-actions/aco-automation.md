---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer-automation.html
---

# AWS Compute Optimizer Automation IAM actions, resources and condition keys (`aco-automation`)

## Signature / Usage

Use `aco-automation:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aco-automation` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html (lines 508-531 of its Markdown twin https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",                   
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "iam:CreateServiceLinkedRole",
            "Resource": "arn:aws:iam::*:role/aws-service-role/aco-automation.amazonaws.com/AWSServiceRoleForComputeOptimizerAutomation",
            "Condition": {"StringLike": {"iam:AWSServiceName": "aco-automation.amazonaws.com"}}
        },
        {
            "Effect": "Allow",
            "Action": [
                "iam:PutRolePolicy", 
                "iam:AttachRolePolicy"
            ],
            "Resource": "arn:aws:iam::*:role/aws-service-role/aco-automation.amazonaws.com/AWSServiceRoleForComputeOptimizerAutomation"
        },
        {
            "Effect": "Allow",
            "Action": "aco-automation:UpdateEnrollmentConfiguration",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `aco-automation:AssociateAccounts` | Grants permission to associate member accounts with the management account | Write | not listed | not listed |
| `aco-automation:CreateAutomationRule` | Grants permission to create automation rule | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `aco-automation:DeleteAutomationRule` | Grants permission to delete automation rule | Write | AutomationRule\* | `aws:ResourceTag/${TagKey}` |
| `aco-automation:DeleteOrganizationEnrollmentConfiguration` | Grants permission to delete organization enrollment configurations | Write | not listed | not listed |
| `aco-automation:DisassociateAccounts` | Grants permission to disassociate member accounts from the management account | Write | not listed | not listed |
| `aco-automation:GetAutomationEvent` | Grants permission to get automation event details | Read | not listed | not listed |
| `aco-automation:GetAutomationRule` | Grants permission to get automation rule | Read | AutomationRule\* | `aws:ResourceTag/${TagKey}` |
| `aco-automation:GetEnrollmentConfiguration` | Grants permission to get enrollment configuration | Read | not listed | not listed |
| `aco-automation:ListAccounts` | Grants permission to list the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled the Automation feature | List | not listed | not listed |
| `aco-automation:ListAutomationEventSteps` | Grants permission to list automation event steps | List | not listed | not listed |
| `aco-automation:ListAutomationEventSummaries` | Grants permission to list automation event summaries | List | not listed | not listed |
| `aco-automation:ListAutomationEvents` | Grants permission to list automation events | List | not listed | not listed |
| `aco-automation:ListAutomationRulePreview` | Grants permission to list automation rule preview results | List | not listed | not listed |
| `aco-automation:ListAutomationRulePreviewSummaries` | Grants permission to list automation rule preview summaries | List | not listed | not listed |
| `aco-automation:ListAutomationRules` | Grants permission to list automation rules | List | not listed | not listed |
| `aco-automation:ListOrganizationEnrollmentConfigurations` | Grants permission to list organization enrollment configurations | List | not listed | not listed |
| `aco-automation:ListOrganizationalUnits` | Grants permission to list organizational units and their effective organization rule modes | List | not listed | not listed |
| `aco-automation:ListRecommendedActionSummaries` | Grants permission to list recommended action summaries | List | not listed | not listed |
| `aco-automation:ListRecommendedActions` | Grants permission to list recommended actions | List | not listed | not listed |
| `aco-automation:ListTagsForResource` | Grants permission to list tags for automation rule | List | AutomationRule\* | `aws:ResourceTag/${TagKey}` |
| `aco-automation:PutOrganizationEnrollmentConfiguration` | Grants permission to create or update an organization enrollment configurations | Write | not listed | not listed |
| `aco-automation:RollbackAutomationEvent` | Grants permission to initiate a rollback for an automation event | Write | not listed | not listed |
| `aco-automation:StartAutomationEvent` | Grants permission to initiate an on-demand automation for a recommended action | Write | not listed | not listed |
| `aco-automation:TagResource` | Grants permission to add tags to automation rule | Tagging, Write | AutomationRule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aco-automation:UntagResource` | Grants permission to remove tags from automation rule | Tagging, Write | AutomationRule\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aco-automation:UpdateAutomationRule` | Grants permission to update automation rule | Write | AutomationRule\* | `aws:ResourceTag/${TagKey}` |
| `aco-automation:UpdateEnrollmentConfiguration` | Grants permission to update enrollment configuration for the Compute Optimizer automation feature | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `AutomationRule` | `arn:${Partition}:compute-optimizer::${Account}:automation-rule/${RuleId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateAccounts` | not listed | `aco-automation:AssociateAccounts` |
| `CreateAutomationRule` | not listed | `aco-automation:CreateAutomationRule`, `aco-automation:TagResource` |
| `DeleteAutomationRule` | not listed | `aco-automation:DeleteAutomationRule` |
| `DeleteOrganizationEnrollmentConfiguration` | not listed | `aco-automation:DeleteOrganizationEnrollmentConfiguration` |
| `DisassociateAccounts` | not listed | `aco-automation:DisassociateAccounts` |
| `GetAutomationEvent` | not listed | `aco-automation:GetAutomationEvent` |
| `GetAutomationRule` | not listed | `aco-automation:GetAutomationRule` |
| `GetEnrollmentConfiguration` | not listed | `aco-automation:GetEnrollmentConfiguration` |
| `ListAccounts` | not listed | `aco-automation:ListAccounts` |
| `ListAutomationEventSteps` | not listed | `aco-automation:ListAutomationEventSteps` |
| `ListAutomationEventSummaries` | not listed | `aco-automation:ListAutomationEventSummaries` |
| `ListAutomationEvents` | not listed | `aco-automation:ListAutomationEvents` |
| `ListAutomationRulePreview` | not listed | `aco-automation:ListAutomationRulePreview`, `ec2:DescribeVolumes` |
| `ListAutomationRulePreviewSummaries` | not listed | `aco-automation:ListAutomationRulePreviewSummaries` |
| `ListAutomationRules` | not listed | `aco-automation:ListAutomationRules` |
| `ListOrganizationEnrollmentConfigurations` | not listed | `aco-automation:ListOrganizationEnrollmentConfigurations` |
| `ListOrganizationalUnits` | not listed | `aco-automation:ListOrganizationalUnits` |
| `ListRecommendedActionSummaries` | not listed | `aco-automation:ListRecommendedActionSummaries` |
| `ListRecommendedActions` | not listed | `aco-automation:ListRecommendedActions`, `ec2:DescribeVolumes` |
| `ListTagsForResource` | not listed | `aco-automation:ListTagsForResource` |
| `PutOrganizationEnrollmentConfiguration` | not listed | `aco-automation:PutOrganizationEnrollmentConfiguration` |
| `RollbackAutomationEvent` | not listed | `aco-automation:RollbackAutomationEvent` |
| `StartAutomationEvent` | not listed | `aco-automation:StartAutomationEvent` |
| `TagResource` | not listed | `aco-automation:TagResource` |
| `UntagResource` | not listed | `aco-automation:UntagResource` |
| `UpdateAutomationRule` | not listed | `aco-automation:UpdateAutomationRule` |
| `UpdateEnrollmentConfiguration` | not listed | `aco-automation:UpdateEnrollmentConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer-automation.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
