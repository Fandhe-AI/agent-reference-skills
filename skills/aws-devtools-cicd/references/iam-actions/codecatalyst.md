---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecatalyst.html
---

# Amazon CodeCatalyst IAM actions, resources and condition keys (`codecatalyst`)

## Signature / Usage

Use `codecatalyst:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codecatalyst` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/codecatalyst/latest/userguide/security-iam.html (lines 194-205 of its Markdown twin https://docs.aws.amazon.com/codecatalyst/latest/userguide/security-iam.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Action": [
                "codecatalyst:*"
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
| `codecatalyst:AcceptConnection` | Grants permission to accept a request to connect this account to an Amazon CodeCatalyst space | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codecatalyst:AssociateIamRoleToConnection` | Grants permission to associate an IAM role to a connection | Write | connections\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:AssociateIdentityCenterApplicationToSpace` | Grants permission to associate an IAM Identity Center application with an Amazon CodeCatalyst space | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:AssociateIdentityToIdentityCenterApplication` | Grants permission to associate an identity with an IAM Identity Center application for an Amazon CodeCatalyst space | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:BatchAssociateIdentitiesToIdentityCenterApplication` | Grants permission to associate multiple identities with an IAM Identity Center application for an Amazon CodeCatalyst space | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:BatchDisassociateIdentitiesFromIdentityCenterApplication` | Grants permission to disassociate multiple identities from an IAM Identity Center application for an Amazon CodeCatalyst space | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:CreateIdentityCenterApplication` | Grants permission to create an IAM Identity Center application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codecatalyst:CreateSpace` | Grants permission to create an Amazon CodeCatalyst space | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codecatalyst:CreateSpaceAdminRoleAssignment` | Grants permission to create an administrator role assignment for a given Amazon CodeCatalyst space and IAM Identity Center application | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:DeleteConnection` | Grants permission to delete a connection | Write | connections\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:DeleteIdentityCenterApplication` | Grants permission to delete an IAM Identity Center application | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:DisassociateIamRoleFromConnection` | Grants permission to disassociate an IAM role from a connection | Write | connections\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:DisassociateIdentityCenterApplicationFromSpace` | Grants permission to disassociate an IAM Identity Center application from an Amazon CodeCatalyst space | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:DisassociateIdentityFromIdentityCenterApplication` | Grants permission to disassociate an identity from an IAM Identity Center application for an Amazon CodeCatalyst space | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:GetBillingAuthorization` | Grants permission to describe the billing authorization for a connection | Read | connections\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:GetConnection` | Grants permission to get a connection | Read | connections\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:GetIdentityCenterApplication` | Grants permission to get information about an IAM Identity Center application | Read | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:GetPendingConnection` | Grants permission to get a pending request to connect this account to an Amazon CodeCatalyst space | Read | not listed | not listed |
| `codecatalyst:ListConnections` | Grants permission to list connections that are not pending | List | not listed | not listed |
| `codecatalyst:ListIamRolesForConnection` | Grants permission to list IAM roles associated with a connection | List | connections\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:ListIdentityCenterApplications` | Grants permission to view a list of all IAM Identity Center applications in the account | List | not listed | not listed |
| `codecatalyst:ListIdentityCenterApplicationsForSpace` | Grants permission to view a list of IAM Identity Center applications by Amazon CodeCatalyst space | List | not listed | not listed |
| `codecatalyst:ListSpacesForIdentityCenterApplication` | Grants permission to view a list of Amazon CodeCatalyst spaces by IAM Identity Center application | List | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:ListTagsForResource` | Grants permission to list tags for an Amazon CodeCatalyst resource | Read | connections, identity-center-applications | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:PutBillingAuthorization` | Grants permission to create or update the billing authorization for a connection | Write | connections\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:RejectConnection` | Grants permission to reject a request to connect this account to an Amazon CodeCatalyst space | Write | not listed | not listed |
| `codecatalyst:SynchronizeIdentityCenterApplication` | Grants permission to synchronize an IAM Identity Center application with the backing identity store | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |
| `codecatalyst:TagResource` | Grants permission to tag an Amazon CodeCatalyst resource | Tagging, Write | connections, identity-center-applications | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codecatalyst:UntagResource` | Grants permission to untag an Amazon CodeCatalyst resource | Tagging, Write | connections, identity-center-applications | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codecatalyst:UpdateIdentityCenterApplication` | Grants permission to update an IAM Identity Center application | Write | identity-center-applications\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `connections` | `arn:${Partition}:codecatalyst:${Region}:${Account}:/connections/${ConnectionId}` | `aws:ResourceTag/${TagKey}` |
| `identity-center-applications` | `arn:${Partition}:codecatalyst:${Region}:${Account}:/identity-center-applications/${IdentityCenterApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `project` | `arn:${Partition}:codecatalyst:::space/${SpaceId}/project/${ProjectId}` | not listed |
| `space` | `arn:${Partition}:codecatalyst:::space/${SpaceId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecatalyst.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/codecatalyst/latest/userguide/security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/codecatalyst/latest/userguide/security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
