---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codestar-notifications.html
---

# AWS CodeStar Notifications IAM actions, resources and condition keys (`codestar-notifications`)

## Signature / Usage

Use `codestar-notifications:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codestar-notifications` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-notifications.html (lines 241-257 of its Markdown twin https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-notifications.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Id": "CodeNotificationforReadOnly",
    "Statement": [
        {
            "Sid": "ReadsAccess",
            "Effect": "Allow",
            "Action": [
                "codestar-notifications:DescribeNotificationRule",
                "codestar-notifications:ListNotificationRules",
                "codestar-notifications:ListTargets",
                "codestar-notifications:ListEventTypes"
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
| `codestar-notifications:CreateNotificationRule` | Grants permission to create a notification rule for a resource | Write | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codestar-notifications:NotificationsForResource` |
| `codestar-notifications:DeleteNotificationRule` | Grants permission to delete a notification rule for a resource | Write | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codestar-notifications:NotificationsForResource` |
| `codestar-notifications:DeleteTarget` | Grants permission to delete a target for a notification rule | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codestar-notifications:DescribeNotificationRule` | Grants permission to get information about a notification rule | Read | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codestar-notifications:NotificationsForResource` |
| `codestar-notifications:ListEventTypes` | Grants permission to list notifications event types | List | not listed | not listed |
| `codestar-notifications:ListNotificationRules` | Grants permission to list notification rules in an AWS account | List | not listed | not listed |
| `codestar-notifications:ListTagsForResource` | Grants permission to list the tags attached to a notification rule resource ARN | List | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codestar-notifications:ListTargets` | Grants permission to list the notification rule targets for an AWS account | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codestar-notifications:Subscribe` | Grants permission to create an association between a notification rule and an Amazon SNS topic | Write | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codestar-notifications:NotificationsForResource` |
| `codestar-notifications:TagResource` | Grants permission to attach resource tags to a notification rule resource ARN | Tagging, Write | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codestar-notifications:Unsubscribe` | Grants permission to remove an association between a notification rule and an Amazon SNS topic | Write | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codestar-notifications:NotificationsForResource` |
| `codestar-notifications:UntagResource` | Grants permission to disassociate resource tags from a notification rule resource ARN | Tagging, Write | notificationrule\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codestar-notifications:UpdateNotificationRule` | Grants permission to change a notification rule for a resource | Write | notificationrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codestar-notifications:NotificationsForResource` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `notificationrule` | `arn:${Partition}:codestar-notifications:${Region}:${Account}:notificationrule/${NotificationRuleId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |
| `codestar-notifications:NotificationsForResource` | Filters access based on the ARN of the resource for which notifications are configured | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateNotificationRule` | not listed | `codestar-notifications:CreateNotificationRule`, `codestar-notifications:TagResource` |
| `DeleteNotificationRule` | not listed | `codestar-notifications:DeleteNotificationRule` |
| `DeleteTarget` | not listed | `codestar-notifications:DeleteTarget` |
| `DescribeNotificationRule` | not listed | `codestar-notifications:DescribeNotificationRule` |
| `ListEventTypes` | not listed | `codestar-notifications:ListEventTypes` |
| `ListNotificationRules` | not listed | `codestar-notifications:ListNotificationRules` |
| `ListTagsForResource` | not listed | `codestar-notifications:ListTagsForResource` |
| `ListTargets` | not listed | `codestar-notifications:ListTargets` |
| `Subscribe` | not listed | `codestar-notifications:Subscribe` |
| `TagResource` | not listed | `codestar-notifications:TagResource` |
| `Unsubscribe` | not listed | `codestar-notifications:Unsubscribe` |
| `UntagResource` | not listed | `codestar-notifications:UntagResource` |
| `UpdateNotificationRule` | not listed | `codestar-notifications:UpdateNotificationRule` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codestar-notifications.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-notifications.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-notifications.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
