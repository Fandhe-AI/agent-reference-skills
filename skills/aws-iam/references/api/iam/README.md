# AWS Identity and Access Management API (iam)

| Name | Description | Path |
|---|---|---|
| `AcceptDelegationRequest` | Accepts a delegation request, granting the requested temporary access. | [operations-1.md](operations-1.md#acceptdelegationrequest) |
| `AcquireRole` | Acquires an IAM role from the specified role template, creating the role if it does not already exist in the account. | [operations-1.md](operations-1.md#acquirerole) |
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
| `CreateWorkloadIdentityProvider` | Creates a workload identity provider in your account or in your organization, according to `ResourceScope`. | [operations-4.md](operations-4.md#createworkloadidentityprovider) |
| `CreateWorkloadIdentityProviderOutboundSigner` | Attaches an Amazon Web Services Private CA certificate authority to a workload identity provider as an X.509 outbound ... | [operations-4.md](operations-4.md#createworkloadidentityprovideroutboundsigner) |
| `CreateWorkloadIdentityTemplate` | Creates a workload identity template under a workload identity provider. | [operations-4.md](operations-4.md#createworkloadidentitytemplate) |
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
| `DeleteWorkloadIdentityProvider` | Deletes a workload identity provider. | [operations-4.md](operations-4.md#deleteworkloadidentityprovider) |
| `DeleteWorkloadIdentityProviderOutboundSigner` | Permanently removes one X.509 outbound signer entry from a workload identity provider. | [operations-4.md](operations-4.md#deleteworkloadidentityprovideroutboundsigner) |
| `DeleteWorkloadIdentityProviderResourcePolicy` | Removes the resource policy from a workload identity provider and leaves the provider in place. | [operations-5.md](operations-5.md#deleteworkloadidentityproviderresourcepolicy) |
| `DeleteWorkloadIdentityTemplate` | Deletes a workload identity template, addressed by its own ARN. | [operations-5.md](operations-5.md#deleteworkloadidentitytemplate) |
| `DeleteWorkloadIdentityTemplateAttestationPolicy` | Removes a workload identity template's attestation policy and leaves the template itself in place. | [operations-5.md](operations-5.md#deleteworkloadidentitytemplateattestationpolicy) |
| `DetachGroupPolicy` | Removes the specified managed policy from the specified IAM group. | [operations-2.md](operations-2.md#detachgrouppolicy) |
| `DetachRolePolicy` | Removes the specified managed policy from the specified role. | [operations-2.md](operations-2.md#detachrolepolicy) |
| `DetachUserPolicy` | Removes the specified managed policy from the specified user. | [operations-2.md](operations-2.md#detachuserpolicy) |
| `DisableOrganizationLevelResources` | Disables your organization's ability to create organization-level resources. | [operations-5.md](operations-5.md#disableorganizationlevelresources) |
| `DisableOrganizationsRootCredentialsManagement` | Disables the management of privileged root user credentials across member accounts in your organization. | [operations-2.md](operations-2.md#disableorganizationsrootcredentialsmanagement) |
| `DisableOrganizationsRootSessions` | Disables root user sessions for privileged tasks across member accounts in your organization. | [operations-2.md](operations-2.md#disableorganizationsrootsessions) |
| `DisableOutboundWebIdentityFederation` | Disables the outbound identity federation feature for your Amazon Web Services account. | [operations-2.md](operations-2.md#disableoutboundwebidentityfederation) |
| `DisableWorkloadIdentityProviderOutboundSigner` | Immediately stops a workload identity provider from issuing X.509 credentials. | [operations-5.md](operations-5.md#disableworkloadidentityprovideroutboundsigner) |
| `EnableMFADevice` | Enables the specified MFA device and associates it with the specified IAM user. | [operations-2.md](operations-2.md#enablemfadevice) |
| `EnableOrganizationLevelResources` | Enables your organization to create organization-level resources. | [operations-5.md](operations-5.md#enableorganizationlevelresources) |
| `EnableOrganizationsRootCredentialsManagement` | Enables the management of privileged root user credentials across member accounts in your organization. | [operations-2.md](operations-2.md#enableorganizationsrootcredentialsmanagement) |
| `EnableOrganizationsRootSessions` | Allows the management account or delegated administrator to perform privileged tasks on member accounts in your ... | [operations-2.md](operations-2.md#enableorganizationsrootsessions) |
| `EnableOutboundWebIdentityFederation` | Enables the outbound identity federation feature for your Amazon Web Services account. | [operations-2.md](operations-2.md#enableoutboundwebidentityfederation) |
| `EnableWorkloadIdentityProviderOutboundSigner` | Resumes X.509 signing that was stopped with DisableWorkloadIdentityProviderOutboundSigner. | [operations-5.md](operations-5.md#enableworkloadidentityprovideroutboundsigner) |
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
| `GetWorkloadIdentityProvider` | Retrieves a workload identity provider by ARN, including its tags and its outbound signers. | [operations-5.md](operations-5.md#getworkloadidentityprovider) |
| `GetWorkloadIdentityProviderDeletionStatus` | Reads the status of the deletion whose identifier DeleteWorkloadIdentityProvider returned. | [operations-5.md](operations-5.md#getworkloadidentityproviderdeletionstatus) |
| `GetWorkloadIdentityProviderResourcePolicy` | Reads the resource policy on a workload identity provider. | [operations-5.md](operations-5.md#getworkloadidentityproviderresourcepolicy) |
| `GetWorkloadIdentityTemplate` | Retrieves a workload identity template, including its tags, addressed by its own ARN rather than by any name. | [operations-5.md](operations-5.md#getworkloadidentitytemplate) |
| `GetWorkloadIdentityTemplateAttestationPolicy` | Retrieves a workload identity template's attestation policy. | [operations-5.md](operations-5.md#getworkloadidentitytemplateattestationpolicy) |
| `ListAccessKeys` | Returns information about the access key IDs associated with the specified IAM user. | [operations-3.md](operations-3.md#listaccesskeys) |
| `ListAccountAliases` | Lists the account alias associated with the Amazon Web Services account (Note: you can have only one). | [operations-3.md](operations-3.md#listaccountaliases) |
| `ListAttachedGroupPolicies` | Lists all managed policies that are attached to the specified IAM group. | [operations-3.md](operations-3.md#listattachedgrouppolicies) |
| `ListAttachedRolePolicies` | Lists all managed policies that are attached to the specified IAM role. | [operations-3.md](operations-3.md#listattachedrolepolicies) |
| `ListAttachedUserPolicies` | Lists all managed policies that are attached to the specified IAM user. | [operations-3.md](operations-3.md#listattacheduserpolicies) |
| `ListDelegationRequests` | Lists delegation requests based on the specified criteria. | [operations-3.md](operations-3.md#listdelegationrequests) |
| `ListEntitiesForPolicy` | Lists all IAM users, groups, and roles that the specified managed policy is attached to. | [operations-3.md](operations-3.md#listentitiesforpolicy) |
| `ListGroupPolicies` | Lists the names of the inline policies that are embedded in the specified IAM group. | [operations-3.md](operations-3.md#listgrouppolicies) |
| `ListGroups` | Lists the IAM groups that have the specified path prefix. | [operations-3.md](operations-3.md#listgroups) |
| `ListGroupsForUser` | Lists the IAM groups that the specified IAM user belongs to. | [operations-3.md](operations-3.md#listgroupsforuser) |
| `ListInstanceProfileTags` | Lists the tags that are attached to the specified IAM instance profile. | [operations-3.md](operations-3.md#listinstanceprofiletags) |
| `ListInstanceProfiles` | Lists the instance profiles that have the specified path prefix. | [operations-3.md](operations-3.md#listinstanceprofiles) |
| `ListInstanceProfilesForRole` | Lists the instance profiles that have the specified associated IAM role. | [operations-3.md](operations-3.md#listinstanceprofilesforrole) |
| `ListMFADeviceTags` | Lists the tags that are attached to the specified IAM virtual multi-factor authentication (MFA) device. | [operations-3.md](operations-3.md#listmfadevicetags) |
| `ListMFADevices` | Lists the MFA devices for an IAM user. | [operations-3.md](operations-3.md#listmfadevices) |
| `ListOpenIDConnectProviderTags` | Lists the tags that are attached to the specified OpenID Connect (OIDC)-compatible identity provider. | [operations-3.md](operations-3.md#listopenidconnectprovidertags) |
| `ListOpenIDConnectProviders` | Lists information about the IAM OpenID Connect (OIDC) provider resource objects defined in the Amazon Web Services ... | [operations-3.md](operations-3.md#listopenidconnectproviders) |
| `ListOrganizationsFeatures` | Lists the centralized root access features enabled for your organization. | [operations-3.md](operations-3.md#listorganizationsfeatures) |
| `ListPolicies` | Lists all the managed policies that are available in your Amazon Web Services account, including your own ... | [operations-3.md](operations-3.md#listpolicies) |
| `ListPoliciesGrantingServiceAccess` | Retrieves a list of policies that the IAM identity (user, group, or role) can use to access each specified service. | [operations-3.md](operations-3.md#listpoliciesgrantingserviceaccess) |
| `ListPolicyTags` | Lists the tags that are attached to the specified IAM customer managed policy. | [operations-3.md](operations-3.md#listpolicytags) |
| `ListPolicyVersions` | Lists information about the versions of the specified managed policy, including the version that is currently set as ... | [operations-3.md](operations-3.md#listpolicyversions) |
| `ListRolePolicies` | Lists the names of the inline policies that are embedded in the specified IAM role. | [operations-3.md](operations-3.md#listrolepolicies) |
| `ListRoleTags` | Lists the tags that are attached to the specified role. | [operations-3.md](operations-3.md#listroletags) |
| `ListRoles` | Lists the IAM roles that have the specified path prefix. | [operations-3.md](operations-3.md#listroles) |
| `ListSAMLProviderTags` | Lists the tags that are attached to the specified Security Assertion Markup Language (SAML) identity provider. | [operations-3.md](operations-3.md#listsamlprovidertags) |
| `ListSAMLProviders` | Lists the SAML provider resource objects defined in IAM in the account. | [operations-3.md](operations-3.md#listsamlproviders) |
| `ListSSHPublicKeys` | Returns information about the SSH public keys associated with the specified IAM user. | [operations-3.md](operations-3.md#listsshpublickeys) |
| `ListServerCertificateTags` | Lists the tags that are attached to the specified IAM server certificate. | [operations-3.md](operations-3.md#listservercertificatetags) |
| `ListServerCertificates` | Lists the server certificates stored in IAM that have the specified path prefix. | [operations-3.md](operations-3.md#listservercertificates) |
| `ListServiceSpecificCredentials` | Returns information about the service-specific credentials associated with the specified IAM user. | [operations-3.md](operations-3.md#listservicespecificcredentials) |
| `ListSigningCertificates` | Returns information about the signing certificates associated with the specified IAM user. | [operations-3.md](operations-3.md#listsigningcertificates) |
| `ListUserPolicies` | Lists the names of the inline policies embedded in the specified IAM user. | [operations-3.md](operations-3.md#listuserpolicies) |
| `ListUserTags` | Lists the tags that are attached to the specified IAM user. | [operations-3.md](operations-3.md#listusertags) |
| `ListUsers` | Lists the IAM users that have the specified path prefix. | [operations-3.md](operations-3.md#listusers) |
| `ListVirtualMFADevices` | Lists the virtual MFA devices defined in the Amazon Web Services account by assignment status. | [operations-3.md](operations-3.md#listvirtualmfadevices) |
| `ListWorkloadIdentityProviderOutboundSigners` | Lists every outbound signer of a workload identity provider: X.509 and JWT, in every status, including retired ... | [operations-5.md](operations-5.md#listworkloadidentityprovideroutboundsigners) |
| `ListWorkloadIdentityProviderTags` | Lists the tags that are attached to the specified workload identity provider. | [operations-5.md](operations-5.md#listworkloadidentityprovidertags) |
| `ListWorkloadIdentityProviders` | Lists the workload identity providers in one collection. | [operations-5.md](operations-5.md#listworkloadidentityproviders) |
| `ListWorkloadIdentityTemplateTags` | Lists the tags that are attached to the specified workload identity template. | [operations-5.md](operations-5.md#listworkloadidentitytemplatetags) |
| `ListWorkloadIdentityTemplates` | Lists the workload identity templates under a workload identity provider. | [operations-5.md](operations-5.md#listworkloadidentitytemplates) |
| `PutAccountProperties` | Sets account-level properties for the caller's Amazon Web Services account. | [operations-3.md](operations-3.md#putaccountproperties) |
| `PutGroupPolicy` | Adds or updates an inline policy document that is embedded in the specified IAM group. | [operations-3.md](operations-3.md#putgrouppolicy) |
| `PutRolePermissionsBoundary` | Adds or updates the policy that is specified as the IAM role's permissions boundary. | [operations-3.md](operations-3.md#putrolepermissionsboundary) |
| `PutRolePolicy` | Adds or updates an inline policy document that is embedded in the specified IAM role. | [operations-3.md](operations-3.md#putrolepolicy) |
| `PutUserPermissionsBoundary` | Adds or updates the policy that is specified as the IAM user's permissions boundary. | [operations-3.md](operations-3.md#putuserpermissionsboundary) |
| `PutUserPolicy` | Adds or updates an inline policy document that is embedded in the specified IAM user. | [operations-4.md](operations-4.md#putuserpolicy) |
| `PutWorkloadIdentityProviderResourcePolicy` | Attaches a resource policy to a workload identity provider, or replaces the one attached. | [operations-5.md](operations-5.md#putworkloadidentityproviderresourcepolicy) |
| `PutWorkloadIdentityTemplateAttestationPolicy` | Sets a workload identity template's attestation policy. | [operations-5.md](operations-5.md#putworkloadidentitytemplateattestationpolicy) |
| `RejectDelegationRequest` | Rejects a delegation request, denying the requested temporary access. | [operations-4.md](operations-4.md#rejectdelegationrequest) |
| `RemoveClientIDFromOpenIDConnectProvider` | Removes the specified client ID (also known as audience) from the list of client IDs registered for the specified IAM ... | [operations-4.md](operations-4.md#removeclientidfromopenidconnectprovider) |
| `RemoveRoleFromInstanceProfile` | Removes the specified IAM role from the specified Amazon EC2 instance profile. | [operations-4.md](operations-4.md#removerolefrominstanceprofile) |
| `RemoveUserFromGroup` | Removes the specified user from the specified group. | [operations-4.md](operations-4.md#removeuserfromgroup) |
| `ResetServiceSpecificCredential` | Resets the password for a service-specific credential. | [operations-4.md](operations-4.md#resetservicespecificcredential) |
| `ResyncMFADevice` | Synchronizes the specified MFA device with its IAM resource object on the Amazon Web Services servers. | [operations-4.md](operations-4.md#resyncmfadevice) |
| `SendDelegationToken` | Sends the exchange token for an accepted delegation request. | [operations-4.md](operations-4.md#senddelegationtoken) |
| `SetDefaultPolicyVersion` | Sets the specified version of the specified policy as the policy's default (operative) version. | [operations-4.md](operations-4.md#setdefaultpolicyversion) |
| `SetSecurityTokenServicePreferences` | Sets the specified version of the global endpoint token as the token version used for the Amazon Web Services account. | [operations-4.md](operations-4.md#setsecuritytokenservicepreferences) |
| `SimulateCustomPolicy` | Simulate how a set of IAM policies and optionally a resource-based policy works with a list of API operations and ... | [operations-4.md](operations-4.md#simulatecustompolicy) |
| `SimulatePrincipalPolicy` | Simulate how a set of IAM policies attached to an IAM entity works with a list of API operations and Amazon Web ... | [operations-4.md](operations-4.md#simulateprincipalpolicy) |
| `TagInstanceProfile` | Adds one or more tags to an IAM instance profile. | [operations-4.md](operations-4.md#taginstanceprofile) |
| `TagMFADevice` | Adds one or more tags to an IAM virtual multi-factor authentication (MFA) device. | [operations-4.md](operations-4.md#tagmfadevice) |
| `TagOpenIDConnectProvider` | Adds one or more tags to an OpenID Connect (OIDC)-compatible identity provider. | [operations-4.md](operations-4.md#tagopenidconnectprovider) |
| `TagPolicy` | Adds one or more tags to an IAM customer managed policy. | [operations-4.md](operations-4.md#tagpolicy) |
| `TagRole` | Adds one or more tags to an IAM role. | [operations-4.md](operations-4.md#tagrole) |
| `TagSAMLProvider` | Adds one or more tags to a Security Assertion Markup Language (SAML) identity provider. | [operations-4.md](operations-4.md#tagsamlprovider) |
| `TagServerCertificate` | Adds one or more tags to an IAM server certificate. | [operations-4.md](operations-4.md#tagservercertificate) |
| `TagUser` | Adds one or more tags to an IAM user. | [operations-4.md](operations-4.md#taguser) |
| `TagWorkloadIdentityProvider` | Adds tags to the specified workload identity provider. | [operations-5.md](operations-5.md#tagworkloadidentityprovider) |
| `TagWorkloadIdentityTemplate` | Adds tags to the specified workload identity template. | [operations-5.md](operations-5.md#tagworkloadidentitytemplate) |
| `UntagInstanceProfile` | Removes the specified tags from the IAM instance profile. | [operations-4.md](operations-4.md#untaginstanceprofile) |
| `UntagMFADevice` | Removes the specified tags from the IAM virtual multi-factor authentication (MFA) device. | [operations-4.md](operations-4.md#untagmfadevice) |
| `UntagOpenIDConnectProvider` | Removes the specified tags from the specified OpenID Connect (OIDC)-compatible identity provider in IAM. | [operations-4.md](operations-4.md#untagopenidconnectprovider) |
| `UntagPolicy` | Removes the specified tags from the customer managed policy. | [operations-4.md](operations-4.md#untagpolicy) |
| `UntagRole` | Removes the specified tags from the role. | [operations-4.md](operations-4.md#untagrole) |
| `UntagSAMLProvider` | Removes the specified tags from the specified Security Assertion Markup Language (SAML) identity provider in IAM. | [operations-4.md](operations-4.md#untagsamlprovider) |
| `UntagServerCertificate` | Removes the specified tags from the IAM server certificate. | [operations-4.md](operations-4.md#untagservercertificate) |
| `UntagUser` | Removes the specified tags from the user. | [operations-4.md](operations-4.md#untaguser) |
| `UntagWorkloadIdentityProvider` | Removes the specified tag keys from the workload identity provider. | [operations-5.md](operations-5.md#untagworkloadidentityprovider) |
| `UntagWorkloadIdentityTemplate` | Removes the specified tag keys from the workload identity template. | [operations-5.md](operations-5.md#untagworkloadidentitytemplate) |
| `UpdateAccessKey` | Changes the status of the specified access key from Active to Inactive, or vice versa. | [operations-4.md](operations-4.md#updateaccesskey) |
| `UpdateAccountPasswordPolicy` | Updates the password policy settings for the Amazon Web Services account. | [operations-4.md](operations-4.md#updateaccountpasswordpolicy) |
| `UpdateAssumeRolePolicy` | Updates the policy that grants an IAM entity permission to assume a role. | [operations-4.md](operations-4.md#updateassumerolepolicy) |
| `UpdateDelegationRequest` | Updates an existing delegation request with additional information. | [operations-4.md](operations-4.md#updatedelegationrequest) |
| `UpdateGroup` | Updates the name and/or the path of the specified IAM group. | [operations-4.md](operations-4.md#updategroup) |
| `UpdateLoginProfile` | Changes the password or the maximum sign-in session duration for the specified IAM user. | [operations-4.md](operations-4.md#updateloginprofile) |
| `UpdateOpenIDConnectProvider` | Updates the configuration of an existing IAM OpenID Connect (OIDC) identity provider resource object. | [operations-4.md](operations-4.md#updateopenidconnectprovider) |
| `UpdateOpenIDConnectProviderThumbprint` | Replaces the existing list of server certificate thumbprints associated with an OpenID Connect (OIDC) provider resource ... | [operations-4.md](operations-4.md#updateopenidconnectproviderthumbprint) |
| `UpdateRole` | Updates the description, maximum session duration, or maximum sign-in session duration of a role. | [operations-4.md](operations-4.md#updaterole) |
| `UpdateRoleDescription` | Use UpdateRole instead. | [operations-4.md](operations-4.md#updateroledescription) |
| `UpdateSAMLProvider` | Updates the metadata document, SAML encryption settings, and private keys for an existing SAML provider. | [operations-4.md](operations-4.md#updatesamlprovider) |
| `UpdateSSHPublicKey` | Sets the status of an IAM user's SSH public key to active or inactive. | [operations-4.md](operations-4.md#updatesshpublickey) |
| `UpdateServerCertificate` | Updates the name and/or the path of the specified server certificate stored in IAM. | [operations-4.md](operations-4.md#updateservercertificate) |
| `UpdateServiceSpecificCredential` | Sets the status of a service-specific credential to `Active` or `Inactive`. | [operations-4.md](operations-4.md#updateservicespecificcredential) |
| `UpdateSigningCertificate` | Changes the status of the specified user signing certificate from active to disabled, or vice versa. | [operations-4.md](operations-4.md#updatesigningcertificate) |
| `UpdateUser` | Updates the name and/or the path of the specified IAM user. | [operations-4.md](operations-4.md#updateuser) |
| `UpdateWorkloadIdentityProviderOutboundSigner` | Rotates the X.509 outbound signer in a slot to a different Amazon Web Services Private CA certificate authority with ... | [operations-5.md](operations-5.md#updateworkloadidentityprovideroutboundsigner) |
| `UploadSSHPublicKey` | Uploads an SSH public key and associates it with the specified IAM user. | [operations-4.md](operations-4.md#uploadsshpublickey) |
| `UploadServerCertificate` | Uploads a server certificate entity for the Amazon Web Services account. | [operations-4.md](operations-4.md#uploadservercertificate) |
| `UploadSigningCertificate` | Uploads an X.509 signing certificate and associates it with the specified IAM user. | [operations-4.md](operations-4.md#uploadsigningcertificate) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `iam`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `iam`. | [shapes-2.md](shapes-2.md) |

## Notes

- Interim update: this service is being updated in two steps. [operations-1.md](operations-1.md), [operations-2.md](operations-2.md), [operations-3.md](operations-3.md), [operations-4.md](operations-4.md), [shapes-1.md](shapes-1.md), [shapes-2.md](shapes-2.md) mix two revisions: the sections named in the "Interim update" line of each page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7, and the rest of each page follows its Source lines.
