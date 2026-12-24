---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control operations (bedrock-agentcore-control) (part 4/4)

## Signature / Usage

Operations of `bedrock-agentcore-control` (sdkId `Bedrock AgentCore Control`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateAgentInsightStore`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /agent-insight-stores/{agentInsightStoreId} HTTP/1.1
```

## Options / Props

### `UpdateAgentInsightStore`

- Updates the enablement status or encryption configuration of an Agent Insight Store.
- HTTP: `PUT /agent-insight-stores/{agentInsightStoreId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-agent-insight-store`
- boto3: `update_agent_insight_store` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateAgentInsightStore`
- Idempotent

Request (`UpdateAgentInsightStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `agentInsightStoreId` | string | uri | yes | length 1..64; pattern `^[a-z0-9-]+$` | Specifies the unique identifier of the Agent Insight Store to update. |
| `enablementStatus` | [AgentInsightStoreEnablementStatus](shapes-1.md#agentinsightstoreenablementstatus) | body | no |  | Specifies whether the Agent Insight Store accepts new Agent Insights. If you don't specify this parameter, the store's current enablement setting remains unchanged. |
| `encryptionConfiguration` | [AgentInsightStoreEncryptionConfiguration](shapes-1.md#agentinsightstoreencryptionconfiguration) | body | no |  | Specifies the encryption mode and key configuration to use for new Agent Insights. If you don't specify this parameter, the store's current encryption configuration remains unchanged. |

Response (`UpdateAgentInsightStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentInsightStoreArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:agent-insight-store\/[a-z0-9-]{1,64}$` | The Amazon Resource Name (ARN) of the updated Agent Insight Store. |
| `agentInsightStoreId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | The unique identifier of the updated Agent Insight Store. |
| `status` | [AgentInsightStoreStatus](shapes-1.md#agentinsightstorestatus) | body |  | The lifecycle status of the Agent Insight Store after the update request. Valid values:<br>ACTIVE<br>The store is available.<br>UPDATING<br>The service is applying a requested change.<br>INACTIVE<br>The store does not accept new Agent Insights.<br>ERROR<br>The store requires intervention. |
| `enablementStatus` | [AgentInsightStoreEnablementStatus](shapes-1.md#agentinsightstoreenablementstatus) | body |  | Specifies whether the Agent Insight Store accepts new Agent Insights after the update request. |
| `updatedAt` | timestamp | body |  | The date and time when the Agent Insight Store was last updated. |
| `failureReason` | string | body | length 0..2048; sensitive | Describes the failure that prevented the Agent Insight Store from reaching its requested lifecycle status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateAgentRuntime`

- Updates an existing Amazon Secure Agent.
- HTTP: `PUT /runtimes/{agentRuntimeId}/` (success 202)
- CLI: `aws bedrock-agentcore-control update-agent-runtime`
- boto3: `update_agent_runtime` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:PassCapacityProvider`, `bedrock-agentcore:UpdateAgentRuntime`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate`
- Idempotent

Request (`UpdateAgentRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime to update. |
| `agentRuntimeArtifact` | [AgentRuntimeArtifact](shapes-3.md#agentruntimeartifact) | body | yes |  | The updated artifact of the AgentCore Runtime. |
| `roleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The updated IAM role ARN that provides permissions for the AgentCore Runtime. |
| `networkConfiguration` | [NetworkConfiguration](shapes-5.md#networkconfiguration) | body | no |  | The updated network configuration for the AgentCore Runtime. |
| `description` | string | body | no | length 1..4096; sensitive | The updated description of the AgentCore Runtime. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  | The updated authorizer configuration for the AgentCore Runtime. |
| `requestHeaderConfiguration` | [RequestHeaderConfiguration](shapes-3.md#requestheaderconfiguration) | body | no |  | The updated configuration for HTTP request headers that will be passed through to the runtime. |
| `protocolConfiguration` | [ProtocolConfiguration](shapes-4.md#protocolconfiguration) | body | no |  | The updated protocol configuration for the AgentCore Runtime, including the protocol, port, and path on which the agent server is available. |
| `lifecycleConfiguration` | [LifecycleConfiguration](shapes-2.md#lifecycleconfiguration) | body | no |  | The updated life cycle configuration for the AgentCore Runtime. |
| `hooksConfiguration` | [RuntimeHooksConfiguration](shapes-3.md#runtimehooksconfiguration) | body | no |  | The updated lifecycle hooks configuration for the AgentCore Runtime. |
| `metadataConfiguration` | [RuntimeMetadataConfiguration](shapes-3.md#runtimemetadataconfiguration) | body | no |  | The updated configuration for microVM Metadata Service (MMDS) settings for the AgentCore Runtime. |
| `environmentVariables` | map<string, string> | body | no | length 0..50; sensitive | Updated environment variables to set in the AgentCore Runtime environment. |
| `filesystemConfigurations` | list<[FilesystemConfiguration](shapes-4.md#filesystemconfiguration)> | body | no | length 0..5 | The updated filesystem configurations to mount into the AgentCore Runtime. |
| `capacityProviderConfiguration` | [CapacityProviderConfiguration](shapes-3.md#capacityproviderconfiguration) | body | no |  | The updated capacity provider configuration for the AgentCore Runtime. |
| `platformVersion` | string | body | no | length 1..128; pattern `^[^\s]+$` | The updated version of the runtime platform to use for the AgentCore Runtime. |
| `allowedPorts` | list<[AllowedPort](shapes-3.md#allowedport)> | body | no | length 1..5 | The updated additional ports on the AgentCore Runtime that are reachable through the runtime's session URL. Specify one to five non-overlapping entries, each containing either a single port or an inclusive port range. Ports must be between `8000` and `12000`, excluding the reserved port `8443`. |
| `resourceConfigurations` | list<[ResourceConfiguration](shapes-3.md#resourceconfiguration)> | body | no | length ..1 | The updated resource configurations for the AgentCore Runtime. You can specify at most one resource configuration. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body | no | length ..1 | The CPU configurations for the AgentCore Runtime. Immutable after creation. Supported only with Runtime platform version V2. |
| `workloadIdentityTemplateArn` | string | body | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of a workload identity template to replace the runtime's current template. You can change the template only on a runtime that was created with one; a runtime created without a template can't have one added. Omit this field to keep the runtime's current template. The new template must be in your own account or owned by your organization, and you need the `iam:PassWorkloadIdentityTemplate` permission to pass it. |

Response (`UpdateAgentRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the updated AgentCore Runtime. |
| `agentRuntimeId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the updated AgentCore Runtime. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  | The workload identity details for the updated AgentCore Runtime. |
| `workloadIdentityTemplateArn` | string | body | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the workload identity template that the updated AgentCore Runtime uses. |
| `agentRuntimeVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the updated AgentCore Runtime. |
| `createdAt` | timestamp | body |  | The timestamp when the AgentCore Runtime was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the AgentCore Runtime was last updated. |
| `status` | [AgentRuntimeStatus](shapes-1.md#agentruntimestatus) | body |  | The current status of the updated AgentCore Runtime. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateAgentRuntimeEndpoint`

- Updates an existing Amazon Bedrock AgentCore Runtime endpoint.
- HTTP: `PUT /runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/` (success 202)
- CLI: `aws bedrock-agentcore-control update-agent-runtime-endpoint`
- boto3: `update_agent_runtime_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateAgentRuntimeEndpoint`
- Idempotent

Request (`UpdateAgentRuntimeEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime associated with the endpoint. |
| `endpointName` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the AgentCore Runtime endpoint to update. |
| `agentRuntimeVersion` | string | body | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The updated version of the AgentCore Runtime for the endpoint. |
| `description` | string | body | no | length 1..256 | The updated description of the AgentCore Runtime endpoint. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateAgentRuntimeEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `liveVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The currently deployed version of the AgentCore Runtime on the endpoint. |
| `targetVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The target version of the AgentCore Runtime for the endpoint. |
| `agentRuntimeEndpointArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}/runtime-endpoint/[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime endpoint. |
| `agentRuntimeArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime. |
| `status` | [AgentRuntimeEndpointStatus](shapes-1.md#agentruntimeendpointstatus) | body |  | The current status of the updated AgentCore Runtime endpoint. |
| `createdAt` | timestamp | body |  | The timestamp when the AgentCore Runtime endpoint was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the AgentCore Runtime endpoint was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateApiKeyCredentialProvider`

- Updates an existing API key credential provider.
- HTTP: `POST /identities/UpdateApiKeyCredentialProvider`
- CLI: `aws bedrock-agentcore-control update-api-key-credential-provider`
- boto3: `update_api_key_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateApiKeyCredentialProvider`
- Idempotent

Request (`UpdateApiKeyCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the API key credential provider to update. |
| `apiKey` | string | body | no | length ..65536; model default `""`; sensitive | The new API key to use for authentication. This value replaces the existing API key and is encrypted and stored securely. |
| `apiKeySecretConfig` | [SecretReference](shapes-4.md#secretreference) | body | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the API key. This includes the secret ID and the JSON key used to extract the API key value from the secret. Required when `apiKeySecretSource` is set to `EXTERNAL`. |
| `apiKeySecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body | no |  | The source type of the API key secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |

Response (`UpdateApiKeyCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `apiKeySecretArn` | [Secret](shapes-3.md#secret) | body |  | The Amazon Resource Name (ARN) of the API key secret in Amazon Web Services Secrets Manager. |
| `apiKeySecretJsonKey` | string | body | length 1..128 | The JSON key used to extract the API key value from the Amazon Web Services Secrets Manager secret. |
| `apiKeySecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body |  | The source type of the API key secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the API key credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the API key credential provider. |
| `createdTime` | timestamp | body |  | The timestamp when the API key credential provider was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the API key credential provider was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateCapacityProvider`

- Updates a capacity provider. Only the description can be changed. To change other configuration, such as instance types, networking, or storage, create a new capacity provider.
- HTTP: `PUT /capacity-providers/{capacityProviderId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-capacity-provider`
- boto3: `update_capacity_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateCapacityProvider`
- Idempotent

Request (`UpdateCapacityProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capacityProviderId` | string | uri | yes | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider to update. |
| `description` | [UpdatedDescription](shapes-4.md#updateddescription) | body | no |  | The updated description of the capacity provider. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`UpdateCapacityProviderOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderId` | string | body | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider. |
| `capacityProviderArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:capacity-provider/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the capacity provider. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the capacity provider. |
| `status` | [CapacityProviderStatus](shapes-1.md#capacityproviderstatus) | body |  | The current status of the capacity provider. For possible values, see `CapacityProviderStatus`. |
| `createdAt` | timestamp | body |  | The timestamp when the capacity provider was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the capacity provider was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateConfigurationBundle`

- Updates a configuration bundle by creating a new version with the specified changes. Each update creates a new version in the version history.
- HTTP: `PUT /configuration-bundles/{bundleId}`
- CLI: `aws bedrock-agentcore-control update-configuration-bundle`
- boto3: `update_configuration_bundle` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateConfigurationBundle`

Request (`UpdateConfigurationBundleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `bundleId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle to update. |
| `bundleName` | string | body | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}$` | The updated name for the configuration bundle. |
| `description` | string | body | no | length 1..500; pattern `^.+$`; sensitive | The updated description for the configuration bundle. |
| `components` | map<string, [ComponentConfiguration](shapes-1.md#componentconfiguration)> | body | no |  | The updated component configurations. Creates a new version of the bundle. |
| `parentVersionIds` | list<string> | body | yes |  | A list of parent version identifiers for lineage tracking. Regular commits have a single parent. Merge commits have two parents: the target branch parent and the source branch parent. If the branch already exists, the first parent must be the latest version on that branch. |
| `branchName` | string | body | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9_/-]{0,127}$` | The branch name for this version. If not specified, inherits the parent's branch or defaults to `mainline`. |
| `commitMessage` | string | body | yes | length 1..500 | A commit message describing the changes in this version. |
| `createdBy` | [VersionCreatedBySource](shapes-5.md#versioncreatedbysource) | body | no |  | The source that created this version, including the source name and optional ARN. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Optional KMS key ARN for encrypting component configurations. If provided, components will be encrypted with this key. If the bundle already has a KMS key, this rotates to the new key. |

Response (`UpdateConfigurationBundleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the updated configuration bundle. |
| `bundleId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the updated configuration bundle. |
| `versionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The new version identifier created by this update. |
| `updatedAt` | timestamp | body |  | The timestamp when the configuration bundle was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateConsentPortal`

- Updates an existing consent portal.
- HTTP: `POST /identities/UpdateConsentPortal` (success 202)
- CLI: `aws bedrock-agentcore-control update-consent-portal`
- boto3: `update_consent_portal` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateConsentPortal`
- Idempotent

Request (`UpdateConsentPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consentPortalIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The identifier of the consent portal. You can specify either the consent portal ID or its Amazon Resource Name (ARN). |
| `executionRoleArn` | string | body | no | pattern `^arn:aws(-[a-z-]+)?:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in its sources. |
| `idpConfig` | [ConsentPortalIdpConfig](shapes-1.md#consentportalidpconfig) | body | no |  | The identity provider configuration that the consent portal uses to authenticate end users. |
| `description` | string | body | no | length ..512 | The description of the consent portal. |

Response (`UpdateConsentPortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sources` | list<[ConsentPortalSource](shapes-1.md#consentportalsource)> | body | length 1..1 | The resources served by the consent portal. |
| `consentPortalArn` | string | body | pattern `^arn:aws[^:]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:consent-portal/[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The Amazon Resource Name (ARN) of the consent portal. |
| `consentPortalId` | string | body | pattern `^[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The unique identifier of the consent portal. |
| `createdAt` | timestamp | body |  | The timestamp for when the consent portal was created. |
| `description` | string | body | length ..512 | The description of the consent portal. |
| `executionRoleArn` | string | body | pattern `^arn:aws(-[a-z-]+)?:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in its sources. |
| `idpConfig` | [ConsentPortalIdpConfig](shapes-1.md#consentportalidpconfig) | body |  | The identity provider configuration that the consent portal uses to authenticate end users. |
| `name` | string | body | length 1..50; pattern `^[a-zA-Z0-9_-]{1,50}$` | The name of the consent portal. |
| `portalUrl` | string | body | length 1..2000 | The URL used to access the consent portal. |
| `status` | [ConsentPortalStatus](shapes-1.md#consentportalstatus) | body |  | The current status of the consent portal. |
| `statusReason` | string | body | length 1..1024 | A message that provides additional information about the current status of the consent portal. |
| `updatedAt` | timestamp | body |  | The timestamp for when the consent portal was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateDataset`

- Updates a dataset's metadata. Synchronous operation. Only provided fields are updated; omitted fields remain unchanged. To modify dataset content, use `AddDatasetExamples`, `UpdateDatasetExamples`, or `DeleteDatasetExamples`.
- HTTP: `PUT /datasets/{datasetId}` (success 200)
- CLI: `aws bedrock-agentcore-control update-dataset`
- boto3: `update_dataset` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateDataset`
- Idempotent

Request (`UpdateDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset to update. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `description` | string | body | no | length ..200 | The updated description for the dataset. |

Response (`UpdateDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the updated dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the updated dataset. |
| `updatedAt` | timestamp | body |  | The timestamp when the dataset was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateDatasetExamples`

- Updates multiple existing examples in-place on DRAFT. All examples are validated against the dataset's schema type before any writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing semantics).
- HTTP: `POST /datasets/{datasetId}/examples/update` (success 202)
- CLI: `aws bedrock-agentcore-control update-dataset-examples`
- boto3: `update_dataset_examples` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateDatasetExamples`

Request (`UpdateDatasetExamplesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `examples` | list<document> | body | yes | length 1..1000 | Examples to update. Each element is a JSON object containing a required `exampleId` field identifying the existing example, plus the replacement fields. Maximum 1000 examples per call. |

Response (`UpdateDatasetExamplesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | body |  | The current status of the dataset. |
| `updatedCount` | long | body |  | The number of examples updated. |
| `updatedAt` | timestamp | body |  | The timestamp when the examples were updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateEvaluator`

- Updates a custom evaluator's configuration, description, or evaluation level. Built-in evaluators cannot be updated. The evaluator must not be locked for modification.
- HTTP: `PUT /evaluators/{evaluatorId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-evaluator`
- boto3: `update_evaluator` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateEvaluator`
- Idempotent

Request (`UpdateEvaluatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `evaluatorId` | string | uri | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator to update. |
| `description` | string | body | no | length 1..200; sensitive | The updated description of the evaluator. |
| `evaluatorConfig` | [EvaluatorConfig](shapes-3.md#evaluatorconfig) | body | no |  | The updated configuration for the evaluator. Specify either LLM-as-a-Judge settings with instructions, rating scale, and model configuration, or code-based settings with a customer-managed Lambda function. |
| `level` | [EvaluatorLevel](shapes-1.md#evaluatorlevel) | body | no |  | The updated evaluation level (`TOOL_CALL`, `TRACE`, or `SESSION`) that determines the scope of evaluation. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of a customer managed KMS key to use for encrypting sensitive evaluator data. Specify a new key ARN to rotate the encryption key, or specify a key ARN to add encryption to an evaluator that was previously created without one. When you rotate to a new key, the service decrypts the existing data with the old key and re-encrypts it with the new key. Only symmetric encryption KMS keys are supported. For more information, see [Encryption at rest for AgentCore Evaluations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations-encryption.html). |

Response (`UpdateEvaluatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:evaluator\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$\|^arn:aws[a-zA-Z-]*:bedrock-agentcore:::evaluator/(Builtin\|ThirdParty)\.[a-zA-Z0-9._-]+$` | The Amazon Resource Name (ARN) of the updated evaluator. |
| `evaluatorId` | string | body | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the updated evaluator. |
| `updatedAt` | timestamp | body |  | The timestamp when the evaluator was last updated. |
| `status` | [EvaluatorStatus](shapes-1.md#evaluatorstatus) | body |  | The status of the evaluator update operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateGateway`

- Updates an existing gateway.<br>Replaces the entire gateway configuration. Any optional field that you omit, including fields in `protocolConfiguration`, is reset. For information about retrieving the current configuration, see [GetGateway](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_GetGateway.html).
- HTTP: `PUT /gateways/{gatewayIdentifier}/` (success 202)
- CLI: `aws bedrock-agentcore-control update-gateway`
- boto3: `update_gateway` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateGateway`, `bedrock-agentcore:UpdateGateway`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate`
- Idempotent

Request (`UpdateGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway to update. |
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][-]?){1,48}$` | The name of the gateway. This name must be the same as the one when the gateway was created. |
| `description` | string | body | no | length 1..200; sensitive | The updated description for the gateway. |
| `roleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The updated IAM role ARN that provides permissions for the gateway. |
| `protocolType` | [GatewayProtocolType](shapes-1.md#gatewayprotocoltype) | body | no | model default `"MCP"` | The updated protocol type for the gateway. |
| `protocolConfiguration` | [GatewayProtocolConfiguration](shapes-4.md#gatewayprotocolconfiguration) | body | no |  |  |
| `authorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body | yes |  | The updated authorizer type for the gateway. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  | The updated authorizer configuration for the gateway. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The updated ARN of the KMS key used to encrypt the gateway. |
| `customTransformConfiguration` | [CustomTransformConfiguration](shapes-2.md#customtransformconfiguration) | body | no |  | The updated custom transformation configuration for the gateway. This configuration defines how the gateway transforms requests and responses. |
| `interceptorConfigurations` | list<[GatewayInterceptorConfiguration](shapes-3.md#gatewayinterceptorconfiguration)> | body | no | length 1..2 | The updated interceptor configurations for the gateway. |
| `policyEngineConfiguration` | [GatewayPolicyEngineConfiguration](shapes-1.md#gatewaypolicyengineconfiguration) | body | no |  | The updated policy engine configuration for the gateway. A policy engine is a collection of policies that evaluates and authorizes agent tool calls. When associated with a gateway, the policy engine intercepts all agent requests and determines whether to allow or deny each action based on the defined policies. |
| `exceptionLevel` | [ExceptionLevel](shapes-1.md#exceptionlevel) | body | no |  | The level of detail in error messages returned when invoking the gateway.<br>- If the value is `DEBUG`, granular exception messages are returned to help a user debug the gateway.<br>- If the value is omitted, a generic error message is returned to the end user. |
| `wafConfiguration` | [WafConfiguration](shapes-5.md#wafconfiguration) | body | no |  | The updated Amazon Web Services WAF configuration for the gateway. |
| `domainOverride` | [DomainOverride](shapes-1.md#domainoverride) | body | no |  | The updated public domain names that the gateway advertises in its OAuth discovery URLs instead of the inbound Host header. Specify this when clients reach the gateway through your own proxy or custom domain. |
| `workloadIdentityTemplateArn` | string | body | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The updated Amazon Resource Name (ARN) of the IAM workload identity template for the gateway. The template defines the workload identity format of the gateway and grants permission for the gateway to render the workload identity. |

Response (`UpdateGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the updated gateway. |
| `gatewayId` | string | body | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the updated gateway. |
| `gatewayUrl` | string | body | length 1..1024 | An endpoint for invoking the updated gateway. |
| `createdAt` | timestamp | body |  | The timestamp when the gateway was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the gateway was last updated. |
| `status` | [GatewayStatus](shapes-1.md#gatewaystatus) | body |  | The current status of the updated gateway. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the updated gateway. |
| `name` | string | body | pattern `^([0-9a-zA-Z][-]?){1,48}$` | The name of the gateway. |
| `description` | string | body | length 1..200; sensitive | The updated description of the gateway. |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The updated IAM role ARN that provides permissions for the gateway. |
| `protocolType` | [GatewayProtocolType](shapes-1.md#gatewayprotocoltype) | body | model default `"MCP"` | The updated protocol type for the gateway. |
| `protocolConfiguration` | [GatewayProtocolConfiguration](shapes-4.md#gatewayprotocolconfiguration) | body |  |  |
| `authorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body |  | The updated authorizer type for the gateway. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  | The updated authorizer configuration for the gateway. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The updated ARN of the KMS key used to encrypt the gateway. |
| `customTransformConfiguration` | [CustomTransformConfiguration](shapes-2.md#customtransformconfiguration) | body |  | The custom transformation configuration for the gateway. This configuration defines how the gateway transforms requests and responses. |
| `interceptorConfigurations` | list<[GatewayInterceptorConfiguration](shapes-3.md#gatewayinterceptorconfiguration)> | body | length 1..2 | The updated interceptor configurations for the gateway. |
| `policyEngineConfiguration` | [GatewayPolicyEngineConfiguration](shapes-1.md#gatewaypolicyengineconfiguration) | body |  | The updated policy engine configuration for the gateway. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  | The workload identity details for the updated gateway. |
| `exceptionLevel` | [ExceptionLevel](shapes-1.md#exceptionlevel) | body |  | The level of detail in error messages returned when invoking the gateway.<br>- If the value is `DEBUG`, granular exception messages are returned to help a user debug the gateway.<br>- If the value is omitted, a generic error message is returned to the end user. |
| `webAclArn` | string | body | length 1..2048; pattern `^arn:[a-z0-9\-]+:wafv2:[a-z0-9\-]+:[0-9]{12}:regional/webacl/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services WAF web ACL associated with the gateway. |
| `wafConfiguration` | [WafConfiguration](shapes-5.md#wafconfiguration) | body |  | The Amazon Web Services WAF configuration for the gateway. |
| `domainOverride` | [DomainOverride](shapes-1.md#domainoverride) | body |  | The public domain names that the gateway advertises in its OAuth discovery URLs instead of the inbound Host header. |
| `workloadIdentityTemplateArn` | string | body | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the IAM workload identity template for the gateway. The template defines the workload identity format of the gateway and grants permission for the gateway to render the workload identity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateGatewayRateLimit`

- Updates the entries of a gateway rate limit. The dimension keys are immutable after creation.
- HTTP: `PATCH /gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}` (success 200)
- CLI: `aws bedrock-agentcore-control update-gateway-rate-limit`
- boto3: `update_gateway_rate_limit` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateGatewayRateLimit`

Request (`UpdateGatewayRateLimitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `rateLimitId` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the rate limit to update. |
| `description` | string | body | no | length 0..512 | The updated human-readable description for this rate limit. |
| `entries` | list<[LimitEntry](shapes-3.md#limitentry)> | body | yes | length 1..1000 | The updated rule entries. The dimension keys are immutable after creation and cannot be changed. |

Response (`UpdateGatewayRateLimitResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rateLimitId` | string | body | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the rate limit. |
| `gatewayIdentifier` | string | body | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `description` | string | body | length 0..512 | The human-readable description of the rate limit. |
| `dimensionKeys` | list<string> | body | length 1..10 | The ordered list of dimension key names that define the scope of this rate limit. |
| `entries` | list<[LimitEntry](shapes-3.md#limitentry)> | body | length 1..1000 | The list of rule entries that map dimension values to rate configurations. |
| `status` | [GatewayRateLimitStatus](shapes-1.md#gatewayratelimitstatus) | body |  | The current status of the rate limit. |
| `createdAt` | timestamp | body |  | The timestamp when the rate limit was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the rate limit was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateGatewayRule`

- Updates a gateway rule's priority, conditions, actions, or description.
- HTTP: `PATCH /gateways/{gatewayIdentifier}/rules/{ruleId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-gateway-rule`
- boto3: `update_gateway_rule` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateGatewayRule`
- Idempotent

Request (`UpdateGatewayRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway containing the rule. |
| `ruleId` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the rule to update. |
| `priority` | integer | body | no | range 1..1000000 | The updated priority of the rule. |
| `conditions` | list<[Condition](shapes-3.md#condition)> | body | no | length 0..3 | The updated conditions for the rule. |
| `actions` | list<[Action](shapes-5.md#action)> | body | no | length 1..2 | The updated actions for the rule. |
| `description` | string | body | no | length 1..256 | The updated description of the rule. |

Response (`UpdateGatewayRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the gateway rule. |
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway that the rule belongs to. |
| `priority` | integer | body | range 1..1000000 | The priority of the rule. Rules are evaluated in order of priority, with lower numbers evaluated first. |
| `conditions` | list<[Condition](shapes-3.md#condition)> | body | length 0..3 | The conditions that must be met for the rule to apply. |
| `actions` | list<[Action](shapes-5.md#action)> | body | length 1..2 | The actions to take when the rule conditions are met. |
| `description` | string | body | length 1..256 | The description of the gateway rule. |
| `createdAt` | timestamp | body |  | The timestamp when the rule was created. |
| `status` | [GatewayRuleStatus](shapes-1.md#gatewayrulestatus) | body |  | The current status of the rule. |
| `system` | [SystemManagedBlock](shapes-4.md#systemmanagedblock) | body |  | System-managed metadata for rules created by automated processes. |
| `updatedAt` | timestamp | body |  | The timestamp when the rule was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateGatewayTarget`

- Updates an existing gateway target.<br>You cannot update a target that is in a pending authorization state (`CREATE_PENDING_AUTH`, `UPDATE_PENDING_AUTH`, or `SYNCHRONIZE_PENDING_AUTH`). Wait for the authorization to complete or fail before updating the target.
- HTTP: `PUT /gateways/{gatewayIdentifier}/targets/{targetId}/` (success 202)
- CLI: `aws bedrock-agentcore-control update-gateway-target`
- boto3: `update_gateway_target` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:SynchronizeGatewayTargets`, `bedrock-agentcore:UpdateGatewayTarget`
- Idempotent

Request (`UpdateGatewayTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway associated with the target. |
| `targetId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the gateway target to update. |
| `name` | string | body | no | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The updated name for the gateway target. |
| `description` | string | body | no | length 1..200; sensitive | The updated description for the gateway target. |
| `targetConfiguration` | [TargetConfiguration](shapes-4.md#targetconfiguration) | body | yes |  |  |
| `credentialProviderConfigurations` | list<[CredentialProviderConfiguration](shapes-5.md#credentialproviderconfiguration)> | body | no | length 1..1 | The updated credential provider configurations for the gateway target. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-2.md#metadataconfiguration) | body | no |  | Configuration for HTTP header and query parameter propagation to the gateway target. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | body | no |  | The private endpoint configuration for the gateway target. Use this to connect the gateway to private resources in your VPC. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | body | no | length 1..1 | The private certificate authority (CA) configurations for the gateway target. Use this to have the gateway trust a private CA when it establishes TLS connections to the target endpoint. Provide each certificate by reference to an Amazon S3 object or an Amazon Web Services Secrets Manager secret. You can specify only one certificate authority configuration in this list. To remove a previously configured certificate authority, omit this field on update. |

Response (`UpdateGatewayTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway. |
| `targetId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the updated gateway target. |
| `createdAt` | timestamp | body |  | The timestamp when the gateway target was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the gateway target was last updated. |
| `status` | [TargetStatus](shapes-4.md#targetstatus) | body |  | The current status of the updated gateway target. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the updated gateway target. |
| `name` | string | body | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The updated name of the gateway target. |
| `description` | string | body | length 1..200; sensitive | The updated description of the gateway target. |
| `targetConfiguration` | [TargetConfiguration](shapes-4.md#targetconfiguration) | body |  |  |
| `credentialProviderConfigurations` | list<[CredentialProviderConfiguration](shapes-5.md#credentialproviderconfiguration)> | body | length 1..1 | The updated credential provider configurations for the gateway target. |
| `lastSynchronizedAt` | timestamp | body |  | The date and time at which the targets were last synchronized. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-2.md#metadataconfiguration) | body |  | The metadata configuration that was applied to the gateway target. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | body |  | The private endpoint configuration for the gateway target. |
| `privateEndpointManagedResources` | list<[ManagedResourceDetails](shapes-2.md#managedresourcedetails)> | body |  | The managed resources created by the gateway for private endpoint connectivity. |
| `authorizationData` | [AuthorizationData](shapes-2.md#authorizationdata) | body |  | OAuth2 authorization data for the updated gateway target. This data is returned when a target is configured with a credential provider with authorization code grant type and requires user federation. |
| `protocolType` | [TargetProtocolType](shapes-4.md#targetprotocoltype) | body |  | The protocol type of the updated gateway target. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | body | length 1..1 | The private certificate authority (CA) configurations for the gateway target. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateHarness`

- Operation to update a harness.
- HTTP: `PATCH /harnesses/{harnessId}` (success 200)
- CLI: `aws bedrock-agentcore-control update-harness`
- boto3: `update_harness` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateAgentRuntime`, `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:GetAgentRuntime`, `bedrock-agentcore:GetMemory`, `bedrock-agentcore:UpdateAgentRuntime`, `bedrock-agentcore:UpdateHarness`, `bedrock-agentcore:UpdateMemory`, `iam:PassRole`
- Idempotent

Request (`UpdateHarnessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness to update. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `executionRoleArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The ARN of the IAM role that the harness assumes when running. If not specified, the existing value is retained. |
| `environment` | [HarnessEnvironmentProviderRequest](shapes-5.md#harnessenvironmentproviderrequest) | body | no |  | The compute environment configuration for the harness. If not specified, the existing value is retained. |
| `environmentArtifact` | [UpdatedHarnessEnvironmentArtifact](shapes-4.md#updatedharnessenvironmentartifact) | body | no |  | The environment artifact for the harness. Use the optionalValue wrapper to set a new value, or set it to null to clear the existing configuration. |
| `environmentVariables` | map<string, string> | body | no | length 0..50; sensitive | Environment variables to set in the harness runtime environment. If specified, this replaces all existing environment variables. If not specified, the existing value is retained. |
| `authorizerConfiguration` | [UpdatedAuthorizerConfiguration](shapes-4.md#updatedauthorizerconfiguration) | body | no |  |  |
| `model` | [HarnessModelConfiguration](shapes-2.md#harnessmodelconfiguration) | body | no |  | The model configuration for the harness. If not specified, the existing value is retained. |
| `systemPrompt` | list<[HarnessSystemContentBlock](shapes-2.md#harnesssystemcontentblock)> | body | no |  | The system prompt that defines the agent's behavior. If not specified, the existing value is retained. |
| `tools` | list<[HarnessTool](shapes-2.md#harnesstool)> | body | no |  | The tools available to the agent. If specified, this replaces all existing tools. If not specified, the existing value is retained. |
| `skills` | list<[HarnessSkill](shapes-2.md#harnessskill)> | body | no |  | The skills available to the agent. If specified, this replaces all existing skills. If not specified, the existing value is retained. |
| `allowedTools` | list<string> | body | no |  | The tools that the agent is allowed to use. If specified, this replaces all existing allowed tools. If not specified, the existing value is retained. |
| `memory` | [UpdatedHarnessMemoryConfiguration](shapes-4.md#updatedharnessmemoryconfiguration) | body | no |  | The AgentCore Memory configuration. Use the optionalValue wrapper to set a new value, or set it to null to clear the existing configuration. |
| `truncation` | [HarnessTruncationConfiguration](shapes-2.md#harnesstruncationconfiguration) | body | no |  | The truncation configuration for managing conversation context. If not specified, the existing value is retained. |
| `hooks` | list<[HarnessHook](shapes-2.md#harnesshook)> | body | no | length ..20 | The lifecycle hooks to run at defined points in the agent loop. If specified, this replaces all existing hooks. If not specified, the existing hooks are retained. |
| `maxIterations` | integer | body | no |  | The maximum number of iterations the agent loop can execute per invocation. If not specified, the existing value is retained. |
| `maxTokens` | integer | body | no |  | The maximum total number of output tokens the agent can generate across all model calls within a single invocation. If not specified, the existing value is retained. |
| `timeoutSeconds` | integer | body | no |  | The maximum duration in seconds for the agent loop execution per invocation. If not specified, the existing value is retained. |

Response (`UpdateHarnessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `harness` | [Harness](shapes-5.md#harness) | body |  | The updated harness. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateHarnessEndpoint`

- Operation to update a harness endpoint.
- HTTP: `PATCH /harnesses/{harnessId}/endpoints/{endpointName}` (success 200)
- CLI: `aws bedrock-agentcore-control update-harness-endpoint`
- boto3: `update_harness_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateHarnessEndpoint`
- Idempotent

Request (`UpdateHarnessEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness that the endpoint belongs to. |
| `endpointName` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the endpoint to update. |
| `targetVersion` | string | body | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The harness version that the endpoint points to. If not specified, the existing value is retained. |
| `description` | string | body | no | length 1..256 | A description of the endpoint. If not specified, the existing value is retained. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateHarnessEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | [HarnessEndpoint](shapes-2.md#harnessendpoint) | body |  | The updated endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateMemory`

- Update an Amazon Bedrock AgentCore Memory resource memory.
- HTTP: `PUT /memories/{memoryId}/update` (success 202)
- CLI: `aws bedrock-agentcore-control update-memory`
- boto3: `update_memory` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateMemory`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification`, `iam:PassRole`
- Idempotent

Request (`UpdateMemoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..500 | A client token is used for keeping track of idempotent requests. It can contain a session id which can be around 250 chars, combined with a unique Amazon Web Services identifier. |
| `memoryId` | string | uri | yes | length 12..; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory to update. |
| `description` | string | body | no | length 1..4096; sensitive | The updated description of the AgentCore Memory resource. |
| `eventExpiryDuration` | integer | body | no | range 3..3650 | The number of days after which memory events expire, between 7 and 3650 days. |
| `memoryExecutionRoleArn` | string | body | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the IAM role that provides permissions for the AgentCore Memory resource. |
| `memoryStrategies` | [ModifyMemoryStrategies](shapes-5.md#modifymemorystrategies) | body | no |  | The memory strategies to add, modify, or delete. |
| `addIndexedKeys` | list<[IndexedKey](shapes-2.md#indexedkey)> | body | no | length 1..10 | Additional metadata keys to index. Previously indexed keys cannot be removed. |
| `namespaceKeys` | list<[NamespaceKeyEntry](shapes-2.md#namespacekeyentry)> | body | no | length ..5 | The namespace variable key definitions with validation rules for this memory. This value fully replaces the existing set — any key you omit is removed. Any referenced `namespaceKey` omission will throw ValidationException. |
| `streamDeliveryResources` | [StreamDeliveryResources](shapes-4.md#streamdeliveryresources) | body | no |  | Configuration for streaming memory record data to external resources. |

Response (`UpdateMemoryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memory` | [Memory](shapes-5.md#memory) | body |  | The updated AgentCore Memory resource details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-4.md#serviceexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottledException`](shapes-4.md#throttledexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateOauth2CredentialProvider`

- Updates an existing OAuth2 credential provider.
- HTTP: `POST /identities/UpdateOauth2CredentialProvider`
- CLI: `aws bedrock-agentcore-control update-oauth2-credential-provider`
- boto3: `update_oauth2_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateOauth2CredentialProvider`

Request (`UpdateOauth2CredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider to update. |
| `credentialProviderVendor` | [CredentialProviderVendorType](shapes-1.md#credentialprovidervendortype) | body | yes |  | The vendor of the OAuth2 credential provider. |
| `oauth2ProviderConfigInput` | [Oauth2ProviderConfigInput](shapes-4.md#oauth2providerconfiginput) | body | yes |  | The configuration input for the OAuth2 provider. |

Response (`UpdateOauth2CredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientSecretArn` | [Secret](shapes-3.md#secret) | body |  | The Amazon Resource Name (ARN) of the client secret in Amazon Web Services Secrets Manager. |
| `clientSecretJsonKey` | string | body | length 1..128 | The JSON key used to extract the client secret value from the Amazon Web Services Secrets Manager secret. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body |  | The source type of the client secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider. |
| `credentialProviderVendor` | [CredentialProviderVendorType](shapes-1.md#credentialprovidervendortype) | body |  | The vendor of the OAuth2 credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/oauth2credentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the OAuth2 credential provider. |
| `callbackUrl` | string | body |  | Callback URL to register on the OAuth2 credential provider as an allowed callback URL. This URL is where the OAuth2 authorization server redirects users after they complete the authorization flow. |
| `oauth2ProviderConfigOutput` | [Oauth2ProviderConfigOutput](shapes-4.md#oauth2providerconfigoutput) | body |  | The configuration output for the OAuth2 provider. |
| `createdTime` | timestamp | body |  | The timestamp when the OAuth2 credential provider was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the OAuth2 credential provider was last updated. |
| `status` | [Status](shapes-4.md#status) | body |  | The current status of the updated OAuth2 credential provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateOnlineEvaluationConfig`

- Updates an online evaluation configuration's settings, including rules, data sources, evaluators, and execution status. Changes take effect immediately for ongoing evaluations.
- HTTP: `PUT /online-evaluation-configs/{onlineEvaluationConfigId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-online-evaluation-config`
- boto3: `update_online_evaluation_config` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateOnlineEvaluationConfig`, `iam:PassRole`
- Idempotent

Request (`UpdateOnlineEvaluationConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `onlineEvaluationConfigId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the online evaluation configuration to update. |
| `description` | string | body | no | length 1..200; pattern `^.+$`; sensitive | The updated description of the online evaluation configuration. |
| `rule` | [Rule](shapes-4.md#rule) | body | no |  | The updated evaluation rule containing sampling configuration, filters, and session settings. |
| `dataSourceConfig` | [DataSourceConfig](shapes-1.md#datasourceconfig) | body | no |  | The updated data source configuration specifying CloudWatch log groups and service names to monitor. |
| `evaluators` | list<[EvaluatorReference](shapes-1.md#evaluatorreference)> | body | no | length 0..25 | The updated list of evaluators to apply during online evaluation. |
| `insights` | list<[Insight](shapes-2.md#insight)> | body | no | length 0..10 | The updated list of insight types to run against agent sessions. |
| `clusteringConfig` | [ClusteringConfig](shapes-1.md#clusteringconfig) | body | no |  | The updated clustering configuration for periodic batch evaluation. |
| `outputConfig` | [OutputConfig](shapes-3.md#outputconfig) | body | no |  |  |
| `evaluationExecutionRoleArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The updated Amazon Resource Name (ARN) of the IAM role used for evaluation execution. |
| `executionStatus` | [OnlineEvaluationExecutionStatus](shapes-3.md#onlineevaluationexecutionstatus) | body | no |  | The updated execution status to enable or disable the online evaluation. |

Response (`UpdateOnlineEvaluationConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the updated online evaluation configuration. |
| `onlineEvaluationConfigId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the updated online evaluation configuration. |
| `updatedAt` | timestamp | body |  | The timestamp when the online evaluation configuration was last updated. |
| `status` | [OnlineEvaluationConfigStatus](shapes-3.md#onlineevaluationconfigstatus) | body |  | The status of the online evaluation configuration. |
| `executionStatus` | [OnlineEvaluationExecutionStatus](shapes-3.md#onlineevaluationexecutionstatus) | body |  | The execution status indicating whether the online evaluation is currently running. |
| `failureReason` | string | body |  | The reason for failure if the online evaluation configuration update or execution failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdatePaymentConnector`

- Updates an existing payment connector. This operation uses PATCH semantics, so you only need to specify the fields you want to change.
- HTTP: `PATCH /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-payment-connector`
- boto3: `update_payment_connector` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetPaymentCredentialProvider`, `bedrock-agentcore:UpdatePaymentConnector`
- Idempotent

Request (`UpdatePaymentConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the parent payment manager. |
| `paymentConnectorId` | string | uri | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment connector to update. |
| `description` | string | body | no | length 1..4096; pattern `^[^\p{C}]*$` | The updated description of the payment connector. |
| `type` | [PaymentConnectorType](shapes-3.md#paymentconnectortype) | body | no |  | The updated type of the payment connector. |
| `credentialProviderConfigurations` | list<[CredentialsProviderConfiguration](shapes-3.md#credentialsproviderconfiguration)> | body | no | length 0..1 | The updated credential provider configurations for the payment connector. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`UpdatePaymentConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentConnectorId` | string | body | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the updated payment connector. |
| `paymentManagerId` | string | body | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the parent payment manager. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the updated payment connector. |
| `type` | [PaymentConnectorType](shapes-3.md#paymentconnectortype) | body |  | The type of the updated payment connector. |
| `credentialProviderConfigurations` | list<[CredentialsProviderConfiguration](shapes-3.md#credentialsproviderconfiguration)> | body | length 0..1 | The credential provider configurations for the updated payment connector. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the payment connector was last updated. |
| `status` | [PaymentConnectorStatus](shapes-3.md#paymentconnectorstatus) | body |  | The current status of the updated payment connector. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `authorizationUrl` | string | body | length 1..4096; pattern `^https://[^\p{C}]*$` | The URL that the user must open to complete OAuth consent. This field is only present when the payment connector status is `PENDING_AUTHENTICATION`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`SubscriptionRequiredException`](shapes-4.md#subscriptionrequiredexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdatePaymentCredentialProvider`

- Updates an existing payment credential provider with new authentication credentials.
- HTTP: `POST /identities/UpdatePaymentCredentialProvider`
- CLI: `aws bedrock-agentcore-control update-payment-credential-provider`
- boto3: `update_payment_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdatePaymentCredentialProvider`

Request (`UpdatePaymentCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the payment credential provider to update. |
| `credentialProviderVendor` | [PaymentCredentialProviderVendorType](shapes-3.md#paymentcredentialprovidervendortype) | body | yes |  | The vendor type for the payment credential provider (e.g., CoinbaseCDP, StripePrivy). |
| `providerConfigurationInput` | [PaymentProviderConfigurationInput](shapes-4.md#paymentproviderconfigurationinput) | body | yes |  | Configuration specific to the vendor, including API credentials. |

Response (`UpdatePaymentCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the updated payment credential provider. |
| `credentialProviderVendor` | [PaymentCredentialProviderVendorType](shapes-3.md#paymentcredentialprovidervendortype) | body |  | The vendor type for the updated payment credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/paymentcredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the updated payment credential provider. |
| `providerConfigurationOutput` | [PaymentProviderConfigurationOutput](shapes-4.md#paymentproviderconfigurationoutput) | body |  | Output configuration (contains secret ARNs, excludes actual secret values). |
| `createdTime` | timestamp | body |  | The timestamp when the payment credential provider was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the payment credential provider was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdatePaymentManager`

- Updates an existing payment manager. This operation uses PATCH semantics, so you only need to specify the fields you want to change.
- HTTP: `PATCH /payments/managers/{paymentManagerId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-payment-manager`
- boto3: `update_payment_manager` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdatePaymentManager`, `iam:PassRole`
- Idempotent

Request (`UpdatePaymentManagerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment manager to update. |
| `description` | string | body | no | length 1..4096; pattern `^[^\p{C}]*$` | The updated description of the payment manager. |
| `authorizerType` | [PaymentsAuthorizerType](shapes-3.md#paymentsauthorizertype) | body | no |  | The updated authorizer type for the payment manager. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  | The updated authorizer configuration for the payment manager. |
| `roleArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The updated Amazon Resource Name (ARN) of the IAM role for the payment manager. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The updated Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt sensitive payment manager data at rest. |

Response (`UpdatePaymentManagerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentManagerArn` | string | body | length 66..2048; pattern `^arn:(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the updated payment manager. |
| `paymentManagerId` | string | body | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the updated payment manager. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9]{0,47}$` | The name of the updated payment manager. |
| `authorizerType` | [PaymentsAuthorizerType](shapes-3.md#paymentsauthorizertype) | body |  | The type of authorizer for the updated payment manager. |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with the updated payment manager. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  |  |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the payment manager was last updated. |
| `status` | [PaymentManagerStatus](shapes-3.md#paymentmanagerstatus) | body |  | The current status of the updated payment manager. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if configured. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdatePolicy`

- Updates an existing policy within the AgentCore Policy system. This operation allows modification of the policy description and definition while maintaining the policy's identity. The updated policy is validated against the Cedar schema before being applied. This is an asynchronous operation. Use the `GetPolicy` operation to poll the `status` field to track completion.<br>If the updated policy is a temporal policy, the policy engine invalidates all active temporal sessions. If the update adds or removes temporal operators, the policy engine also invalidates active temporal sessions. For more information about temporal policy sessions, see [session-based temporal policies](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-session-based-temporal.html). The policy engine returns an HTTP 409 `ConflictException` to in-flight sessions. To resume, you must start a new session with a new session ID.
- HTTP: `PATCH /policy-engines/{policyEngineId}/policies/{policyId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-policy`
- boto3: `update_policy` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdatePolicy`
- Idempotent

Request (`UpdatePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages the policy to be updated. This ensures the policy is updated within the correct policy engine context. |
| `policyId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy to be updated. This must be a valid policy ID that exists within the specified policy engine. |
| `description` | [UpdatedDescription](shapes-4.md#updateddescription) | body | no |  | The new human-readable description for the policy. This optional field allows updating the policy's documentation while keeping the same policy logic. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | body | no |  | The new Cedar or Dogwood policy statement that defines the access control rules. This replaces the existing policy definition with new logic while maintaining the policy's identity. |
| `validationMode` | [PolicyValidationMode](shapes-3.md#policyvalidationmode) | body | no | model default `"FAIL_ON_ANY_FINDINGS"` | The validation mode for the policy update. Determines how Cedar analyzer validation results are handled during policy updates. FAIL_ON_ANY_FINDINGS runs the Cedar analyzer and fails the update if validation issues are detected, ensuring the policy conforms to the Cedar schema and tool context. IGNORE_ALL_FINDINGS runs the Cedar analyzer but allows updates despite validation warnings. Use FAIL_ON_ANY_FINDINGS to ensure policy correctness during updates, especially when modifying policy logic or conditions. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | body | no |  | The enforcement mode for the policy. Run this policy in `LOG_ONLY` mode to collect data on how it affects your application. Once you are satisfied with the data gathered, switch the policy to `ACTIVE`. If you omit this field, the policy's existing enforcement mode is unchanged. |

Response (`UpdatePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the updated policy. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The name of the updated policy. |
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine managing the updated policy. |
| `createdAt` | timestamp | body |  | The original creation timestamp of the policy. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy was last updated. |
| `policyArn` | string | body | length 95..202; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The ARN of the updated policy. |
| `status` | [PolicyStatus](shapes-3.md#policystatus) | body |  | The current status of the updated policy. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | body | model default `"ACTIVE"` | The current enforcement mode of the updated policy. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | body |  | The updated Cedar or Dogwood policy statement. |
| `description` | string | body | length 1..4096; sensitive | The updated description of the policy. |
| `statusReasons` | list<string> | body |  | Additional information about the update status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdatePolicyEngine`

- Updates an existing policy engine within the AgentCore Policy system. This operation allows modification of the policy engine description while maintaining its identity. This is an asynchronous operation. Use the `GetPolicyEngine` operation to poll the `status` field to track completion.
- HTTP: `PATCH /policy-engines/{policyEngineId}` (success 202)
- CLI: `aws bedrock-agentcore-control update-policy-engine`
- boto3: `update_policy_engine` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdatePolicyEngine`
- Idempotent

Request (`UpdatePolicyEngineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy engine to be updated. |
| `description` | [UpdatedDescription](shapes-4.md#updateddescription) | body | no |  | The new description for the policy engine. |
| `policyInformationProviderConfiguration` | map<string, [UpdatedPolicyInformationProviderConfiguration](shapes-5.md#updatedpolicyinformationproviderconfiguration)> | body | no | length 1..7 | Specifies the changes to make to the third-party guardrail providers registered on the policy engine, keyed by provider ID. Only the providers and fields that you include change. For each provider ID, do one of the following:<br>- To register the provider or change its configuration, set the `providerConfiguration` field of the entry.<br>- To remove the provider from the policy engine, send an empty object as the entry. You can't remove a provider while a policy in the policy engine depends on it.<br>Valid provider IDs are `CheckPoint`, `Netskope`, `PromptSecurity`, `Rubrik`, and `Zscaler`. You can't include the built-in `BedrockGuardrails` provider in this map. |

Response (`UpdatePolicyEngineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the updated policy engine. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The name of the updated policy engine. |
| `createdAt` | timestamp | body |  | The original creation timestamp of the policy engine. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy engine was last updated. |
| `policyEngineArn` | string | body | length 75..135; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The ARN of the updated policy engine. |
| `status` | [PolicyEngineStatus](shapes-3.md#policyenginestatus) | body |  | The current status of the updated policy engine. |
| `encryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |
| `description` | string | body | length 1..4096; sensitive | The updated description of the policy engine. |
| `statusReasons` | list<string> | body |  | Additional information about the update status. |
| `policyInformationProviderConfiguration` | map<string, [PolicyInformationProviderConfiguration](shapes-5.md#policyinformationproviderconfiguration)> | body | length 0..7 | The guardrail providers registered on the policy engine after the update, keyed by provider ID, including the built-in `BedrockGuardrails` provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateRegistry`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Updates an existing registry. This operation uses PATCH semantics, so you only need to specify the fields you want to change.
- HTTP: `PATCH /registries/{registryId}` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_registry` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateRegistry`

Request (`UpdateRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to update. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `name` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The updated name of the registry. |
| `description` | [UpdatedDescription](shapes-4.md#updateddescription) | body | no |  | The updated description of the registry. To clear the description, include the `UpdatedDescription` wrapper with `optionalValue` not specified. |
| `authorizerConfiguration` | [UpdatedAuthorizerConfiguration](shapes-4.md#updatedauthorizerconfiguration) | body | no |  | The updated authorizer configuration for the registry. Changing the authorizer configuration can break existing consumers of the registry who are using the authorization type prior to the update. |
| `approvalConfiguration` | [UpdatedApprovalConfiguration](shapes-4.md#updatedapprovalconfiguration) | body | no |  | The updated approval configuration for registry records. The updated configuration only affects new records that move to `PENDING_APPROVAL` status after the change. Existing records already in `PENDING_APPROVAL` status are not affected. |

Response (`UpdateRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the updated registry. |
| `description` | string | body | length 1..4096; sensitive | The description of the updated registry. |
| `registryId` | string | body | length 12..16; pattern `^[a-zA-Z0-9]{12,16}$` | The unique identifier of the updated registry. |
| `registryArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the updated registry. |
| `authorizerType` | [RegistryAuthorizerType](shapes-3.md#registryauthorizertype) | body |  | The type of authorizer used by the updated registry. This controls the authorization method for the Search and Invoke APIs used by consumers.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  | The authorizer configuration for the updated registry. For details, see the `AuthorizerConfiguration` data type. |
| `approvalConfiguration` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | body |  | The approval configuration for the updated registry. For details, see the `ApprovalConfiguration` data type. |
| `status` | [RegistryStatus](shapes-3.md#registrystatus) | body |  | The current status of the updated registry. Possible values include `CREATING`, `READY`, `UPDATING`, `CREATE_FAILED`, `UPDATE_FAILED`, `DELETING`, and `DELETE_FAILED`. |
| `statusReason` | string | body |  | The reason for the current status of the updated registry. |
| `createdAt` | timestamp | body |  | The timestamp when the registry was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the registry was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateRegistryRecord`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Updates an existing registry record. This operation uses PATCH semantics, so you only need to specify the fields you want to change. The update is processed asynchronously and returns HTTP 202 Accepted.
- HTTP: `PATCH /registries/{registryId}/records/{recordId}` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_registry_record` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateRegistryRecord`, `iam:PassRole`

Request (`UpdateRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to update. You can specify either the Amazon Resource Name (ARN) or the ID of the record. |
| `name` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The updated name for the registry record. |
| `description` | [UpdatedDescription](shapes-4.md#updateddescription) | body | no |  | The updated description for the registry record. To clear the description, include the `UpdatedDescription` wrapper with `optionalValue` not specified. |
| `descriptorType` | [DescriptorType](shapes-1.md#descriptortype) | body | no |  | The updated descriptor type for the registry record. Changing the descriptor type may require updating the `descriptors` field to match the new type's schema requirements. |
| `descriptors` | [UpdatedDescriptors](shapes-4.md#updateddescriptors) | body | no |  | The updated descriptor-type-specific configuration containing the resource schema and metadata. Uses PATCH semantics where individual descriptor fields can be updated independently. |
| `recordVersion` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version of the registry record for optimistic locking. If provided, it must match the current version of the record. The service automatically increments the version after a successful update. |
| `synchronizationType` | [UpdatedSynchronizationType](shapes-4.md#updatedsynchronizationtype) | body | no |  | The updated synchronization type for the registry record. |
| `synchronizationConfiguration` | [UpdatedSynchronizationConfiguration](shapes-4.md#updatedsynchronizationconfiguration) | body | no |  | The updated synchronization configuration for the registry record. |
| `triggerSynchronization` | boolean | body | no |  | Whether to trigger synchronization using the stored or provided configuration. When set to `true`, the service will synchronize the record metadata from the configured external source. |

Response (`UpdateRegistryRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry that contains the updated record. |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the updated registry record. |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the updated registry record. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the updated registry record. |
| `description` | string | body | length 1..4096; sensitive | The description of the updated registry record. |
| `descriptorType` | [DescriptorType](shapes-1.md#descriptortype) | body |  | The descriptor type of the updated registry record. Possible values are `MCP`, `A2A`, `CUSTOM`, and `AGENT_SKILLS`. |
| `descriptors` | [Descriptors](shapes-4.md#descriptors) | body |  | The descriptor-type-specific configuration of the updated registry record. For details, see the `Descriptors` data type. |
| `recordVersion` | string | body | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version of the updated registry record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | body |  | The current status of the updated registry record. Possible values include `CREATING`, `DRAFT`, `APPROVED`, `PENDING_APPROVAL`, `REJECTED`, `DEPRECATED`, `UPDATING`, `CREATE_FAILED`, and `UPDATE_FAILED`. |
| `createdAt` | timestamp | body |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the registry record was last updated. |
| `statusReason` | string | body |  | The reason for the current status of the updated registry record. |
| `synchronizationType` | [SynchronizationType](shapes-4.md#synchronizationtype) | body |  | The synchronization type of the updated registry record. |
| `synchronizationConfiguration` | [SynchronizationConfiguration](shapes-4.md#synchronizationconfiguration) | body |  | The synchronization configuration of the updated registry record. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateRegistryRecordStatus`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Updates the status of a registry record. Use this operation to approve, reject, or deprecate a registry record.
- HTTP: `PATCH /registries/{registryId}/records/{recordId}/status` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_registry_record_status` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateRegistryRecordStatus`

Request (`UpdateRegistryRecordStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to update the status for. You can specify either the Amazon Resource Name (ARN) or the ID of the record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | body | yes |  | The target status for the registry record. |
| `statusReason` | string | body | yes | length 0..255 | The reason for the status change, such as why the record was approved or rejected. |

Response (`UpdateRegistryRecordStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry that contains the record. |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | body |  | The resulting status of the registry record. |
| `statusReason` | string | body |  | The reason for the status change. |
| `updatedAt` | timestamp | body |  | The timestamp when the record was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UpdateWorkloadIdentity`

- Updates an existing workload identity.
- HTTP: `POST /identities/UpdateWorkloadIdentity`
- CLI: `aws bedrock-agentcore-control update-workload-identity`
- boto3: `update_workload_identity` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UpdateWorkloadIdentity`
- Idempotent

Request (`UpdateWorkloadIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity to update. |
| `allowedResourceOauth2ReturnUrls` | list<string> | body | no |  | The new list of allowed OAuth2 return URLs for resources associated with this workload identity. This list replaces the existing list. |

Response (`UpdateWorkloadIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity. |
| `workloadIdentityArn` | string | body | length 1..1024 | The Amazon Resource Name (ARN) of the workload identity. |
| `allowedResourceOauth2ReturnUrls` | list<string> | body |  | The list of allowed OAuth2 return URLs for resources associated with this workload identity. |
| `createdTime` | timestamp | body |  | The timestamp when the workload identity was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the workload identity was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `UpdateRegistry` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `UpdateRegistryRecord` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `UpdateRegistryRecordStatus` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Mentions deprecation: output members of the operation `UpdateRegistryRecord`: the model description of `status` says "The current status of the updated registry record. Possible values include CREATING, DRAFT, APPROVED, PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agentcore-control/2023-06-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
