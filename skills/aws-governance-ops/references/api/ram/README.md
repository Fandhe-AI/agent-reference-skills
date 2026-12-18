# AWS Resource Access Manager API (ram)

| Name | Description | Path |
|---|---|---|
| `AcceptResourceShareInvitation` | Accepts an invitation to a resource share from another Amazon Web Services account. | [operations-1.md](operations-1.md#acceptresourceshareinvitation) |
| `AssociateResourceShare` | Adds the specified list of principals, resources, and source constraints to a resource share. | [operations-1.md](operations-1.md#associateresourceshare) |
| `AssociateResourceSharePermission` | Adds or replaces the RAM permission for a resource type included in a resource share. | [operations-1.md](operations-1.md#associateresourcesharepermission) |
| `CreatePermission` | Creates a customer managed permission for a specified resource type that you can attach to resource shares. | [operations-1.md](operations-1.md#createpermission) |
| `CreatePermissionVersion` | Creates a new version of the specified customer managed permission. | [operations-1.md](operations-1.md#createpermissionversion) |
| `CreateResourceShare` | Creates a resource share. | [operations-1.md](operations-1.md#createresourceshare) |
| `DeletePermission` | Deletes the specified customer managed permission in the Amazon Web Services Region in which you call this operation. | [operations-1.md](operations-1.md#deletepermission) |
| `DeletePermissionVersion` | Deletes one version of a customer managed permission. | [operations-1.md](operations-1.md#deletepermissionversion) |
| `DeleteResourceShare` | Deletes the specified resource share. | [operations-1.md](operations-1.md#deleteresourceshare) |
| `DisassociateResourceShare` | Removes the specified principals, resources, or source constraints from participating in the specified resource share. | [operations-1.md](operations-1.md#disassociateresourceshare) |
| `DisassociateResourceSharePermission` | Removes a managed permission from a resource share. | [operations-1.md](operations-1.md#disassociateresourcesharepermission) |
| `EnableSharingWithAwsOrganization` | Enables resource sharing within your organization in Organizations. | [operations-1.md](operations-1.md#enablesharingwithawsorganization) |
| `GetPermission` | Retrieves the contents of a managed permission in JSON format. | [operations-1.md](operations-1.md#getpermission) |
| `GetResourcePolicies` | Retrieves the resource policies for the specified resources that you own and have shared. | [operations-1.md](operations-1.md#getresourcepolicies) |
| `GetResourceShareAssociations` | Retrieves the lists of resources and principals that associated for resource shares that you own. | [operations-1.md](operations-1.md#getresourceshareassociations) |
| `GetResourceShareInvitations` | Retrieves details about invitations that you have received for resource shares. | [operations-1.md](operations-1.md#getresourceshareinvitations) |
| `GetResourceShares` | Retrieves details about the resource shares that you own or that are shared with you. | [operations-1.md](operations-1.md#getresourceshares) |
| `ListPendingInvitationResources` | Lists the resources in a resource share that is shared with you but for which the invitation is still `PENDING`. | [operations-1.md](operations-1.md#listpendinginvitationresources) |
| `ListPermissionAssociations` | Lists information about the managed permission and its associations to any resource shares that use this managed ... | [operations-1.md](operations-1.md#listpermissionassociations) |
| `ListPermissionVersions` | Lists the available versions of the specified RAM permission. | [operations-1.md](operations-1.md#listpermissionversions) |
| `ListPermissions` | Retrieves a list of available RAM permissions that you can use for the supported resource types. | [operations-1.md](operations-1.md#listpermissions) |
| `ListPrincipals` | Lists the principals that you are sharing resources with or that are sharing resources with you. | [operations-1.md](operations-1.md#listprincipals) |
| `ListReplacePermissionAssociationsWork` | Retrieves the current status of the asynchronous tasks performed by RAM when you perform the ... | [operations-1.md](operations-1.md#listreplacepermissionassociationswork) |
| `ListResourceSharePermissions` | Lists the RAM permissions that are associated with a resource share. | [operations-1.md](operations-1.md#listresourcesharepermissions) |
| `ListResourceTypes` | Lists the resource types that can be shared by RAM. | [operations-1.md](operations-1.md#listresourcetypes) |
| `ListResources` | Lists the resources that you added to a resource share or the resources that are shared with you. | [operations-1.md](operations-1.md#listresources) |
| `ListSourceAssociations` | Lists source associations for resource shares. | [operations-1.md](operations-1.md#listsourceassociations) |
| `PromotePermissionCreatedFromPolicy` | When you attach a resource-based policy to a resource, RAM automatically creates a resource share of ... | [operations-1.md](operations-1.md#promotepermissioncreatedfrompolicy) |
| `PromoteResourceShareCreatedFromPolicy` | When you attach a resource-based policy to a resource, RAM automatically creates a resource share of ... | [operations-1.md](operations-1.md#promoteresourcesharecreatedfrompolicy) |
| `RejectResourceShareInvitation` | Rejects an invitation to a resource share from another Amazon Web Services account. | [operations-1.md](operations-1.md#rejectresourceshareinvitation) |
| `ReplacePermissionAssociations` | Updates all resource shares that use a managed permission to a different managed permission. | [operations-1.md](operations-1.md#replacepermissionassociations) |
| `SetDefaultPermissionVersion` | Designates the specified version number as the default version for the specified customer managed permission. | [operations-1.md](operations-1.md#setdefaultpermissionversion) |
| `TagResource` | Adds the specified tag keys and values to a resource share or managed permission. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes the specified tag key and value pairs from the specified resource share or managed permission. | [operations-1.md](operations-1.md#untagresource) |
| `UpdatePermission` | Updates the status of the specified customer managed permission. | [operations-1.md](operations-1.md#updatepermission) |
| `UpdateResourceShare` | Modifies some of the properties of the specified resource share. | [operations-1.md](operations-1.md#updateresourceshare) |
| Data types | Structures, unions, enums and errors referenced by the operations of `ram`. | [shapes-1.md](shapes-1.md) |
