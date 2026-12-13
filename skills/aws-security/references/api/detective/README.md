# Amazon Detective API (detective)

| Name | Description | Path |
|---|---|---|
| `AcceptInvitation` | Accepts an invitation for the member account to contribute data to a behavior graph. | [operations-1.md](operations-1.md#acceptinvitation) |
| `BatchGetGraphMemberDatasources` | Gets data source package information for the behavior graph. | [operations-1.md](operations-1.md#batchgetgraphmemberdatasources) |
| `BatchGetMembershipDatasources` | Gets information on the data source package history for an account. | [operations-1.md](operations-1.md#batchgetmembershipdatasources) |
| `CreateGraph` | Creates a new behavior graph for the calling account, and sets that account as the administrator account. | [operations-1.md](operations-1.md#creategraph) |
| `CreateMembers` | `CreateMembers` is used to send invitations to accounts. | [operations-1.md](operations-1.md#createmembers) |
| `DeleteGraph` | Disables the specified behavior graph and queues it to be deleted. | [operations-1.md](operations-1.md#deletegraph) |
| `DeleteMembers` | Removes the specified member accounts from the behavior graph. | [operations-1.md](operations-1.md#deletemembers) |
| `DescribeOrganizationConfiguration` | Returns information about the configuration for the organization behavior graph. | [operations-1.md](operations-1.md#describeorganizationconfiguration) |
| `DisableOrganizationAdminAccount` | Removes the Detective administrator account in the current Region. | [operations-1.md](operations-1.md#disableorganizationadminaccount) |
| `DisassociateMembership` | Removes the member account from the specified behavior graph. | [operations-1.md](operations-1.md#disassociatemembership) |
| `EnableOrganizationAdminAccount` | Designates the Detective administrator account for the organization in the current Region. | [operations-1.md](operations-1.md#enableorganizationadminaccount) |
| `GetInvestigation` | Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. | [operations-1.md](operations-1.md#getinvestigation) |
| `GetMembers` | Returns the membership details for specified member accounts for a behavior graph. | [operations-1.md](operations-1.md#getmembers) |
| `ListDatasourcePackages` | Lists data source packages in the behavior graph. | [operations-1.md](operations-1.md#listdatasourcepackages) |
| `ListGraphs` | Returns the list of behavior graphs that the calling account is an administrator account of. | [operations-1.md](operations-1.md#listgraphs) |
| `ListIndicators` | Gets the indicators from an investigation. | [operations-1.md](operations-1.md#listindicators) |
| `ListInvestigations` | Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. | [operations-1.md](operations-1.md#listinvestigations) |
| `ListInvitations` | Retrieves the list of open and accepted behavior graph invitations for the member account. | [operations-1.md](operations-1.md#listinvitations) |
| `ListMembers` | Retrieves the list of member accounts for a behavior graph. | [operations-1.md](operations-1.md#listmembers) |
| `ListOrganizationAdminAccounts` | Returns information about the Detective administrator account for an organization. | [operations-1.md](operations-1.md#listorganizationadminaccounts) |
| `ListTagsForResource` | Returns the tag values that are assigned to a behavior graph. | [operations-1.md](operations-1.md#listtagsforresource) |
| `RejectInvitation` | Rejects an invitation to contribute the account data to a behavior graph. | [operations-1.md](operations-1.md#rejectinvitation) |
| `StartInvestigation` | Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. | [operations-1.md](operations-1.md#startinvestigation) |
| `StartMonitoringMember` | Sends a request to enable data ingest for a member account that has a status of `ACCEPTED_BUT_DISABLED`. | [operations-1.md](operations-1.md#startmonitoringmember) |
| `TagResource` | Applies tag values to a behavior graph. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from a behavior graph. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateDatasourcePackages` | Starts a data source package for the Detective behavior graph. | [operations-1.md](operations-1.md#updatedatasourcepackages) |
| `UpdateInvestigationState` | Updates the state of an investigation. | [operations-1.md](operations-1.md#updateinvestigationstate) |
| `UpdateOrganizationConfiguration` | Updates the configuration for the Organizations integration in the current Region. | [operations-1.md](operations-1.md#updateorganizationconfiguration) |
| Data types | Structures, unions, enums and errors referenced by the operations of `detective`. | [shapes-1.md](shapes-1.md) |
