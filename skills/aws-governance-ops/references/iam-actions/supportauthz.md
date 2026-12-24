---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_supportauthz.html
---

# AWS Support Authorization IAM actions, resources and condition keys (`supportauthz`)

## Signature / Usage

Use `supportauthz:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `supportauthz` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awssupport/latest/user/support-authorization-getting-started.html (lines 70-122 of its Markdown twin https://docs.aws.amazon.com/awssupport/latest/user/support-authorization-getting-started.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "supportauthz:CreateSupportPermit",
                "supportauthz:RegisterKey",
                "supportauthz:DeleteSupportPermit",
                "supportauthz:GetSupportPermit",
                "supportauthz:ListSupportPermits",
                "supportauthz:ListSupportPermitRequests",
                "supportauthz:RejectSupportPermitRequest",
                "supportauthz:GetAction",
                "supportauthz:ListActions"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "kms:DescribeKey"
            ],
            "Resource": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
            "Condition": {
                "StringEquals": {
                    "kms:ViaService": "supportauthz.us-east-1.amazonaws.com"
                }
            }
        },
        {
            "Effect": "Allow",
            "Action": [
                "kms:CreateGrant"
            ],
            "Resource": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
            "Condition": {
                "StringEquals": {
                    "kms:ViaService": "supportauthz.us-east-1.amazonaws.com",
                    "kms:RetiringServicePrincipal": "us-east-1.supportauthz.amazonaws.com",
                    "kms:GranteeServicePrincipal": "us-east-1.supportauthz.amazonaws.com"
                },
                "ForAllValues:StringEquals": {
                    "kms:GrantOperations": [
                        "DescribeKey",
                        "GetPublicKey",
                        "Sign"
                    ]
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
| `supportauthz:CreateSupportPermit` | Grants permission to create a support permit | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `supportauthz:DeleteSupportPermit` | Grants permission to delete a support permit | Write | supportpermit\* | `aws:ResourceTag/${TagKey}` |
| `supportauthz:GetAction` | Grants permission to retrieve details about a support action | Read | not listed | not listed |
| `supportauthz:GetSupportPermit` | Grants permission to retrieve a support permit | Read | supportpermit\* | `aws:ResourceTag/${TagKey}` |
| `supportauthz:ListActions` | Grants permission to list available support actions | List | not listed | not listed |
| `supportauthz:ListSupportPermitRequests` | Grants permission to list support permit requests | List | not listed | not listed |
| `supportauthz:ListSupportPermits` | Grants permission to list support permits | List | not listed | not listed |
| `supportauthz:ListTagsForResource` | Grants permission to list tags for a resource | Read | supportpermit\* | `aws:ResourceTag/${TagKey}` |
| `supportauthz:RejectSupportPermitRequest` | Grants permission to reject a support permit request | Write | supportpermitrequest\* | not listed |
| `supportauthz:TagResource` | Grants permission to add tags to a resource | Tagging, Write | supportpermit\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `supportauthz:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | supportpermit\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `supportauthz:RegisterKey` | Grants permission to register a KMS key to use for a support permit | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `supportpermit` | `arn:${Partition}:supportauthz:${Region}:${Account}:supportpermit/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `supportpermitrequest` | `arn:${Partition}:supportauthz:${Region}:${Account}:supportpermitrequest/${ResourceId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key-value pair in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key-value pair assigned to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateSupportPermit` | not listed | `supportauthz:CreateSupportPermit`, `supportauthz:TagResource` |
| `DeleteSupportPermit` | not listed | `supportauthz:DeleteSupportPermit` |
| `GetAction` | not listed | `supportauthz:GetAction` |
| `GetSupportPermit` | not listed | `supportauthz:GetSupportPermit` |
| `ListActions` | not listed | `supportauthz:ListActions` |
| `ListSupportPermitRequests` | not listed | `supportauthz:ListSupportPermitRequests` |
| `ListSupportPermits` | not listed | `supportauthz:ListSupportPermits` |
| `ListTagsForResource` | not listed | `supportauthz:ListTagsForResource` |
| `RejectSupportPermitRequest` | not listed | `supportauthz:RejectSupportPermitRequest` |
| `TagResource` | not listed | `supportauthz:TagResource` |
| `UntagResource` | not listed | `supportauthz:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_supportauthz.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awssupport/latest/user/support-authorization-getting-started.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/awssupport/latest/user/support-authorization-getting-started.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
