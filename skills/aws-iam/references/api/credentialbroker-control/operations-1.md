---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker-control/service/2026-09-30/credentialbroker-control-2026-09-30.json
---

# AWS IAM CredentialBroker Control operations (credentialbroker-control)

## Signature / Usage

Operations of `credentialbroker-control` (sdkId `CredentialBroker Control`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateCredentialProvider`, built from the `smithy.api#http` trait; no values or body.

```http
POST /CreateCredentialProvider HTTP/1.1
```

## Options / Props

### `CreateCredentialProvider`

- Creates a CredentialProvider under a parent CredentialProviderPool. The provider type is determined by which member of `providerConfigurationInput` you set: `oauthConfiguration` creates an `OAUTH` provider, `apiKeyConfiguration` an `API_KEY` provider. Set exactly one. The operation always returns 202 Accepted.<br>Creation is asynchronous. The provider is returned with a transitional `status` and reaches `READY` or `FAILED` on its own; poll `GetCredentialProvider` to observe the transition.<br>Credentials this provider caches are encrypted under the parent pool's encryption configuration unless the provider overrides it. Within `oauthConfiguration`, set `providerEncryptionConfiguration` to a customer managed key to use that key in place of the pool's, or to `inheritFromPool` to follow the pool. A provider cannot select service-managed encryption on its own, the only way to use the service-owned key is to inherit it from a pool configured that way. An OAuth provider's response reports which applies in `encryptionSource`, as `INHERITED` or `PROVIDER_OVERRIDE`, alongside the resolved `encryptionConfiguration`.<br>Required permissions: in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: `secretsmanager:GetSecretValue` and `secretsmanager:DescribeSecret` when the provider references a secret you own; `secretsmanager:CreateSecret` when you supply the credential value instead, so that the service stores it in a secret it creates; and `kms:CreateGrant`, `kms:DescribeKey`, `kms:GenerateDataKeyWithoutPlaintext`, `kms:ReEncryptFrom`, `kms:ReEncryptTo`, `kms:Encrypt`, and `kms:Decrypt` when a customer managed KMS key is in use.
- HTTP: `POST /CreateCredentialProvider` (success 202)
- CLI: `aws credentialbroker-control create-credential-provider`
- boto3: `create_credential_provider` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `secretsmanager:GetSecretValue`, `secretsmanager:DescribeSecret`, `secretsmanager:CreateSecret`, `kms:CreateGrant`, `kms:DescribeKey`, `kms:GenerateDataKeyWithoutPlaintext`, `kms:ReEncryptFrom`, `kms:ReEncryptTo`, `kms:Encrypt`, `kms:Decrypt`

Request (`CreateCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool. |
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name for the credential provider. Must be unique among the providers that currently exist in the same pool. You can change it later with UpdateCredentialProvider. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | SDK-populated idempotency token for safe retries. |
| `providerConfigurationInput` | [CredentialProviderConfigurationInput](shapes-1.md#credentialproviderconfigurationinput) | body | yes |  | Type-specific input configuration. Exactly one member must be set. |
| `tags` | map<string, string> | body | no | length 0..50 | Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies. |

Response (`CreateCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier. |
| `credentialProviderId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | body |  | The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time. |
| `status` | [ProviderStatus](shapes-1.md#providerstatus) | body |  | Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `providerConfiguration` | [CredentialProviderConfigurationOutput](shapes-1.md#credentialproviderconfigurationoutput) | body |  | Type-specific resolved configuration with redacted secrets. |
| `statusReason` | string | body | length 0..1024 | Explains why a resource is in a non-terminal status (e.g., FAILED, DELETING). |
| `createdAt` | timestamp | body |  | When the credential provider was created. |
| `updatedAt` | timestamp | body |  | When the credential provider was last modified. Equal to `createdAt` until the first successful update. |
| `tags` | map<string, string> | body | length 0..50 | Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCredentialProviderPool`

- Creates a CredentialProviderPool. The customer provides the pool name; the service generates the pool id and ARN.<br>Creation is asynchronous. The operation returns the pool with a transitional `status`, and the pool reaches `READY` or `FAILED` on its own; poll `GetCredentialProviderPool` to observe the transition.<br>The encryption configuration you set here governs every credential provider in the pool: a provider encrypts the credentials it caches under the pool's configuration unless it overrides that with a customer managed key of its own. A provider that inherits follows the pool, so setting or changing the pool's key later moves those providers onto the new key, while a provider that set its own key is unaffected.<br>Required permissions: this operation needs additional permissions depending on how you configure the pool. If you associate an IAM Identity Center instance, you also need `sso:CreateApplication`, `sso:PutApplicationAuthenticationMethod`, `sso:PutApplicationGrant`, and `sso:PutApplicationAssignmentConfiguration`. If you encrypt with a customer managed KMS key, you also need `kms:CreateGrant` and `kms:DescribeKey` on that key.
- HTTP: `POST /CreateCredentialProviderPool` (success 202)
- CLI: `aws credentialbroker-control create-credential-provider-pool`
- boto3: `create_credential_provider_pool` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sso:CreateApplication`, `sso:PutApplicationAuthenticationMethod`, `sso:PutApplicationGrant`, `sso:PutApplicationAssignmentConfiguration`, `kms:CreateGrant`, `kms:DescribeKey`

Request (`CreateCredentialProviderPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name for the credential provider pool. Must be unique among the pools that currently exist in your account. You can change it later with UpdateCredentialProviderPool. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | SDK auto-populates; enables safe retries. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own. |
| `identityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | body | no |  | Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application. |
| `tags` | map<string, string> | body | no | length 0..50 | Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies. |

Response (`CreateCredentialProviderPoolResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderPoolArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse. |
| `status` | [Status](shapes-1.md#status) | body |  | Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches `READY` or `FAILED` on its own. Poll with the matching `Get` operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own. |
| `identityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | body |  | Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application. |
| `identityCenterApplicationArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):sso::[0-9]{12}:application/ssoins-[0-9a-f]{16}/apl-[0-9a-f]{16}$` | Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value. |
| `createdAt` | timestamp | body |  | When the pool was created. |
| `updatedAt` | timestamp | body |  | When the pool was last modified. Equal to `createdAt` until the first successful update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCredentialProvider`

- Accepts an asynchronous request to delete a CredentialProvider of any provider type.<br>The operation is idempotent. Poll `GetCredentialProvider` until it returns a resource-not-found error to observe that deletion has finished.<br>Required permissions: in addition to permission for this operation, the service performs `secretsmanager:DeleteSecret` on your behalf, but only when the provider's credential is held in a secret the service created. A provider that references a secret you own leaves that secret untouched.
- HTTP: `POST /DeleteCredentialProvider` (success 202)
- CLI: `aws credentialbroker-control delete-credential-provider`
- boto3: `delete_credential_provider` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `secretsmanager:DeleteSecret`
- Idempotent

Request (`DeleteCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool. |
| `credentialProviderIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider. |

Response (`DeleteCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier. |
| `credentialProviderId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | body |  | The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time. |
| `status` | [ProviderStatus](shapes-1.md#providerstatus) | body |  | The provider transitions to DELETING while asynchronous cleanup completes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCredentialProviderPool`

- Deletes a CredentialProviderPool. Deletion is asynchronous; the pool transitions to DELETING.<br>The operation is idempotent. Poll `GetCredentialProviderPool` until it returns a resource-not-found error to observe that deletion has finished.<br>Required permissions: in addition to permission for this operation, the service performs `sso:DeleteApplication` on your behalf, but only when the pool is associated with an IAM Identity Center instance.
- HTTP: `POST /DeleteCredentialProviderPool` (success 202)
- CLI: `aws credentialbroker-control delete-credential-provider-pool`
- boto3: `delete_credential_provider_pool` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sso:DeleteApplication`
- Idempotent

Request (`DeleteCredentialProviderPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool. |

Response (`DeleteCredentialProviderPoolResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderPoolArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `status` | [Status](shapes-1.md#status) | body |  | Delete is asynchronous; the pool transitions to DELETING. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCredentialProvider`

- Retrieves a CredentialProvider of any provider type. Credential material is never returned: the response reports the Amazon Resource Name of the secret holding each credential, not its value. Nor does the response include the provider's tags; call `ListTagsForResource` for those.<br>This is also the operation to poll while an asynchronous create, update, or delete settles: `status` reports the transition. Once a delete finishes the provider no longer exists, so this operation returns `ResourceNotFoundException` rather than a deleted status.
- HTTP: `POST /GetCredentialProvider` (success 200)
- CLI: `aws credentialbroker-control get-credential-provider`
- boto3: `get_credential_provider` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool. |
| `credentialProviderIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider. |

Response (`GetCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier. |
| `credentialProviderId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | body |  | The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time. |
| `status` | [ProviderStatus](shapes-1.md#providerstatus) | body |  | Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `providerConfiguration` | [CredentialProviderConfigurationOutput](shapes-1.md#credentialproviderconfigurationoutput) | body |  | Type-specific configuration. The member that is set matches providerType. |
| `statusReason` | string | body | length 0..1024 | Explains why a resource is in a non-terminal status (e.g., FAILED, DELETING). |
| `createdAt` | timestamp | body |  | When the credential provider was created. |
| `updatedAt` | timestamp | body |  | When the credential provider was last modified. Equal to `createdAt` until the first successful update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCredentialProviderPool`

- Retrieves a CredentialProviderPool by identifier. The response does not include the pool's tags; call `ListTagsForResource` for those.<br>This is also the operation to poll while an asynchronous create, update, or delete settles: `status` reports the transition. Once a delete finishes the pool no longer exists, so this operation returns `ResourceNotFoundException` rather than a deleted status.
- HTTP: `POST /GetCredentialProviderPool` (success 200)
- CLI: `aws credentialbroker-control get-credential-provider-pool`
- boto3: `get_credential_provider_pool` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetCredentialProviderPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool. |

Response (`GetCredentialProviderPoolResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderPoolArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse. |
| `status` | [Status](shapes-1.md#status) | body |  | Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches `READY` or `FAILED` on its own. Poll with the matching `Get` operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own. |
| `identityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | body |  | Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application. |
| `identityCenterApplicationArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):sso::[0-9]{12}:application/ssoins-[0-9a-f]{16}/apl-[0-9a-f]{16}$` | Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value. |
| `statusReason` | string | body | length 0..1024 | Present when status = FAILED. |
| `createdAt` | timestamp | body |  | When the pool was created. |
| `updatedAt` | timestamp | body |  | When the pool was last modified. Equal to `createdAt` until the first successful update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCredentialProviderPools`

- Lists the CredentialProviderPools in your account, optionally filtered by name substring. Each entry is a summary that omits the pool's encryption and IAM Identity Center configuration; call `GetCredentialProviderPool` for a single pool's full detail.
- HTTP: `POST /ListCredentialProviderPools` (success 200)
- CLI: `aws credentialbroker-control list-credential-provider-pools`
- boto3: `list_credential_provider_pools` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCredentialProviderPoolsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nameContains` | string | body | no | length 1..255 | Return only pools whose name contains this substring. Matching is case-sensitive. Omit to return pools of any name. |
| `nextToken` | string | body | no | length 1..2048 | Continues a previous `ListCredentialProviderPools` call. Set it to the `nextToken` the previous response returned, passed back unchanged. Valid only when you received a `nextToken`; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as `ValidationException`. |
| `maxResults` | integer | body | no | range 1..20 | The maximum number of pools to return in one page. The service might return fewer than the number you request even when more results are available, so check `nextToken` on every response rather than inferring from the number of items returned. |

Response (`ListCredentialProviderPoolsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[CredentialProviderPoolSummary](shapes-1.md#credentialproviderpoolsummary)> | body |  | A page of credential provider pools, each a summary that omits the pool's encryption and IAM Identity Center configuration. Empty when the account has no pools, or none that match the requested filter. |
| `nextToken` | string | body | length 1..2048 | Present when more results are available than this response contains; absent on the last page. Call `ListCredentialProviderPools` again with this value to get the next page, and repeat until a response comes back without a `nextToken`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCredentialProviders`

- Lists the CredentialProviders in a pool, optionally filtered by name substring and provider type. Each entry is a summary that omits the provider's type-specific configuration; call `GetCredentialProvider` for a single provider's full detail.<br>Results are returned in no particular order, and the order may change between calls. Do not rely on it.
- HTTP: `POST /ListCredentialProviders` (success 200)
- CLI: `aws credentialbroker-control list-credential-providers`
- boto3: `list_credential_providers` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCredentialProvidersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Parent pool identifier. Accepts an ARN or service-generated ID. |
| `nameContains` | string | body | no | length 1..255 | Return only providers whose name contains this substring. Matching is case-sensitive. Omit to return providers of any name. |
| `providerTypes` | list<[ProviderType](shapes-1.md#providertype)> | body | no | length 1..10 | Provider types to include. When omitted, all provider types are returned. |
| `maxResults` | integer | body | no | range 1..20 | The maximum number of providers to return in one page. The service might return fewer than the number you request even when more results are available, so check `nextToken` on every response rather than inferring from the number of items returned. |
| `nextToken` | string | body | no | length 1..2048 | Continues a previous `ListCredentialProviders` call. Set it to the `nextToken` the previous response returned, passed back unchanged. Valid only when you received a `nextToken`; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as `ValidationException`. |

Response (`ListCredentialProvidersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[CredentialProviderSummary](shapes-1.md#credentialprovidersummary)> | body |  | A page of credential providers, each a summary that omits the provider's type-specific configuration. Empty when the pool contains no providers, or none that match the requested filters. |
| `nextToken` | string | body | length 1..2048 | Present when more results are available than this response contains; absent on the last page. Call `ListCredentialProviders` again with this value to get the next page, and repeat until a response comes back without a `nextToken`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags attached to a credential provider pool or a credential provider. Returns an empty map when the resource has no tags.
- HTTP: `POST /ListTagsForResource` (success 200)
- CLI: `aws credentialbroker-control list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..1010; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):credentialbroker:[a-z0-9-]*:[0-9]{12}:credentialproviderpool/[a-z0-9]+((/credentialprovider/[a-z0-9]+)?)$` | Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or replaces tags on a credential provider pool or a credential provider. A key that is already present on the resource has its value overwritten; keys that are not named are left alone. Takes effect immediately.<br>The operation is idempotent.
- HTTP: `POST /TagResource` (success 200)
- CLI: `aws credentialbroker-control tag-resource`
- boto3: `tag_resource` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..1010; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):credentialbroker:[a-z0-9-]*:[0-9]{12}:credentialproviderpool/[a-z0-9]+((/credentialprovider/[a-z0-9]+)?)$` | Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool. |
| `tags` | map<string, string> | body | yes | length 1..50; length 0..50 | Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a credential provider pool or a credential provider. Keys that are not present on the resource are ignored, so removing the same keys twice succeeds. Takes effect immediately.<br>The operation is idempotent.
- HTTP: `POST /UntagResource` (success 200)
- CLI: `aws credentialbroker-control untag-resource`
- boto3: `untag_resource` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..1010; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b):credentialbroker:[a-z0-9-]*:[0-9]{12}:credentialproviderpool/[a-z0-9]+((/credentialprovider/[a-z0-9]+)?)$` | Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool. |
| `tagKeys` | list<string> | body | yes | length 1..50 | A list of tag keys. Keys that are not present on the resource are ignored. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCredentialProvider`

- Updates a CredentialProvider asynchronously. Supply only the fields to change; omitted fields are left unchanged (partial update). The configuration member you set must match the provider's existing type — an update cannot change the provider type.<br>The operation is idempotent. It returns the provider with a transitional `status`; poll `GetCredentialProvider` to observe the transition.<br>Required permissions: in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: `secretsmanager:GetSecretValue` and `secretsmanager:DescribeSecret` when the provider references a secret you own; `secretsmanager:CreateSecret` and `secretsmanager:PutSecretValue` when you supply the credential value instead, so that the service stores it in a secret it creates or updates; `secretsmanager:DeleteSecret` when an update leaves a service-created secret no longer needed; and `kms:CreateGrant`, `kms:DescribeKey`, `kms:GenerateDataKeyWithoutPlaintext`, `kms:ReEncryptFrom`, `kms:ReEncryptTo`, `kms:Encrypt`, and `kms:Decrypt` when a customer managed KMS key is in use.
- HTTP: `POST /UpdateCredentialProvider` (success 202)
- CLI: `aws credentialbroker-control update-credential-provider`
- boto3: `update_credential_provider` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `secretsmanager:GetSecretValue`, `secretsmanager:DescribeSecret`, `secretsmanager:CreateSecret`, `secretsmanager:PutSecretValue`, `secretsmanager:DeleteSecret`, `kms:CreateGrant`, `kms:DescribeKey`, `kms:GenerateDataKeyWithoutPlaintext`, `kms:ReEncryptFrom`, `kms:ReEncryptTo`, `kms:Encrypt`, `kms:Decrypt`
- Idempotent

Request (`UpdateCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool. |
| `credentialProviderIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider. |
| `name` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | Rename the provider. If provided, MUST be unique within the pool; omitting leaves the name unchanged. |
| `providerConfigurationInput` | [CredentialProviderConfigurationInput](shapes-1.md#credentialproviderconfigurationinput) | body | no |  | Type-specific fields to update. Omit to change only the name; within that member, omit any field to leave it unchanged. The member must match the provider's existing type. |

Response (`UpdateCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier. |
| `credentialProviderId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse. |
| `providerType` | [ProviderType](shapes-1.md#providertype) | body |  | The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time. |
| `status` | [ProviderStatus](shapes-1.md#providerstatus) | body |  | Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `providerConfiguration` | [CredentialProviderConfigurationOutput](shapes-1.md#credentialproviderconfigurationoutput) | body |  |  |
| `statusReason` | string | body | length 0..1024 | Explains why a resource is in a non-terminal status (e.g., FAILED, DELETING). |
| `createdAt` | timestamp | body |  | When the credential provider was created. |
| `updatedAt` | timestamp | body |  | When the credential provider was last modified. Equal to `createdAt` until the first successful update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCredentialProviderPool`

- Updates a CredentialProviderPool. Partial update, only provided fields are modified; omitted fields are left unchanged.<br>The update is applied asynchronously and the operation is idempotent. The operation returns the pool with a transitional `status`; poll `GetCredentialProviderPool` to observe the transition.<br>Required permissions: in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: `sso:CreateApplication`, `sso:PutApplicationAuthenticationMethod`, `sso:PutApplicationGrant`, and `sso:PutApplicationAssignmentConfiguration` when the request associates an IAM Identity Center instance; `sso:DeleteApplication` when it disassociates one; and `kms:CreateGrant`, `kms:DescribeKey`, `kms:GenerateDataKeyWithoutPlaintext`, `kms:ReEncryptFrom`, `kms:ReEncryptTo`, `kms:Encrypt`, and `kms:Decrypt` when it sets or changes a customer managed KMS key, which re-encrypts the pool's stored credentials under that key.
- HTTP: `POST /UpdateCredentialProviderPool` (success 202)
- CLI: `aws credentialbroker-control update-credential-provider-pool`
- boto3: `update_credential_provider_pool` (client `credentialbroker-control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sso:CreateApplication`, `sso:PutApplicationAuthenticationMethod`, `sso:PutApplicationGrant`, `sso:PutApplicationAssignmentConfiguration`, `sso:DeleteApplication`, `kms:CreateGrant`, `kms:DescribeKey`, `kms:GenerateDataKeyWithoutPlaintext`, `kms:ReEncryptFrom`, `kms:ReEncryptTo`, `kms:Encrypt`, `kms:Decrypt`
- Idempotent

Request (`UpdateCredentialProviderPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderPoolIdentifier` | string | body | yes | length 1..256; pattern `^(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})$` | Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool. |
| `name` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | Rename the pool. If provided, MUST be unique within the account; omitting leaves the name unchanged. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | Changes how cached tokens are encrypted at rest for the providers in this pool. Use it to move between a customer managed key and a service-owned key, or to point at a different customer managed key. Omit to leave the current configuration unchanged. Providers that override the pool with a key of their own are unaffected. |
| `identityCenterUpdate` | [IdentityCenterUpdate](shapes-1.md#identitycenterupdate) | body | no |  | Identity Center update action. Omit to preserve existing binding. |

Response (`UpdateCredentialProviderPoolResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderPoolArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}$` | Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier. |
| `credentialProviderPoolId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]{1,128}$` | The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse. |
| `status` | [Status](shapes-1.md#status) | body |  | Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches `READY` or `FAILED` on its own. Poll with the matching `Get` operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | How cached tokens are encrypted at rest. Set exactly one member: a customer-managed configuration must name a KMS key, and a service-managed configuration takes no parameters. |
| `identityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | body |  | Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application. |
| `identityCenterApplicationArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):sso::[0-9]{12}:application/ssoins-[0-9a-f]{16}/apl-[0-9a-f]{16}$` | Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value. |
| `createdAt` | timestamp | body |  | When the pool was created. |
| `updatedAt` | timestamp | body |  | When the pool was last modified. Equal to `createdAt` until the first successful update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker-control/service/2026-09-30/credentialbroker-control-2026-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/credentialbroker-control/2026-09-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 13 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); lists 19 action(s) for the IAM prefix `credentialbroker`, which the documentation does not list yet. The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
