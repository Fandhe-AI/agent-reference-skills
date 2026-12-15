# Amazon Verified Permissions API (verifiedpermissions)

| Name | Description | Path |
|---|---|---|
| `BatchGetPolicy` | Retrieves information about a group (batch) of policies. | [operations-1.md](operations-1.md#batchgetpolicy) |
| `BatchIsAuthorized` | Makes a series of decisions about multiple authorization requests for one principal or resource. | [operations-1.md](operations-1.md#batchisauthorized) |
| `BatchIsAuthorizedWithToken` | Makes a series of decisions about multiple authorization requests for one token. | [operations-1.md](operations-1.md#batchisauthorizedwithtoken) |
| `CreateIdentitySource` | Adds an identity source to a policy store–an Amazon Cognito user pool or OpenID Connect (OIDC) identity provider (IdP). | [operations-1.md](operations-1.md#createidentitysource) |
| `CreatePolicy` | Creates a Cedar policy and saves it in the specified policy store. | [operations-1.md](operations-1.md#createpolicy) |
| `CreatePolicyStore` | Creates a policy store. | [operations-1.md](operations-1.md#createpolicystore) |
| `CreatePolicyStoreAlias` | Creates a policy store alias for the specified policy store. | [operations-1.md](operations-1.md#createpolicystorealias) |
| `CreatePolicyTemplate` | Creates a policy template. | [operations-1.md](operations-1.md#createpolicytemplate) |
| `DeleteIdentitySource` | Deletes an identity source that references an identity provider (IdP) such as Amazon Cognito. | [operations-1.md](operations-1.md#deleteidentitysource) |
| `DeletePolicy` | Deletes the specified policy from the policy store. | [operations-1.md](operations-1.md#deletepolicy) |
| `DeletePolicyStore` | Deletes the specified policy store. | [operations-1.md](operations-1.md#deletepolicystore) |
| `DeletePolicyStoreAlias` | Deletes the specified policy store alias. | [operations-1.md](operations-1.md#deletepolicystorealias) |
| `DeletePolicyTemplate` | Deletes the specified policy template from the policy store. | [operations-1.md](operations-1.md#deletepolicytemplate) |
| `GetIdentitySource` | Retrieves the details about the specified identity source. | [operations-1.md](operations-1.md#getidentitysource) |
| `GetPolicy` | Retrieves information about the specified policy. | [operations-1.md](operations-1.md#getpolicy) |
| `GetPolicyStore` | Retrieves details about a policy store. | [operations-1.md](operations-1.md#getpolicystore) |
| `GetPolicyStoreAlias` | Retrieves details about the specified policy store alias. | [operations-1.md](operations-1.md#getpolicystorealias) |
| `GetPolicyTemplate` | Retrieve the details for the specified policy template in the specified policy store. | [operations-1.md](operations-1.md#getpolicytemplate) |
| `GetSchema` | Retrieve the details for the specified schema in the specified policy store. | [operations-1.md](operations-1.md#getschema) |
| `IsAuthorized` | Makes an authorization decision about a service request described in the parameters. | [operations-1.md](operations-1.md#isauthorized) |
| `IsAuthorizedWithToken` | Makes an authorization decision about a service request described in the parameters. | [operations-1.md](operations-1.md#isauthorizedwithtoken) |
| `ListIdentitySources` | Returns a paginated list of all of the identity sources defined in the specified policy store. | [operations-1.md](operations-1.md#listidentitysources) |
| `ListPolicies` | Returns a paginated list of all policies stored in the specified policy store. | [operations-2.md](operations-2.md#listpolicies) |
| `ListPolicyStoreAliases` | Returns a paginated list of all policy store aliases in the calling Amazon Web Services account. | [operations-2.md](operations-2.md#listpolicystorealiases) |
| `ListPolicyStores` | Returns a paginated list of all policy stores in the calling Amazon Web Services account. | [operations-2.md](operations-2.md#listpolicystores) |
| `ListPolicyTemplates` | Returns a paginated list of all policy templates in the specified policy store. | [operations-2.md](operations-2.md#listpolicytemplates) |
| `ListTagsForResource` | Returns the tags associated with the specified Amazon Verified Permissions resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `PutSchema` | Creates or updates the policy schema in the specified policy store. | [operations-2.md](operations-2.md#putschema) |
| `TagResource` | Assigns one or more tags (key-value pairs) to the specified Amazon Verified Permissions resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified Amazon Verified Permissions resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateIdentitySource` | Updates the specified identity source to use a new identity provider (IdP), or to change the mapping of identities from ... | [operations-2.md](operations-2.md#updateidentitysource) |
| `UpdatePolicy` | Modifies a Cedar static policy in the specified policy store. | [operations-2.md](operations-2.md#updatepolicy) |
| `UpdatePolicyStore` | Modifies the validation setting for a policy store. | [operations-2.md](operations-2.md#updatepolicystore) |
| `UpdatePolicyTemplate` | Updates the specified policy template. | [operations-2.md](operations-2.md#updatepolicytemplate) |
| Data types | Structures, unions, enums and errors referenced by the operations of `verifiedpermissions`. | [shapes-1.md](shapes-1.md) |
