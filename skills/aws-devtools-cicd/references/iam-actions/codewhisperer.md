---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codewhisperer.html
---

# Amazon CodeWhisperer IAM actions, resources and condition keys (`codewhisperer`)

## Signature / Usage

Use `codewhisperer:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codewhisperer` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.html (lines 136-156 of its Markdown twin https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.md, retrieved 2026-12-17, verbatim: a policy example from the Amazon Q Developer User Guide, the guide of the successor service named by the service's own guide (see Notes)):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "codewhisperer:GenerateRecommendations",
                "codewhisperer:ListCustomizations"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "q:StartConversation",
                "q:SendMessage"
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
| `codewhisperer:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for CodeWhisperer customization resource | Permissions management, Write | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:AssociateCustomizationPermission` | Grants permission to invoke AssociateCustomizationPermission on CodeWhisperer | Write | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:CreateCustomization` | Grants permission to invoke CreateCustomization on CodeWhisperer | Write | customization\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codewhisperer:CreateProfile` | Grants permission to invoke CreateProfile on CodeWhisperer | Write | profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codewhisperer:DeleteCustomization` | Grants permission to invoke DeleteCustomization on CodeWhisperer | Write | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:DeleteProfile` | Grants permission to invoke DeleteProfile on CodeWhisperer | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:DisassociateCustomizationPermission` | Grants permission to invoke DisassociateCustomizationPermission on CodeWhisperer | Write | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:GenerateRecommendations` | Grants permission to invoke GenerateRecommendations on CodeWhisperer | Read | not listed | not listed |
| `codewhisperer:GetCustomization` | Grants permission to invoke GetCustomization on CodeWhisperer | Read | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:ListCustomizationPermissions` | Grants permission to invoke ListCustomizationPermissions on CodeWhisperer | List | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:ListCustomizationVersions` | Grants permission to invoke ListCustomizationVersions on CodeWhisperer | List | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:ListCustomizations` | Grants permission to invoke ListCustomizations on CodeWhisperer | List | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:ListProfiles` | Grants permission to invoke ListProfiles on CodeWhisperer | List | not listed | not listed |
| `codewhisperer:ListTagsForResource` | Grants permission to invoke ListTagsForResource on CodeWhisperer | List | customization, profile | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:StartEnterpriseManagementOptIn` | Grants permission to move a profile from its legacy settings to Kiro enterprise management | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:TagResource` | Grants permission to invoke TagResource on CodeWhisperer | Tagging, Write | customization, profile | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codewhisperer:TestOtelConnection` | Grants permission to test the OpenTelemetry export connection of a profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:UntagResource` | Grants permission to invoke UntagResource on CodeWhisperer | Tagging, Write | customization, profile | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codewhisperer:UpdateCustomization` | Grants permission to invoke UpdateCustomization on CodeWhisperer | Write | customization\* | `aws:ResourceTag/${TagKey}` |
| `codewhisperer:UpdateProfile` | Grants permission to invoke UpdateProfile on CodeWhisperer | Write | profile\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `customization` | `arn:${Partition}:codewhisperer:${Region}:${Account}:customization/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `profile` | `arn:${Partition}:codewhisperer:${Region}:${Account}:profile/${Identifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with CodeWhisperer resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codewhisperer.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.md). The policy example in Signature / Usage is copied from this page of the Amazon Q Developer User Guide, the guide of the successor service: the service's own guide states the move on https://docs.aws.amazon.com/codewhisperer/latest/userguide/whisper-legacy.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/codewhisperer/latest/userguide/whisper-legacy.md): "All of the features of CodeWhisperer are moving to Amazon Q Developer." (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
