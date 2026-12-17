---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity/service/2014-06-30/cognito-identity-2014-06-30.json
---

# Amazon Cognito Identity operations (cognito-identity)

## Signature / Usage

Operations of `cognito-identity` (sdkId `Cognito Identity`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateIdentityPool`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSCognitoIdentityService.CreateIdentityPool
```

## Options / Props

### `CreateIdentityPool`

- Creates a new identity pool. The identity pool is a store of user identity information that is specific to your Amazon Web Services account. The keys for `SupportedLoginProviders` are as follows:<br>- Facebook: `graph.facebook.com`<br>- Google: `accounts.google.com`<br>- Sign in With Apple: `appleid.apple.com`<br>- Amazon: `www.amazon.com`<br>- Twitter: `api.twitter.com`<br>- Digits: `www.digits.com`<br>Important:<br>If you don't provide a value for a parameter, Amazon Cognito sets it to its default value.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.CreateIdentityPool`
- CLI: `aws cognito-identity create-identity-pool`
- boto3: `create_identity_pool` (client `cognito-identity`)
- IAM actions: `cognito-identity:CreateIdentityPool`, `cognito-identity:TagResource`

Request (`CreateIdentityPoolInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolName` | string | yes | length 1..128; pattern `^[\w\s+=,.@-]+$` | A string that you provide. |
| `AllowUnauthenticatedIdentities` | boolean | yes | model default `false` | TRUE if the identity pool supports unauthenticated logins. |
| `AllowClassicFlow` | boolean | no |  | Enables or disables the Basic (Classic) authentication flow. For more information, see [Identity Pools (Federated Identities) Authentication Flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html) in the Amazon Cognito Developer Guide. |
| `SupportedLoginProviders` | map<string, string> | no | length 0..10 | Optional key:value pairs mapping provider names to provider app IDs. |
| `DeveloperProviderName` | string | no | length 1..128; pattern `^[\w._-]+$` | The "domain" by which Cognito will refer to your users. This name acts as a placeholder that allows your backend and the Cognito service to communicate about the developer provider. For the `DeveloperProviderName`, you can use letters as well as period (`.`), underscore (`_`), and dash (`-`).<br>Once you have set a developer provider name, you cannot change it. Please take care in setting this parameter. |
| `OpenIdConnectProviderARNs` | list<string> | no |  | The Amazon Resource Names (ARN) of the OpenID Connect providers. |
| `CognitoIdentityProviders` | list<[CognitoIdentityProvider](shapes-1.md#cognitoidentityprovider)> | no |  | An array of Amazon Cognito user pools and their client IDs. |
| `SamlProviderARNs` | list<string> | no |  | An array of Amazon Resource Names (ARNs) of the SAML provider for your identity pool. |
| `IdentityPoolTags` | map<string, string> | no |  | Tags to assign to the identity pool. A tag is a label that you can apply to identity pools to categorize and manage them in different ways, such as by purpose, owner, environment, or other criteria. |

Response (`IdentityPool`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPoolId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `IdentityPoolName` | string | length 1..128; pattern `^[\w\s+=,.@-]+$` | A string that you provide. |
| `AllowUnauthenticatedIdentities` | boolean | model default `false` | TRUE if the identity pool supports unauthenticated logins. |
| `AllowClassicFlow` | boolean |  | Enables or disables the Basic (Classic) authentication flow. For more information, see [Identity Pools (Federated Identities) Authentication Flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html) in the Amazon Cognito Developer Guide. |
| `SupportedLoginProviders` | map<string, string> | length 0..10 | Optional key:value pairs mapping provider names to provider app IDs. |
| `DeveloperProviderName` | string | length 1..128; pattern `^[\w._-]+$` | The "domain" by which Cognito will refer to your users. |
| `OpenIdConnectProviderARNs` | list<string> |  | The ARNs of the OpenID Connect providers. |
| `CognitoIdentityProviders` | list<[CognitoIdentityProvider](shapes-1.md#cognitoidentityprovider)> |  | A list representing an Amazon Cognito user pool and its client ID. |
| `SamlProviderARNs` | list<string> |  | An array of Amazon Resource Names (ARNs) of the SAML provider for your identity pool. |
| `IdentityPoolTags` | map<string, string> |  | The tags that are assigned to the identity pool. A tag is a label that you can apply to identity pools to categorize and manage them in different ways, such as by purpose, owner, environment, or other criteria. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteIdentities`

- Deletes identities from an identity pool. You can specify a list of 1-60 identities that you want to delete.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.DeleteIdentities`
- CLI: `aws cognito-identity delete-identities`
- boto3: `delete_identities` (client `cognito-identity`)
- IAM actions: `cognito-identity:DeleteIdentities`

Request (`DeleteIdentitiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityIdsToDelete` | list<string> | yes | length 1..60 | A list of 1-60 identities that you want to delete. |

Response (`DeleteIdentitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UnprocessedIdentityIds` | list<[UnprocessedIdentityId](shapes-1.md#unprocessedidentityid)> | length 0..60 | An array of UnprocessedIdentityId objects, each of which contains an ErrorCode and IdentityId. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteIdentityPool`

- Deletes an identity pool. Once a pool is deleted, users will not be able to authenticate with the pool.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.DeleteIdentityPool`
- CLI: `aws cognito-identity delete-identity-pool`
- boto3: `delete_identity_pool` (client `cognito-identity`)
- IAM actions: `cognito-identity:DeleteIdentityPool`

Request (`DeleteIdentityPoolInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeIdentity`

- Returns metadata related to the given identity, including when the identity was created and any associated linked logins.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.DescribeIdentity`
- CLI: `aws cognito-identity describe-identity`
- boto3: `describe_identity` (client `cognito-identity`)
- IAM actions: `cognito-identity:DescribeIdentity`

Request (`DescribeIdentityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |

Response (`IdentityDescription`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Logins` | list<string> |  | The provider names. |
| `CreationDate` | timestamp |  | Date on which the identity was created. |
| `LastModifiedDate` | timestamp |  | Date on which the identity was last modified. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeIdentityPool`

- Gets details about a particular identity pool, including the pool name, ID description, creation date, and current number of users.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.DescribeIdentityPool`
- CLI: `aws cognito-identity describe-identity-pool`
- boto3: `describe_identity_pool` (client `cognito-identity`)
- IAM actions: `cognito-identity:DescribeIdentityPool`

Request (`DescribeIdentityPoolInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |

Response (`IdentityPool`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPoolId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `IdentityPoolName` | string | length 1..128; pattern `^[\w\s+=,.@-]+$` | A string that you provide. |
| `AllowUnauthenticatedIdentities` | boolean | model default `false` | TRUE if the identity pool supports unauthenticated logins. |
| `AllowClassicFlow` | boolean |  | Enables or disables the Basic (Classic) authentication flow. For more information, see [Identity Pools (Federated Identities) Authentication Flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html) in the Amazon Cognito Developer Guide. |
| `SupportedLoginProviders` | map<string, string> | length 0..10 | Optional key:value pairs mapping provider names to provider app IDs. |
| `DeveloperProviderName` | string | length 1..128; pattern `^[\w._-]+$` | The "domain" by which Cognito will refer to your users. |
| `OpenIdConnectProviderARNs` | list<string> |  | The ARNs of the OpenID Connect providers. |
| `CognitoIdentityProviders` | list<[CognitoIdentityProvider](shapes-1.md#cognitoidentityprovider)> |  | A list representing an Amazon Cognito user pool and its client ID. |
| `SamlProviderARNs` | list<string> |  | An array of Amazon Resource Names (ARNs) of the SAML provider for your identity pool. |
| `IdentityPoolTags` | map<string, string> |  | The tags that are assigned to the identity pool. A tag is a label that you can apply to identity pools to categorize and manage them in different ways, such as by purpose, owner, environment, or other criteria. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetCredentialsForIdentity`

- Returns credentials for the provided identity ID. Any provided logins will be validated against supported login providers. If the token is for `cognito-identity.amazonaws.com`, it will be passed through to Security Token Service with the appropriate role for the token.<br>This is a public API. You do not need any credentials to call this API.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.GetCredentialsForIdentity`
- CLI: `aws cognito-identity get-credentials-for-identity`
- boto3: `get_credentials_for_identity` (client `cognito-identity`)
- IAM actions: `cognito-identity:GetCredentialsForIdentity`

Request (`GetCredentialsForIdentityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Logins` | map<string, string> | no | length 0..10 | A set of optional name-value pairs that map provider names to provider tokens. The name-value pair will follow the syntax "provider_name": "provider_user_identifier".<br>Logins should not be specified when trying to get credentials for an unauthenticated identity.<br>The Logins parameter is required when using identities associated with external identity providers such as Facebook. For examples of `Logins` maps, see the code examples in the [External Identity Providers](https://docs.aws.amazon.com/cognito/latest/developerguide/external-identity-providers.html) section of the Amazon Cognito Developer Guide. |
| `CustomRoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the role to be assumed when multiple roles were received in the token from the identity provider. For example, a SAML-based identity provider. This parameter is optional for identity providers that do not support role customization. |

Response (`GetCredentialsForIdentityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | Credentials for the provided identity ID. |

Errors: [`ExternalServiceException`](shapes-1.md#externalserviceexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidIdentityPoolConfigurationException`](shapes-1.md#invalididentitypoolconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetId`

- Generates (or retrieves) IdentityID. Supplying multiple logins will create an implicit linked account.<br>This is a public API. You do not need any credentials to call this API.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.GetId`
- CLI: `aws cognito-identity get-id`
- boto3: `get_id` (client `cognito-identity`)
- IAM actions: `cognito-identity:GetId`

Request (`GetIdInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 1..15; pattern `^\d+$` | A standard Amazon Web Services account ID (9+ digits). |
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `Logins` | map<string, string> | no | length 0..10 | A set of optional name-value pairs that map provider names to provider tokens. The available provider names for `Logins` are as follows:<br>- Facebook: `graph.facebook.com`<br>- Amazon Cognito user pool: `cognito-idp.<region>.amazonaws.com/<YOUR_USER_POOL_ID>`, for example, `cognito-idp.us-east-1.amazonaws.com/us-east-1_123456789`.<br>- Google: `accounts.google.com`<br>- Amazon: `www.amazon.com`<br>- Twitter: `api.twitter.com`<br>- Digits: `www.digits.com` |

Response (`GetIdResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |

Errors: [`ExternalServiceException`](shapes-1.md#externalserviceexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetIdentityPoolRoles`

- Gets the roles for an identity pool.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.GetIdentityPoolRoles`
- CLI: `aws cognito-identity get-identity-pool-roles`
- boto3: `get_identity_pool_roles` (client `cognito-identity`)
- IAM actions: `cognito-identity:GetIdentityPoolRoles`

Request (`GetIdentityPoolRolesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |

Response (`GetIdentityPoolRolesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPoolId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `Roles` | map<string, string> | length 0..2 | The map of roles associated with this pool. Currently only authenticated and unauthenticated roles are supported. |
| `RoleMappings` | map<string, [RoleMapping](shapes-1.md#rolemapping)> | length 0..10 | How users for a specific identity provider are to mapped to roles. This is a String-to-RoleMapping object map. The string identifies the identity provider, for example, `graph.facebook.com` or `cognito-idp.us-east-1.amazonaws.com/us-east-1_abcdefghi:app_client_id`. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetOpenIdToken`

- Gets an OpenID token, using a known Cognito ID. This known Cognito ID is returned by GetId. You can optionally add additional logins for the identity. Supplying multiple logins creates an implicit link.<br>The OpenID token is valid for 10 minutes.<br>This is a public API. You do not need any credentials to call this API.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.GetOpenIdToken`
- CLI: `aws cognito-identity get-open-id-token`
- boto3: `get_open_id_token` (client `cognito-identity`)
- IAM actions: `cognito-identity:GetOpenIdToken`

Request (`GetOpenIdTokenInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Logins` | map<string, string> | no | length 0..10 | A set of optional name-value pairs that map provider names to provider tokens. When using graph.facebook.com and www.amazon.com, supply the access_token returned from the provider's authflow. For accounts.google.com, an Amazon Cognito user pool provider, or any other OpenID Connect provider, always include the `id_token`. |

Response (`GetOpenIdTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. Note that the IdentityId returned may not match the one passed on input. |
| `Token` | string | sensitive | An OpenID token, valid for 10 minutes. |

Errors: [`ExternalServiceException`](shapes-1.md#externalserviceexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetOpenIdTokenForDeveloperIdentity`

- Registers (or retrieves) a Cognito `IdentityId` and an OpenID Connect token for a user authenticated by your backend authentication process. Supplying multiple logins will create an implicit linked account. You can only specify one developer provider as part of the `Logins` map, which is linked to the identity pool. The developer provider is the "domain" by which Cognito will refer to your users.<br>You can use `GetOpenIdTokenForDeveloperIdentity` to create a new identity and to link new logins (that is, user credentials issued by a public provider or developer provider) to an existing identity. When you want to create a new identity, the `IdentityId` should be null. When you want to associate a new login with an existing authenticated/unauthenticated identity, you can do so by providing the existing `IdentityId`. This API will create the identity in the specified `IdentityPoolId`.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.GetOpenIdTokenForDeveloperIdentity`
- CLI: `aws cognito-identity get-open-id-token-for-developer-identity`
- boto3: `get_open_id_token_for_developer_identity` (client `cognito-identity`)
- IAM actions: `cognito-identity:GetOpenIdTokenForDeveloperIdentity`

Request (`GetOpenIdTokenForDeveloperIdentityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `IdentityId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Logins` | map<string, string> | yes | length 0..10 | A set of optional name-value pairs that map provider names to provider tokens. Each name-value pair represents a user from a public provider or developer provider. If the user is from a developer provider, the name-value pair will follow the syntax `"developer_provider_name": "developer_user_identifier"`. The developer provider is the "domain" by which Cognito will refer to your users; you provided this domain while creating/updating the identity pool. The developer user identifier is an identifier from your backend that uniquely identifies a user. When you create an identity pool, you can specify the supported logins. |
| `PrincipalTags` | map<string, string> | no | length 0..50 | Use this operation to configure attribute mappings for custom providers. |
| `TokenDuration` | long | no | range 1..86400 | The expiration time of the token, in seconds. You can specify a custom expiration time for the token so that you can cache it. If you don't provide an expiration time, the token is valid for 15 minutes. You can exchange the token with Amazon STS for temporary Amazon Web Services credentials, which are valid for a maximum of one hour. The maximum token duration you can set is 24 hours. You should take care in setting the expiration time for a token, as there are significant security implications: an attacker could use a leaked token to access your Amazon Web Services resources for the token's duration.<br>Note:<br>Please provide for a small grace period, usually no more than 5 minutes, to account for clock skew. |

Response (`GetOpenIdTokenForDeveloperIdentityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Token` | string | sensitive | An OpenID token. |

Errors: [`DeveloperUserAlreadyRegisteredException`](shapes-1.md#developeruseralreadyregisteredexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetPrincipalTagAttributeMap`

- Use `GetPrincipalTagAttributeMap` to list all mappings between `PrincipalTags` and user attributes.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.GetPrincipalTagAttributeMap`
- CLI: `aws cognito-identity get-principal-tag-attribute-map`
- boto3: `get_principal_tag_attribute_map` (client `cognito-identity`)
- IAM actions: `cognito-identity:GetPrincipalTagAttributeMap`

Request (`GetPrincipalTagAttributeMapInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | You can use this operation to get the ID of the Identity Pool you setup attribute mappings for. |
| `IdentityProviderName` | string | yes | length 1..128 | You can use this operation to get the provider name. |

Response (`GetPrincipalTagAttributeMapResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPoolId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | You can use this operation to get the ID of the Identity Pool you setup attribute mappings for. |
| `IdentityProviderName` | string | length 1..128 | You can use this operation to get the provider name. |
| `UseDefaults` | boolean |  | You can use this operation to list |
| `PrincipalTags` | map<string, string> | length 0..50 | You can use this operation to add principal tags. The `PrincipalTags`operation enables you to reference user attributes in your IAM permissions policy. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListIdentities`

- Lists the identities in an identity pool.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.ListIdentities`
- CLI: `aws cognito-identity list-identities`
- boto3: `list_identities` (client `cognito-identity`)
- IAM actions: `cognito-identity:ListIdentities`

Request (`ListIdentitiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `MaxResults` | integer | yes | range 1..60 | The maximum number of identities to return. |
| `NextToken` | string | no | length 1..65535; pattern `^[\S]+$` | A pagination token. |
| `HideDisabled` | boolean | no | model default `false` | An optional boolean parameter that allows you to hide disabled identities. If omitted, the ListIdentities API will include disabled identities in the response. |

Response (`ListIdentitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPoolId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `Identities` | list<[IdentityDescription](shapes-1.md#identitydescription)> |  | An object containing a set of identities and associated mappings. |
| `NextToken` | string | length 1..65535; pattern `^[\S]+$` | A pagination token. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListIdentityPools`

- Lists all of the Cognito identity pools registered for your account.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.ListIdentityPools`
- CLI: `aws cognito-identity list-identity-pools`
- boto3: `list_identity_pools` (client `cognito-identity`)
- IAM actions: `cognito-identity:ListIdentityPools`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IdentityPools`, pageSize `MaxResults`

Request (`ListIdentityPoolsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | yes | range 1..60 | The maximum number of identities to return. |
| `NextToken` | string | no | length 1..65535; pattern `^[\S]+$` | A pagination token. |

Response (`ListIdentityPoolsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPools` | list<[IdentityPoolShortDescription](shapes-1.md#identitypoolshortdescription)> |  | The identity pools returned by the ListIdentityPools action. |
| `NextToken` | string | length 1..65535; pattern `^[\S]+$` | A pagination token. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagsForResource`

- Lists the tags that are assigned to an Amazon Cognito identity pool.<br>A tag is a label that you can apply to identity pools to categorize and manage them in different ways, such as by purpose, owner, environment, or other criteria.<br>You can use this action up to 10 times per second, per account.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.ListTagsForResource`
- CLI: `aws cognito-identity list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cognito-identity`)
- IAM actions: `cognito-identity:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the identity pool that the tags are assigned to. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> |  | The tags that are assigned to the identity pool. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `LookupDeveloperIdentity`

- Retrieves the `IdentityID` associated with a `DeveloperUserIdentifier` or the list of `DeveloperUserIdentifier` values associated with an `IdentityId` for an existing identity. Either `IdentityID` or `DeveloperUserIdentifier` must not be null. If you supply only one of these values, the other value will be searched in the database and returned as a part of the response. If you supply both, `DeveloperUserIdentifier` will be matched against `IdentityID`. If the values are verified against the database, the response returns both values and is the same as the request. Otherwise, a `ResourceConflictException` is thrown.<br>`LookupDeveloperIdentity` is intended for low-throughput control plane operations: for example, to enable customer service to locate an identity ID by username. If you are using it for higher-volume operations such as user authentication, your requests are likely to be throttled. GetOpenIdTokenForDeveloperIdentity is a better option for higher-volume operations for user authentication.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.LookupDeveloperIdentity`
- CLI: `aws cognito-identity lookup-developer-identity`
- boto3: `lookup_developer_identity` (client `cognito-identity`)
- IAM actions: `cognito-identity:LookupDeveloperIdentity`

Request (`LookupDeveloperIdentityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `IdentityId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `DeveloperUserIdentifier` | string | no | length 1..1024 | A unique ID used by your backend authentication process to identify a user. Typically, a developer identity provider would issue many developer user identifiers, in keeping with the number of users. |
| `MaxResults` | integer | no | range 1..60 | The maximum number of identities to return. |
| `NextToken` | string | no | length 1..65535; pattern `^[\S]+$` | A pagination token. The first call you make will have `NextToken` set to null. After that the service will return `NextToken` values as needed. For example, let's say you make a request with `MaxResults` set to 10, and there are 20 matches in the database. The service will return a pagination token as a part of the response. This token can be used to call the API again and get results starting from the 11th match. |

Response (`LookupDeveloperIdentityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `DeveloperUserIdentifierList` | list<string> |  | This is the list of developer user identifiers associated with an identity ID. Cognito supports the association of multiple developer user identifiers with an identity ID. |
| `NextToken` | string | length 1..65535; pattern `^[\S]+$` | A pagination token. The first call you make will have `NextToken` set to null. After that the service will return `NextToken` values as needed. For example, let's say you make a request with `MaxResults` set to 10, and there are 20 matches in the database. The service will return a pagination token as a part of the response. This token can be used to call the API again and get results starting from the 11th match. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `MergeDeveloperIdentities`

- Merges two users having different `IdentityId`s, existing in the same identity pool, and identified by the same developer provider. You can use this action to request that discrete users be merged and identified as a single user in the Cognito environment. Cognito associates the given source user (`SourceUserIdentifier`) with the `IdentityId` of the `DestinationUserIdentifier`. Only developer-authenticated users can be merged. If the users to be merged are associated with the same public provider, but as two different users, an exception will be thrown.<br>The number of linked logins is limited to 20. So, the number of linked logins for the source user, `SourceUserIdentifier`, and the destination user, `DestinationUserIdentifier`, together should not be larger than 20. Otherwise, an exception will be thrown.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.MergeDeveloperIdentities`
- CLI: `aws cognito-identity merge-developer-identities`
- boto3: `merge_developer_identities` (client `cognito-identity`)
- IAM actions: `cognito-identity:MergeDeveloperIdentities`

Request (`MergeDeveloperIdentitiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUserIdentifier` | string | yes | length 1..1024 | User identifier for the source user. The value should be a `DeveloperUserIdentifier`. |
| `DestinationUserIdentifier` | string | yes | length 1..1024 | User identifier for the destination user. The value should be a `DeveloperUserIdentifier`. |
| `DeveloperProviderName` | string | yes | length 1..128; pattern `^[\w._-]+$` | The "domain" by which Cognito will refer to your users. This is a (pseudo) domain name that you provide while creating an identity pool. This name acts as a placeholder that allows your backend and the Cognito service to communicate about the developer provider. For the `DeveloperProviderName`, you can use letters as well as period (.), underscore (\_), and dash (-). |
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |

Response (`MergeDeveloperIdentitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SetIdentityPoolRoles`

- Sets the roles for an identity pool. These roles are used when making calls to GetCredentialsForIdentity action.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.SetIdentityPoolRoles`
- CLI: `aws cognito-identity set-identity-pool-roles`
- boto3: `set_identity_pool_roles` (client `cognito-identity`)
- IAM actions: `cognito-identity:SetIdentityPoolRoles`, `iam:PassRole`

Request (`SetIdentityPoolRolesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `Roles` | map<string, string> | yes | length 0..2 | The map of roles associated with this pool. For a given role, the key will be either "authenticated" or "unauthenticated" and the value will be the Role ARN. |
| `RoleMappings` | map<string, [RoleMapping](shapes-1.md#rolemapping)> | no | length 0..10 | How users for a specific identity provider are to mapped to roles. This is a string to RoleMapping object map. The string identifies the identity provider, for example, `graph.facebook.com` or `cognito-idp.us-east-1.amazonaws.com/us-east-1_abcdefghi:app_client_id`.<br>Up to 25 rules can be specified per identity provider. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SetPrincipalTagAttributeMap`

- You can use this operation to use default (username and clientID) attribute or custom attribute mappings.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.SetPrincipalTagAttributeMap`
- CLI: `aws cognito-identity set-principal-tag-attribute-map`
- boto3: `set_principal_tag_attribute_map` (client `cognito-identity`)
- IAM actions: `cognito-identity:SetPrincipalTagAttributeMap`

Request (`SetPrincipalTagAttributeMapInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | The ID of the Identity Pool you want to set attribute mappings for. |
| `IdentityProviderName` | string | yes | length 1..128 | The provider name you want to use for attribute mappings. |
| `UseDefaults` | boolean | no |  | You can use this operation to use default (username and clientID) attribute mappings. |
| `PrincipalTags` | map<string, string> | no | length 0..50 | You can use this operation to add principal tags. |

Response (`SetPrincipalTagAttributeMapResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPoolId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | The ID of the Identity Pool you want to set attribute mappings for. |
| `IdentityProviderName` | string | length 1..128 | The provider name you want to use for attribute mappings. |
| `UseDefaults` | boolean |  | You can use this operation to select default (username and clientID) attribute mappings. |
| `PrincipalTags` | map<string, string> | length 0..50 | You can use this operation to add principal tags. The `PrincipalTags`operation enables you to reference user attributes in your IAM permissions policy. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TagResource`

- Assigns a set of tags to the specified Amazon Cognito identity pool. A tag is a label that you can use to categorize and manage identity pools in different ways, such as by purpose, owner, environment, or other criteria.<br>Each tag consists of a key and value, both of which you define. A key is a general category for more specific values. For example, if you have two versions of an identity pool, one for testing and another for production, you might assign an `Environment` tag key to both identity pools. The value of this key might be `Test` for one identity pool and `Production` for the other.<br>Tags are useful for cost tracking and access control. You can activate your tags so that they appear on the Billing and Cost Management console, where you can track the costs associated with your identity pools. In an IAM policy, you can constrain permissions for identity pools based on specific tags or tag values.<br>You can use this action up to 5 times per second, per account. An identity pool can have as many as 50 tags.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.TagResource`
- CLI: `aws cognito-identity tag-resource`
- boto3: `tag_resource` (client `cognito-identity`)
- IAM actions: `cognito-identity:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the identity pool. |
| `Tags` | map<string, string> | yes |  | The tags to assign to the identity pool. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UnlinkDeveloperIdentity`

- Unlinks a `DeveloperUserIdentifier` from an existing identity. Unlinked developer users will be considered new identities next time they are seen. If, for a given Cognito identity, you remove all federated identities as well as the developer user identifier, the Cognito identity becomes inaccessible.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.UnlinkDeveloperIdentity`
- CLI: `aws cognito-identity unlink-developer-identity`
- boto3: `unlink_developer_identity` (client `cognito-identity`)
- IAM actions: `cognito-identity:UnlinkDeveloperIdentity`

Request (`UnlinkDeveloperIdentityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `DeveloperProviderName` | string | yes | length 1..128; pattern `^[\w._-]+$` | The "domain" by which Cognito will refer to your users. |
| `DeveloperUserIdentifier` | string | yes | length 1..1024 | A unique ID used by your backend authentication process to identify a user. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UnlinkIdentity`

- Unlinks a federated identity from an existing account. Unlinked logins will be considered new identities next time they are seen. Removing the last linked login will make this identity inaccessible.<br>This is a public API. You do not need any credentials to call this API.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.UnlinkIdentity`
- CLI: `aws cognito-identity unlink-identity`
- boto3: `unlink_identity` (client `cognito-identity`)
- IAM actions: `cognito-identity:UnlinkIdentity`

Request (`UnlinkIdentityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A unique identifier in the format REGION:GUID. |
| `Logins` | map<string, string> | yes | length 0..10 | A set of optional name-value pairs that map provider names to provider tokens. |
| `LoginsToRemove` | list<string> | yes |  | Provider names to unlink from this identity. |

Response: none

Errors: [`ExternalServiceException`](shapes-1.md#externalserviceexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UntagResource`

- Removes the specified tags from the specified Amazon Cognito identity pool. You can use this action up to 5 times per second, per account
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.UntagResource`
- CLI: `aws cognito-identity untag-resource`
- boto3: `untag_resource` (client `cognito-identity`)
- IAM actions: `cognito-identity:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the identity pool. |
| `TagKeys` | list<string> | yes |  | The keys of the tags to remove from the user pool. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateIdentityPool`

- Updates the configuration of an identity pool.<br>Important:<br>If you don't provide a value for a parameter, Amazon Cognito sets it to its default value.<br>You must use Amazon Web Services developer credentials to call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityService.UpdateIdentityPool`
- CLI: `aws cognito-identity update-identity-pool`
- boto3: `update_identity_pool` (client `cognito-identity`)
- IAM actions: `cognito-identity:TagResource`, `cognito-identity:UntagResource`, `cognito-identity:UpdateIdentityPool`

Request (`IdentityPool`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `IdentityPoolName` | string | yes | length 1..128; pattern `^[\w\s+=,.@-]+$` | A string that you provide. |
| `AllowUnauthenticatedIdentities` | boolean | yes | model default `false` | TRUE if the identity pool supports unauthenticated logins. |
| `AllowClassicFlow` | boolean | no |  | Enables or disables the Basic (Classic) authentication flow. For more information, see [Identity Pools (Federated Identities) Authentication Flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html) in the Amazon Cognito Developer Guide. |
| `SupportedLoginProviders` | map<string, string> | no | length 0..10 | Optional key:value pairs mapping provider names to provider app IDs. |
| `DeveloperProviderName` | string | no | length 1..128; pattern `^[\w._-]+$` | The "domain" by which Cognito will refer to your users. |
| `OpenIdConnectProviderARNs` | list<string> | no |  | The ARNs of the OpenID Connect providers. |
| `CognitoIdentityProviders` | list<[CognitoIdentityProvider](shapes-1.md#cognitoidentityprovider)> | no |  | A list representing an Amazon Cognito user pool and its client ID. |
| `SamlProviderARNs` | list<string> | no |  | An array of Amazon Resource Names (ARNs) of the SAML provider for your identity pool. |
| `IdentityPoolTags` | map<string, string> | no |  | The tags that are assigned to the identity pool. A tag is a label that you can apply to identity pools to categorize and manage them in different ways, such as by purpose, owner, environment, or other criteria. |

Response (`IdentityPool`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityPoolId` | string | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | An identity pool ID in the format REGION:GUID. |
| `IdentityPoolName` | string | length 1..128; pattern `^[\w\s+=,.@-]+$` | A string that you provide. |
| `AllowUnauthenticatedIdentities` | boolean | model default `false` | TRUE if the identity pool supports unauthenticated logins. |
| `AllowClassicFlow` | boolean |  | Enables or disables the Basic (Classic) authentication flow. For more information, see [Identity Pools (Federated Identities) Authentication Flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html) in the Amazon Cognito Developer Guide. |
| `SupportedLoginProviders` | map<string, string> | length 0..10 | Optional key:value pairs mapping provider names to provider app IDs. |
| `DeveloperProviderName` | string | length 1..128; pattern `^[\w._-]+$` | The "domain" by which Cognito will refer to your users. |
| `OpenIdConnectProviderARNs` | list<string> |  | The ARNs of the OpenID Connect providers. |
| `CognitoIdentityProviders` | list<[CognitoIdentityProvider](shapes-1.md#cognitoidentityprovider)> |  | A list representing an Amazon Cognito user pool and its client ID. |
| `SamlProviderARNs` | list<string> |  | An array of Amazon Resource Names (ARNs) of the SAML provider for your identity pool. |
| `IdentityPoolTags` | map<string, string> |  | The tags that are assigned to the identity pool. A tag is a label that you can apply to identity pools to categorize and manage them in different ways, such as by purpose, owner, environment, or other criteria. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity/service/2014-06-30/cognito-identity-2014-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cognito-identity/2014-06-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cognito-identity/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
