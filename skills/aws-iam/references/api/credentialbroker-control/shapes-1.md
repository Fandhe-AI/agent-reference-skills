---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker-control/service/2026-09-30/credentialbroker-control-2026-09-30.json
---

# AWS IAM CredentialBroker Control data types (credentialbroker-control)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `credentialbroker-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker-control/service/2026-09-30/credentialbroker-control-2026-09-30.json#L1398-L1404 (shape `CredentialBrokerSelfSubjectTokenSource`, lines 1398-1404 of the model file, verbatim):

```json
    "com.amazonaws.credentialbrokercontrol#CredentialBrokerSelfSubjectTokenSource": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Selects this provider's own stored end-user token as the exchange subject. Takes no parameters.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller is not authorized to perform the request, or a resource the request depends on refused access. `reason` distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [AccessDeniedReason](shapes-1.md#accessdeniedreason) | no |  |  |

### AccessDeniedReason

- Kind: enum
- Identifies what denied the request. New values may be added over time, so treat an unrecognized value as a generic authorization failure and rely on `message` for detail.

| Value | Description |
|---|---|
| `SECRET_ACCESS_DENIED` | The service was denied access to a Secrets Manager secret you own. Check the secret's resource policy and, if it is encrypted with a customer-managed key, that key's policy. |
| `IDENTITY_CENTER_ACCESS_DENIED` | The service was denied access to the IAM Identity Center instance or application the request needed. |
| `KMS_KEY_ACCESS_DENIED` | Caller does not have permission to use the customer-managed KMS key (key policy missing required grants such as kms:Encrypt, kms:Decrypt, kms:ReEncrypt\*). |
| `IDENTITY_CENTER_GRANT_MISSING` | The required IAM Identity Center application grant is not configured. |
| `IDENTITY_CENTER_SESSION_EXPIRED` | The IAM Identity Center session has expired. Re-authenticate. |
| `EXTERNAL_IDP_INVALID_REQUEST` | The external IdP rejected the request as malformed or invalid (RFC 6749 §5.2 `invalid_request`). |
| `EXTERNAL_IDP_INVALID_CLIENT` | The external IdP failed client authentication — unknown client, bad secret, or unsupported auth method (RFC 6749 §5.2 `invalid_client`). |
| `EXTERNAL_IDP_UNAUTHORIZED_CLIENT` | The external IdP determined the authenticated client is not authorized to use this grant type (RFC 6749 §5.2 `unauthorized_client`). |
| `EXTERNAL_IDP_INVALID_GRANT` | The external IdP rejected the provided grant as invalid, expired, or revoked (RFC 6749 §5.2 `invalid_grant`). |
| `EXTERNAL_IDP_UNSUPPORTED_GRANT_TYPE` | The external IdP does not support the requested grant type (RFC 6749 §5.2 `unsupported_grant_type`). |
| `EXTERNAL_IDP_INVALID_SCOPE` | The external IdP rejected the requested scope as invalid, unknown, or exceeding what was granted (RFC 6749 §5.2 `invalid_scope`). |
| `EXTERNAL_IDP_INVALID_TARGET` | The external IdP rejected the requested resource or audience (RFC 8707 `invalid_target`). |
| `EXTERNAL_IDP_REQUEST_DENIED` | The external IdP rejected the token request for another configuration-related reason not covered by a more specific code. See logs for the upstream error detail. |
| `IDENTITY_CENTER_SESSION_ACCESS_DENIED` | The IAM Identity Center token associated with the request's session is not authorized to perform this operation. |
| `SESSION_BINDING_IDENTITY_MISMATCH` | The identity that completed the session-binding call is not the identity that started the consent flow. The same identity must do both. |
| `SUBJECT_TOKEN_MISSING` | No stored user token is available to exchange for the requested target. The end user must complete the consent flow for this provider before a token can be issued on their behalf. |

### ActorTokenContent

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `M2M` |  |

### ApiKeyCredentialProviderConfigurationInput

- Kind: structure
- API key credential provider input configuration. On create, apiKeySecretInput is required (enforced by the service); on update it is optional and omitting it leaves the stored secret unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeySecretInput` | [ApiKeySecretInput](shapes-1.md#apikeysecretinput) | no |  | API key material: a raw managed key or an external secret reference. |

### ApiKeyCredentialProviderConfigurationOutput

- Kind: structure
- Redacted API key configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeySecretOutput` | [ApiKeySecretOutput](shapes-1.md#apikeysecretoutput) | no |  | Secret pointer and source; never the API key value. |

### ApiKeySecretInput

- Kind: union
- How the provider's API key is supplied. Set exactly one member: give the key value and let the service store it in a secret it owns, or point at an AWS Secrets Manager secret you already own. Either way, reads return only the ARN of the secret, never the key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | no | length 1..65536; sensitive | The API key value. The service stores it in an AWS Secrets Manager secret that the service owns. Write-only: reads return only the ARN of the secret holding it. |
| `apiKeySecretReference` | [SecretReference](shapes-1.md#secretreference) | no |  | An AWS Secrets Manager secret you own that holds the API key. The service reads the key from your secret rather than storing a copy of its own. |

### ApiKeySecretOutput

- Kind: structure
- Where the provider's API key is stored. Reports the ARN of the AWS Secrets Manager secret holding it and whether that secret is service-owned or yours, never the key itself.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKeySecretArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):secretsmanager:[a-zA-Z0-9-]{1,64}:[0-9]{12}:secret:[a-zA-Z0-9-_/+=.@!]+$` | The Amazon Resource Name (ARN) of the AWS Secrets Manager secret holding the API key. Returned instead of the key itself, so reads never expose the value. |
| `apiKeySecretSource` | [SecretSource](shapes-1.md#secretsource) | yes |  | Whether the secret holding the API key is one the service created and owns (MANAGED), or one you own in AWS Secrets Manager that the service reads (EXTERNAL). |
| `apiKeySecretJsonKey` | string | no | length 1..128 | The key read from the secret's JSON payload to obtain the API key. Present only when the secret is one you own and holds a JSON object. |

### AtlassianOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from Atlassian. Atlassian's OAuth endpoints are known to the service, so only client credentials are required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |

### AtlassianOAuthConfigurationOutput

- Kind: structure
- An Atlassian provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |

### AuthorizationServerMetadata

- Kind: structure
- An authorization server's OAuth endpoints, stated explicitly rather than discovered. Use this when the authorization server publishes no discovery document, or when you want to pin the endpoints instead of resolving them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes | length 1..2048; pattern `^https://[^\s]+$` | Identifier the authorization server uses for itself, as it appears in the tokens it issues. |
| `tokenEndpoint` | string | yes | length 1..2048; pattern `^https://[^\s]+$` | An HTTPS URL identifying or exposed by an authorization server, its issuer identifier, its authorization endpoint, or its token endpoint. |
| `authorizationEndpoint` | string | no | length 1..2048; pattern `^https://[^\s]+$` | Where the end user is sent to grant consent. Required in practice for a provider using AUTHORIZATION_CODE, which has no other source for it; a provider that resolves its endpoints from discoveryUrl instead takes it from the discovery document. Optional so the grants that never redirect a browser need not supply one. |

### ClientAuthenticationConfigurationInput

- Kind: structure
- The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationMethod` | [ClientAuthenticationMethod](shapes-1.md#clientauthenticationmethod) | no |  | How the client authenticates to its authorization server. Optional: when omitted, the service defaults to CLIENT_SECRET_BASIC. CLIENT_SECRET_BASIC and CLIENT_SECRET_POST both require a clientSecret; NONE is a public client that sends no secret. |
| `clientId` | string | yes | length 1..512 | OAuth client identifier registered with the authorization server. |
| `clientSecret` | [ClientSecretInput](shapes-1.md#clientsecretinput) | no |  | The client secret, supplied either as a value for the service to store or as a reference to a secret you own. Required when clientAuthenticationMethod is CLIENT_SECRET_BASIC or CLIENT_SECRET_POST, and must be omitted when it is NONE. |

### ClientAuthenticationConfigurationOutput

- Kind: structure
- The client credentials this provider uses to authenticate to its authorization server. The client secret is reported as an AWS Secrets Manager ARN, never as a value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationMethod` | [ClientAuthenticationMethod](shapes-1.md#clientauthenticationmethod) | no |  | How a credential provider authenticates itself to its authorization server on token requests. The authorization server decides which methods it accepts, so choose the one it is configured for. |
| `clientId` | string | no | length 1..512 | OAuth client identifier registered with the authorization server. |
| `clientSecretArn` | string | no | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):secretsmanager:[a-zA-Z0-9-]{1,64}:[0-9]{12}:secret:[a-zA-Z0-9-_/+=.@!]+$` | The Amazon Resource Name (ARN) of the AWS Secrets Manager secret holding the client secret. Present when clientAuthenticationMethod is CLIENT_SECRET_BASIC or CLIENT_SECRET_POST; absent for a public client authenticating with NONE. |
| `clientSecretJsonKey` | string | no | length 1..128 | Key to read from the secret's JSON payload. The secret value must be a JSON object, and this key must be present in it; the value stored under the key is used as the credential. |
| `clientSecretSource` | [ClientSecretSource](shapes-1.md#clientsecretsource) | no |  | Whether the client secret is held in a secret the service owns or in one you own. |

### ClientAuthenticationMethod

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_SECRET_BASIC` |  |
| `CLIENT_SECRET_POST` |  |
| `NONE` |  |

### ClientSecretInput

- Kind: union
- How the provider's OAuth client secret is supplied. Set exactly one member: give the secret value and let the service store it, or point at a Secrets Manager secret you already own. Either way, reads return only the ARN of the secret, never the value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientSecret` | string | no | length 1..2048; sensitive | The client secret value. The service stores it in a Secrets Manager secret that it owns. |
| `clientSecretReference` | [SecretReference](shapes-1.md#secretreference) | no |  | A Secrets Manager secret you own that holds the client secret. |

### ClientSecretSource

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `EXTERNAL` |  |

### CognitoOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from an Amazon Cognito user pool. The user pool determines the endpoints, so `userPoolId` is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |
| `userPoolId` | string | yes | length 1..55 | Identifier of the Amazon Cognito user pool that issues the credentials. |
| `cognitoRegion` | string | no | length 1..64 | Defaults to the call region when omitted. |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationInput](shapes-1.md#onbehalfoftokenexchangeconfigurationinput) | no |  |  |

### CognitoOAuthConfigurationOutput

- Kind: structure
- An Amazon Cognito provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationOutput](shapes-1.md#onbehalfoftokenexchangeconfigurationoutput) | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. Nothing was changed. Depending on `reason`, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource the request conflicted with, when the service attributes the conflict to a single resource. |
| `resourceType` | string | no |  | The type of the resource named by `resourceId`, when present. |
| `reason` | [ConflictExceptionReason](shapes-1.md#conflictexceptionreason) | yes |  |  |

### ConflictExceptionReason

- Kind: enum
- Identifies the kind of state conflict that caused the request to be rejected. New values may be added over time, so treat an unrecognized value as a generic conflict and rely on `message`.

| Value | Description |
|---|---|
| `RESOURCE_ALREADY_EXISTS` | A resource with the requested name already exists in the same scope. Choose a different name. |
| `CONCURRENT_MODIFICATION` | Another request modified the resource at the same time. Read the resource again and retry. |
| `RESOURCE_STATE_CONFLICT` | The resource's current status does not permit this operation. Wait until it reaches a settled state and retry. |
| `KEY_TRANSITION_IN_PROGRESS` | The resource's stored credentials are being re-encrypted under a different key. The operation conflicts with that transition and can be retried once it completes. |
| `SESSION_STATE_CONFLICT` | The user consent session is already bound, has expired, or is not waiting to be bound, so it cannot be bound again. Start a new consent session. |

### CredentialBrokerSelfSubjectTokenSource

- Kind: structure
- Selects this provider's own stored end-user token as the exchange subject. Takes no parameters.

(no members)

### CredentialProviderConfigurationInput

- Kind: union
- Credential provider input configuration. Exactly one member is set based on the provider type. The same shape is used for create and update: on create the service requires the type-specific fields (enforced in the business layer); on update every field is optional and an omitted field is left unchanged (partial update).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthConfiguration` | [OAuthCredentialProviderConfigurationInput](shapes-1.md#oauthcredentialproviderconfigurationinput) | no |  | OAuth / OIDC configuration. |
| `apiKeyConfiguration` | [ApiKeyCredentialProviderConfigurationInput](shapes-1.md#apikeycredentialproviderconfigurationinput) | no |  | API key configuration. |

### CredentialProviderConfigurationOutput

- Kind: union
- Type-specific output configuration. The member that is set matches the provider type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthConfiguration` | [OAuthCredentialProviderConfigurationOutput](shapes-1.md#oauthcredentialproviderconfigurationoutput) | no |  | Configuration of an OAuth credential provider. |
| `apiKeyConfiguration` | [ApiKeyCredentialProviderConfigurationOutput](shapes-1.md#apikeycredentialproviderconfigurationoutput) | no |  | Configuration of an API key credential provider, with the key reported as a Secrets Manager ARN rather than a value. |

### CredentialProviderPoolSummary

- Kind: structure
- Summary of a credential provider pool as returned by ListCredentialProviderPools. Omits the pool's encryption and IAM Identity Center configuration; call GetCredentialProviderPool for a single pool's full detail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderPoolArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier. |
| `credentialProviderPoolId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse. |
| `status` | [Status](shapes-1.md#status) | yes |  | Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches `READY` or `FAILED` on its own. Poll with the matching `Get` operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `createdAt` | timestamp | no |  | When the pool was created. |
| `updatedAt` | timestamp | no |  | When the pool was last modified. Equal to `createdAt` until the first successful update. |

### CredentialProviderSummary

- Kind: structure
- Summary of a credential provider as returned by ListCredentialProviders. Omits the provider's type-specific configuration; call GetCredentialProvider for a single provider's full detail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier. |
| `credentialProviderId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN. |
| `credentialProviderPoolId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | yes |  | The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time. |
| `status` | [ProviderStatus](shapes-1.md#providerstatus) | yes |  | Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `statusReason` | string | no | length 0..1024 | Explains why a resource is in a non-terminal status (e.g., FAILED, DELETING). |
| `createdAt` | timestamp | no |  | When the credential provider was created. |
| `updatedAt` | timestamp | no |  | When the credential provider was last modified. Equal to `createdAt` until the first successful update. |

### CustomOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from an OAuth authorization server the service has no built-in knowledge of. Because nothing can be inferred about the server, `oauthDiscovery` is required so its endpoints are either discovered or stated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | yes |  |  |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationInput](shapes-1.md#onbehalfoftokenexchangeconfigurationinput) | no |  |  |

### CustomOAuthConfigurationOutput

- Kind: structure
- The stored configuration of a provider for any other OAuth authorization server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationOutput](shapes-1.md#onbehalfoftokenexchangeconfigurationoutput) | no |  |  |

### CustomerManagedEncryption

- Kind: structure
- Encryption with a KMS key that you own and manage, rather than one owned by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyIdentifier` | string | yes | length 1..2048; pattern `^(arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):kms:[a-zA-Z0-9-]+:[0-9]{12}:(key/[a-zA-Z0-9-]{36}\|alias/[a-zA-Z0-9/_-]{1,250})\|alias/[a-zA-Z0-9/_-]{1,250})$` | Identifier of the customer-managed KMS key used to encrypt cached tokens. Accepts a key ARN (`...:key/<id>`), an alias ARN (`...:alias/<name>`), or a bare alias name (`alias/<name>`). Any alias is dereferenced to its underlying key ARN via `kms:DescribeKey` at create/update time, and only the resolved key ARN is persisted and returned, a KMS alias is a mutable pointer, so pinning the key ARN keeps the configuration stable. A bare alias name resolves in the caller's own account and Region; to reference a key in a different account (cross-account), supply a full key ARN or alias ARN so the account is explicit. |

### EncryptionConfiguration

- Kind: union
- How cached tokens are encrypted at rest. Set exactly one member: a customer-managed configuration must name a KMS key, and a service-managed configuration takes no parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerManaged` | [CustomerManagedEncryption](shapes-1.md#customermanagedencryption) | no |  | Encrypt with a customer managed KMS key that you own. |
| `serviceManaged` | unit | no |  | Encrypt with a service-owned, AWS-managed key. Carries no parameters. |

### EncryptionSource

- Kind: enum

| Value | Description |
|---|---|
| `INHERITED` |  |
| `PROVIDER_OVERRIDE` |  |

### GithubOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from GitHub. GitHub's OAuth endpoints are known to the service, so only client credentials are required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |

### GithubOAuthConfigurationOutput

- Kind: structure
- A GitHub provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |

### GoogleOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from Google. Google's OAuth endpoints are known to the service, so only client credentials are required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |

### GoogleOAuthConfigurationOutput

- Kind: structure
- A Google provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |

### GrantType

- Kind: enum
- An OAuth 2.0 grant type. A credential provider declares the grant types it is allowed to use when it is created, and a token request names the grant to use for that call. Requesting a grant the provider does not allow is rejected.

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` | The client authenticates as itself and receives a token representing the application rather than a user (RFC 6749 section 4.4). No user is involved. |
| `TOKEN_EXCHANGE` | An existing token is exchanged for a token scoped to a different audience, preserving the identity it represents (RFC 8693). Used to act on behalf of a caller downstream. |
| `JWT_AUTHORIZATION_GRANT` | A signed JWT is presented as the authorization grant (RFC 7523), so no client secret is sent on the token request. |
| `AUTHORIZATION_CODE` | The end user grants consent in a browser and the resulting authorization code is redeemed for a token (RFC 6749 section 4.1). The token represents that user. |

### IdentityCenterConfiguration

- Kind: structure
- Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idcInstanceArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):sso:::instance/ssoins-[0-9a-f]{16}$` | Amazon Resource Name of the IAM Identity Center instance to associate with a pool. The instance must already exist and be in the same Region as the pool. |

### IdentityCenterUpdate

- Kind: union
- Union describing the Identity Center action to take during UpdateCredentialProviderPool. Omit the field entirely to preserve the existing binding (no-op).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associate` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | no |  | Associate Identity Center with the pool using the provided configuration. |
| `disassociate` | unit | no |  | Disassociate Identity Center from the pool. The existing application is deleted. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying. If this field is absent, retry with exponential backoff. |

### LinkedinOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from LinkedIn. LinkedIn's OAuth endpoints are known to the service, so only client credentials are required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |

### LinkedinOAuthConfigurationOutput

- Kind: structure
- A LinkedIn provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |

### MicrosoftOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from Microsoft Entra ID. Supply `tenantId` to target a specific tenant's endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |
| `tenantId` | string | no | length 1..256 | Entra tenant. Resolves into tenant-specific discovery endpoints. |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationInput](shapes-1.md#onbehalfoftokenexchangeconfigurationinput) | no |  |  |

### MicrosoftOAuthConfigurationOutput

- Kind: structure
- A Microsoft Entra ID provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationOutput](shapes-1.md#onbehalfoftokenexchangeconfigurationoutput) | no |  |  |

### OAuthCredentialProviderConfigurationInput

- Kind: structure
- OAuth credential provider input configuration. On create, allowedGrantTypes and vendorConfigurationInput are required (enforced by the service). On update every field is optional; omit a field to leave it unchanged, and the supplied vendor member must match the provider's existing vendor type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedGrantTypes` | list<[GrantType](shapes-1.md#granttype)> | no | length 1..4 | The grant types this provider is allowed to use. Required on create; omit on update to leave unchanged. |
| `vendorConfigurationInput` | [OAuthVendorConfigurationInput](shapes-1.md#oauthvendorconfigurationinput) | no |  | Vendor-specific OAuth configuration (GitHub, Google, custom, and others). Required on create; omit on update to leave unchanged. |
| `allowedSessionBindingUrls` | list<string> | no | length 1..10 | Return URLs this provider accepts at the end of a user consent flow. Required when allowedGrantTypes includes AUTHORIZATION_CODE. |
| `providerEncryptionConfiguration` | [ProviderEncryptionConfiguration](shapes-1.md#providerencryptionconfiguration) | no |  | Overrides the pool-level customer-managed KMS key. Omit to leave the current encryption configuration unchanged. |

### OAuthCredentialProviderConfigurationOutput

- Kind: structure
- Resolved OAuth configuration with redacted client authentication details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedGrantTypes` | list<[GrantType](shapes-1.md#granttype)> | yes | length 1..4 | The grant types this credential provider is allowed to use. A token request naming a grant that is not in this list is rejected. |
| `vendorConfigurationOutput` | [OAuthVendorConfigurationOutput](shapes-1.md#oauthvendorconfigurationoutput) | no |  | Resolved discovery and redacted client authentication details. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | How cached tokens are encrypted at rest. Set exactly one member: a customer-managed configuration must name a KMS key, and a service-managed configuration takes no parameters. |
| `encryptionSource` | [EncryptionSource](shapes-1.md#encryptionsource) | no |  | Whether encryptionConfiguration comes from the pool or the provider override. |
| `identityCenterApplicationArn` | string | no | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):sso::[0-9]{12}:application/ssoins-[0-9a-f]{16}/apl-[0-9a-f]{16}$` | Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value. |
| `idcInstanceArn` | string | no | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):sso:::instance/ssoins-[0-9a-f]{16}$` | Amazon Resource Name of the IAM Identity Center instance to associate with a pool. The instance must already exist and be in the same Region as the pool. |
| `allowedSessionBindingUrls` | list<string> | no | length 1..10 | The return URLs this provider accepts at the end of a user consent flow, as configured at creation. Present only when the provider allows the AUTHORIZATION_CODE grant. |
| `callbackUrls` | list<string> | no | length 1..10 | Redirect URIs to register with the authorization server as allowed callbacks for this provider. These are the URLs the authorization server redirects a user to after they complete the authorization flow. Present only when the provider allows the AUTHORIZATION_CODE grant. |

### OAuthDiscovery

- Kind: union
- How the authorization server's OAuth endpoints are determined. Set exactly one member: give a discovery URL and let the service fetch the endpoints, or state the endpoints yourself. On reads, this reports the endpoints the service resolved and is using.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoveryUrl` | string | no | pattern `^https://[^\s?#]+/\.well-known/(openid-configuration\|oauth-authorization-server)(/[^\s?#]+)?$` | URL of the authorization server's discovery document. The service fetches it and resolves the endpoints from it. |
| `authorizationServerMetadata` | [AuthorizationServerMetadata](shapes-1.md#authorizationservermetadata) | no |  | The authorization server's endpoints, supplied explicitly instead of discovered. |

### OAuthVendorConfigurationInput

- Kind: union
- Identifies the authorization server a credential provider talks to, and carries the settings that server needs. Set exactly one member; the member you choose fixes the provider's vendor, which cannot be changed afterwards. Well-known vendors resolve their own OAuth endpoints, so you supply only client credentials and any tenant-specific detail. Use `customConfiguration` for any other OAuth authorization server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `githubConfiguration` | [GithubOAuthConfigurationInput](shapes-1.md#githuboauthconfigurationinput) | no |  | Configuration for GitHub. |
| `googleConfiguration` | [GoogleOAuthConfigurationInput](shapes-1.md#googleoauthconfigurationinput) | no |  | Configuration for Google. |
| `cognitoConfiguration` | [CognitoOAuthConfigurationInput](shapes-1.md#cognitooauthconfigurationinput) | no |  | Configuration for an Amazon Cognito user pool. |
| `microsoftConfiguration` | [MicrosoftOAuthConfigurationInput](shapes-1.md#microsoftoauthconfigurationinput) | no |  | Configuration for Microsoft Entra ID. |
| `atlassianConfiguration` | [AtlassianOAuthConfigurationInput](shapes-1.md#atlassianoauthconfigurationinput) | no |  | Configuration for Atlassian. |
| `oktaConfiguration` | [OktaOAuthConfigurationInput](shapes-1.md#oktaoauthconfigurationinput) | no |  | Configuration for Okta. |
| `slackConfiguration` | [SlackOAuthConfigurationInput](shapes-1.md#slackoauthconfigurationinput) | no |  | Configuration for Slack. |
| `salesforceConfiguration` | [SalesforceOAuthConfigurationInput](shapes-1.md#salesforceoauthconfigurationinput) | no |  | Configuration for Salesforce. |
| `linkedinConfiguration` | [LinkedinOAuthConfigurationInput](shapes-1.md#linkedinoauthconfigurationinput) | no |  | Configuration for LinkedIn. |
| `customConfiguration` | [CustomOAuthConfigurationInput](shapes-1.md#customoauthconfigurationinput) | no |  | Configuration for any other OAuth authorization server, whose endpoints you supply. |

### OAuthVendorConfigurationOutput

- Kind: union
- A provider's vendor configuration as stored. The member that is set matches the provider's vendor, which is fixed at creation. Each member reports the OAuth endpoints the service resolved, and reports client secrets as Secrets Manager ARNs rather than values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `githubConfiguration` | [GithubOAuthConfigurationOutput](shapes-1.md#githuboauthconfigurationoutput) | no |  | Configuration of a GitHub provider. |
| `googleConfiguration` | [GoogleOAuthConfigurationOutput](shapes-1.md#googleoauthconfigurationoutput) | no |  | Configuration of a Google provider. |
| `cognitoConfiguration` | [CognitoOAuthConfigurationOutput](shapes-1.md#cognitooauthconfigurationoutput) | no |  | Configuration of an Amazon Cognito provider. |
| `microsoftConfiguration` | [MicrosoftOAuthConfigurationOutput](shapes-1.md#microsoftoauthconfigurationoutput) | no |  | Configuration of a Microsoft Entra ID provider. |
| `atlassianConfiguration` | [AtlassianOAuthConfigurationOutput](shapes-1.md#atlassianoauthconfigurationoutput) | no |  | Configuration of an Atlassian provider. |
| `oktaConfiguration` | [OktaOAuthConfigurationOutput](shapes-1.md#oktaoauthconfigurationoutput) | no |  | Configuration of an Okta provider. |
| `slackConfiguration` | [SlackOAuthConfigurationOutput](shapes-1.md#slackoauthconfigurationoutput) | no |  | Configuration of a Slack provider. |
| `salesforceConfiguration` | [SalesforceOAuthConfigurationOutput](shapes-1.md#salesforceoauthconfigurationoutput) | no |  | Configuration of a Salesforce provider. |
| `linkedinConfiguration` | [LinkedinOAuthConfigurationOutput](shapes-1.md#linkedinoauthconfigurationoutput) | no |  | Configuration of a LinkedIn provider. |
| `customConfiguration` | [CustomOAuthConfigurationOutput](shapes-1.md#customoauthconfigurationoutput) | no |  | Configuration of a provider for any other OAuth authorization server. |

### OktaOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from Okta. The Okta organization's domain determines its endpoints, so `oktaDomain` is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |
| `oktaDomain` | string | yes | length 1..253 | Okta org domain (e.g. "mycompany.okta.com"). Resolves per-tenant endpoints. |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationInput](shapes-1.md#onbehalfoftokenexchangeconfigurationinput) | no |  |  |

### OktaOAuthConfigurationOutput

- Kind: structure
- An Okta provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationOutput](shapes-1.md#onbehalfoftokenexchangeconfigurationoutput) | no |  |  |

### OnBehalfOfTokenExchangeConfigurationInput

- Kind: structure
- Configures on-behalf-of token exchange (RFC 8693) for a credential provider, so the provider can trade a token identifying a user for a token scoped to another audience while preserving that user's identity. Supply this to enable the `TOKEN_EXCHANGE` grant; omit it on update to leave the existing exchange configuration unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subjectTokenSource` | [SubjectTokenSourceConfiguration](shapes-1.md#subjecttokensourceconfiguration) | yes |  | Where an on-behalf-of token exchange gets the subject token. The token identifying the user the exchanged token will represent. Set exactly one member. |
| `tokenExchangeActorConfiguration` | [TokenExchangeActorConfigurationInput](shapes-1.md#tokenexchangeactorconfigurationinput) | no |  | The actor presented alongside the subject in a token exchange, the party acting on the user's behalf. Omit to send no actor token. |
| `tokenExchangeRequesterConfiguration` | [TokenExchangeRequesterConfigurationInput](shapes-1.md#tokenexchangerequesterconfigurationinput) | no |  | How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token. |

### OnBehalfOfTokenExchangeConfigurationOutput

- Kind: structure
- The provider's on-behalf-of token exchange configuration as stored, with client secrets reported as Secrets Manager ARNs rather than values. Present only when the provider is configured for token exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subjectTokenSource` | [SubjectTokenSourceConfiguration](shapes-1.md#subjecttokensourceconfiguration) | yes |  | Where an on-behalf-of token exchange gets the subject token. The token identifying the user the exchanged token will represent. Set exactly one member. |
| `tokenExchangeActorConfiguration` | [TokenExchangeActorConfigurationOutput](shapes-1.md#tokenexchangeactorconfigurationoutput) | no |  | The actor presented alongside the subject in a token exchange, the party acting on the user's behalf. Omit to send no actor token. |
| `tokenExchangeRequesterConfiguration` | [TokenExchangeRequesterConfigurationOutput](shapes-1.md#tokenexchangerequesterconfigurationoutput) | no |  | How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token. |

### ProviderEncryptionConfiguration

- Kind: union
- How a single credential provider's cached tokens are encrypted at rest. Set exactly one member. A provider either uses its own customer-managed KMS key or inherits whatever the parent pool uses; it cannot independently choose service-managed encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerManaged` | [CustomerManagedEncryption](shapes-1.md#customermanagedencryption) | no |  | Encrypt this provider's cached tokens with a customer managed key of its own, instead of the key the parent pool uses. Supply it again with a different key to rotate. |
| `inheritFromPool` | unit | no |  | Inherit the parent pool's encryption configuration. |

### ProviderStatus

- Kind: enum
- Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.

| Value | Description |
|---|---|
| `CREATING` | The provider is being created and cannot yet issue credentials. It becomes `READY` when creation finishes, or `FAILED` if it does not. |
| `UPDATING` | An update is being applied. The provider keeps issuing credentials using its previous configuration until the update completes. |
| `DELETING` | The provider is being deleted and can no longer issue credentials. Terminal from the caller's perspective: the provider disappears when deletion finishes, and subsequent reads return a resource-not-found error. |
| `READY` | The provider is fully configured and can issue credentials. |
| `FAILED` | The provider could not be created or updated and cannot issue credentials. Check `statusReason` for the cause; delete the provider and create it again once the cause is addressed. |

### ProviderType

- Kind: enum
- The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time.

| Value | Description |
|---|---|
| `OAUTH` | The provider obtains OAuth 2.0 access tokens from an authorization server, using client credentials and endpoints you configure. |
| `API_KEY` | The provider presents a static API key, supplied at creation or referenced in a secret you own. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource that could not be found, echoed from the request. |
| `resourceType` | string | no |  | The type of the resource named by `resourceId`, when present. |

### SalesforceOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from Salesforce. The organization's My Domain host determines its endpoints, so `instanceUrl` is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |
| `instanceUrl` | string | yes | length 1..2048 | Salesforce My Domain host (e.g. "mycompany.my.salesforce.com"). |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationInput](shapes-1.md#onbehalfoftokenexchangeconfigurationinput) | no |  |  |

### SalesforceOAuthConfigurationOutput

- Kind: structure
- A Salesforce provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |
| `onBehalfOfTokenExchangeConfiguration` | [OnBehalfOfTokenExchangeConfigurationOutput](shapes-1.md#onbehalfoftokenexchangeconfigurationoutput) | no |  |  |

### SecretReference

- Kind: structure
- A reference to a credential held in a Secrets Manager secret that you own and manage. Use this instead of supplying the credential directly, so the value stays in your own secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretId` | string | yes | length 1..2048 | Name or Amazon Resource Name of a secret in AWS Secrets Manager that you own. The secret must be in the same Region as the resource that references it, and its resource policy must allow this service to read it. |
| `jsonKey` | string | yes | length 1..128 | Key to read from the secret's JSON payload. The secret value must be a JSON object, and this key must be present in it; the value stored under the key is used as the credential. |

### SecretSource

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `EXTERNAL` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using `serviceCode` and `quotaCode`, then retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource whose quota was exceeded, when the quota applies to a specific resource rather than the account. |
| `resourceType` | string | no |  | The type of the resource named by `resourceId`, when present. |
| `serviceCode` | string | no |  | The Service Quotas requirement that identifies the originating service. |
| `quotaCode` | string | no |  | The Service Quotas requirement that identifies the originating quota. |

### SlackOAuthConfigurationInput

- Kind: structure
- Settings for a provider that obtains credentials from Slack. Slack's OAuth endpoints are known to the service, so only client credentials are required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  |  |

### SlackOAuthConfigurationOutput

- Kind: structure
- A Slack provider's stored configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthDiscovery` | [OAuthDiscovery](shapes-1.md#oauthdiscovery) | no |  |  |
| `clientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  |  |

### Status

- Kind: enum
- Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches `READY` or `FAILED` on its own. Poll with the matching `Get` operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.

| Value | Description |
|---|---|
| `CREATING` | The resource is being created and is not yet usable. It becomes `READY` when creation finishes, or `FAILED` if it does not. |
| `UPDATING` | An update is being applied. The resource remains usable with its previous configuration until the update completes. |
| `DELETING` | The resource is being deleted and can no longer be used. Terminal from the caller's perspective: the resource disappears when deletion finishes, and subsequent reads return a resource-not-found error. |
| `READY` | The resource is fully provisioned and usable. |
| `FAILED` | The resource could not be created or updated. Check `statusReason` for the cause. The resource is not usable in this state; delete it and create it again once the cause is addressed. |

### SubjectTokenSourceConfiguration

- Kind: union
- Where an on-behalf-of token exchange gets the subject token. The token identifying the user the exchanged token will represent. Set exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamIdentityCenter` | unit | no |  | Use the identity in the caller's IAM Identity Center session as the subject. |
| `credentialProvider` | string | no | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Use an end-user token stored by the credential provider named here as the subject. |
| `credentialProviderSelf` | [CredentialBrokerSelfSubjectTokenSource](shapes-1.md#credentialbrokerselfsubjecttokensource) | no |  | Use this provider's own stored end-user token as the subject, so that the same provider both obtains the user's token and exchanges it. Requires the provider to allow the `AUTHORIZATION_CODE` grant. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring `retryAfterSeconds` when it is present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying. If this field is absent, retry with exponential backoff. |

### TokenExchangeActorConfigurationInput

- Kind: structure
- The actor presented alongside the subject in a token exchange, the party acting on the user's behalf. Omit to send no actor token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actorTokenContent` | [ActorTokenContent](shapes-1.md#actortokencontent) | yes |  | What the actor token in an on-behalf-of exchange asserts. The actor token identifies the party performing the exchange, as distinct from the user it acts for. |
| `actorTokenScopes` | list<string> | no | length 1..50 | OAuth scopes to request. The authorization server decides which of them it grants, so the issued token may carry fewer. |

### TokenExchangeActorConfigurationOutput

- Kind: structure
- The actor configuration as stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actorTokenContent` | [ActorTokenContent](shapes-1.md#actortokencontent) | yes |  | What the actor token in an on-behalf-of exchange asserts. The actor token identifies the party performing the exchange, as distinct from the user it acts for. |
| `actorTokenScopes` | list<string> | no | length 1..50 | OAuth scopes to request. The authorization server decides which of them it grants, so the issued token may carry fewer. |

### TokenExchangeRequesterConfigurationInput

- Kind: union
- How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requesterClientAuthenticationConfiguration` | [ClientAuthenticationConfigurationInput](shapes-1.md#clientauthenticationconfigurationinput) | no |  | Authenticate the exchange request with these client credentials. |
| `noClient` | unit | no |  | Send no client credentials on the exchange request. Takes no parameters. |

### TokenExchangeRequesterConfigurationOutput

- Kind: union
- The exchange request's client authentication as stored, with any client secret reported as a Secrets Manager ARN rather than a value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requesterClientAuthenticationConfiguration` | [ClientAuthenticationConfigurationOutput](shapes-1.md#clientauthenticationconfigurationoutput) | no |  | The client credentials used to authenticate the exchange request. |
| `noClient` | unit | no |  | No client credentials are sent on the exchange request. Takes no parameters. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use `reason` to branch in code and `message` for the human-readable detail of which field or combination of fields was at fault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  |  |

### ValidationExceptionReason

- Kind: enum
- Identifies which validation check a request failed. New values may be added over time, so treat an unrecognized value as a generic validation failure and rely on `message` for detail.

| Value | Description |
|---|---|
| `MISSING_REQUIRED_FIELD` | A required or conditionally-required field is absent. |
| `INVALID_FIELD_VALUE` | A single field's value violates a format/length/pattern rule. |
| `INVALID_SECRET_REFERENCE` | The referenced AWS Secrets Manager secret could not be found or read, the JSON key named in the reference is absent from the secret, or the secret's value is not valid JSON. |
| `FIELD_COMBINATION_INVALID` | Two fields were supplied that are mutually exclusive, or a field that requires exactly one of several alternatives received none or more than one — for example how the secret is supplied, how endpoints are discovered, or how the requester is identified for an on-behalf-of exchange. |
| `UNSUPPORTED_CONFIGURATION` | Every field is individually valid, but the service does not support this combination — for example a capability the chosen vendor does not offer, or a feature not yet available in this Region. |
| `IMMUTABLE_FIELD_CHANGE` | The update tried to change a field that is fixed once the resource is created, such as its vendor or its provider type. |
| `IDEMPOTENT_PARAMETER_MISMATCH` | The same idempotency token was reused with different request parameters. Use a new token, or resend the original request unchanged. |
| `INVALID_IDENTITY_CENTER_INSTANCE_REFERENCE` | The referenced IAM Identity Center instance does not exist or is not accessible. |
| `KMS_KEY_NOT_FOUND` | The customer-managed KMS key ARN is malformed or does not exist. |
| `KMS_KEY_DISABLED` | The customer-managed KMS key is disabled. |
| `KMS_KEY_INVALID_STATE` | The customer-managed KMS key is in an invalid state (e.g. pending deletion or pending import). |
| `KMS_KEY_INVALID_USAGE` | The customer-managed KMS key usage is not compatible (must support ENCRYPT_DECRYPT). |
| `INVALID_DISCOVERY_METADATA` | The OAuth discovery document is missing, unparseable, or lacks required fields (e.g. token_endpoint). Fix the discovery URL or the IdP's .well-known document. |
| `INVALID_IDP_RESPONSE` | The external IdP returned an HTTP 200 token response that violates RFC 6749 §5.1 — the body is unparseable or is missing the required access_token. |
| `SESSION_BINDING_URL_NOT_ALLOWED` | The supplied `sessionBindingUrl` is not one of the provider's `allowedSessionBindingUrls`. Add the URL to the provider, or use one that is already allowed. |
| `GRANT_TYPE_NOT_ALLOWED` | The provider's `allowedGrantTypes` does not include `AUTHORIZATION_CODE`, so it cannot start a user consent flow. Update the provider to allow that grant type. |
| `EXTERNAL_IDP_UNAVAILABLE` | The external identity provider that the caller configured did not return a usable response to the token or discovery request — for example its endpoint could not be reached, or it answered with something other than the expected token or metadata. This is a problem with the caller's IdP configuration or that external dependency, surfaced as a client-side validation error — it is not a failure or unavailability of this service. Verify the configured IdP endpoint is correct and responding as expected. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker-control/service/2026-09-30/credentialbroker-control-2026-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
