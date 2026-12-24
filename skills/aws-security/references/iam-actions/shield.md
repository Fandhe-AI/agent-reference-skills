---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html
---

# AWS Shield IAM actions, resources and condition keys (`shield`)

## Signature / Usage

Use `shield:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `shield` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/waf/latest/developerguide/ddos-flow-logs.html (lines 87-99 of its Markdown twin https://docs.aws.amazon.com/waf/latest/developerguide/ddos-flow-logs.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ServiceLevelAccessForLogDelivery",
            "Effect": "Allow",
            "Action": [
                "shield:AllowVendedLogDeliveryForResource"
            ],
            "Resource": "arn:aws:shield::accountID:protection/*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `shield:AssociateDRTLogBucket` | Grants permission to authorize the DDoS Response team to access the specified Amazon S3 bucket containing your flow logs | Write | not listed | not listed |
| `shield:AssociateDRTRole` | Grants permission to authorize the DDoS Response team using the specified role, to access your AWS account to assist with DDoS attack mitigation during potential attacks | Write | not listed | not listed |
| `shield:AssociateHealthCheck` | Grants permission to add health-based detection to the Shield Advanced protection for a resource | Write | protection\* | `aws:ResourceTag/${TagKey}` |
| `shield:AssociateProactiveEngagementDetails` | Grants permission to initialize proactive engagement and set the list of contacts for the DDoS Response Team (DRT) to use | Write | not listed | not listed |
| `shield:CreateProtection` | Grants permission to activate DDoS protection service for a given resource ARN | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `shield:CreateProtectionGroup` | Grants permission to create a grouping of protected resources so they can be handled as a collective | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `shield:CreateSubscription` | Grants permission to activate subscription | Write | not listed | not listed |
| `shield:DeleteProtection` | Grants permission to delete an existing protection | Write | protection\* | `aws:ResourceTag/${TagKey}` |
| `shield:DeleteProtectionGroup` | Grants permission to remove the specified protection group | Write | protection-group\* | `aws:ResourceTag/${TagKey}` |
| `shield:DeleteSubscription` | Grants permission to deactivate subscription | Write | not listed | not listed |
| `shield:DescribeAttack` | Grants permission to get attack details. For getting attack details protected by AWS WAF anti-DDoS managed rule group, this action additionally calls wafv2:DescribeTopContributorsByEvent to retrieve application layer attack contributors, which requires to have wafv2:DescribeTopContributorsByEvent permission in IAM policy | Read | attack\* | not listed |
| `shield:DescribeAttackStatistics` | Grants permission to describe information about the number and type of attacks AWS Shield has detected in the last year | Read | not listed | not listed |
| `shield:DescribeDRTAccess` | Grants permission to describe the current role and list of Amazon S3 log buckets used by the DDoS Response team to access your AWS account while assisting with attack mitigation | Read | not listed | not listed |
| `shield:DescribeEmergencyContactSettings` | Grants permission to list the email addresses that the DRT can use to contact you during a suspected attack | Read | not listed | not listed |
| `shield:DescribeProtection` | Grants permission to get protection details | Read | protection\* | `aws:ResourceTag/${TagKey}` |
| `shield:DescribeProtectionGroup` | Grants permission to describe the specification for the specified protection group | Read | protection-group\* | `aws:ResourceTag/${TagKey}` |
| `shield:DescribeSubscription` | Grants permission to get subscription details, such as start time | Read | not listed | not listed |
| `shield:DisableApplicationLayerAutomaticResponse` | Grants permission to disable application layer automatic response for Shield Advanced protection for a resource | Write | not listed | not listed |
| `shield:DisableProactiveEngagement` | Grants permission to remove authorization from the DDoS Response Team (DRT) to notify contacts about escalations | Write | not listed | not listed |
| `shield:DisassociateDRTLogBucket` | Grants permission to remove the DDoS Response team's access to the specified Amazon S3 bucket containing your flow logs | Write | not listed | not listed |
| `shield:DisassociateDRTRole` | Grants permission to remove the DDoS Response team's access to your AWS account | Write | not listed | not listed |
| `shield:DisassociateHealthCheck` | Grants permission to remove health-based detection from the Shield Advanced protection for a resource | Write | protection\* | `aws:ResourceTag/${TagKey}` |
| `shield:EnableApplicationLayerAutomaticResponse` | Grants permission to enable application layer automatic response for Shield Advanced protection for a resource | Write | not listed | not listed |
| `shield:EnableProactiveEngagement` | Grants permission to authorize the DDoS Response Team (DRT) to use email and phone to notify contacts about escalations | Write | not listed | not listed |
| `shield:GetSubscriptionState` | Grants permission to get subscription state | Read | not listed | not listed |
| `shield:ListAttacks` | Grants permission to list all existing attacks | List | not listed | not listed |
| `shield:ListProtectionGroups` | Grants permission to retrieve the protection groups for the account | List | not listed | not listed |
| `shield:ListProtections` | Grants permission to list all existing protections | List | not listed | not listed |
| `shield:ListResourcesInProtectionGroup` | Grants permission to retrieve the resources that are included in the protection group | List | protection-group\* | `aws:ResourceTag/${TagKey}` |
| `shield:ListTagsForResource` | Grants permission to get information about AWS tags for a specified Amazon Resource Name (ARN) in AWS Shield | Read | protection, protection-group | `aws:ResourceTag/${TagKey}` |
| `shield:TagResource` | Grants permission to add or updates tags for a resource in AWS Shield | Tagging, Write | protection, protection-group | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `shield:UntagResource` | Grants permission to remove tags from a resource in AWS Shield | Tagging, Write | protection, protection-group | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `shield:UpdateApplicationLayerAutomaticResponse` | Grants permission to update application layer automatic response for Shield Advanced protection for a resource | Write | not listed | not listed |
| `shield:UpdateEmergencyContactSettings` | Grants permission to update the details of the list of email addresses that the DRT can use to contact you during a suspected attack | Write | not listed | not listed |
| `shield:UpdateProtectionGroup` | Grants permission to update an existing protection group | Write | protection-group\* | `aws:ResourceTag/${TagKey}` |
| `shield:UpdateSubscription` | Grants permission to update the details of an existing subscription | Write | not listed | not listed |
| `shield:AllowVendedLogDeliveryForResource` | Grants permission to allow vended log delivery for a protection | Write | protection\* | `aws:ResourceTag/${TagKey}` |
| `shield:DescribeAttackContributors` | Grants permission to get detailed information about the contributors to a specific DDoS attack | Read | attack\*, protection-group | `aws:ResourceTag/${TagKey}` |
| `shield:GetGlobalThreatData` | Grants permission to retrieve global threat intelligence data and trends from AWS Shield's threat monitoring systems | Read | not listed | not listed |
| `shield:ListMitigations` | Grants permission to retrieve a list of mitigation actions that have been applied during DDoS attacks | List | attack\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `attack` | `arn:${Partition}:shield::${Account}:attack/${Id}` | not listed |
| `protection` | `arn:${Partition}:shield::${Account}:protection/${Id}` | `aws:ResourceTag/${TagKey}` |
| `protection-group` | `arn:${Partition}:shield::${Account}:protection-group/${Id}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateDRTLogBucket` | not listed | `shield:AssociateDRTLogBucket` |
| `AssociateDRTRole` | not listed | `shield:AssociateDRTRole`, `iam:PassRole` |
| `AssociateHealthCheck` | not listed | `shield:AssociateHealthCheck` |
| `AssociateProactiveEngagementDetails` | not listed | `shield:AssociateProactiveEngagementDetails` |
| `CreateProtection` | not listed | `shield:CreateProtection`, `shield:TagResource` |
| `CreateProtectionGroup` | not listed | `shield:CreateProtectionGroup`, `shield:TagResource` |
| `CreateSubscription` | not listed | `shield:CreateSubscription` |
| `DeleteProtection` | not listed | `shield:DeleteProtection` |
| `DeleteProtectionGroup` | not listed | `shield:DeleteProtectionGroup` |
| `DeleteSubscription` | not listed | `shield:DeleteSubscription` |
| `DescribeAttack` | not listed | `shield:DescribeAttack`, `shield:DescribeProtectionGroup` |
| `DescribeAttackStatistics` | not listed | `shield:DescribeAttackStatistics` |
| `DescribeDRTAccess` | not listed | `shield:DescribeDRTAccess` |
| `DescribeEmergencyContactSettings` | not listed | `shield:DescribeEmergencyContactSettings` |
| `DescribeProtection` | not listed | `shield:DescribeProtection` |
| `DescribeProtectionGroup` | not listed | `shield:DescribeProtectionGroup` |
| `DescribeSubscription` | not listed | `shield:DescribeSubscription` |
| `DisableApplicationLayerAutomaticResponse` | not listed | `shield:DisableApplicationLayerAutomaticResponse` |
| `DisableProactiveEngagement` | not listed | `shield:DisableProactiveEngagement` |
| `DisassociateDRTLogBucket` | not listed | `shield:DisassociateDRTLogBucket` |
| `DisassociateDRTRole` | not listed | `shield:DisassociateDRTRole` |
| `DisassociateHealthCheck` | not listed | `shield:DisassociateHealthCheck` |
| `EnableApplicationLayerAutomaticResponse` | not listed | `shield:EnableApplicationLayerAutomaticResponse` |
| `EnableProactiveEngagement` | not listed | `shield:EnableProactiveEngagement` |
| `GetSubscriptionState` | not listed | `shield:GetSubscriptionState` |
| `ListAttacks` | not listed | `shield:ListAttacks` |
| `ListProtectionGroups` | not listed | `shield:ListProtectionGroups` |
| `ListProtections` | not listed | `shield:ListProtections` |
| `ListResourcesInProtectionGroup` | not listed | `shield:ListResourcesInProtectionGroup` |
| `ListTagsForResource` | not listed | `shield:ListTagsForResource` |
| `TagResource` | not listed | `shield:TagResource` |
| `UntagResource` | not listed | `shield:UntagResource` |
| `UpdateApplicationLayerAutomaticResponse` | not listed | `shield:UpdateApplicationLayerAutomaticResponse` |
| `UpdateEmergencyContactSettings` | not listed | `shield:UpdateEmergencyContactSettings` |
| `UpdateProtectionGroup` | not listed | `shield:UpdateProtectionGroup` |
| `UpdateSubscription` | not listed | `shield:UpdateSubscription` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_shield.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/waf/latest/developerguide/ddos-flow-logs.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/waf/latest/developerguide/ddos-flow-logs.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 87-99 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{accountID}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
