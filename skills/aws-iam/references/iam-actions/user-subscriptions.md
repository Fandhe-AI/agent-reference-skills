---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_user-subscriptions.html
---

# AWS User Subscriptions IAM actions, resources and condition keys (`user-subscriptions`)

## Signature / Usage

Use `user-subscriptions:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `user-subscriptions` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/setting-up.html (lines 164-199 of its Markdown twin https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/setting-up.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "QBusinessSubscriptionPermissions",
            "Effect": "Allow",
            "Action": [
                "qbusiness:UpdateSubscription",
                "qbusiness:CreateSubscription",
                "qbusiness:CancelSubscription",
                "qbusiness:ListSubscriptions"
            ],
            "Resource": [
                "arn:aws:qbusiness:us-east-1:111122223333:application/application-id",
                "arn:aws:qbusiness:us-east-1:111122223333:application/application-id/subscription/subscription-id"
            ]
        },
        {
            "Sid": "QBusinessServicePermissions",
            "Effect": "Allow",
            "Action": [
                "user-subscriptions:UpdateClaim",
                "user-subscriptions:CreateClaim",
                "organizations:DescribeOrganization",
                "iam:CreateServiceLinkedRole",
                "sso-directory:DescribeGroup",
                "sso-directory:DescribeUser",
                "sso:DescribeApplication",
                "sso:DescribeInstance"
            ],
            "Resource": [
                "*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `user-subscriptions:CancelPurchaseSession` | Grants permission to cancel a User subscription purchase session | Write | not listed | not listed |
| `user-subscriptions:ConfirmPurchaseSession` | Grants permission to confirm a User subscription purchase session | Write | not listed | not listed |
| `user-subscriptions:CreateClaim` | Grants permission to create a User subscription Claim | Write | not listed | `user-subscriptions:CreateForSelf` |
| `user-subscriptions:CreateClaimAddOn` | Grants permission to create a User subscription Claim add-on | Write | not listed | not listed |
| `user-subscriptions:CreatePurchaseSession` | Grants permission to create a User subscription purchase session | Write | not listed | not listed |
| `user-subscriptions:CreateUpdatePlanPreview` | Grants permission to create a preview of a User subscription plan update | Write | not listed | not listed |
| `user-subscriptions:DeleteAutoTopUpRule` | Grants permission to delete a User subscription auto-top-up rule | Write | not listed | not listed |
| `user-subscriptions:DeleteClaim` | Grants permission to delete a User subscription Claim | Write | not listed | not listed |
| `user-subscriptions:GetAutoTopUpRule` | Grants permission to get a User subscription auto-top-up rule | Read | not listed | not listed |
| `user-subscriptions:GetCurrentPlanDetails` | Grants permission to get the current plan details for a User subscription | Read | not listed | not listed |
| `user-subscriptions:GetEffectiveUsageLimit` | Grants permission to get a User subscription effective usage limit | Read | not listed | not listed |
| `user-subscriptions:GetOverageConfig` | Grants permission to get a User subscription overage configuration | Read | not listed | not listed |
| `user-subscriptions:GetPurchaseSession` | Grants permission to get a User subscription purchase session | Read | not listed | not listed |
| `user-subscriptions:GetUsageLimitHistory` | Grants permission to get User subscription usage limit history | Read | not listed | not listed |
| `user-subscriptions:ListApplicationClaims` | Grants permission to list all User subscription Claims for Application | List | not listed | not listed |
| `user-subscriptions:ListClaimAddOns` | Grants permission to list all User subscription Claim add-ons | List | not listed | not listed |
| `user-subscriptions:ListClaims` | Grants permission to list all User subscription Claims | List | not listed | not listed |
| `user-subscriptions:ListEntitlements` | Grants permission to list all User subscription entitlements | List | not listed | not listed |
| `user-subscriptions:ListSeatAssignments` | Grants permission to list User subscription seat assignments | List | not listed | not listed |
| `user-subscriptions:ListUsageLimits` | Grants permission to list all User subscription usage limits | List | not listed | not listed |
| `user-subscriptions:ListUsagesAndLimits` | Grants permission to list User subscription usages and limits | List | not listed | not listed |
| `user-subscriptions:ListUserSubscriptions` | Grants permission to list all User subscriptions | List | not listed | not listed |
| `user-subscriptions:SetAutoTopUpRule` | Grants permission to set a User subscription auto-top-up rule | Write | not listed | not listed |
| `user-subscriptions:SetOverageConfig` | Grants permission to set a User subscription overage configuration | Write | not listed | not listed |
| `user-subscriptions:SetUsageLimit` | Grants permission to set a User subscription usage limit | Write | not listed | not listed |
| `user-subscriptions:UpdateClaim` | Grants permission to update a User subscription Claim | Write | not listed | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `user-subscriptions:CreateForSelf` | Filters access by only allowing creation of User subscription Claims for the caller | Bool |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_user-subscriptions.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/setting-up.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/setting-up.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 164-199 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{application-id}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
