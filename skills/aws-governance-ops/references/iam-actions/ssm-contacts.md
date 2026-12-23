---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html
---

# AWS Systems Manager Incident Manager Contacts IAM actions, resources and condition keys (`ssm-contacts`)

## Signature / Usage

Use `ssm-contacts:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ssm-contacts` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.html (lines 72-93 of its Markdown twin https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "PrincipalAccess",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::999988887777:root"
            },
            "Action": [
                "ssm-contacts:GetContact",
                "ssm-contacts:StartEngagement",
                "ssm-contacts:DescribeEngagement",
                "ssm-contacts:ListPagesByContact"
            ],
            "Resource": [
                "arn:aws:ssm-contacts:*:111122223333:contact/mycontact",
                "arn:aws:ssm-contacts:*:111122223333:engagement/mycontact/*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ssm-contacts:AcceptPage` | Grants permission to accept a page | Write | page\* | not listed |
| `ssm-contacts:ActivateContactChannel` | Grants permission to activate a contact's contact channel | Write | contactchannel\* | not listed |
| `ssm-contacts:CreateContact` | Grants permission to create a contact | Write | contact\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-contacts:CreateContactChannel` | Grants permission to create a contact channel for a contact | Write | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:CreateRotation` | Grants permission to create a rotation in an on-call schedule | Write | rotation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-contacts:CreateRotationOverride` | Grants permission to create an override for a rotation in an on-call schedule | Write | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:DeactivateContactChannel` | Grants permission to deactivate a contact's contact channel | Write | contactchannel\* | not listed |
| `ssm-contacts:DeleteContact` | Grants permission to delete a contact | Write | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:DeleteContactChannel` | Grants permission to delete a contact's contact channel | Write | contactchannel\* | not listed |
| `ssm-contacts:DeleteRotation` | Grants permission to delete a rotation | Write | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:DeleteRotationOverride` | Grants permission to delete a rotation's rotation override | Write | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:DescribeEngagement` | Grants permission to describe an engagement | Read | engagement\* | not listed |
| `ssm-contacts:DescribePage` | Grants permission to describe a page | Read | page\* | not listed |
| `ssm-contacts:GetContact` | Grants permission to get a contact | Read | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:GetContactChannel` | Grants permission to get a contact's contact channel | Read | contactchannel\* | not listed |
| `ssm-contacts:GetContactPolicy` | Grants permission to get a contact's resource policy | Read | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:GetRotation` | Grants permission to retrieve information about an on-call rotation | Read | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:GetRotationOverride` | Grants permission to retrieve information about an override in an on-call rotation | Read | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:ListContactChannels` | Grants permission to list all of a contact's contact channels | List | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:ListContacts` | Grants permission to list all contacts | List | not listed | not listed |
| `ssm-contacts:ListEngagements` | Grants permission to list all engagements | List | not listed | not listed |
| `ssm-contacts:ListPageReceipts` | Grants permission to list all receipts of a page | List | page\* | not listed |
| `ssm-contacts:ListPageResolutions` | Grants permission to list the resolution path of an engagement | List | page\* | not listed |
| `ssm-contacts:ListPagesByContact` | Grants permission to list all pages sent to a contact | List | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:ListPagesByEngagement` | Grants permission to list all pages created in an engagement | List | engagement\* | not listed |
| `ssm-contacts:ListPreviewRotationShifts` | Grants permission to retrieve a list of shifts based on rotation configuration parameters | List | not listed | not listed |
| `ssm-contacts:ListRotationOverrides` | Grants permission to retrieve a list of overrides currently specified for an on-call rotation | List | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:ListRotationShifts` | Grants permission to retrieve a list of rotation shifts in an on-call schedule | List | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:ListRotations` | Grants permission to retrieve a list of on-call rotations | List | not listed | not listed |
| `ssm-contacts:ListTagsForResource` | Grants permission to view a list of resource tags for a specified resource | Read | contact, rotation | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:PutContactPolicy` | Grants permission to add a resource policy to a contact | Write | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:SendActivationCode` | Grants permission to send the activation code of a contact's contact channel | Write | contactchannel\* | not listed |
| `ssm-contacts:StartEngagement` | Grants permission to start an engagement | Write | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:StopEngagement` | Grants permission to stop an engagement | Write | engagement\* | not listed |
| `ssm-contacts:TagResource` | Grants permission to add tags to the specified resource | Tagging, Write | contact, rotation | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-contacts:UntagResource` | Grants permission to remove tags from the specified resource | Tagging, Write | contact, rotation | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-contacts:UpdateContact` | Grants permission to update a contact | Write | contact\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:UpdateContactChannel` | Grants permission to update a contact's contact channel | Write | contactchannel\* | not listed |
| `ssm-contacts:UpdateRotation` | Grants permission to update the information specified for an on-call rotation | Write | rotation\* | `aws:ResourceTag/${TagKey}` |
| `ssm-contacts:AssociateContact` | Grants permission to use a contact in an escalation plan | Permissions management, Write | contact\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `contact` | `arn:${Partition}:ssm-contacts:${Region}:${Account}:contact/${ContactAlias}` | `aws:ResourceTag/${TagKey}` |
| `contactchannel` | `arn:${Partition}:ssm-contacts:${Region}:${Account}:contact-channel/${ContactAlias}/${ContactChannelId}` | not listed |
| `engagement` | `arn:${Partition}:ssm-contacts:${Region}:${Account}:engagement/${ContactAlias}/${EngagementId}` | not listed |
| `page` | `arn:${Partition}:ssm-contacts:${Region}:${Account}:page/${ContactAlias}/${PageId}` | not listed |
| `rotation` | `arn:${Partition}:ssm-contacts:${Region}:${Account}:rotation/${RotationId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptPage` | not listed | `ssm-contacts:AcceptPage` |
| `ActivateContactChannel` | not listed | `ssm-contacts:ActivateContactChannel` |
| `CreateContact` | not listed | `ssm-contacts:AssociateContact`, `ssm-contacts:CreateContact`, `ssm-contacts:TagResource` |
| `CreateContactChannel` | not listed | `ssm-contacts:CreateContactChannel` |
| `CreateRotation` | not listed | `ssm-contacts:CreateRotation`, `ssm-contacts:TagResource` |
| `CreateRotationOverride` | not listed | `ssm-contacts:CreateRotationOverride` |
| `DeactivateContactChannel` | not listed | `ssm-contacts:DeactivateContactChannel` |
| `DeleteContact` | not listed | `ssm-contacts:DeleteContact` |
| `DeleteContactChannel` | not listed | `ssm-contacts:DeleteContactChannel` |
| `DeleteRotation` | not listed | `ssm-contacts:DeleteRotation` |
| `DeleteRotationOverride` | not listed | `ssm-contacts:DeleteRotationOverride` |
| `DescribeEngagement` | not listed | `ssm-contacts:DescribeEngagement` |
| `DescribePage` | not listed | `ssm-contacts:DescribePage` |
| `GetContact` | not listed | `ssm-contacts:GetContact` |
| `GetContactChannel` | not listed | `ssm-contacts:GetContactChannel` |
| `GetContactPolicy` | not listed | `ssm-contacts:GetContactPolicy` |
| `GetRotation` | not listed | `ssm-contacts:GetRotation` |
| `GetRotationOverride` | not listed | `ssm-contacts:GetRotationOverride` |
| `ListContactChannels` | not listed | `ssm-contacts:ListContactChannels` |
| `ListContacts` | not listed | `ssm-contacts:ListContacts` |
| `ListEngagements` | not listed | `ssm-contacts:ListEngagements` |
| `ListPageReceipts` | not listed | `ssm-contacts:ListPageReceipts` |
| `ListPageResolutions` | not listed | `ssm-contacts:ListPageResolutions` |
| `ListPagesByContact` | not listed | `ssm-contacts:ListPagesByContact` |
| `ListPagesByEngagement` | not listed | `ssm-contacts:ListPagesByEngagement` |
| `ListPreviewRotationShifts` | not listed | `ssm-contacts:ListPreviewRotationShifts` |
| `ListRotationOverrides` | not listed | `ssm-contacts:ListRotationOverrides` |
| `ListRotationShifts` | not listed | `ssm-contacts:ListRotationShifts` |
| `ListRotations` | not listed | `ssm-contacts:ListRotations` |
| `ListTagsForResource` | not listed | `ssm-contacts:ListTagsForResource` |
| `PutContactPolicy` | not listed | `ssm-contacts:PutContactPolicy` |
| `SendActivationCode` | not listed | `ssm-contacts:SendActivationCode` |
| `StartEngagement` | not listed | `ssm-contacts:StartEngagement` |
| `StopEngagement` | not listed | `ssm-contacts:StopEngagement` |
| `TagResource` | not listed | `ssm-contacts:TagResource` |
| `UntagResource` | not listed | `ssm-contacts:UntagResource` |
| `UpdateContact` | not listed | `ssm-contacts:AssociateContact`, `ssm-contacts:UpdateContact` |
| `UpdateContactChannel` | not listed | `ssm-contacts:UpdateContactChannel` |
| `UpdateRotation` | not listed | `ssm-contacts:UpdateRotation` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
