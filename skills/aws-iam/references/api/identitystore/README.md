# AWS SSO Identity Store API (identitystore)

| Name | Description | Path |
|---|---|---|
| `CreateGroup` | Creates a group within the specified identity store. | [operations-1.md](operations-1.md#creategroup) |
| `CreateGroupMembership` | Creates a relationship between a member and a group. | [operations-1.md](operations-1.md#creategroupmembership) |
| `CreateUser` | Creates a user within the specified identity store. | [operations-1.md](operations-1.md#createuser) |
| `DeleteGroup` | Delete a group within an identity store given `GroupId`. | [operations-1.md](operations-1.md#deletegroup) |
| `DeleteGroupMembership` | Delete a membership within a group given `MembershipId`. | [operations-1.md](operations-1.md#deletegroupmembership) |
| `DeleteUser` | Deletes a user within an identity store given `UserId`. | [operations-1.md](operations-1.md#deleteuser) |
| `DescribeGroup` | Retrieves the group metadata and attributes from `GroupId` in an identity store. | [operations-1.md](operations-1.md#describegroup) |
| `DescribeGroupMembership` | Retrieves membership metadata and attributes from `MembershipId` in an identity store. | [operations-1.md](operations-1.md#describegroupmembership) |
| `DescribeIdentityStore` | Retrieves details about the specified identity store, including its Amazon Resource Name (ARN) and network ... | [operations-1.md](operations-1.md#describeidentitystore) |
| `DescribeUser` | Retrieves the user metadata and attributes from the `UserId` in an identity store. | [operations-1.md](operations-1.md#describeuser) |
| `GetGroupId` | Retrieves `GroupId` in an identity store. | [operations-1.md](operations-1.md#getgroupid) |
| `GetGroupMembershipId` | Retrieves the `MembershipId` in an identity store. | [operations-1.md](operations-1.md#getgroupmembershipid) |
| `GetUserId` | Retrieves the `UserId` in an identity store. | [operations-1.md](operations-1.md#getuserid) |
| `IsMemberInGroups` | Checks the user's membership in all requested groups and returns if the member exists in all queried groups. | [operations-1.md](operations-1.md#ismemberingroups) |
| `ListGroupMemberships` | For the specified group in the specified identity store, returns the list of all `GroupMembership` objects and returns ... | [operations-1.md](operations-1.md#listgroupmemberships) |
| `ListGroupMembershipsForMember` | For the specified member in the specified identity store, returns the list of all `GroupMembership` objects and returns ... | [operations-1.md](operations-1.md#listgroupmembershipsformember) |
| `ListGroups` | Lists all groups in the identity store. | [operations-1.md](operations-1.md#listgroups) |
| `ListIdentityStores` | Lists the identity stores that you have access to. | [operations-1.md](operations-1.md#listidentitystores) |
| `ListUsers` | Lists all users in the identity store. | [operations-1.md](operations-1.md#listusers) |
| `UpdateGroup` | Updates the specified group metadata and attributes in the specified identity store. | [operations-1.md](operations-1.md#updategroup) |
| `UpdateIdentityStore` | Updates the configuration of the specified identity store, including its network configuration. | [operations-1.md](operations-1.md#updateidentitystore) |
| `UpdateUser` | Updates the specified user metadata and attributes in the specified identity store. | [operations-1.md](operations-1.md#updateuser) |
| Data types | Structures, unions, enums and errors referenced by the operations of `identitystore`. | [shapes-1.md](shapes-1.md) |
