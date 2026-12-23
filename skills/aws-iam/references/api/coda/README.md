# AWS IAM CODA API (coda)

| Name | Description | Path |
|---|---|---|
| `AcceptDelegation` | Accepts a delegation that was offered to your account or organization. | [operations-1.md](operations-1.md#acceptdelegation) |
| `AcceptDelegationRenewal` | Accepts a pending renewal and changes the delegation's expiration to its `ProposedExpiresAt` value. | [operations-1.md](operations-1.md#acceptdelegationrenewal) |
| `AssociateCapabilityGrant` | Associates a capability grant with an access group. | [operations-1.md](operations-1.md#associatecapabilitygrant) |
| `CancelDelegation` | Cancels a delegation that you offered. | [operations-1.md](operations-1.md#canceldelegation) |
| `CreateAccessGroup` | Creates an access group. | [operations-1.md](operations-1.md#createaccessgroup) |
| `CreateCapability` | Creates a capability: a permission template that you can bundle in a package and delegate. | [operations-1.md](operations-1.md#createcapability) |
| `CreateDelegation` | Offers a package of capabilities to a customer account, or to an organization or organizational units (OUs) in ... | [operations-1.md](operations-1.md#createdelegation) |
| `CreateDelegationRenewal` | Proposes a new expiration date for a delegation. | [operations-1.md](operations-1.md#createdelegationrenewal) |
| `CreatePackage` | Creates a package bundling one or more capabilities. | [operations-1.md](operations-1.md#createpackage) |
| `DeleteAccessGroup` | Deletes the specified access group. | [operations-1.md](operations-1.md#deleteaccessgroup) |
| `DeleteCapability` | Deletes the specified capability. | [operations-1.md](operations-1.md#deletecapability) |
| `DeletePackage` | Deletes the specified package. | [operations-1.md](operations-1.md#deletepackage) |
| `DisassociateCapabilityGrant` | Disassociates a capability grant from an access group. | [operations-1.md](operations-1.md#disassociatecapabilitygrant) |
| `GetAccessGroup` | Returns the specified access group. | [operations-1.md](operations-1.md#getaccessgroup) |
| `GetAccessGroupPolicy` | Returns the resource policy of the specified access group. | [operations-1.md](operations-1.md#getaccessgrouppolicy) |
| `GetCapability` | Returns the specified capability. | [operations-1.md](operations-1.md#getcapability) |
| `GetCapabilityGrant` | Returns the specified capability grant. | [operations-1.md](operations-1.md#getcapabilitygrant) |
| `GetDelegation` | Returns the specified delegation, including the permissions that each capability provisions. | [operations-1.md](operations-1.md#getdelegation) |
| `GetLinkedAccount` | Returns the specified linked account. | [operations-1.md](operations-1.md#getlinkedaccount) |
| `GetPackage` | Returns the specified package. | [operations-1.md](operations-1.md#getpackage) |
| `GetSettings` | Returns the settings of your service provider account, including the session context mapping. | [operations-1.md](operations-1.md#getsettings) |
| `ListAccessGroups` | Lists your access groups. | [operations-1.md](operations-1.md#listaccessgroups) |
| `ListCapabilities` | Lists your capabilities or Amazon Web Services managed capabilities. | [operations-1.md](operations-1.md#listcapabilities) |
| `ListCapabilityGrants` | Lists your capability grants. | [operations-1.md](operations-1.md#listcapabilitygrants) |
| `ListDelegations` | Lists the delegations that you offered (`OUTGOING`) or that target your account (`INCOMING`). | [operations-1.md](operations-1.md#listdelegations) |
| `ListLinkedAccounts` | Lists your linked accounts, which are the accounts that you have capability grants for. | [operations-1.md](operations-1.md#listlinkedaccounts) |
| `ListPackages` | Lists your packages. | [operations-1.md](operations-1.md#listpackages) |
| `ListTagsForResource` | Lists the tags attached to the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutAccessGroupPolicy` | Sets the resource policy of the specified access group. | [operations-1.md](operations-1.md#putaccessgrouppolicy) |
| `RejectDelegation` | Rejects a delegation that was offered to your account or organization. | [operations-1.md](operations-1.md#rejectdelegation) |
| `RejectDelegationRenewal` | Rejects a pending renewal. | [operations-1.md](operations-1.md#rejectdelegationrenewal) |
| `RevokeDelegation` | Revokes a delegation. | [operations-1.md](operations-1.md#revokedelegation) |
| `TagResource` | Adds or overwrites tags on the specified resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes the specified tags from the specified resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAccessGroup` | Updates the name or description of the specified access group. | [operations-1.md](operations-1.md#updateaccessgroup) |
| `UpdateLinkedAccount` | Updates the display name of the specified linked account. | [operations-1.md](operations-1.md#updatelinkedaccount) |
| `UpdateSettings` | Replaces the session context mapping of your service provider account. | [operations-1.md](operations-1.md#updatesettings) |
| Data types | Structures, unions, enums and errors referenced by the operations of `coda`. | [shapes-1.md](shapes-1.md) |
