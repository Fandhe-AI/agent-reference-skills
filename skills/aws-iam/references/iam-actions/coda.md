---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda.html
---

# AWS IAM CODA IAM actions, resources and condition keys (`coda`)

## Signature / Usage

Use `coda:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `coda` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/coda/latest/userguide/operator-prerequisites.html (lines 13-48 of its Markdown twin https://docs.aws.amazon.com/coda/latest/userguide/operator-prerequisites.md, retrieved 2026-12-23, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "FindAccessGroupsAndCapabilityGrants",
            "Effect": "Allow",
            "Action": [
                "coda:ListAccessGroups",
                "coda:ListCapabilityGrants",
                "coda:GetCapability",
                "coda:GetCapabilityGrant"
            ],
            "Resource": "*"
        },
        {
            "Sid": "GetGrantContextForCapabilityGrants",
            "Effect": "Allow",
            "Action": "coda-access:IssueGrantContext",
            "Resource": "*"
        },
        {
            "Sid": "AssumeRolesInCustomerAccounts",
            "Effect": "Allow",
            "Action": [
                "sts:AssumeRole",
                "sts:SetContext"
            ],
            "Resource": "*",
            "Condition": {
                "ForAnyValue:StringEquals": {
                    "sts:RequestContextProviders": "arn:aws:iam::aws:contextProvider/CODA"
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
| `coda:AcceptDelegation` | Grants permission to accept a delegation that targets your account or organization | Permissions management, Write | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:AcceptDelegationRenewal` | Grants permission to accept the renewal of a delegation that targets your account or organization | Permissions management, Write | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:AssociateCapabilityGrant` | Grants permission to add a capability grant to an access group | Permissions management, Write | access-group\* | `aws:ResourceTag/${TagKey}` |
| `coda:CancelDelegation` | Grants permission to cancel a delegation that you offered before it is accepted | Permissions management, Write | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:CreateAccessGroup` | Grants permission to create an access group. Requires coda:TagResource when tags are specified | Write | access-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `coda:CreateCapability` | Grants permission to create a capability. Requires coda:TagResource when tags are specified | Write | capability\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `coda:CreateDelegation` | Grants permission to create a delegation that offers a package to a customer account or organization. Requires coda:TagResource when tags are specified | Write | delegation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `coda:CreateDelegationRenewal` | Grants permission to request the renewal of a delegation that you offered | Permissions management, Write | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:CreatePackage` | Grants permission to create a package. Requires coda:TagResource when tags are specified | Write | package\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `coda:DeleteAccessGroup` | Grants permission to delete an access group | Write | access-group\* | `aws:ResourceTag/${TagKey}` |
| `coda:DeleteCapability` | Grants permission to delete a capability | Write | capability\* | `aws:ResourceTag/${TagKey}` |
| `coda:DeletePackage` | Grants permission to delete a package | Write | package\* | `aws:ResourceTag/${TagKey}` |
| `coda:DisassociateCapabilityGrant` | Grants permission to remove a capability grant from an access group | Permissions management, Write | access-group\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetAccessGroup` | Grants permission to get the details of an access group | Read | access-group\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetAccessGroupPolicy` | Grants permission to get the resource policy of an access group | Read | access-group\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetCapability` | Grants permission to get the details of a capability | Read | capability\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetCapabilityGrant` | Grants permission to get the details of a capability grant | Read | capability-grant\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetDelegation` | Grants permission to get the details of a delegation | Read | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetLinkedAccount` | Grants permission to get the details of a linked account | Read | linked-account\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetPackage` | Grants permission to get the details of a package | Read | package\* | `aws:ResourceTag/${TagKey}` |
| `coda:GetSettings` | Grants permission to get the settings of your account | Read | not listed | not listed |
| `coda:ListAccessGroups` | Grants permission to list the access groups in your account | List | not listed | not listed |
| `coda:ListCapabilities` | Grants permission to list capabilities in an ownership scope | List | not listed | not listed |
| `coda:ListCapabilityGrants` | Grants permission to list capability grants | List | not listed | not listed |
| `coda:ListDelegations` | Grants permission to list the delegations offered by or targeting your account | List | not listed | not listed |
| `coda:ListLinkedAccounts` | Grants permission to list the linked accounts in your account | List | not listed | not listed |
| `coda:ListPackages` | Grants permission to list the packages visible to your account | List | not listed | not listed |
| `coda:ListTagsForResource` | Grants permission to list the tags on a resource | Read | access-group\*, capability\*, capability-grant\*, delegation\*, linked-account\*, package\* | `aws:ResourceTag/${TagKey}` |
| `coda:PutAccessGroupPolicy` | Grants permission to set the resource policy of an access group | Permissions management, Write | access-group\* | `aws:ResourceTag/${TagKey}` |
| `coda:RejectDelegation` | Grants permission to reject a delegation that targets your account or organization | Permissions management, Write | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:RejectDelegationRenewal` | Grants permission to reject the renewal of a delegation that targets your account or organization | Permissions management, Write | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:RevokeDelegation` | Grants permission to revoke a delegation that you offered or that targets your account or organization | Permissions management, Write | delegation\* | `aws:ResourceTag/${TagKey}` |
| `coda:TagResource` | Grants permission to add or overwrite tags on a resource | Tagging, Write | access-group, capability, capability-grant, delegation, linked-account, package | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `coda:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | access-group, capability, capability-grant, delegation, linked-account, package | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `coda:UpdateAccessGroup` | Grants permission to update the name or description of an access group | Write | access-group\* | `aws:ResourceTag/${TagKey}` |
| `coda:UpdateLinkedAccount` | Grants permission to update the display name of a linked account | Write | linked-account\* | `aws:ResourceTag/${TagKey}` |
| `coda:UpdateSettings` | Grants permission to update the settings of your account | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-group` | `arn:${Partition}:coda::${Account}:access-group/${AccessGroupId}` | `aws:ResourceTag/${TagKey}` |
| `capability` | `arn:${Partition}:coda::${Account}:capability/${CapabilityId}` | `aws:ResourceTag/${TagKey}` |
| `capability-grant` | `arn:${Partition}:coda::${Account}:capability-grant/${CapabilityGrantId}` | `aws:ResourceTag/${TagKey}` |
| `delegation` | `arn:${Partition}:coda::${Account}:delegation/${DelegationId}` | `aws:ResourceTag/${TagKey}` |
| `linked-account` | `arn:${Partition}:coda::${Account}:linked-account/${LinkedAccountId}` | `aws:ResourceTag/${TagKey}` |
| `package` | `arn:${Partition}:coda::${Account}:package/${PackageId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptDelegation` | not listed | `coda:AcceptDelegation` |
| `AcceptDelegationRenewal` | not listed | `coda:AcceptDelegationRenewal` |
| `AssociateCapabilityGrant` | not listed | `coda:AssociateCapabilityGrant` |
| `CancelDelegation` | not listed | `coda:CancelDelegation` |
| `CreateAccessGroup` | not listed | `coda:CreateAccessGroup`, `coda:TagResource` |
| `CreateCapability` | not listed | `coda:CreateCapability`, `coda:TagResource` |
| `CreateDelegation` | not listed | `coda:CreateDelegation`, `coda:TagResource` |
| `CreateDelegationRenewal` | not listed | `coda:CreateDelegationRenewal` |
| `CreatePackage` | not listed | `coda:CreatePackage`, `coda:TagResource` |
| `DeleteAccessGroup` | not listed | `coda:DeleteAccessGroup` |
| `DeleteCapability` | not listed | `coda:DeleteCapability` |
| `DeletePackage` | not listed | `coda:DeletePackage` |
| `DisassociateCapabilityGrant` | not listed | `coda:DisassociateCapabilityGrant` |
| `GetAccessGroup` | not listed | `coda:GetAccessGroup` |
| `GetAccessGroupPolicy` | not listed | `coda:GetAccessGroupPolicy` |
| `GetCapability` | not listed | `coda:GetCapability` |
| `GetCapabilityGrant` | not listed | `coda:GetCapabilityGrant` |
| `GetDelegation` | not listed | `coda:GetDelegation` |
| `GetLinkedAccount` | not listed | `coda:GetLinkedAccount` |
| `GetPackage` | not listed | `coda:GetPackage` |
| `GetSettings` | not listed | `coda:GetSettings` |
| `ListAccessGroups` | not listed | `coda:ListAccessGroups` |
| `ListCapabilities` | not listed | `coda:ListCapabilities` |
| `ListCapabilityGrants` | not listed | `coda:ListCapabilityGrants` |
| `ListDelegations` | not listed | `coda:ListDelegations` |
| `ListLinkedAccounts` | not listed | `coda:ListLinkedAccounts` |
| `ListPackages` | not listed | `coda:ListPackages` |
| `ListTagsForResource` | not listed | `coda:ListTagsForResource` |
| `PutAccessGroupPolicy` | not listed | `coda:PutAccessGroupPolicy` |
| `RejectDelegation` | not listed | `coda:RejectDelegation` |
| `RejectDelegationRenewal` | not listed | `coda:RejectDelegationRenewal` |
| `RevokeDelegation` | not listed | `coda:RevokeDelegation` |
| `TagResource` | not listed | `coda:TagResource` |
| `UntagResource` | not listed | `coda:UntagResource` |
| `UpdateAccessGroup` | not listed | `coda:UpdateAccessGroup` |
| `UpdateLinkedAccount` | not listed | `coda:UpdateLinkedAccount` |
| `UpdateSettings` | not listed | `coda:UpdateSettings` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/coda/latest/userguide/operator-prerequisites.html (retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/coda/latest/userguide/operator-prerequisites.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
