---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rolesanywhere.html
---

# AWS Identity and Access Management Roles Anywhere IAM actions, resources and condition keys (`rolesanywhere`)

## Signature / Usage

Use `rolesanywhere:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rolesanywhere` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/vpc-interface-endpoints.html (lines 46-59 of its Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/vpc-interface-endpoints.md, retrieved 2026-12-24, verbatim: a VPC endpoint policy example, not an identity-based policy, from the service's own documentation):

```json
{
   "Statement":[
      {
         "Principal":"*",
         "Effect":"Allow",
         "Action":[
            "rolesanywhere:CreateTrustAnchor",
            "rolesanywhere:CreateProfile",
            "rolesanywhere:UpdateProfile"
         ],
         "Resource":"*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `rolesanywhere:CreateProfile` | Grants permission to create a profile | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `rolesanywhere:CreateTrustAnchor` | Grants permission to create a trust anchor | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `rolesanywhere:DeleteAttributeMapping` | Grants permission to delete a mapping rule from a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:DeleteCrl` | Grants permission to delete a certificate revocation list (crl) | Write | crl\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:DeleteProfile` | Grants permission to delete a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:DeleteTrustAnchor` | Grants permission to delete a trust anchor | Write | trust-anchor\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:DisableCrl` | Grants permission to disable a certificate revocation list (crl) | Write | crl\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:DisableProfile` | Grants permission to disable a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:DisableTrustAnchor` | Grants permission to disable a trust anchor | Write | trust-anchor\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:EnableCrl` | Grants permission to enable a certificate revocation list (crl) | Write | crl\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:EnableProfile` | Grants permission to enable a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:EnableTrustAnchor` | Grants permission to enable a trust anchor | Write | trust-anchor\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:GetCrl` | Grants permission to get a certificate revocation list (crl) | Read | crl\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:GetProfile` | Grants permission to get a profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:GetSubject` | Grants permission to get a subject | Read | subject\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:GetTrustAnchor` | Grants permission to get a trust anchor | Read | trust-anchor\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:ImportCrl` | Grants permission to import a certificate revocation list (crl) | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `rolesanywhere:ListCrls` | Grants permission to list certificate revocation lists (crls) | List | not listed | not listed |
| `rolesanywhere:ListProfiles` | Grants permission to list profiles | List | not listed | not listed |
| `rolesanywhere:ListSubjects` | Grants permission to list subjects | List | not listed | not listed |
| `rolesanywhere:ListTagsForResource` | Grants permission to list tags for a resource | List | not listed | not listed |
| `rolesanywhere:ListTrustAnchors` | Grants permission to list trust anchors | List | not listed | not listed |
| `rolesanywhere:PutAttributeMapping` | Grants permission to put a mapping rule into a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:PutNotificationSettings` | Grants permission to attach notification settings to a trust anchor | Write | trust-anchor\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:ResetNotificationSettings` | Grants permission to reset custom notification settings to IAM Roles Anywhere defined default state | Write | trust-anchor\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:TagResource` | Grants permission to tag a resource | Tagging, Write | crl, profile, subject, trust-anchor | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rolesanywhere:UntagResource` | Grants permission to untag a resource | Tagging, Write | crl, profile, subject, trust-anchor | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rolesanywhere:UpdateCrl` | Grants permission to update a certificate revocation list (crl) | Write | crl\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:UpdateProfile` | Grants permission to update a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `rolesanywhere:UpdateTrustAnchor` | Grants permission to update a trust anchor | Write | trust-anchor\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `crl` | `arn:${Partition}:rolesanywhere:${Region}:${Account}:crl/${CrlId}` | `aws:ResourceTag/${TagKey}` |
| `profile` | `arn:${Partition}:rolesanywhere:${Region}:${Account}:profile/${ProfileId}` | `aws:ResourceTag/${TagKey}` |
| `subject` | `arn:${Partition}:rolesanywhere:${Region}:${Account}:subject/${SubjectId}` | `aws:ResourceTag/${TagKey}` |
| `trust-anchor` | `arn:${Partition}:rolesanywhere:${Region}:${Account}:trust-anchor/${TrustAnchorId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateProfile` | not listed | `rolesanywhere:CreateProfile`, `rolesanywhere:TagResource`, `iam:PassRole` |
| `CreateTrustAnchor` | not listed | `rolesanywhere:CreateTrustAnchor`, `rolesanywhere:TagResource` |
| `DeleteAttributeMapping` | not listed | `rolesanywhere:DeleteAttributeMapping` |
| `DeleteCrl` | not listed | `rolesanywhere:DeleteCrl` |
| `DeleteProfile` | not listed | `rolesanywhere:DeleteProfile` |
| `DeleteTrustAnchor` | not listed | `rolesanywhere:DeleteTrustAnchor` |
| `DisableCrl` | not listed | `rolesanywhere:DisableCrl` |
| `DisableProfile` | not listed | `rolesanywhere:DisableProfile` |
| `DisableTrustAnchor` | not listed | `rolesanywhere:DisableTrustAnchor` |
| `EnableCrl` | not listed | `rolesanywhere:EnableCrl` |
| `EnableProfile` | not listed | `rolesanywhere:EnableProfile`, `iam:PassRole` |
| `EnableTrustAnchor` | not listed | `rolesanywhere:EnableTrustAnchor` |
| `GetCrl` | not listed | `rolesanywhere:GetCrl` |
| `GetProfile` | not listed | `rolesanywhere:GetProfile` |
| `GetSubject` | not listed | `rolesanywhere:GetSubject` |
| `GetTrustAnchor` | not listed | `rolesanywhere:GetTrustAnchor` |
| `ImportCrl` | not listed | `rolesanywhere:ImportCrl`, `rolesanywhere:TagResource` |
| `ListCrls` | not listed | `rolesanywhere:ListCrls` |
| `ListProfiles` | not listed | `rolesanywhere:ListProfiles` |
| `ListSubjects` | not listed | `rolesanywhere:ListSubjects` |
| `ListTagsForResource` | not listed | `rolesanywhere:ListTagsForResource` |
| `ListTrustAnchors` | not listed | `rolesanywhere:ListTrustAnchors` |
| `PutAttributeMapping` | not listed | `rolesanywhere:PutAttributeMapping` |
| `PutNotificationSettings` | not listed | `rolesanywhere:PutNotificationSettings` |
| `ResetNotificationSettings` | not listed | `rolesanywhere:ResetNotificationSettings` |
| `TagResource` | not listed | `rolesanywhere:TagResource` |
| `UntagResource` | not listed | `rolesanywhere:UntagResource` |
| `UpdateCrl` | not listed | `rolesanywhere:UpdateCrl` |
| `UpdateProfile` | not listed | `rolesanywhere:UpdateProfile`, `iam:PassRole` |
| `UpdateTrustAnchor` | not listed | `rolesanywhere:UpdateTrustAnchor` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rolesanywhere.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/vpc-interface-endpoints.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/vpc-interface-endpoints.md). The policy example in Signature / Usage (a VPC endpoint policy example, not an identity-based policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
