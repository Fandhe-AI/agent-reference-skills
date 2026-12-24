---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_notificationscontacts.html
---

# AWS User Notifications Contacts IAM actions, resources and condition keys (`notifications-contacts`)

## Signature / Usage

Use `notifications-contacts:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `notifications-contacts` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.html (lines 117-132 of its Markdown twin https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "notifications:Get*",
        "notifications:List*",
        "notifications-contacts:Get*",
        "notifications-contacts:List*"
        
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
| `notifications-contacts:ActivateEmailContact` | Grants permission to activate the email contact associated with the given ARN if the provided code is valid | Write | EmailContactResource\* | `aws:ResourceTag/${TagKey}` |
| `notifications-contacts:CreateEmailContact` | Grants permission to create an email contact | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `notifications-contacts:DeleteEmailContact` | Grants permission to delete an email contact associated with the given ARN | Write | EmailContactResource\* | `aws:ResourceTag/${TagKey}` |
| `notifications-contacts:GetEmailContact` | Grants permission to get an email contact associated with the given ARN | Read | EmailContactResource\* | `aws:ResourceTag/${TagKey}` |
| `notifications-contacts:ListEmailContacts` | Grants permission to list email contacts | List | not listed | not listed |
| `notifications-contacts:ListTagsForResource` | Grants permission to get tags for a resource | Read | not listed | not listed |
| `notifications-contacts:SendActivationCode` | Grants permission to send an activation link to the email associated with the given ARN | Write | EmailContactResource\* | `aws:ResourceTag/${TagKey}` |
| `notifications-contacts:TagResource` | Grants permission to tag a resource | Tagging, Write | EmailContactResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `notifications-contacts:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | EmailContactResource\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `EmailContactResource` | `arn:${Partition}:notifications-contacts::${Account}:emailcontact/${EmailContactId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ActivateEmailContact` | not listed | `notifications-contacts:ActivateEmailContact` |
| `CreateEmailContact` | not listed | `notifications-contacts:CreateEmailContact`, `notifications-contacts:TagResource` |
| `DeleteEmailContact` | not listed | `notifications-contacts:DeleteEmailContact` |
| `GetEmailContact` | not listed | `notifications-contacts:GetEmailContact` |
| `ListEmailContacts` | not listed | `notifications-contacts:ListEmailContacts` |
| `ListTagsForResource` | not listed | `notifications-contacts:ListTagsForResource` |
| `SendActivationCode` | not listed | `notifications-contacts:SendActivationCode` |
| `TagResource` | not listed | `notifications-contacts:TagResource` |
| `UntagResource` | not listed | `notifications-contacts:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_notificationscontacts.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
