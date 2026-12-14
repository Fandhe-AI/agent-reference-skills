---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html
---

# Amazon SNS IAM actions, resources and condition keys (`sns`)

## Signature / Usage

Use `sns:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sns` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/sns/latest/dg/sns-using-identity-based-policies.html (lines 110-116 of its Markdown twin https://docs.aws.amazon.com/sns/latest/dg/sns-using-identity-based-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Statement": [{
    "Effect": "Allow",
    "Action": ["sns:CreateTopic", "sns:ListTopics", "sns:SetTopicAttributes", "sns:DeleteTopic"],
    "Resource": "*"
  }]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sns:AddPermission` | Grants permission to add a statement to a topic's access control policy, granting access for the specified AWS accounts to the specified actions | Permissions management, Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:CheckIfPhoneNumberIsOptedOut` | Grants permission to accept a phone number and indicate whether the phone holder has opted out of receiving SMS messages from your account | Read | not listed | not listed |
| `sns:ConfirmSubscription` | Grants permission to verify an endpoint owner's intent to receive messages by validating the token sent to the endpoint by an earlier Subscribe action | Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:CreatePlatformApplication` | Grants permission to create a platform application object for one of the supported push notification services, such as APNS and GCM, to which devices and mobile apps may register | Write | not listed | not listed |
| `sns:CreatePlatformEndpoint` | Grants permission to create an endpoint for a device and mobile app on one of the supported push notification services, such as GCM and APNS | Write | not listed | not listed |
| `sns:CreateSMSSandboxPhoneNumber` | Grants permission to add a destination phone number and send a one-time password (OTP) to that phone number for an AWS account | Write | not listed | not listed |
| `sns:CreateTopic` | Grants permission to create a topic to which notifications can be published | Write | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sns:DeleteEndpoint` | Grants permission to delete the endpoint for a device and mobile app from Amazon SNS | Write | not listed | not listed |
| `sns:DeletePlatformApplication` | Grants permission to delete a platform application object for one of the supported push notification services, such as APNS and GCM | Write | not listed | not listed |
| `sns:DeleteSMSSandboxPhoneNumber` | Grants permission to delete an AWS account's verified or pending phone number | Write | not listed | not listed |
| `sns:DeleteTopic` | Grants permission to delete a topic and all its subscriptions | Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:GetDataProtectionPolicy` | Grants permission to return the data protection policy of the topic | Read | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:GetEndpointAttributes` | Grants permission to retrieve the endpoint attributes for a device on one of the supported push notification services, such as GCM and APNS | Read | not listed | not listed |
| `sns:GetPlatformApplicationAttributes` | Grants permission to retrieve the attributes of the platform application object for the supported push notification services, such as APNS and GCM | Read | not listed | not listed |
| `sns:GetSMSAttributes` | Grants permission to return the settings for sending SMS messages from your account | Read | not listed | not listed |
| `sns:GetSMSSandboxAccountStatus` | Grants permission to retrieve the sandbox status for the calling account in the target region | Read | not listed | not listed |
| `sns:GetSubscriptionAttributes` | Grants permission to return all of the properties of a subscription | Read | topic | `aws:ResourceTag/${TagKey}` |
| `sns:GetTopicAttributes` | Grants permission to return all of the properties of a topic | Read | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:ListEndpointsByPlatformApplication` | Grants permission to list the endpoints and endpoint attributes for devices in a supported push notification service, such as GCM and APNS | List | not listed | not listed |
| `sns:ListOriginationNumbers` | Grants permission to list all origination numbers, and their metadata | List | not listed | not listed |
| `sns:ListPhoneNumbersOptedOut` | Grants permission to return a list of phone numbers that are opted out, meaning you cannot send SMS messages to them | Read | not listed | not listed |
| `sns:ListPlatformApplications` | Grants permission to list the platform application objects for the supported push notification services, such as APNS and GCM | List | not listed | not listed |
| `sns:ListSMSSandboxPhoneNumbers` | Grants permission to list the calling account's current pending and verified destination phone numbers | List | not listed | not listed |
| `sns:ListSubscriptions` | Grants permission to return a list of the requester's subscriptions | List | not listed | not listed |
| `sns:ListSubscriptionsByTopic` | Grants permission to return a list of the subscriptions to a specific topic | List | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:ListTagsForResource` | Grants permission to list all tags added to the specified Amazon SNS topic | Read | topic | `aws:ResourceTag/${TagKey}` |
| `sns:ListTopics` | Grants permission to return a list of the requester's topics | List | not listed | not listed |
| `sns:OptInPhoneNumber` | Grants permission to opt in a phone number that is currently opted out, which enables you to resume sending SMS messages to the number | Write | not listed | not listed |
| `sns:Publish` | Grants permission to send a message to all of a topic's subscribed endpoints | Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:PutDataProtectionPolicy` | Grants permission to allow a topic owner to set the data protection policy | Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:RemovePermission` | Grants permission to remove a statement from a topic's access control policy | Permissions management, Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:SetEndpointAttributes` | Grants permission to set the attributes for an endpoint for a device on one of the supported push notification services, such as GCM and APNS | Write | not listed | not listed |
| `sns:SetPlatformApplicationAttributes` | Grants permission to set the attributes of the platform application object for the supported push notification services, such as APNS and GCM | Write | not listed | not listed |
| `sns:SetSMSAttributes` | Grants permission to set the default settings for sending SMS messages and receiving daily SMS usage reports | Write | not listed | not listed |
| `sns:SetSubscriptionAttributes` | Grants permission to allow a subscription owner to set an attribute of the topic to a new value | Write | topic | `aws:ResourceTag/${TagKey}` |
| `sns:SetTopicAttributes` | Grants permission to allow a topic owner to set an attribute of the topic to a new value | Permissions management, Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `sns:Subscribe` | Grants permission to prepare to subscribe an endpoint by sending the endpoint a confirmation message | Write | topic\* | `aws:ResourceTag/${TagKey}`, `sns:Endpoint`, `sns:Protocol` |
| `sns:TagResource` | Grants permission to add tags to the specified Amazon SNS topic | Tagging, Write | topic | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sns:Unsubscribe` | Grants permission to delete a subscription | Write | topic | `aws:ResourceTag/${TagKey}` |
| `sns:UntagResource` | Grants permission to remove tags from the specified Amazon SNS topic | Tagging, Write | topic | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sns:VerifySMSSandboxPhoneNumber` | Grants permission to verify a destination phone number with a one-time password (OTP) for an AWS account | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `topic` | `arn:${Partition}:sns:${Region}:${Account}:${TopicName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tags from request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tags associated with the resource | String |
| `aws:TagKeys` | Filters access by tag keys from request | ArrayOfString |
| `sns:Endpoint` | Filters access by the URL, email address, or ARN from a Subscribe request or a previously confirmed subscription | String |
| `sns:Protocol` | Filters access by the protocol value from a Subscribe request or a previously confirmed subscription | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddPermission` | not listed | `sns:AddPermission` |
| `CheckIfPhoneNumberIsOptedOut` | not listed | `sns:CheckIfPhoneNumberIsOptedOut` |
| `ConfirmSubscription` | not listed | `sns:ConfirmSubscription` |
| `CreatePlatformApplication` | not listed | `sns:CreatePlatformApplication`, `iam:PassRole` |
| `CreatePlatformEndpoint` | not listed | `sns:CreatePlatformEndpoint` |
| `CreateSMSSandboxPhoneNumber` | not listed | `sns:CreateSMSSandboxPhoneNumber` |
| `CreateTopic` | not listed | `sns:CreateTopic`, `sns:PutDataProtectionPolicy`, `sns:TagResource`, `iam:PassRole` |
| `DeleteEndpoint` | not listed | `sns:DeleteEndpoint` |
| `DeletePlatformApplication` | not listed | `sns:DeletePlatformApplication` |
| `DeleteSMSSandboxPhoneNumber` | not listed | `sns:DeleteSMSSandboxPhoneNumber` |
| `DeleteTopic` | not listed | `sns:DeleteTopic` |
| `GetDataProtectionPolicy` | not listed | `sns:GetDataProtectionPolicy` |
| `GetEndpointAttributes` | not listed | `sns:GetEndpointAttributes` |
| `GetPlatformApplicationAttributes` | not listed | `sns:GetPlatformApplicationAttributes` |
| `GetSMSAttributes` | not listed | `sns:GetSMSAttributes` |
| `GetSMSSandboxAccountStatus` | not listed | `sns:GetSMSSandboxAccountStatus` |
| `GetSubscriptionAttributes` | not listed | `sns:GetSubscriptionAttributes` |
| `GetTopicAttributes` | not listed | `sns:GetTopicAttributes` |
| `ListEndpointsByPlatformApplication` | not listed | `sns:ListEndpointsByPlatformApplication` |
| `ListOriginationNumbers` | not listed | `sns:ListOriginationNumbers` |
| `ListPhoneNumbersOptedOut` | not listed | `sns:ListPhoneNumbersOptedOut` |
| `ListPlatformApplications` | not listed | `sns:ListPlatformApplications` |
| `ListSMSSandboxPhoneNumbers` | not listed | `sns:ListSMSSandboxPhoneNumbers` |
| `ListSubscriptions` | not listed | `sns:ListSubscriptions` |
| `ListSubscriptionsByTopic` | not listed | `sns:ListSubscriptionsByTopic` |
| `ListTagsForResource` | not listed | `sns:ListTagsForResource` |
| `ListTopics` | not listed | `sns:ListTopics` |
| `OptInPhoneNumber` | not listed | `sns:OptInPhoneNumber` |
| `Publish` | not listed | `sns:Publish` |
| `PublishBatch` | not listed | `sns:Publish` |
| `PutDataProtectionPolicy` | not listed | `sns:PutDataProtectionPolicy` |
| `RemovePermission` | not listed | `sns:RemovePermission` |
| `SetEndpointAttributes` | not listed | `sns:SetEndpointAttributes` |
| `SetPlatformApplicationAttributes` | not listed | `sns:SetPlatformApplicationAttributes`, `iam:PassRole` |
| `SetSMSAttributes` | not listed | `sns:SetSMSAttributes`, `iam:PassRole` |
| `SetSubscriptionAttributes` | not listed | `sns:SetSubscriptionAttributes`, `iam:PassRole` |
| `SetTopicAttributes` | not listed | `sns:SetTopicAttributes`, `iam:PassRole` |
| `Subscribe` | not listed | `sns:Subscribe`, `iam:PassRole` |
| `TagResource` | not listed | `sns:TagResource` |
| `Unsubscribe` | not listed | `sns:Unsubscribe` |
| `UntagResource` | not listed | `sns:UntagResource` |
| `VerifySMSSandboxPhoneNumber` | not listed | `sns:VerifySMSSandboxPhoneNumber` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sns/latest/dg/sns-using-identity-based-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/sns/latest/dg/sns-using-identity-based-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
