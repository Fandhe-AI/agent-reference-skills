---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore.html
---

# AWS Identity Store IAM actions, resources and condition keys (`identitystore`)

## Signature / Usage

Use `identitystore:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `identitystore` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.html (lines 167-228 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AAMManageEntitlementsOnly",
      "Effect": "Allow",
      "Action": [
        "account-access:CreateEntitlement",
        "account-access:DeleteEntitlement",
        "account-access:GetApplication",
        "account-access:GetEntitlement",
        "account-access:ListEntitlements"
      ],
      "Resource": "arn:aws:account-access:*:111122223333:application/*"
    },
    {
      "Sid": "AAMListApplications",
      "Effect": "Allow",
      "Action": "account-access:ListApplications",
      "Resource": "*"
    },
    {
      "Sid": "DependentIdentityCenterActions",
      "Effect": "Allow",
      "Action": "sso:ListInstances",
      "Resource": "*"
    },
    {
      "Sid": "DependentIdentityStoreActions",
      "Effect": "Allow",
      "Action": [
        "identitystore:DescribeGroup",
        "identitystore:DescribeUser",
        "identitystore:ListGroupMemberships",
        "sso-directory:DescribeGroup",
        "sso-directory:DescribeGroups",
        "sso-directory:DescribeUser",
        "sso-directory:DescribeUsers",
        "sso-directory:ListGroupsForUser",
        "sso-directory:ListMembersInGroup",
        "sso-directory:SearchGroups",
        "sso-directory:SearchUsers"
      ],
      "Resource": "*"
    },
    {
      "Sid": "DependentOrganizationsActions",
      "Effect": "Allow",
      "Action": [
        "organizations:DescribeAccount",
        "organizations:DescribeOrganization",
        "organizations:ListAccounts",
        "organizations:ListAccountsForParent",
        "organizations:ListAWSServiceAccessForOrganization",
        "organizations:ListDelegatedAdministrators",
        "organizations:ListOrganizationalUnitsForParent",
        "organizations:ListRoots"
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
| `identitystore:AddRegion` | Grants permission to add a region to an IdentityStore | Write | Identitystore\* | not listed |
| `identitystore:CreateGroup` | Grants permission to create a group in the specified IdentityStore | Write | Identitystore\* | `identitystore:GroupExternalIdIssuers`, `identitystore:PrimaryRegion` |
| `identitystore:CreateGroupMembership` | Grants permission to create a member to a group in the specified IdentityStore | Write | Group\*, Identitystore\*, User\* | `identitystore:PrimaryRegion` |
| `identitystore:CreateIdentityStore` | Grants permission to create a new IdentityStore in an AWS account | Write | not listed | not listed |
| `identitystore:CreateUser` | Grants permission to create a user in the specified IdentityStore | Write | Identitystore\* | `identitystore:PrimaryRegion`, `identitystore:ReservedUserId`, `identitystore:UserExternalIdIssuers` |
| `identitystore:DeleteGroup` | Grants permission to delete a group in the specified IdentityStore | Write | Group\*, Identitystore\* | `identitystore:GroupExternalIdIssuers`, `identitystore:PrimaryRegion` |
| `identitystore:DeleteGroupMembership` | Grants permission to remove a member that is part of a group in the specified IdentityStore | Write | Group\*, GroupMembership\*, Identitystore\*, User\* | `identitystore:PrimaryRegion` |
| `identitystore:DeleteIdentityStore` | Grants permission to delete an IdentityStore | Write | Identitystore\* | not listed |
| `identitystore:DeleteUser` | Grants permission to delete a user in the specified IdentityStore | Write | Identitystore\*, User\* | `identitystore:PrimaryRegion`, `identitystore:UserExternalIdIssuers` |
| `identitystore:DescribeGroup` | Grants permission to retrieve information about a group in the specified IdentityStore | Read | Group\*, Identitystore\* | `identitystore:GroupExternalIdIssuers`, `identitystore:PrimaryRegion` |
| `identitystore:DescribeGroupMembership` | Grants permission to retrieve information about a member that is part of a group in the specified IdentityStore | Read | Group\*, GroupMembership\*, Identitystore\*, User\* | `identitystore:PrimaryRegion` |
| `identitystore:DescribeIdentityStore` | Grants permission to retrieve information about an IdentityStore | Read | Identitystore\* | `identitystore:PrimaryRegion` |
| `identitystore:DescribeRegion` | Grants permission to retrieve configuration details for a specific IdentityStore region | Read | Identitystore\* | `identitystore:PrimaryRegion` |
| `identitystore:DescribeUser` | Grants permission to retrieve information about a user in the specified IdentityStore | Read | Identitystore\*, User\* | `identitystore:PrimaryRegion`, `identitystore:UserExternalIdIssuers` |
| `identitystore:GetGroupId` | Grants permission to retrieve ID information about a group in the specified IdentityStore | Read | Group\*, Identitystore\* | `identitystore:PrimaryRegion` |
| `identitystore:GetGroupMembershipId` | Grants permission to retrieve ID information of a member which is part of a group in the specified IdentityStore | Read | Group\*, GroupMembership\*, Identitystore\*, User\* | `identitystore:PrimaryRegion` |
| `identitystore:GetUserId` | Grants permission to retrieve ID information about a user in the specified IdentityStore | Read | Identitystore\*, User\* | `identitystore:PrimaryRegion` |
| `identitystore:IsMemberInGroups` | Grants permission to check if a member is a part of groups in the specified IdentityStore | Read | AllGroupMemberships\*, Group\*, Identitystore\*, User\* | `identitystore:PrimaryRegion` |
| `identitystore:ListGroupMemberships` | Grants permission to retrieve all members that are part of a group in the specified IdentityStore | List | AllGroupMemberships\*, Group\*, Identitystore\* | `identitystore:PrimaryRegion` |
| `identitystore:ListGroupMembershipsForMember` | Grants permission to list groups of the target member in the specified IdentityStore | List | AllGroupMemberships\*, Identitystore\*, User\* | `identitystore:PrimaryRegion` |
| `identitystore:ListGroups` | Grants permission to retrieve information about all groups in the specified IdentityStore | List | AllGroups\*, Identitystore\* | `identitystore:GroupExternalIdIssuers`, `identitystore:PrimaryRegion` |
| `identitystore:ListIdentityStores` | Grants permission to list IdentityStores in an AWS account | List | not listed | not listed |
| `identitystore:ListRegions` | Grants permission to list all regions configured for an IdentityStore | List | Identitystore\* | `identitystore:PrimaryRegion` |
| `identitystore:ListUsers` | Grants permission to retrieve information about all users in the specified IdentityStore | List | AllUsers\*, Identitystore\* | `identitystore:PrimaryRegion`, `identitystore:UserExternalIdIssuers` |
| `identitystore:RemoveRegion` | Grants permission to remove a region from an IdentityStore | Write | Identitystore\* | not listed |
| `identitystore:ReserveUser` | Grants permission to reserve a user by getting a userId | Write | Identitystore\* | `identitystore:PrimaryRegion` |
| `identitystore:UpdateGroup` | Grants permission to update information about a group in the specified IdentityStore | Write | Group\*, Identitystore\* | `identitystore:GroupExternalIdIssuers`, `identitystore:PrimaryRegion` |
| `identitystore:UpdateIdentityStore` | Grants permission to update the configuration of an IdentityStore | Write | Identitystore\* | `identitystore:VpceAccessRequired` |
| `identitystore:UpdateUser` | Grants permission to update user information in the specified IdentityStore | Write | Identitystore\*, User\* | `identitystore:PrimaryRegion`, `identitystore:UserExternalIdIssuers` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `AllGroupMemberships` | `arn:${Partition}:identitystore:::membership/*` | not listed |
| `AllGroups` | `arn:${Partition}:identitystore:::group/*` | not listed |
| `AllUsers` | `arn:${Partition}:identitystore:::user/*` | not listed |
| `Group` | `arn:${Partition}:identitystore:::group/${GroupId}` | not listed |
| `GroupMembership` | `arn:${Partition}:identitystore:::membership/${MembershipId}` | not listed |
| `Identitystore` | `arn:${Partition}:identitystore::${Account}:identitystore/${IdentityStoreId}` | not listed |
| `User` | `arn:${Partition}:identitystore:::user/${UserId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `identitystore:GroupExternalIdIssuers` | Filters access by Issuer present in ExternalIds for Group resources | ArrayOfARN |
| `identitystore:IdentityStoreArn` | Filters access by Identity Store ARN | ARN |
| `identitystore:PrimaryRegion` | Filters access by Primary Region of Identity Store | String |
| `identitystore:ReservedUserId` | Filters access by a previously reserved User ID for CreateUser operation | String |
| `identitystore:UserExternalIdIssuers` | Filters access by Issuer present in ExternalIds for User resources | ArrayOfARN |
| `identitystore:UserId` | Filters access by Identity Store User ID | String |
| `identitystore:VpceAccessRequired` | Filters access by whether the Identity Store requires access through a VPC endpoint | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateGroup` | not listed | `identitystore:CreateGroup`, `sso-directory:CreateGroup` |
| `CreateGroupMembership` | not listed | `identitystore:CreateGroupMembership`, `sso-directory:AddMemberToGroup` |
| `CreateUser` | not listed | `identitystore:CreateUser`, `sso-directory:CreateUser` |
| `DeleteGroup` | not listed | `identitystore:DeleteGroup`, `sso-directory:DeleteGroup` |
| `DeleteGroupMembership` | not listed | `identitystore:DeleteGroupMembership`, `sso-directory:RemoveMemberFromGroup` |
| `DeleteUser` | not listed | `identitystore:DeleteUser`, `sso-directory:DeleteUser` |
| `DescribeGroup` | not listed | `identitystore:DescribeGroup`, `sso-directory:DescribeGroup`, `sso-directory:DescribeGroups` |
| `DescribeGroupMembership` | not listed | `identitystore:DescribeGroupMembership`, `sso-directory:ListGroupsForMember`, `sso-directory:ListGroupsForUser` |
| `DescribeIdentityStore` | not listed | `identitystore:DescribeIdentityStore` |
| `DescribeUser` | not listed | `identitystore:DescribeUser`, `sso-directory:DescribeUser`, `sso-directory:DescribeUsers` |
| `GetGroupId` | not listed | `identitystore:GetGroupId`, `sso-directory:GetGroupId` |
| `GetGroupMembershipId` | not listed | `identitystore:GetGroupMembershipId`, `sso-directory:ListGroupsForMember`, `sso-directory:ListGroupsForUser` |
| `GetUserId` | not listed | `identitystore:GetUserId`, `sso-directory:GetUserId` |
| `IsMemberInGroups` | not listed | `identitystore:IsMemberInGroups`, `sso-directory:IsMemberInGroup`, `sso-directory:IsMemberInGroups` |
| `ListGroupMemberships` | not listed | `identitystore:ListGroupMemberships`, `sso-directory:ListMembersInGroup` |
| `ListGroupMembershipsForMember` | not listed | `identitystore:ListGroupMembershipsForMember`, `sso-directory:ListGroupsForMember`, `sso-directory:ListGroupsForUser` |
| `ListGroups` | not listed | `identitystore:ListGroups`, `sso-directory:ListGroups`, `sso-directory:SearchGroups` |
| `ListIdentityStores` | not listed | `identitystore:ListIdentityStores` |
| `ListUsers` | not listed | `identitystore:ListUsers`, `sso-directory:ListUsers`, `sso-directory:SearchUsers` |
| `UpdateGroup` | not listed | `identitystore:UpdateGroup`, `sso-directory:UpdateGroup`, `sso-directory:UpdateGroupDisplayName` |
| `UpdateIdentityStore` | not listed | `identitystore:UpdateIdentityStore` |
| `UpdateUser` | not listed | `identitystore:UpdateUser`, `sso-directory:DisableUser`, `sso-directory:EnableUser`, `sso-directory:UpdateUser`, `sso-directory:UpdateUserName` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
