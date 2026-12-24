# AWS Organizations API (organizations)

| Name | Description | Path |
|---|---|---|
| `AcceptHandshake` | Accepts a handshake by sending an `ACCEPTED` response to the sender. | [operations-1.md](operations-1.md#accepthandshake) |
| `AttachPolicy` | Attaches a policy to a root, an organizational unit (OU), or an individual account. | [operations-1.md](operations-1.md#attachpolicy) |
| `CancelHandshake` | Cancels a Handshake. | [operations-1.md](operations-1.md#cancelhandshake) |
| `CloseAccount` | Closes an Amazon Web Services member account within an organization. | [operations-1.md](operations-1.md#closeaccount) |
| `CreateAccount` | Creates an Amazon Web Services account that is automatically a member of the organization whose credentials made the ... | [operations-1.md](operations-1.md#createaccount) |
| `CreateGovCloudAccount` | Organizations automatically creates the required service-linked role named `AWSServiceRoleForOrganizations`. | [operations-1.md](operations-1.md#creategovcloudaccount) |
| `CreateOrganization` | Creates an Amazon Web Services organization. | [operations-1.md](operations-1.md#createorganization) |
| `CreateOrganizationalUnit` | Creates an organizational unit (OU) within a root or parent OU. | [operations-1.md](operations-1.md#createorganizationalunit) |
| `CreatePolicy` | Creates a policy of a specified type that you can attach to a root, an organizational unit (OU), or an individual ... | [operations-1.md](operations-1.md#createpolicy) |
| `DeclineHandshake` | Declines a Handshake. | [operations-1.md](operations-1.md#declinehandshake) |
| `DeleteOrganization` | Deletes the organization. | [operations-1.md](operations-1.md#deleteorganization) |
| `DeleteOrganizationalUnit` | Deletes an organizational unit (OU) from a root or another OU. | [operations-1.md](operations-1.md#deleteorganizationalunit) |
| `DeletePolicy` | Deletes the specified policy from your organization. | [operations-1.md](operations-1.md#deletepolicy) |
| `DeleteResourcePolicy` | Deletes the resource policy from your organization. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeregisterDelegatedAdministrator` | Removes the specified member Amazon Web Services account as a delegated administrator for the specified Amazon Web ... | [operations-1.md](operations-1.md#deregisterdelegatedadministrator) |
| `DescribeAccount` | Retrieves Organizations-related information about the specified account. | [operations-1.md](operations-1.md#describeaccount) |
| `DescribeCreateAccountStatus` | Retrieves the current status of an asynchronous request to create an account. | [operations-1.md](operations-1.md#describecreateaccountstatus) |
| `DescribeEffectivePolicy` | Returns the contents of the effective policy for specified policy type and account. | [operations-1.md](operations-1.md#describeeffectivepolicy) |
| `DescribeHandshake` | Returns details for a handshake. | [operations-1.md](operations-1.md#describehandshake) |
| `DescribeOrganization` | Retrieves information about the organization that the user's account belongs to. | [operations-1.md](operations-1.md#describeorganization) |
| `DescribeOrganizationalUnit` | Retrieves information about an organizational unit (OU). | [operations-1.md](operations-1.md#describeorganizationalunit) |
| `DescribePolicy` | Retrieves information about a policy. | [operations-1.md](operations-1.md#describepolicy) |
| `DescribeResourcePolicy` | Retrieves information about a resource policy. | [operations-1.md](operations-1.md#describeresourcepolicy) |
| `DescribeResponsibilityTransfer` | Returns details for a transfer. | [operations-1.md](operations-1.md#describeresponsibilitytransfer) |
| `DetachPolicy` | Detaches a policy from a target root, organizational unit (OU), or account. | [operations-1.md](operations-1.md#detachpolicy) |
| `DisableAWSServiceAccess` | Disables the integration of an Amazon Web Services service (the service that is specified by `ServicePrincipal`) with ... | [operations-1.md](operations-1.md#disableawsserviceaccess) |
| `DisablePolicyType` | Disables an organizational policy type in a root. | [operations-1.md](operations-1.md#disablepolicytype) |
| `EnableAWSServiceAccess` | Provides an Amazon Web Services service (the service that is specified by `ServicePrincipal`) with permissions to view ... | [operations-1.md](operations-1.md#enableawsserviceaccess) |
| `EnableAllFeatures` | Enables all features in an organization. | [operations-1.md](operations-1.md#enableallfeatures) |
| `EnablePolicyType` | Enables a policy type in a root. | [operations-1.md](operations-1.md#enablepolicytype) |
| `InviteAccountToOrganization` | Sends an invitation to another account to join your organization as a member account. | [operations-1.md](operations-1.md#inviteaccounttoorganization) |
| `InviteOrganizationToTransferResponsibility` | Sends an invitation to another organization's management account to designate your account with the specified ... | [operations-1.md](operations-1.md#inviteorganizationtotransferresponsibility) |
| `LeaveOrganization` | Removes a member account from its parent organization. | [operations-1.md](operations-1.md#leaveorganization) |
| `ListAWSServiceAccessForOrganization` | Returns a list of the Amazon Web Services services that you enabled to integrate with your organization. | [operations-1.md](operations-1.md#listawsserviceaccessfororganization) |
| `ListAccounts` | Lists all the accounts in the organization. | [operations-1.md](operations-1.md#listaccounts) |
| `ListAccountsForParent` | Lists the accounts in an organization that are contained by the specified target root or organizational unit (OU). | [operations-1.md](operations-1.md#listaccountsforparent) |
| `ListAccountsWithInvalidEffectivePolicy` | Lists all the accounts in an organization that have invalid effective policies. | [operations-1.md](operations-1.md#listaccountswithinvalideffectivepolicy) |
| `ListChildren` | Lists all of the organizational units (OUs) or accounts that are contained in the specified parent OU or root. | [operations-1.md](operations-1.md#listchildren) |
| `ListCreateAccountStatus` | Lists the account creation requests that match the specified status that is currently being tracked for the ... | [operations-2.md](operations-2.md#listcreateaccountstatus) |
| `ListDelegatedAdministrators` | Lists the Amazon Web Services accounts that are designated as delegated administrators in this organization. | [operations-2.md](operations-2.md#listdelegatedadministrators) |
| `ListDelegatedServicesForAccount` | List the Amazon Web Services services for which the specified account is a delegated administrator. | [operations-2.md](operations-2.md#listdelegatedservicesforaccount) |
| `ListEffectivePolicyValidationErrors` | Lists all the validation errors on an effective policy for a specified account and policy type. | [operations-2.md](operations-2.md#listeffectivepolicyvalidationerrors) |
| `ListHandshakesForAccount` | Lists the recent handshakes that you have received. | [operations-2.md](operations-2.md#listhandshakesforaccount) |
| `ListHandshakesForOrganization` | Lists the recent handshakes that you have sent. | [operations-2.md](operations-2.md#listhandshakesfororganization) |
| `ListInboundResponsibilityTransfers` | Lists transfers that allow you to manage the specified responsibilities for another organization. | [operations-2.md](operations-2.md#listinboundresponsibilitytransfers) |
| `ListOrganizationalUnitsForParent` | Lists the organizational units (OUs) in a parent organizational unit or root. | [operations-2.md](operations-2.md#listorganizationalunitsforparent) |
| `ListOutboundResponsibilityTransfers` | Lists transfers that allow an account outside your organization to manage the specified responsibilities for your ... | [operations-2.md](operations-2.md#listoutboundresponsibilitytransfers) |
| `ListParents` | Lists the root or organizational units (OUs) that serve as the immediate parent of the specified child OU or account. | [operations-2.md](operations-2.md#listparents) |
| `ListPolicies` | Retrieves the list of all policies in an organization of a specified type. | [operations-2.md](operations-2.md#listpolicies) |
| `ListPoliciesForTarget` | Lists the policies that are directly attached to the specified target root, organizational unit (OU), or account. | [operations-2.md](operations-2.md#listpoliciesfortarget) |
| `ListRoots` | Lists the roots that are defined in the current organization. | [operations-2.md](operations-2.md#listroots) |
| `ListTagsForResource` | Lists tags that are attached to the specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTargetsForPolicy` | Lists all the roots, organizational units (OUs), and accounts that the specified policy is attached to. | [operations-2.md](operations-2.md#listtargetsforpolicy) |
| `MoveAccount` | Moves an account from its current source parent root or organizational unit (OU) to the specified destination parent ... | [operations-2.md](operations-2.md#moveaccount) |
| `PutResourcePolicy` | Creates or updates a resource policy. | [operations-2.md](operations-2.md#putresourcepolicy) |
| `RegisterDelegatedAdministrator` | Enables the specified member account to administer the Organizations features of the specified Amazon Web Services ... | [operations-2.md](operations-2.md#registerdelegatedadministrator) |
| `RemoveAccountFromOrganization` | Removes the specified account from the organization. | [operations-2.md](operations-2.md#removeaccountfromorganization) |
| `ResendOneTimePasscode` | Sends a new one-time passcode for a resource that requires one. | [operations-2.md](operations-2.md#resendonetimepasscode) |
| `TagResource` | Adds one or more tags to the specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `TerminateResponsibilityTransfer` | Ends a transfer. | [operations-2.md](operations-2.md#terminateresponsibilitytransfer) |
| `UntagResource` | Removes any tags with the specified keys from the specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateOrganizationalUnit` | Renames the specified organizational unit (OU). | [operations-2.md](operations-2.md#updateorganizationalunit) |
| `UpdatePolicy` | Updates an existing policy with a new name, description, or content. | [operations-2.md](operations-2.md#updatepolicy) |
| `UpdateResponsibilityTransfer` | Updates a transfer. | [operations-2.md](operations-2.md#updateresponsibilitytransfer) |
| Data types | Structures, unions, enums and errors referenced by the operations of `organizations`. | [shapes-1.md](shapes-1.md) |
