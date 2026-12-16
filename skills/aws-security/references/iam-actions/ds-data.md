---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html
---

# AWS Directory Service Data IAM actions, resources and condition keys (`ds-data`)

## Signature / Usage

Use `ds-data:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ds-data` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ds-data:AddGroupMember` | Grants permission to add a member to a group on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:MemberName`, `ds-data:MemberRealm`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:CreateGroup` | Grants permission to create a group on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:CreateUser` | Grants permission to create a user on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:DeleteGroup` | Grants permission to delete a group on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:DeleteUser` | Grants permission to delete a user on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:DescribeGroup` | Grants permission to describe a group on a directory | Read | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:DescribeUser` | Grants permission to describe a user on a directory | Read | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:DisableUser` | Grants permission to disable a user on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:ListGroupMembers` | Grants permission to list members in a group on a directory | List | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:MemberRealm`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:ListGroups` | Grants permission to list groups on a directory | List | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Realm` |
| `ds-data:ListGroupsForMember` | Grants permission to list the groups that a member is in on a directory | List | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:MemberRealm`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:ListUsers` | Grants permission to list users on a directory | List | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Realm` |
| `ds-data:RemoveGroupMember` | Grants permission to remove a member from a group on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:MemberName`, `ds-data:MemberRealm`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:SearchGroups` | Grants permission to search for groups on a directory | Read | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Realm` |
| `ds-data:SearchUsers` | Grants permission to search for users on a directory | Read | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Realm` |
| `ds-data:UpdateGroup` | Grants permission to update a group on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |
| `ds-data:UpdateUser` | Grants permission to update a user on a directory | Write | directory\* | `aws:ResourceTag/${TagKey}`, `ds-data:Identifier`, `ds-data:Realm`, `ds-data:SAMAccountName` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `directory` | `arn:${Partition}:ds:${Region}:${Account}:directory/${DirectoryId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by the AWS DS Resource being acted upon | String |
| `ds-data:Identifier` | Filters access by the type of identifier provided in the request (i.e. SAM Account Name) | String |
| `ds-data:MemberName` | Filters access by the directory SAM Account Name included in the MemberName input of the request | String |
| `ds-data:MemberRealm` | Filters access by the directory realm name included in the MemberRealm input of the request | String |
| `ds-data:Realm` | Filters access by the directory realm name for the request | String |
| `ds-data:SAMAccountName` | Filters access by the directory SAM Account Name included in the SAMAccountName input of the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddGroupMember` | not listed | `ds-data:AddGroupMember`, `ds:AccessDSData` |
| `CreateGroup` | not listed | `ds-data:CreateGroup`, `ds:AccessDSData` |
| `CreateUser` | not listed | `ds-data:CreateUser`, `ds:AccessDSData` |
| `DeleteGroup` | not listed | `ds-data:DeleteGroup`, `ds:AccessDSData` |
| `DeleteUser` | not listed | `ds-data:DeleteUser`, `ds:AccessDSData` |
| `DescribeGroup` | not listed | `ds-data:DescribeGroup`, `ds:AccessDSData` |
| `DescribeUser` | not listed | `ds-data:DescribeUser`, `ds:AccessDSData` |
| `DisableUser` | not listed | `ds-data:DisableUser`, `ds:AccessDSData` |
| `ListGroupMembers` | not listed | `ds-data:ListGroupMembers`, `ds:AccessDSData` |
| `ListGroups` | not listed | `ds-data:ListGroups`, `ds:AccessDSData` |
| `ListGroupsForMember` | not listed | `ds-data:ListGroupsForMember`, `ds:AccessDSData` |
| `ListUsers` | not listed | `ds-data:ListUsers`, `ds:AccessDSData` |
| `RemoveGroupMember` | not listed | `ds-data:RemoveGroupMember`, `ds:AccessDSData` |
| `SearchGroups` | not listed | `ds-data:DescribeGroup`, `ds-data:SearchGroups`, `ds:AccessDSData` |
| `SearchUsers` | not listed | `ds-data:DescribeUser`, `ds-data:SearchUsers`, `ds:AccessDSData` |
| `UpdateGroup` | not listed | `ds-data:UpdateGroup`, `ds:AccessDSData` |
| `UpdateUser` | not listed | `ds-data:UpdateUser`, `ds:AccessDSData` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `ds-data:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
