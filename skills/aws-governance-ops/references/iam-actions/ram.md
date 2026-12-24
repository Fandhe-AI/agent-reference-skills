---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html
---

# AWS Resource Access Manager (RAM) IAM actions, resources and condition keys (`ram`)

## Signature / Usage

Use `ram:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ram` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/ram/latest/userguide/security-iam-policies-examples.html (lines 31-56 of its Markdown twin https://docs.aws.amazon.com/ram/latest/userguide/security-iam-policies-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ram:CreateResourceShare",
                "ram:AssociateResourceShare"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Deny",
            "Action": [
                "ram:CreateResourceShare",
                "ram:AssociateResourceShare"
            ],
            "Resource": "*",
            "Condition": {
                "ForAnyValue:ArnNotEquals": {
                    "ram:RequestedResourceArns": "arn:aws:route53resolver:us-west-2:123456789012:resolver-rule/rslvr-rr-5328a0899aexample"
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
| `ram:AcceptResourceShareInvitation` | Grants permission to accept the specified resource share invitation | Write | resource-share-invitation\* | `ram:ResourceShareName`, `ram:ShareOwnerAccountId` |
| `ram:AssociateResourceShare` | Grants permission to associate resource(s) and/or principal(s) to a resource share | Write | resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:Principal`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:RequestedPrincipals`, `ram:RequestedResourceArns`, `ram:RequestedResourceType`, `ram:RequestedResourceTypes`, `ram:ResourceArn`, `ram:ResourceShareName`, `ram:ResourceTag/${TagKey}`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:AssociateResourceSharePermission` | Grants permission to associate a Permission with a Resource Share | Write | customer-managed-permission\*, permission\*, resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:PermissionTemplateParameter/${ParameterName}`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:CreatePermission` | Grants permission to create a Permission that can be associated to a Resource Share | Write | customer-managed-permission\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:CreatePermissionVersion` | Grants permission to create a new version of a Permission that can be associated to a Resource Share | Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:CreateResourceShare` | Grants permission to create a resource share with provided resource(s) and/or principal(s) | Write | customer-managed-permission, permission, resource-share\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:PermissionTemplateParameter/${ParameterName}`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:RequestedPrincipals`, `ram:RequestedResourceArns`, `ram:RequestedResourceTypes`, `ram:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:Principal`, `ram:RequestedAllowsExternalPrincipals`, `ram:RequestedResourceType`, `ram:ResourceArn`, `ram:ResourceShareName`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:DeletePermission` | Grants permission to delete a specified Permission | Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:DeletePermissionVersion` | Grants permission to delete a specified version of a permission | Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:DeleteResourceShare` | Grants permission to delete resource share | Write | resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:ResourceTag/${TagKey}`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:DisassociateResourceShare` | Grants permission to disassociate resource(s) and/or principal(s) from a resource share | Write | resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:Principal`, `ram:RequestedPrincipals`, `ram:RequestedResourceArns`, `ram:RequestedResourceType`, `ram:RequestedResourceTypes`, `ram:ResourceArn`, `ram:ResourceShareName`, `ram:ResourceTag/${TagKey}`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:DisassociateResourceSharePermission` | Grants permission to disassociate a Permission from a Resource Share | Write | customer-managed-permission\*, permission\*, resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:EnableSharingWithAwsOrganization` | Grants permission to access customer's organization and create a SLR in the customer's account | Permissions management, Write | not listed | not listed |
| `ram:GetPermission` | Grants permission to get the contents of an AWS RAM permission | Read | customer-managed-permission\*, permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:GetResourcePolicies` | Grants permission to get the policies for the specified resources that you own and have shared | Read | not listed | not listed |
| `ram:GetResourceShareAssociations` | Grants permission to get a set of resource share associations from a provided list or with a specified status of the specified type | Read | not listed | not listed |
| `ram:GetResourceShareInvitations` | Grants permission to get resource share invitations by the specified invitation arn or those for the resource share | Read | not listed | not listed |
| `ram:GetResourceShares` | Grants permission to get a set of resource shares from a provided list or with a specified status | Read | not listed | not listed |
| `ram:ListPendingInvitationResources` | Grants permission to list the resources in a resource share that is shared with you but that the invitation is still pending for | Read | resource-share-invitation\* | `ram:ResourceShareName`, `ram:ShareOwnerAccountId` |
| `ram:ListPermissionAssociations` | Grants permission to list information about the permission and any associations | List | not listed | `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes` |
| `ram:ListPermissionVersions` | Grants permission to list the versions of an AWS RAM permission | List | customer-managed-permission\*, permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:ResourceTag/${TagKey}` |
| `ram:ListPermissions` | Grants permission to list the AWS RAM permissions | List | not listed | not listed |
| `ram:ListPrincipals` | Grants permission to list the principals that you have shared resources with or that have shared resources with you | List | not listed | not listed |
| `ram:ListReplacePermissionAssociationsWork` | Grants permission to retrieve the status of the asynchronous permission replacement | List | not listed | not listed |
| `ram:ListResourceSharePermissions` | Grants permission to list the Permissions associated with a Resource Share | List | resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:ResourceTag/${TagKey}`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:ListResourceTypes` | Grants permission to list the shareable resource types supported by AWS RAM | List | not listed | not listed |
| `ram:ListResources` | Grants permission to list the resources that you added to resource shares or the resources that are shared with you | List | not listed | not listed |
| `ram:ListSourceAssociations` | Grants permission to list source associations for resource shares | List | not listed | not listed |
| `ram:PromotePermissionCreatedFromPolicy` | Grants permission to create a separate, fully manageable customer managed permission | Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:PromoteResourceShareCreatedFromPolicy` | Grants permission to promote the specified resource share | Write | resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:ResourceTag/${TagKey}`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:RejectResourceShareInvitation` | Grants permission to reject the specified resource share invitation | Write | resource-share-invitation\* | `ram:ResourceShareName`, `ram:ShareOwnerAccountId` |
| `ram:ReplacePermissionAssociations` | Grants permission to update all resource shares to a new permission | Write | customer-managed-permission\*, permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:PermissionTemplateParameter/${ParameterName}`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:SetDefaultPermissionVersion` | Grants permission to specify a version number as the default version for the respective customer managed permission | Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:TagResource` | Grants permission to tag the specified resource share or permission | Tagging, Write | customer-managed-permission, resource-share | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:UntagResource` | Grants permission to untag the specified resource share or permission | Tagging, Write | customer-managed-permission, resource-share | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:UpdatePermission` | Grants permission to update a customer managed permission, such as to deprecate it or restore it | Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:UpdateResourceShare` | Grants permission to update attributes of the resource share | Write | resource-share\* | `aws:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:RequestedAllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:ResourceTag/${TagKey}`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `ram:DeleteCustomerManagedPermissionPolicy` | Grants permission to delete a resource-based policy on a customer-managed permission | Permissions management, Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:GetCustomerManagedPermissionPolicy` | Grants permission to get a resource-based policy on a customer-managed permission | Read | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |
| `ram:PutCustomerManagedPermissionPolicy` | Grants permission to put a resource-based policy on a customer-managed permission | Permissions management, Write | customer-managed-permission\* | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:RequestedPermissionArns`, `ram:RequestedPermissionResourceTypes`, `ram:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `customer-managed-permission` | `arn:${Partition}:ram:${Region}:${Account}:permission/${ResourcePath}` | `aws:ResourceTag/${TagKey}`, `ram:PermissionArn`, `ram:PermissionResourceType`, `ram:ResourceTag/${TagKey}` |
| `permission` | `arn:${Partition}:ram::aws:permission/${ResourcePath}` | `ram:PermissionArn`, `ram:PermissionResourceType` |
| `resource-share` | `arn:${Partition}:ram:${Region}:${Account}:resource-share/${ResourcePath}` | `aws:ResourceTag/${TagKey}`, `ram:AllowsExternalPrincipals`, `ram:ResourceShareName`, `ram:ResourceTag/${TagKey}`, `ram:RetainSharingOnAccountLeaveOrganization` |
| `resource-share-invitation` | `arn:${Partition}:ram:${Region}:${Account}:resource-share-invitation/${ResourcePath}` | `ram:ResourceShareName`, `ram:ShareOwnerAccountId` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request when creating or tagging a resource share. If users don't pass these specific tags, or if they don't specify tags at all, the request fails | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed when creating or tagging a resource share | ArrayOfString |
| `ram:AllowsExternalPrincipals` | Filters access by resource shares that allow or deny sharing with external principals. For example, specify true if the action can only be performed on resource shares that allow sharing with external principals. External principals are AWS accounts that are outside of its AWS organization | Bool |
| `ram:PermissionArn` | Filters access by the specified Permission ARN. WARNING: We recommend using ram:RequestedPermissionArns instead | ARN |
| `ram:PermissionResourceType` | Filters access by permissions of specified resource type. WARNING: We recommend using ram:RequestedPermissionResourceTypes instead | String |
| `ram:PermissionTemplateParameter/${ParameterName}` | Filters access by permission template parameter values | ArrayOfString |
| `ram:Principal` | Filters access by format of the specified principal. WARNING: We recommend using ram:RequestedPrincipals instead | String |
| `ram:RequestedAllowsExternalPrincipals` | Filters access by the specified value for 'allowExternalPrincipals'. External principals are AWS accounts that are outside of its AWS Organization | Bool |
| `ram:RequestedPermissionArns` | Filters access by the specified Permission ARNs | ArrayOfARN |
| `ram:RequestedPermissionResourceTypes` | Filters access by permissions of specified resource types | ArrayOfString |
| `ram:RequestedPrincipals` | Filters access by format of the specified principals | ArrayOfString |
| `ram:RequestedResourceArns` | Filters access by the specified ARNs | ArrayOfARN |
| `ram:RequestedResourceType` | Filters access by the specified resource type. WARNING: We recommend using ram:RequestedResourceTypes instead | String |
| `ram:RequestedResourceTypes` | Filters access by the specified resource types | ArrayOfString |
| `ram:ResourceArn` | Filters access by the specified ARN. WARNING: We recommend using ram:RequestedResourceArns instead | ARN |
| `ram:ResourceShareName` | Filters access by a resource share with the specified name | String |
| `ram:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `ram:RetainSharingOnAccountLeaveOrganization` | Filters access by RetainSharingOnAccountLeaveOrganization value within ResourceShareConfiguration that is set on resource share | Bool |
| `ram:ShareOwnerAccountId` | Filters access by resource shares owned by a specific account. For example, you can use this condition key to specify which resource share invitations can be accepted or rejected based on the resource share owner's account ID | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptResourceShareInvitation` | not listed | `ram:AcceptResourceShareInvitation` |
| `AssociateResourceShare` | not listed | `ram:AssociateResourceShare` |
| `AssociateResourceSharePermission` | not listed | `ram:AssociateResourceSharePermission` |
| `CreatePermission` | not listed | `ram:CreatePermission`, `ram:TagResource` |
| `CreatePermissionVersion` | not listed | `ram:CreatePermissionVersion` |
| `CreateResourceShare` | not listed | `ram:CreateResourceShare`, `ram:TagResource` |
| `DeletePermission` | not listed | `ram:DeletePermission` |
| `DeletePermissionVersion` | not listed | `ram:DeletePermissionVersion` |
| `DeleteResourceShare` | not listed | `ram:DeleteResourceShare` |
| `DisassociateResourceShare` | not listed | `ram:DisassociateResourceShare` |
| `DisassociateResourceSharePermission` | not listed | `ram:DisassociateResourceSharePermission` |
| `EnableSharingWithAwsOrganization` | not listed | `ram:EnableSharingWithAwsOrganization` |
| `GetPermission` | not listed | `ram:GetPermission` |
| `GetResourcePolicies` | not listed | `ram:GetResourcePolicies` |
| `GetResourceShareAssociations` | not listed | `ram:GetResourceShareAssociations` |
| `GetResourceShareInvitations` | not listed | `ram:GetResourceShareInvitations` |
| `GetResourceShares` | not listed | `ram:GetResourceShares` |
| `ListPendingInvitationResources` | not listed | `ram:ListPendingInvitationResources` |
| `ListPermissionAssociations` | not listed | `ram:ListPermissionAssociations` |
| `ListPermissionVersions` | not listed | `ram:ListPermissionVersions` |
| `ListPermissions` | not listed | `ram:ListPermissions` |
| `ListPrincipals` | not listed | `ram:ListPrincipals` |
| `ListReplacePermissionAssociationsWork` | not listed | `ram:ListReplacePermissionAssociationsWork` |
| `ListResourceSharePermissions` | not listed | `ram:ListResourceSharePermissions` |
| `ListResourceTypes` | not listed | `ram:ListResourceTypes` |
| `ListResources` | not listed | `ram:ListResources` |
| `ListSourceAssociations` | not listed | `ram:ListSourceAssociations` |
| `PromotePermissionCreatedFromPolicy` | not listed | `ram:PromotePermissionCreatedFromPolicy` |
| `PromoteResourceShareCreatedFromPolicy` | not listed | `ram:PromoteResourceShareCreatedFromPolicy` |
| `RejectResourceShareInvitation` | not listed | `ram:RejectResourceShareInvitation` |
| `ReplacePermissionAssociations` | not listed | `ram:ReplacePermissionAssociations` |
| `SetDefaultPermissionVersion` | not listed | `ram:SetDefaultPermissionVersion` |
| `TagResource` | not listed | `ram:TagResource` |
| `UntagResource` | not listed | `ram:UntagResource` |
| `UpdatePermission` | not listed | `ram:UpdatePermission` |
| `UpdateResourceShare` | not listed | `ram:UpdateResourceShare` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ram/latest/userguide/security-iam-policies-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/ram/latest/userguide/security-iam-policies-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
