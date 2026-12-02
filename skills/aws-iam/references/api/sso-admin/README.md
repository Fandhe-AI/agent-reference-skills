# AWS Single Sign-On Admin API (sso-admin)

| Name | Description | Path |
|---|---|---|
| `AddRegion` | Adds a Region to an IAM Identity Center instance. | [operations-1.md](operations-1.md#addregion) |
| `AttachCustomerManagedPolicyReferenceToPermissionSet` | Attaches the specified customer managed policy to the specified PermissionSet. | [operations-1.md](operations-1.md#attachcustomermanagedpolicyreferencetopermissionset) |
| `AttachManagedPolicyToPermissionSet` | Attaches an Amazon Web Services managed policy ARN to a permission set. | [operations-1.md](operations-1.md#attachmanagedpolicytopermissionset) |
| `CreateAccountAssignment` | Assigns access to a principal for a specified Amazon Web Services account using a specified permission set. | [operations-1.md](operations-1.md#createaccountassignment) |
| `CreateApplication` | Creates an OAuth 2.0 customer managed application in IAM Identity Center for the given application provider. | [operations-1.md](operations-1.md#createapplication) |
| `CreateApplicationAssignment` | Grant application access to a user or group. | [operations-1.md](operations-1.md#createapplicationassignment) |
| `CreateInstance` | Creates an instance of IAM Identity Center for a standalone Amazon Web Services account that is not managed by ... | [operations-1.md](operations-1.md#createinstance) |
| `CreateInstanceAccessControlAttributeConfiguration` | Enables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance. | [operations-1.md](operations-1.md#createinstanceaccesscontrolattributeconfiguration) |
| `CreatePermissionSet` | Creates a permission set within a specified IAM Identity Center instance. | [operations-1.md](operations-1.md#createpermissionset) |
| `CreateTrustedTokenIssuer` | Creates a connection to a trusted token issuer in an instance of IAM Identity Center. | [operations-1.md](operations-1.md#createtrustedtokenissuer) |
| `DeleteAccountAssignment` | Deletes a principal's access from a specified Amazon Web Services account using a specified permission set. | [operations-1.md](operations-1.md#deleteaccountassignment) |
| `DeleteApplication` | Deletes the association with the application. | [operations-1.md](operations-1.md#deleteapplication) |
| `DeleteApplicationAccessScope` | Deletes an IAM Identity Center access scope from an application. | [operations-1.md](operations-1.md#deleteapplicationaccessscope) |
| `DeleteApplicationAssignment` | Revoke application access to an application by deleting application assignments for a user or group. | [operations-1.md](operations-1.md#deleteapplicationassignment) |
| `DeleteApplicationAuthenticationMethod` | Deletes an authentication method from an application. | [operations-1.md](operations-1.md#deleteapplicationauthenticationmethod) |
| `DeleteApplicationGrant` | Deletes a grant from an application. | [operations-1.md](operations-1.md#deleteapplicationgrant) |
| `DeleteInlinePolicyFromPermissionSet` | Deletes the inline policy from a specified permission set. | [operations-1.md](operations-1.md#deleteinlinepolicyfrompermissionset) |
| `DeleteInstance` | Deletes the instance of IAM Identity Center. | [operations-1.md](operations-1.md#deleteinstance) |
| `DeleteInstanceAccessControlAttributeConfiguration` | Disables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance and deletes ... | [operations-1.md](operations-1.md#deleteinstanceaccesscontrolattributeconfiguration) |
| `DeletePermissionSet` | Deletes the specified permission set. | [operations-1.md](operations-1.md#deletepermissionset) |
| `DeletePermissionsBoundaryFromPermissionSet` | Deletes the permissions boundary from a specified PermissionSet. | [operations-1.md](operations-1.md#deletepermissionsboundaryfrompermissionset) |
| `DeleteTrustedTokenIssuer` | Deletes a trusted token issuer configuration from an instance of IAM Identity Center. | [operations-1.md](operations-1.md#deletetrustedtokenissuer) |
| `DescribeAccountAssignmentCreationStatus` | Describes the status of the assignment creation request. | [operations-1.md](operations-1.md#describeaccountassignmentcreationstatus) |
| `DescribeAccountAssignmentDeletionStatus` | Describes the status of the assignment deletion request. | [operations-1.md](operations-1.md#describeaccountassignmentdeletionstatus) |
| `DescribeApplication` | Retrieves the details of an application associated with an instance of IAM Identity Center. | [operations-1.md](operations-1.md#describeapplication) |
| `DescribeApplicationAssignment` | Retrieves a direct assignment of a user or group to an application. | [operations-1.md](operations-1.md#describeapplicationassignment) |
| `DescribeApplicationProvider` | Retrieves details about a provider that can be used to connect an Amazon Web Services managed application or customer ... | [operations-1.md](operations-1.md#describeapplicationprovider) |
| `DescribeInstance` | Returns the details of an instance of IAM Identity Center. | [operations-1.md](operations-1.md#describeinstance) |
| `DescribeInstanceAccessControlAttributeConfiguration` | Returns the list of IAM Identity Center identity store attributes that have been configured to work with ... | [operations-1.md](operations-1.md#describeinstanceaccesscontrolattributeconfiguration) |
| `DescribePermissionSet` | Gets the details of the permission set. | [operations-1.md](operations-1.md#describepermissionset) |
| `DescribePermissionSetProvisioningStatus` | Describes the status for the given permission set provisioning request. | [operations-1.md](operations-1.md#describepermissionsetprovisioningstatus) |
| `DescribeRegion` | Retrieves details about a specific Region enabled in an IAM Identity Center instance. | [operations-1.md](operations-1.md#describeregion) |
| `DescribeTrustedTokenIssuer` | Retrieves details about a trusted token issuer configuration stored in an instance of IAM Identity Center. | [operations-1.md](operations-1.md#describetrustedtokenissuer) |
| `DetachCustomerManagedPolicyReferenceFromPermissionSet` | Detaches the specified customer managed policy from the specified PermissionSet. | [operations-1.md](operations-1.md#detachcustomermanagedpolicyreferencefrompermissionset) |
| `DetachManagedPolicyFromPermissionSet` | Detaches the attached Amazon Web Services managed policy ARN from the specified permission set. | [operations-1.md](operations-1.md#detachmanagedpolicyfrompermissionset) |
| `GetApplicationAccessScope` | Retrieves the authorized targets for an IAM Identity Center access scope for an application. | [operations-1.md](operations-1.md#getapplicationaccessscope) |
| `GetApplicationAssignmentConfiguration` | Retrieves the configuration of PutApplicationAssignmentConfiguration. | [operations-1.md](operations-1.md#getapplicationassignmentconfiguration) |
| `GetApplicationAuthenticationMethod` | Retrieves details about an authentication method used by an application. | [operations-1.md](operations-1.md#getapplicationauthenticationmethod) |
| `GetApplicationGrant` | Retrieves details about an application grant. | [operations-1.md](operations-1.md#getapplicationgrant) |
| `GetApplicationSessionConfiguration` | Retrieves the session configuration for an application in IAM Identity Center. | [operations-1.md](operations-1.md#getapplicationsessionconfiguration) |
| `GetInlinePolicyForPermissionSet` | Obtains the inline policy assigned to the permission set. | [operations-1.md](operations-1.md#getinlinepolicyforpermissionset) |
| `GetPermissionsBoundaryForPermissionSet` | Obtains the permissions boundary for a specified PermissionSet. | [operations-1.md](operations-1.md#getpermissionsboundaryforpermissionset) |
| `ListAccountAssignmentCreationStatus` | Lists the status of the Amazon Web Services account assignment creation requests for a specified IAM Identity Center ... | [operations-1.md](operations-1.md#listaccountassignmentcreationstatus) |
| `ListAccountAssignmentDeletionStatus` | Lists the status of the Amazon Web Services account assignment deletion requests for a specified IAM Identity Center ... | [operations-1.md](operations-1.md#listaccountassignmentdeletionstatus) |
| `ListAccountAssignments` | Lists the assignee of the specified Amazon Web Services account with the specified permission set. | [operations-1.md](operations-1.md#listaccountassignments) |
| `ListAccountAssignmentsForPrincipal` | Retrieves a list of the IAM Identity Center associated Amazon Web Services accounts that the principal has access to. | [operations-1.md](operations-1.md#listaccountassignmentsforprincipal) |
| `ListAccountsForProvisionedPermissionSet` | Lists all the Amazon Web Services accounts where the specified permission set is provisioned. | [operations-1.md](operations-1.md#listaccountsforprovisionedpermissionset) |
| `ListApplicationAccessScopes` | Lists the access scopes and authorized targets associated with an application. | [operations-1.md](operations-1.md#listapplicationaccessscopes) |
| `ListApplicationAssignments` | Lists Amazon Web Services account users that are assigned to an application. | [operations-1.md](operations-1.md#listapplicationassignments) |
| `ListApplicationAssignmentsForPrincipal` | Lists the applications to which a specified principal is assigned. | [operations-1.md](operations-1.md#listapplicationassignmentsforprincipal) |
| `ListApplicationAuthenticationMethods` | Lists all of the authentication methods supported by the specified application. | [operations-1.md](operations-1.md#listapplicationauthenticationmethods) |
| `ListApplicationGrants` | List the grants associated with an application. | [operations-1.md](operations-1.md#listapplicationgrants) |
| `ListApplicationProviders` | Lists the application providers configured in the IAM Identity Center identity store. | [operations-1.md](operations-1.md#listapplicationproviders) |
| `ListApplications` | Lists all applications associated with the instance of IAM Identity Center. | [operations-1.md](operations-1.md#listapplications) |
| `ListCustomerManagedPolicyReferencesInPermissionSet` | Lists all customer managed policies attached to a specified PermissionSet. | [operations-1.md](operations-1.md#listcustomermanagedpolicyreferencesinpermissionset) |
| `ListInstances` | Lists the details of the organization and account instances of IAM Identity Center that were created in or visible to ... | [operations-1.md](operations-1.md#listinstances) |
| `ListManagedPoliciesInPermissionSet` | Lists the Amazon Web Services managed policy that is attached to a specified permission set. | [operations-1.md](operations-1.md#listmanagedpoliciesinpermissionset) |
| `ListPermissionSetProvisioningStatus` | Lists the status of the permission set provisioning requests for a specified IAM Identity Center instance. | [operations-1.md](operations-1.md#listpermissionsetprovisioningstatus) |
| `ListPermissionSets` | Lists the PermissionSets in an IAM Identity Center instance. | [operations-1.md](operations-1.md#listpermissionsets) |
| `ListPermissionSetsProvisionedToAccount` | Lists all the permission sets that are provisioned to a specified Amazon Web Services account. | [operations-2.md](operations-2.md#listpermissionsetsprovisionedtoaccount) |
| `ListRegions` | Lists all enabled Regions of an IAM Identity Center instance, including those that are being added or removed. | [operations-2.md](operations-2.md#listregions) |
| `ListTagsForResource` | Lists the tags that are attached to a specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTrustedTokenIssuers` | Lists all the trusted token issuers configured in an instance of IAM Identity Center. | [operations-2.md](operations-2.md#listtrustedtokenissuers) |
| `ProvisionPermissionSet` | The process by which a specified permission set is provisioned to the specified target. | [operations-2.md](operations-2.md#provisionpermissionset) |
| `PutApplicationAccessScope` | Adds or updates the list of authorized targets for an IAM Identity Center access scope for an application. | [operations-2.md](operations-2.md#putapplicationaccessscope) |
| `PutApplicationAssignmentConfiguration` | Configure how users gain access to an application. | [operations-2.md](operations-2.md#putapplicationassignmentconfiguration) |
| `PutApplicationAuthenticationMethod` | Adds or updates an authentication method for an application. | [operations-2.md](operations-2.md#putapplicationauthenticationmethod) |
| `PutApplicationGrant` | Creates a configuration for an application to use grants. | [operations-2.md](operations-2.md#putapplicationgrant) |
| `PutApplicationSessionConfiguration` | Updates the session configuration for an application in IAM Identity Center. | [operations-2.md](operations-2.md#putapplicationsessionconfiguration) |
| `PutInlinePolicyToPermissionSet` | Attaches an inline policy to a permission set. | [operations-2.md](operations-2.md#putinlinepolicytopermissionset) |
| `PutPermissionsBoundaryToPermissionSet` | Attaches an Amazon Web Services managed or customer managed policy to the specified PermissionSet as a permissions ... | [operations-2.md](operations-2.md#putpermissionsboundarytopermissionset) |
| `RemoveRegion` | Removes an additional Region from an IAM Identity Center instance. | [operations-2.md](operations-2.md#removeregion) |
| `TagResource` | Associates a set of tags with a specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Disassociates a set of tags from a specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateApplication` | Updates application properties. | [operations-2.md](operations-2.md#updateapplication) |
| `UpdateInstance` | Update the details for the instance of IAM Identity Center that is owned by the Amazon Web Services account. | [operations-2.md](operations-2.md#updateinstance) |
| `UpdateInstanceAccessControlAttributeConfiguration` | Updates the IAM Identity Center identity store attributes that you can use with the IAM Identity Center instance for ... | [operations-2.md](operations-2.md#updateinstanceaccesscontrolattributeconfiguration) |
| `UpdatePermissionSet` | Updates an existing permission set. | [operations-2.md](operations-2.md#updatepermissionset) |
| `UpdateTrustedTokenIssuer` | Updates the name of the trusted token issuer, or the path of a source attribute or destination attribute for a trusted ... | [operations-2.md](operations-2.md#updatetrustedtokenissuer) |
| Data types | Structures, unions, enums and errors referenced by the operations of `sso-admin`. | [shapes-1.md](shapes-1.md) |
