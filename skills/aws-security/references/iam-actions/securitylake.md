---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securitylake.html
---

# Amazon Security Lake IAM actions, resources and condition keys (`securitylake`)

## Signature / Usage

Use `securitylake:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `securitylake` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/security-lake/latest/userguide/security_iam_id-based-policy-examples.html (lines 106-118 of its Markdown twin https://docs.aws.amazon.com/security-lake/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "securitylake:RegisterDataLakeDelegatedAdministrator",
                "securitylake:DeregisterDataLakeDelegatedAdministrator"
            ],
            "Resource": "arn:aws:securitylake:*:*:*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `securitylake:CreateAwsLogSource` | Grants permission to enable any source type in any region for accounts that are either part of a trusted organization or standalone account | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:CreateCustomLogSource` | Grants permission to add a custom source | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:CreateDataLake` | Grants permission to create a new security data lake | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `securitylake:CreateDataLakeExceptionSubscription` | Grants permission to get instant notifications about exceptions. Subscribes to the SNS topics for exception notifications | Write | not listed | not listed |
| `securitylake:CreateDataLakeOrganizationConfiguration` | Grants permission to automatically enable Amazon Security Lake for new member accounts in your organization | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:CreateSubscriber` | Grants permission to create a subscriber | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `securitylake:CreateSubscriberNotification` | Grants permission to create a webhook invocation to notify a client when there is new data in the data lake | Write | subscriber\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:DeleteAwsLogSource` | Grants permission to disable any source type in any region for accounts that are part of a trusted organization or standalone accounts | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:DeleteCustomLogSource` | Grants permission to remove a custom source | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:DeleteDataLake` | Grants permission to delete security data lake | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:DeleteDataLakeExceptionSubscription` | Grants permission to unsubscribe from SNS topics for exception notifications. Removes exception notifications for the SNS topic | Write | not listed | not listed |
| `securitylake:DeleteDataLakeOrganizationConfiguration` | Grants permission to remove the automatic enablement of Amazon Security Lake access for new organization accounts | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:DeleteSubscriber` | Grants permission to delete the specified subscriber | Write | subscriber\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:DeleteSubscriberNotification` | Grants permission to remove a webhook invocation to notify a client when there is new data in the data lake | Write | subscriber\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:DeregisterDataLakeDelegatedAdministrator` | Grants permission to remove the Delegated Administrator account and disable Amazon Security Lake as a service for this organization | Write | not listed | not listed |
| `securitylake:GetDataLakeExceptionSubscription` | Grants permission to query the protocol and endpoint that were provided when subscribing to SNS topics for exception notifications | Read | not listed | not listed |
| `securitylake:GetDataLakeOrganizationConfiguration` | Grants permission to get an organization's configuration setting for automatically enabling Amazon Security Lake access for new organization accounts | Read | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:GetDataLakeSources` | Grants permission to get a static snapshot of the security data lake in the current region. The snapshot includes enabled accounts and log sources | Read | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:GetSubscriber` | Grants permission to get information about subscriber that is already created | Read | subscriber\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:ListDataLakeExceptions` | Grants permission to get the list of all non-retryable failures | List | not listed | not listed |
| `securitylake:ListDataLakes` | Grants permission to list information about the security data lakes | List | not listed | not listed |
| `securitylake:ListLogSources` | Grants permission to view the enabled accounts. You can view the enabled sources in the enabled regions | List | not listed | not listed |
| `securitylake:ListSubscribers` | Grants permission to list all subscribers | List | not listed | not listed |
| `securitylake:ListTagsForResource` | Grants permission to list all tags for the resource | List | data-lake, subscriber | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:RegisterDataLakeDelegatedAdministrator` | Grants permission to designate an account as the Amazon Security Lake administrator account for the organization | Write | not listed | not listed |
| `securitylake:TagResource` | Grants permission to add tags to the resource | Tagging, Write | data-lake, subscriber | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `securitylake:UntagResource` | Grants permission to remove tags from the resource | Tagging, Write | data-lake, subscriber | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `securitylake:UpdateDataLake` | Grants permission to update a security data lake | Write | data-lake\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:UpdateDataLakeExceptionSubscription` | Grants permission to update subscriptions to the SNS topics for exception notifications | Write | not listed | not listed |
| `securitylake:UpdateSubscriber` | Grants permission to update subscriber | Write | subscriber\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `securitylake:UpdateSubscriberNotification` | Grants permission to update a webhook invocation to notify a client when there is new data in the data lake | Write | subscriber\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `data-lake` | `arn:${Partition}:securitylake:${Region}:${Account}:data-lake/default` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `subscriber` | `arn:${Partition}:securitylake:${Region}:${Account}:subscriber/${SubscriberId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAwsLogSource` | not listed | `securitylake:CreateAwsLogSource` |
| `CreateCustomLogSource` | not listed | `securitylake:CreateCustomLogSource`, `iam:PassRole` |
| `CreateDataLake` | not listed | `securitylake:CreateDataLake`, `securitylake:TagResource`, `iam:PassRole` |
| `CreateDataLakeExceptionSubscription` | not listed | `securitylake:CreateDataLakeExceptionSubscription` |
| `CreateDataLakeOrganizationConfiguration` | not listed | `securitylake:CreateDataLakeOrganizationConfiguration` |
| `CreateSubscriber` | not listed | `securitylake:CreateSubscriber`, `securitylake:TagResource` |
| `CreateSubscriberNotification` | not listed | `securitylake:CreateSubscriberNotification`, `iam:PassRole` |
| `DeleteAwsLogSource` | not listed | `securitylake:DeleteAwsLogSource` |
| `DeleteCustomLogSource` | not listed | `securitylake:DeleteCustomLogSource` |
| `DeleteDataLake` | not listed | `securitylake:DeleteDataLake` |
| `DeleteDataLakeExceptionSubscription` | not listed | `securitylake:DeleteDataLakeExceptionSubscription` |
| `DeleteDataLakeOrganizationConfiguration` | not listed | `securitylake:DeleteDataLakeOrganizationConfiguration` |
| `DeleteSubscriber` | not listed | `securitylake:DeleteSubscriber` |
| `DeleteSubscriberNotification` | not listed | `securitylake:DeleteSubscriberNotification` |
| `DeregisterDataLakeDelegatedAdministrator` | not listed | `securitylake:DeregisterDataLakeDelegatedAdministrator` |
| `GetDataLakeExceptionSubscription` | not listed | `securitylake:GetDataLakeExceptionSubscription` |
| `GetDataLakeOrganizationConfiguration` | not listed | `securitylake:GetDataLakeOrganizationConfiguration` |
| `GetDataLakeSources` | not listed | `securitylake:GetDataLakeSources` |
| `GetSubscriber` | not listed | `securitylake:GetSubscriber` |
| `ListDataLakeExceptions` | not listed | `securitylake:ListDataLakeExceptions` |
| `ListDataLakes` | not listed | `securitylake:ListDataLakes` |
| `ListLogSources` | not listed | `securitylake:ListLogSources` |
| `ListSubscribers` | not listed | `securitylake:ListSubscribers` |
| `ListTagsForResource` | not listed | `securitylake:ListTagsForResource` |
| `RegisterDataLakeDelegatedAdministrator` | not listed | `securitylake:RegisterDataLakeDelegatedAdministrator` |
| `TagResource` | not listed | `securitylake:TagResource` |
| `UntagResource` | not listed | `securitylake:UntagResource` |
| `UpdateDataLake` | not listed | `securitylake:UpdateDataLake`, `iam:PassRole` |
| `UpdateDataLakeExceptionSubscription` | not listed | `securitylake:UpdateDataLakeExceptionSubscription` |
| `UpdateSubscriber` | not listed | `securitylake:UpdateSubscriber` |
| `UpdateSubscriberNotification` | not listed | `securitylake:UpdateSubscriberNotification`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securitylake.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/security-lake/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/security-lake/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
