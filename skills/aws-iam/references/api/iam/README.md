# AWS Identity and Access Management API (iam)

| Name | Description | Path |
|---|---|---|
| `AcceptDelegationRequest` | Accepts a delegation request, granting the requested temporary access. | [operations-1.md](operations-1.md#acceptdelegationrequest) |
| `AcquireRole` | Creates an IAM role from the specified role template. | [operations-1.md](operations-1.md#acquirerole) |
| `AddClientIDToOpenIDConnectProvider` | Adds a new client ID (also known as audience) to the list of client IDs already registered for the specified IAM OpenID ... | [operations-1.md](operations-1.md#addclientidtoopenidconnectprovider) |
| `AddRoleToInstanceProfile` | Adds the specified IAM role to the specified instance profile. | [operations-1.md](operations-1.md#addroletoinstanceprofile) |
| `AddUserToGroup` | Adds the specified user to the specified group. | [operations-1.md](operations-1.md#addusertogroup) |
| `AssociateDelegationRequest` | Associates a delegation request with the current identity. | [operations-1.md](operations-1.md#associatedelegationrequest) |
| `AttachGroupPolicy` | Attaches the specified managed policy to the specified IAM group. | [operations-1.md](operations-1.md#attachgrouppolicy) |
| `AttachRolePolicy` | Attaches the specified managed policy to the specified IAM role. | [operations-1.md](operations-1.md#attachrolepolicy) |
| `AttachUserPolicy` | Attaches the specified managed policy to the specified user. | [operations-1.md](operations-1.md#attachuserpolicy) |
| `ChangePassword` | Changes the password of the IAM user who is calling this operation. | [operations-1.md](operations-1.md#changepassword) |
| `CreateAccessKey` | Creates a new Amazon Web Services secret access key and corresponding Amazon Web Services access key ID for the ... | [operations-1.md](operations-1.md#createaccesskey) |
| `CreateAccountAlias` | Creates an alias for your Amazon Web Services account. | [operations-1.md](operations-1.md#createaccountalias) |
| `CreateDelegationRequest` | Creates an IAM delegation request for temporary access delegation. | [operations-1.md](operations-1.md#createdelegationrequest) |
| `CreateGroup` | Creates a new group. | [operations-1.md](operations-1.md#creategroup) |
| `CreateInstanceProfile` | Creates a new instance profile. | [operations-1.md](operations-1.md#createinstanceprofile) |
| `CreateLoginProfile` | Creates a password for the specified IAM user. | [operations-1.md](operations-1.md#createloginprofile) |
| `CreateOpenIDConnectProvider` | Creates an IAM entity to describe an identity provider (IdP) that supports OpenID Connect (OIDC). | [operations-1.md](operations-1.md#createopenidconnectprovider) |
| `CreatePolicy` | Creates a new managed policy for your Amazon Web Services account. | [operations-1.md](operations-1.md#createpolicy) |
| `CreatePolicyVersion` | Creates a new version of the specified managed policy. | [operations-1.md](operations-1.md#createpolicyversion) |
| `CreateRole` | Creates a new role for your Amazon Web Services account. | [operations-1.md](operations-1.md#createrole) |
| `CreateSAMLProvider` | Creates an IAM resource that describes an identity provider (IdP) that supports SAML 2.0. | [operations-1.md](operations-1.md#createsamlprovider) |
| `CreateServiceLinkedRole` | Creates an IAM role that is linked to a specific Amazon Web Services service. | [operations-1.md](operations-1.md#createservicelinkedrole) |
| `CreateServiceSpecificCredential` | Generates a set of credentials consisting of a user name and password that can be used to access the service specified ... | [operations-1.md](operations-1.md#createservicespecificcredential) |
| `CreateUser` | Creates a new IAM user for your Amazon Web Services account. | [operations-1.md](operations-1.md#createuser) |
| `CreateVirtualMFADevice` | Creates a new virtual MFA device for the Amazon Web Services account. | [operations-1.md](operations-1.md#createvirtualmfadevice) |
| `DeactivateMFADevice` | Deactivates the specified MFA device and removes it from association with the user name for which it was originally ... | [operations-1.md](operations-1.md#deactivatemfadevice) |
| `DeleteAccessKey` | Deletes the access key pair associated with the specified IAM user. | [operations-1.md](operations-1.md#deleteaccesskey) |
| `DeleteAccountAlias` | Deletes the specified Amazon Web Services account alias. | [operations-1.md](operations-1.md#deleteaccountalias) |
| `DeleteAccountPasswordPolicy` | Deletes the password policy for the Amazon Web Services account. | [operations-1.md](operations-1.md#deleteaccountpasswordpolicy) |
| `DeleteGroup` | Deletes the specified IAM group. | [operations-1.md](operations-1.md#deletegroup) |
| `DeleteGroupPolicy` | Deletes the specified inline policy that is embedded in the specified IAM group. | [operations-1.md](operations-1.md#deletegrouppolicy) |
| `DeleteInstanceProfile` | Deletes the specified instance profile. | [operations-1.md](operations-1.md#deleteinstanceprofile) |
| `DeleteLoginProfile` | Deletes the password for the specified IAM user or root user, For more information, see Managing passwords for IAM ... | [operations-1.md](operations-1.md#deleteloginprofile) |
| `DeleteOpenIDConnectProvider` | Deletes an OpenID Connect identity provider (IdP) resource object in IAM. | [operations-1.md](operations-1.md#deleteopenidconnectprovider) |
| `DeletePolicy` | Deletes the specified managed policy. | [operations-1.md](operations-1.md#deletepolicy) |
| `DeletePolicyVersion` | Deletes the specified version from the specified managed policy. | [operations-1.md](operations-1.md#deletepolicyversion) |
| `DeleteRole` | Deletes the specified role. | [operations-1.md](operations-1.md#deleterole) |
| `DeleteRolePermissionsBoundary` | Deletes the permissions boundary for the specified IAM role. | [operations-1.md](operations-1.md#deleterolepermissionsboundary) |
| `DeleteRolePolicy` | Deletes the specified inline policy that is embedded in the specified IAM role. | [operations-1.md](operations-1.md#deleterolepolicy) |
| `DeleteSAMLProvider` | Deletes a SAML provider resource in IAM. | [operations-1.md](operations-1.md#deletesamlprovider) |
| `DeleteSSHPublicKey` | Deletes the specified SSH public key. | [operations-1.md](operations-1.md#deletesshpublickey) |
| `DeleteServerCertificate` | Deletes the specified server certificate. | [operations-1.md](operations-1.md#deleteservercertificate) |
| `DeleteServiceLinkedRole` | Submits a service-linked role deletion request and returns a `DeletionTaskId`, which you can use to check the status of ... | [operations-1.md](operations-1.md#deleteservicelinkedrole) |
| `DeleteServiceSpecificCredential` | Deletes the specified service-specific credential. | [operations-1.md](operations-1.md#deleteservicespecificcredential) |
| `DeleteSigningCertificate` | Deletes a signing certificate associated with the specified IAM user. | [operations-1.md](operations-1.md#deletesigningcertificate) |
| `DeleteUser` | Deletes the specified IAM user. | [operations-1.md](operations-1.md#deleteuser) |
| `DeleteUserPermissionsBoundary` | Deletes the permissions boundary for the specified IAM user. | [operations-1.md](operations-1.md#deleteuserpermissionsboundary) |
| `DeleteUserPolicy` | Deletes the specified inline policy that is embedded in the specified IAM user. | [operations-1.md](operations-1.md#deleteuserpolicy) |
| `DeleteVirtualMFADevice` | Deletes a virtual MFA device. | [operations-1.md](operations-1.md#deletevirtualmfadevice) |
| `DetachGroupPolicy` | Removes the specified managed policy from the specified IAM group. | [operations-2.md](operations-2.md#detachgrouppolicy) |
| `DetachRolePolicy` | Removes the specified managed policy from the specified role. | [operations-2.md](operations-2.md#detachrolepolicy) |
| `DetachUserPolicy` | Removes the specified managed policy from the specified user. | [operations-2.md](operations-2.md#detachuserpolicy) |
| `DisableOrganizationsRootCredentialsManagement` | Disables the management of privileged root user credentials across member accounts in your organization. | [operations-2.md](operations-2.md#disableorganizationsrootcredentialsmanagement) |
| `DisableOrganizationsRootSessions` | Disables root user sessions for privileged tasks across member accounts in your organization. | [operations-2.md](operations-2.md#disableorganizationsrootsessions) |
| `DisableOutboundWebIdentityFederation` | Disables the outbound identity federation feature for your Amazon Web Services account. | [operations-2.md](operations-2.md#disableoutboundwebidentityfederation) |
| `EnableMFADevice` | Enables the specified MFA device and associates it with the specified IAM user. | [operations-2.md](operations-2.md#enablemfadevice) |
| `EnableOrganizationsRootCredentialsManagement` | Enables the management of privileged root user credentials across member accounts in your organization. | [operations-2.md](operations-2.md#enableorganizationsrootcredentialsmanagement) |
| `EnableOrganizationsRootSessions` | Allows the management account or delegated administrator to perform privileged tasks on member accounts in your ... | [operations-2.md](operations-2.md#enableorganizationsrootsessions) |
| `EnableOutboundWebIdentityFederation` | Enables the outbound identity federation feature for your Amazon Web Services account. | [operations-2.md](operations-2.md#enableoutboundwebidentityfederation) |
| `GenerateCredentialReport` | Generates a credential report for the Amazon Web Services account. | [operations-2.md](operations-2.md#generatecredentialreport) |
| `GenerateOrganizationsAccessReport` | Generates a report for service last accessed data for Organizations. | [operations-2.md](operations-2.md#generateorganizationsaccessreport) |
| `GenerateServiceLastAccessedDetails` | Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last used in an ... | [operations-2.md](operations-2.md#generateservicelastaccesseddetails) |
| `GetAccessKeyLastUsed` | Retrieves information about when the specified access key was last used. | [operations-2.md](operations-2.md#getaccesskeylastused) |
| `GetAccountAuthorizationDetails` | Retrieves information about all IAM users, groups, roles, and policies in your Amazon Web Services account, including ... | [operations-2.md](operations-2.md#getaccountauthorizationdetails) |
| `GetAccountPasswordPolicy` | Retrieves the password policy for the Amazon Web Services account. | [operations-2.md](operations-2.md#getaccountpasswordpolicy) |
| `GetAccountProperties` | Retrieves the account-level properties for the caller's Amazon Web Services account. | [operations-2.md](operations-2.md#getaccountproperties) |
| `GetAccountSummary` | Retrieves information about IAM entity usage and IAM quotas in the Amazon Web Services account. | [operations-2.md](operations-2.md#getaccountsummary) |
| `GetContextKeysForCustomPolicy` | Gets a list of all of the context keys referenced in the input policies. | [operations-2.md](operations-2.md#getcontextkeysforcustompolicy) |
| `GetContextKeysForPrincipalPolicy` | Gets a list of all of the context keys referenced in all the IAM policies that are attached to the specified IAM entity. | [operations-2.md](operations-2.md#getcontextkeysforprincipalpolicy) |
| `GetCredentialReport` | Retrieves a credential report for the Amazon Web Services account. | [operations-2.md](operations-2.md#getcredentialreport) |
| `GetDelegationRequest` | Retrieves information about a specific delegation request. | [operations-2.md](operations-2.md#getdelegationrequest) |
| `GetGroup` | Returns a list of IAM users that are in the specified IAM group. | [operations-2.md](operations-2.md#getgroup) |
| `GetGroupPolicy` | Retrieves the specified inline policy document that is embedded in the specified IAM group. | [operations-2.md](operations-2.md#getgrouppolicy) |
| `GetHumanReadableSummary` | Retrieves a human readable summary for a given entity. | [operations-2.md](operations-2.md#gethumanreadablesummary) |
| `GetInstanceProfile` | Retrieves information about the specified instance profile, including the instance profile's path, GUID, ARN, and role. | [operations-2.md](operations-2.md#getinstanceprofile) |
| `GetLoginProfile` | Retrieves the user name for the specified IAM user. | [operations-2.md](operations-2.md#getloginprofile) |
| `GetMFADevice` | Retrieves information about an MFA device for a specified user. | [operations-2.md](operations-2.md#getmfadevice) |
| `GetOpenIDConnectProvider` | Returns information about the specified OpenID Connect (OIDC) provider resource object in IAM. | [operations-2.md](operations-2.md#getopenidconnectprovider) |
| `GetOrganizationsAccessReport` | Retrieves the service last accessed data report for Organizations that was previously generated using the ... | [operations-2.md](operations-2.md#getorganizationsaccessreport) |
| `GetOutboundWebIdentityFederationInfo` | Retrieves the configuration information for the outbound identity federation feature in your Amazon Web Services ... | [operations-2.md](operations-2.md#getoutboundwebidentityfederationinfo) |
| `GetPolicy` | Retrieves information about the specified managed policy, including the policy's default version and the total number ... | [operations-2.md](operations-2.md#getpolicy) |
| `GetPolicyVersion` | Retrieves information about the specified version of the specified managed policy, including the policy document. | [operations-2.md](operations-2.md#getpolicyversion) |
| `GetRole` | Retrieves information about the specified role, including the role's path, GUID, ARN, and the role's trust policy that ... | [operations-2.md](operations-2.md#getrole) |
| `GetRolePolicy` | Retrieves the specified inline policy document that is embedded with the specified IAM role. | [operations-2.md](operations-2.md#getrolepolicy) |
| `GetRoleTemplateVersion` | Retrieves information about a version of the specified role template. | [operations-2.md](operations-2.md#getroletemplateversion) |
| `GetSAMLProvider` | Returns the SAML provider metadocument that was uploaded when the IAM SAML provider resource object was created or ... | [operations-2.md](operations-2.md#getsamlprovider) |
| `GetSSHPublicKey` | Retrieves the specified SSH public key, including metadata about the key. | [operations-2.md](operations-2.md#getsshpublickey) |
| `GetServerCertificate` | Retrieves information about the specified server certificate stored in IAM. | [operations-2.md](operations-2.md#getservercertificate) |
| `GetServiceLastAccessedDetails` | Retrieves a service last accessed report that was created using the `GenerateServiceLastAccessedDetails` operation. | [operations-2.md](operations-2.md#getservicelastaccesseddetails) |
| `GetServiceLastAccessedDetailsWithEntities` | After you generate a group or policy report using the `GenerateServiceLastAccessedDetails` operation, you can use the ... | [operations-2.md](operations-2.md#getservicelastaccesseddetailswithentities) |
| `GetServiceLinkedRoleDeletionStatus` | Retrieves the status of your service-linked role deletion. | [operations-2.md](operations-2.md#getservicelinkedroledeletionstatus) |
| `GetUser` | Retrieves information about the specified IAM user, including the user's creation date, path, unique ID, and ARN. | [operations-2.md](operations-2.md#getuser) |
| `GetUserPolicy` | Retrieves the specified inline policy document that is embedded in the specified IAM user. | [operations-2.md](operations-2.md#getuserpolicy) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `iam`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `iam`. | [shapes-2.md](shapes-2.md) |
