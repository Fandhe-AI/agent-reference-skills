# Firewall Management Service API (fms)

| Name | Description | Path |
|---|---|---|
| `AssociateAdminAccount` | Sets a Firewall Manager default administrator account. | [operations-1.md](operations-1.md#associateadminaccount) |
| `AssociateThirdPartyFirewall` | Sets the Firewall Manager policy administrator as a tenant administrator of a third-party firewall service. | [operations-1.md](operations-1.md#associatethirdpartyfirewall) |
| `BatchAssociateResource` | Associate resources to a Firewall Manager resource set. | [operations-1.md](operations-1.md#batchassociateresource) |
| `BatchDisassociateResource` | Disassociates resources from a Firewall Manager resource set. | [operations-1.md](operations-1.md#batchdisassociateresource) |
| `DeleteAppsList` | Permanently deletes an Firewall Manager applications list. | [operations-1.md](operations-1.md#deleteappslist) |
| `DeleteNotificationChannel` | Deletes an Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS) topic that ... | [operations-1.md](operations-1.md#deletenotificationchannel) |
| `DeletePolicy` | Permanently deletes an Firewall Manager policy. | [operations-1.md](operations-1.md#deletepolicy) |
| `DeleteProtocolsList` | Permanently deletes an Firewall Manager protocols list. | [operations-1.md](operations-1.md#deleteprotocolslist) |
| `DeleteResourceSet` | Deletes the specified ResourceSet. | [operations-1.md](operations-1.md#deleteresourceset) |
| `DisassociateAdminAccount` | Disassociates an Firewall Manager administrator account. | [operations-1.md](operations-1.md#disassociateadminaccount) |
| `DisassociateThirdPartyFirewall` | Disassociates a Firewall Manager policy administrator from a third-party firewall tenant. | [operations-1.md](operations-1.md#disassociatethirdpartyfirewall) |
| `GetAdminAccount` | Returns the Organizations account that is associated with Firewall Manager as the Firewall Manager default ... | [operations-1.md](operations-1.md#getadminaccount) |
| `GetAdminScope` | Returns information about the specified account's administrative scope. | [operations-1.md](operations-1.md#getadminscope) |
| `GetAppsList` | Returns information about the specified Firewall Manager applications list. | [operations-1.md](operations-1.md#getappslist) |
| `GetComplianceDetail` | Returns detailed compliance information about the specified member account. | [operations-1.md](operations-1.md#getcompliancedetail) |
| `GetNotificationChannel` | Information about the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager SNS logs. | [operations-1.md](operations-1.md#getnotificationchannel) |
| `GetPolicy` | Returns information about the specified Firewall Manager policy. | [operations-1.md](operations-1.md#getpolicy) |
| `GetProtectionStatus` | If you created a Shield Advanced policy, returns policy-level attack summary information in the event of a potential ... | [operations-1.md](operations-1.md#getprotectionstatus) |
| `GetProtocolsList` | Returns information about the specified Firewall Manager protocols list. | [operations-1.md](operations-1.md#getprotocolslist) |
| `GetResourceSet` | Gets information about a specific resource set. | [operations-1.md](operations-1.md#getresourceset) |
| `GetThirdPartyFirewallAssociationStatus` | The onboarding status of a Firewall Manager admin account to third-party firewall vendor tenant. | [operations-1.md](operations-1.md#getthirdpartyfirewallassociationstatus) |
| `GetViolationDetails` | Retrieves violations for a resource based on the specified Firewall Manager policy and Amazon Web Services account. | [operations-1.md](operations-1.md#getviolationdetails) |
| `ListAdminAccountsForOrganization` | Returns a `AdminAccounts` object that lists the Firewall Manager administrators within the organization that are ... | [operations-1.md](operations-1.md#listadminaccountsfororganization) |
| `ListAdminsManagingAccount` | Lists the accounts that are managing the specified Organizations member account. | [operations-1.md](operations-1.md#listadminsmanagingaccount) |
| `ListAppsLists` | Returns an array of `AppsListDataSummary` objects. | [operations-1.md](operations-1.md#listappslists) |
| `ListComplianceStatus` | Returns an array of `PolicyComplianceStatus` objects. | [operations-1.md](operations-1.md#listcompliancestatus) |
| `ListDiscoveredResources` | Returns an array of resources in the organization's accounts that are available to be associated with a resource set. | [operations-1.md](operations-1.md#listdiscoveredresources) |
| `ListMemberAccounts` | Returns a `MemberAccounts` object that lists the member accounts in the administrator's Amazon Web Services ... | [operations-1.md](operations-1.md#listmemberaccounts) |
| `ListPolicies` | Returns an array of `PolicySummary` objects. | [operations-1.md](operations-1.md#listpolicies) |
| `ListProtocolsLists` | Returns an array of `ProtocolsListDataSummary` objects. | [operations-1.md](operations-1.md#listprotocolslists) |
| `ListResourceSetResources` | Returns an array of resources that are currently associated to a resource set. | [operations-1.md](operations-1.md#listresourcesetresources) |
| `ListResourceSets` | Returns an array of `ResourceSetSummary` objects. | [operations-1.md](operations-1.md#listresourcesets) |
| `ListTagsForResource` | Retrieves the list of tags for the specified Amazon Web Services resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListThirdPartyFirewallFirewallPolicies` | Retrieves a list of all of the third-party firewall policies that are associated with the third-party firewall ... | [operations-1.md](operations-1.md#listthirdpartyfirewallfirewallpolicies) |
| `PutAdminAccount` | Creates or updates an Firewall Manager administrator account. | [operations-1.md](operations-1.md#putadminaccount) |
| `PutAppsList` | Creates an Firewall Manager applications list. | [operations-1.md](operations-1.md#putappslist) |
| `PutNotificationChannel` | Designates the IAM role and Amazon Simple Notification Service (SNS) topic that Firewall Manager uses to record SNS ... | [operations-1.md](operations-1.md#putnotificationchannel) |
| `PutPolicy` | Creates an Firewall Manager policy. | [operations-1.md](operations-1.md#putpolicy) |
| `PutProtocolsList` | Creates an Firewall Manager protocols list. | [operations-1.md](operations-1.md#putprotocolslist) |
| `PutResourceSet` | Creates the resource set. | [operations-1.md](operations-1.md#putresourceset) |
| `TagResource` | Adds one or more tags to an Amazon Web Services resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from an Amazon Web Services resource. | [operations-1.md](operations-1.md#untagresource) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `fms`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `fms`. | [shapes-2.md](shapes-2.md) |
