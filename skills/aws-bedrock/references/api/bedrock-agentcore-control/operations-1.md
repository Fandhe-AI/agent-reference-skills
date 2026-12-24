---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control operations (bedrock-agentcore-control) (part 1/4)

## Signature / Usage

Operations of `bedrock-agentcore-control` (sdkId `Bedrock AgentCore Control`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddDatasetExamples`, built from the `smithy.api#http` trait; no values or body.

```http
POST /datasets/{datasetId}/examples/add HTTP/1.1
```

## Options / Props

### `AddDatasetExamples`

- Adds examples to the dataset's DRAFT. All examples are validated against the dataset's schema type before any writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing semantics).
- HTTP: `POST /datasets/{datasetId}/examples/add` (success 202)
- CLI: `aws bedrock-agentcore-control add-dataset-examples`
- boto3: `add_dataset_examples` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:AddDatasetExamples`

Request (`AddDatasetExamplesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset to add examples to. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `source` | [DataSourceType](shapes-3.md#datasourcetype) | body | yes |  | Source of examples to add. Provide either inline examples or an S3 URI pointing to a JSONL file. |

Response (`AddDatasetExamplesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | body |  | The current status of the dataset. |
| `addedCount` | long | body |  | The number of examples added. |
| `updatedAt` | timestamp | body |  | The timestamp when the examples were added. |
| `exampleIds` | list<string> | body |  | IDs of all added examples (auto-generated UUIDs). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `BatchPutGatewayRateLimits`

- Atomically creates or updates multiple rate limits for a gateway. The operation updates existing limits with matching keys and creates new limits for new keys. If the operation fails, the service applies no changes. Retry the request after resolving the issue.
- HTTP: `PUT /gateways/{gatewayIdentifier}/rate-limits/batch` (success 200)
- CLI: `aws bedrock-agentcore-control batch-put-gateway-rate-limits`
- boto3: `batch_put_gateway_rate_limits` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:BatchPutGatewayRateLimits`
- Idempotent

Request (`BatchPutGatewayRateLimitsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `rateLimits` | list<[BatchPutLimitEntry](shapes-3.md#batchputlimitentry)> | body | yes | length 1..50 | The complete set of rate limits for this gateway. This operation replaces all existing rate limits in a single request. If the operation fails, no rate limits are changed. |

Response (`BatchPutGatewayRateLimitsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rateLimits` | list<[GatewayRateLimitDetail](shapes-3.md#gatewayratelimitdetail)> | body |  | The resulting set of rate limits after the batch operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateAgentRuntime`

- Creates an Amazon Bedrock AgentCore Runtime.
- HTTP: `PUT /runtimes/` (success 202)
- CLI: `aws bedrock-agentcore-control create-agent-runtime`
- boto3: `create_agent_runtime` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateAgentRuntime`, `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:PassCapacityProvider`, `bedrock-agentcore:TagResource`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate`
- Idempotent

Request (`CreateAgentRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the AgentCore Runtime. |
| `agentRuntimeArtifact` | [AgentRuntimeArtifact](shapes-3.md#agentruntimeartifact) | body | yes |  | The artifact of the AgentCore Runtime. |
| `roleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The IAM role ARN that provides permissions for the AgentCore Runtime. |
| `networkConfiguration` | [NetworkConfiguration](shapes-5.md#networkconfiguration) | body | no |  | The network configuration for the AgentCore Runtime. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `description` | string | body | no | length 1..4096; sensitive | The description of the AgentCore Runtime. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  | The authorizer configuration for the AgentCore Runtime. |
| `requestHeaderConfiguration` | [RequestHeaderConfiguration](shapes-3.md#requestheaderconfiguration) | body | no |  | Configuration for HTTP request headers that will be passed through to the runtime. |
| `protocolConfiguration` | [ProtocolConfiguration](shapes-4.md#protocolconfiguration) | body | no |  | The protocol configuration for the AgentCore Runtime, including the protocol, port, and path on which the agent server is available. |
| `lifecycleConfiguration` | [LifecycleConfiguration](shapes-2.md#lifecycleconfiguration) | body | no |  | The life cycle configuration for the AgentCore Runtime. |
| `hooksConfiguration` | [RuntimeHooksConfiguration](shapes-3.md#runtimehooksconfiguration) | body | no |  | The lifecycle hooks configuration for the AgentCore Runtime. Use lifecycle hooks to run actions in the agent's container at fixed points in the runtime's lifecycle, such as warming up the agent before sessions are created. |
| `environmentVariables` | map<string, string> | body | no | length 0..50; sensitive | Environment variables to set in the AgentCore Runtime environment. |
| `filesystemConfigurations` | list<[FilesystemConfiguration](shapes-4.md#filesystemconfiguration)> | body | no | length 0..5 | The filesystem configurations to mount into the AgentCore Runtime. Use filesystem configurations to provide persistent storage to your AgentCore Runtime sessions. |
| `capacityProviderConfiguration` | [CapacityProviderConfiguration](shapes-3.md#capacityproviderconfiguration) | body | no |  | The capacity provider configuration for the AgentCore Runtime. Use a capacity provider to run the AgentCore Runtime on the Instances compute type, which provisions Amazon Web Services managed compute in your account. |
| `cpuConfigurations` | list<[CpuConfiguration](shapes-1.md#cpuconfiguration)> | body | no | length ..1 | The CPU configurations for the AgentCore Runtime. Defaults to a single ARM64 configuration when omitted. At most one entry is permitted. Immutable after creation. Supported only with Runtime platform version V2. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the agent runtime. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |
| `platformVersion` | string | body | no | length 1..128; pattern `^[^\s]+$` | The version of the runtime platform to use for the AgentCore Runtime. |
| `allowedPorts` | list<[AllowedPort](shapes-3.md#allowedport)> | body | no | length 1..5 | The additional ports on the AgentCore Runtime that are reachable through the runtime's session URL. Specify one to five non-overlapping entries, each containing either a single port or an inclusive port range. Ports must be between `8000` and `12000`, excluding the reserved port `8443`. |
| `resourceConfigurations` | list<[ResourceConfiguration](shapes-3.md#resourceconfiguration)> | body | no | length ..1 | The resource configurations for the AgentCore Runtime, such as the minimum amount of memory to allocate to the runtime. You can specify at most one resource configuration. |
| `workloadIdentityTemplateArn` | string | body | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of a workload identity template that gives the AgentCore Runtime an identity, so that the agent's AWS calls carry that identity. The template must be in your own account or owned by your organization, and you need the `iam:PassWorkloadIdentityTemplate` permission to pass it. Supported only on a runtime that uses platform version V2 or the Instances compute type. Agent and workload identity is in preview. |

Response (`CreateAgentRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  | The workload identity details for the AgentCore Runtime. |
| `workloadIdentityTemplateArn` | string | body | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the workload identity template that the AgentCore Runtime uses. |
| `agentRuntimeId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime. |
| `agentRuntimeVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the AgentCore Runtime. |
| `createdAt` | timestamp | body |  | The timestamp when the AgentCore Runtime was created. |
| `status` | [AgentRuntimeStatus](shapes-1.md#agentruntimestatus) | body |  | The current status of the AgentCore Runtime. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateAgentRuntimeEndpoint`

- Creates an AgentCore Runtime endpoint.
- HTTP: `PUT /runtimes/{agentRuntimeId}/runtime-endpoints/` (success 202)
- CLI: `aws bedrock-agentcore-control create-agent-runtime-endpoint`
- boto3: `create_agent_runtime_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreateAgentRuntimeEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime to create an endpoint for. |
| `name` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the AgentCore Runtime endpoint. |
| `agentRuntimeVersion` | string | body | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the AgentCore Runtime to use for the endpoint. |
| `description` | string | body | no | length 1..256 | The description of the AgentCore Runtime endpoint. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the agent runtime endpoint. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateAgentRuntimeEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The target version of the AgentCore Runtime for the endpoint. |
| `agentRuntimeEndpointArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}/runtime-endpoint/[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime endpoint. |
| `agentRuntimeArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the AgentCore Runtime. |
| `agentRuntimeId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime. |
| `endpointName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the AgentCore Runtime endpoint. |
| `status` | [AgentRuntimeEndpointStatus](shapes-1.md#agentruntimeendpointstatus) | body |  | The current status of the AgentCore Runtime endpoint. |
| `createdAt` | timestamp | body |  | The timestamp when the AgentCore Runtime endpoint was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateApiKeyCredentialProvider`

- Creates a new API key credential provider.
- HTTP: `POST /identities/CreateApiKeyCredentialProvider` (success 201)
- CLI: `aws bedrock-agentcore-control create-api-key-credential-provider`
- boto3: `create_api_key_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateApiKeyCredentialProvider`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreateApiKeyCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the API key credential provider. The name must be unique within your account. |
| `apiKey` | string | body | no | length ..65536; model default `""`; sensitive | The API key to use for authentication. This value is encrypted and stored securely. |
| `apiKeySecretConfig` | [SecretReference](shapes-4.md#secretreference) | body | no |  | A reference to the Amazon Web Services Secrets Manager secret that stores the API key. This includes the secret ID and the JSON key used to extract the API key value from the secret. Required when `apiKeySecretSource` is set to `EXTERNAL`. |
| `apiKeySecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body | no |  | The source type of the API key secret. Use `MANAGED` if the secret is managed by the service, or `EXTERNAL` if you manage the secret yourself in Amazon Web Services Secrets Manager. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the API key credential provider. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateApiKeyCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `apiKeySecretArn` | [Secret](shapes-3.md#secret) | body |  | The Amazon Resource Name (ARN) of the secret containing the API key. |
| `apiKeySecretJsonKey` | string | body | length 1..128 | The JSON key used to extract the API key value from the Amazon Web Services Secrets Manager secret. |
| `apiKeySecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body |  | The source type of the API key secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the created API key credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the created API key credential provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateBrowser`

- Creates a custom browser.
- HTTP: `PUT /browsers` (success 202)
- CLI: `aws bedrock-agentcore-control create-browser`
- boto3: `create_browser` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateBrowser`, `bedrock-agentcore:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateBrowserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the browser. The name must be unique within your account. |
| `description` | string | body | no | length 1..4096; sensitive | The description of the browser. |
| `executionRoleArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the browser to access Amazon Web Services services. |
| `networkConfiguration` | [BrowserNetworkConfiguration](shapes-5.md#browsernetworkconfiguration) | body | yes |  | The network configuration for the browser. This configuration specifies the network mode for the browser. |
| `recording` | [RecordingConfig](shapes-3.md#recordingconfig) | body | no |  | The recording configuration for the browser. When enabled, browser sessions are recorded and stored in the specified Amazon S3 location. |
| `browserSigning` | [BrowserSigningConfigInput](shapes-1.md#browsersigningconfiginput) | body | no |  | The browser signing configuration that enables cryptographic agent identification using HTTP message signatures for web bot authentication. |
| `enterprisePolicies` | list<[BrowserEnterprisePolicy](shapes-3.md#browserenterprisepolicy)> | body | no | length 0..100 | A list of enterprise policy files for the browser. |
| `certificates` | list<[Certificate](shapes-4.md#certificate)> | body | no | length 1..200 | A list of certificates to install in the browser. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | no | length 0..10 | The file system configurations to mount into the browser. Use these configurations to mount your own Amazon Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your sessions can then access your data. If you don't specify this field, no file systems are mounted. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request but does not return an error. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the browser. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateBrowserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserId` | string | body | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the created browser. |
| `browserArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):browser(-custom)?/(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the created browser. |
| `createdAt` | timestamp | body |  | The timestamp when the browser was created. |
| `status` | [BrowserStatus](shapes-1.md#browserstatus) | body |  | The current status of the browser. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateBrowserProfile`

- Creates a browser profile in Amazon Bedrock AgentCore. A browser profile stores persistent browser data such as cookies, local storage, session storage, and browsing history that can be saved from browser sessions and reused in subsequent sessions.
- HTTP: `PUT /browser-profiles` (success 200)
- CLI: `aws bedrock-agentcore-control create-browser-profile`
- boto3: `create_browser_profile` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateBrowserProfile`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreateBrowserProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the browser profile. The name must be unique within your account and can contain alphanumeric characters and underscores. |
| `description` | string | body | no | length 1..4096; sensitive | A description of the browser profile. Use this field to describe the purpose or contents of the profile. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request but does not return an error. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the browser profile. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateBrowserProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the created browser profile. |
| `profileArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:browser-profile/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the created browser profile. |
| `createdAt` | timestamp | body |  | The timestamp when the browser profile was created. |
| `status` | [BrowserProfileStatus](shapes-1.md#browserprofilestatus) | body |  | The current status of the browser profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateCapacityProvider`

- Creates a capacity provider. A capacity provider defines the Amazon EC2 infrastructure for AgentCore Runtime, including the operating system, allowed instance types, networking, and storage. It also specifies the IAM permissions that AgentCore uses to manage those instances.<br>The capacity provider name must be unique within your account. After you create the capacity provider, it enters a `CREATING` state and transitions to `READY` when it is available for use.
- HTTP: `PUT /capacity-providers` (success 202)
- CLI: `aws bedrock-agentcore-control create-capacity-provider`
- boto3: `create_capacity_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateCapacityProvider`, `bedrock-agentcore:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateCapacityProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the capacity provider. The name must be unique within your account. |
| `description` | string | body | no | length 1..4096; sensitive | An optional description of the capacity provider. If you don't specify a description, the service creates the capacity provider without one. |
| `permissionsConfiguration` | [PermissionsConfiguration](shapes-3.md#permissionsconfiguration) | body | yes |  | The permissions configuration for the capacity provider. This specifies the IAM role that AgentCore uses to manage the Amazon EC2 instances on your behalf. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to associate with the capacity provider. If you don't specify tags, the capacity provider is created with no tags. |
| `computeConfiguration` | [ComputeConfiguration](shapes-5.md#computeconfiguration) | body | yes |  | The compute configuration for the capacity provider. This defines the Amazon EC2 compute resources used to launch instances: the operating system, allowed instance types, networking, and storage. |

Response (`CreateCapacityProviderOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderId` | string | body | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the created capacity provider. |
| `capacityProviderArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:capacity-provider/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the capacity provider. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the capacity provider. |
| `status` | [CapacityProviderStatus](shapes-1.md#capacityproviderstatus) | body |  | The current status of the capacity provider. For possible values, see `CapacityProviderStatus`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateCodeInterpreter`

- Creates a custom code interpreter.
- HTTP: `PUT /code-interpreters` (success 202)
- CLI: `aws bedrock-agentcore-control create-code-interpreter`
- boto3: `create_code_interpreter` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateCodeInterpreter`, `bedrock-agentcore:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateCodeInterpreterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the code interpreter. The name must be unique within your account. |
| `description` | string | body | no | length 1..4096; sensitive | The description of the code interpreter. |
| `executionRoleArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the code interpreter to access Amazon Web Services services. |
| `networkConfiguration` | [CodeInterpreterNetworkConfiguration](shapes-5.md#codeinterpreternetworkconfiguration) | body | yes |  | The network configuration for the code interpreter. This configuration specifies the network mode for the code interpreter. |
| `certificates` | list<[Certificate](shapes-4.md#certificate)> | body | no | length 1..200 | A list of certificates to install in the code interpreter. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | no | length 0..10 | The file system configurations to mount into the code interpreter. Use these configurations to mount your own Amazon Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your sessions can then access your data. If you don't specify this field, no file systems are mounted. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request but does not return an error. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the code interpreter. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateCodeInterpreterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterId` | string | body | pattern `^(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the created code interpreter. |
| `codeInterpreterArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):code-interpreter(-custom)?/(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the created code interpreter. |
| `createdAt` | timestamp | body |  | The timestamp when the code interpreter was created. |
| `status` | [CodeInterpreterStatus](shapes-1.md#codeinterpreterstatus) | body |  | The current status of the code interpreter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateConfigurationBundle`

- Creates a new configuration bundle resource. A configuration bundle stores versioned component configurations for agent evaluation workflows.
- HTTP: `POST /configuration-bundles/create` (success 201)
- CLI: `aws bedrock-agentcore-control create-configuration-bundle`
- boto3: `create_configuration_bundle` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateConfigurationBundle`, `bedrock-agentcore:TagResource`

Request (`CreateConfigurationBundleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `bundleName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}$` | The name for the configuration bundle. Names must be unique within your account. |
| `description` | string | body | no | length 1..500; pattern `^.+$`; sensitive | The description for the configuration bundle. |
| `components` | map<string, [ComponentConfiguration](shapes-1.md#componentconfiguration)> | body | yes |  | A map of component identifiers to their configurations. Each component represents a configurable element within the bundle. |
| `branchName` | string | body | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9_/-]{0,127}$` | The branch name for version tracking. Defaults to `mainline` if not specified. |
| `commitMessage` | string | body | no | length 1..500 | A commit message describing the initial version of the configuration bundle. |
| `createdBy` | [VersionCreatedBySource](shapes-5.md#versioncreatedbysource) | body | no |  | The source that created this version, including the source name and optional ARN. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Optional KMS key ARN for encrypting component configurations. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the configuration bundle. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateConfigurationBundleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the created configuration bundle. |
| `bundleId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the created configuration bundle. |
| `versionId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The initial version identifier of the configuration bundle. |
| `createdAt` | timestamp | body |  | The timestamp when the configuration bundle was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateConsentPortal`

- Creates a new consent portal.
- HTTP: `POST /identities/CreateConsentPortal` (success 202)
- CLI: `aws bedrock-agentcore-control create-consent-portal`
- boto3: `create_consent_portal` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateConsentPortal`, `bedrock-agentcore:TagResource`, `iam:PassRole`

Request (`CreateConsentPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `executionRoleArn` | string | body | yes | pattern `^arn:aws(-[a-z-]+)?:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in its sources. |
| `idpConfig` | [ConsentPortalIdpConfig](shapes-1.md#consentportalidpconfig) | body | yes |  | The identity provider configuration that the consent portal uses to authenticate end users. |
| `name` | string | body | yes | length 1..50; pattern `^[a-zA-Z0-9_-]{1,50}$` | The name of the consent portal. The name must be unique within your account. |
| `sources` | list<[ConsentPortalSource](shapes-1.md#consentportalsource)> | body | yes | length 1..1 | The resources served by the consent portal. Currently, we only support type `agentcore-gateway`. |
| `description` | string | body | no | length ..512 | The description of the consent portal. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the consent portal. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateConsentPortalResponse`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateDataset`

- Creates a new dataset resource asynchronously. Returns immediately with status CREATING. Poll `GetDataset` until status transitions to ACTIVE or CREATE_FAILED.
- HTTP: `POST /datasets` (success 202)
- CLI: `aws bedrock-agentcore-control create-dataset`
- boto3: `create_dataset` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateDataset`, `bedrock-agentcore:TagResource`

Request (`CreateDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `datasetName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | Human-readable name for the dataset. Must be unique within the account. Immutable after creation. |
| `description` | string | body | no | length ..200 | A description of the dataset. |
| `source` | [DataSourceType](shapes-3.md#datasourcetype) | body | no |  | Source of initial examples. Provide either inline examples or an S3 URI pointing to a JSONL file. |
| `schemaType` | [DatasetSchemaType](shapes-1.md#datasetschematype) | body | no |  | Versioned schema type governing the structure of examples. Immutable after creation. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Optional KMS key ARN for server-side encryption on service Amazon S3 writes. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the dataset. |

Response (`CreateDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the created dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the created dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | body |  | Always CREATING immediately after this call. Poll `GetDataset` until status transitions to ACTIVE or CREATE_FAILED. |
| `createdAt` | timestamp | body |  | The timestamp when the dataset was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateDatasetVersion`

- Publishes the current DRAFT as a new numbered version. The DRAFT is preserved and remains editable after publishing. Returns immediately with status UPDATING. Poll `GetDataset` until status transitions to ACTIVE or UPDATE_FAILED.
- HTTP: `POST /datasets/{datasetId}/versions` (success 202)
- CLI: `aws bedrock-agentcore-control create-dataset-version`
- boto3: `create_dataset_version` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateDatasetVersion`

Request (`CreateDatasetVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset to publish a version for. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`CreateDatasetVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | body |  | Always UPDATING immediately after this call. Poll `GetDataset` until status transitions to ACTIVE or UPDATE_FAILED. |
| `datasetVersion` | string | body | pattern `^(DRAFT\|[0-9]+)$` | The version number being created. |
| `createdAt` | timestamp | body |  | The timestamp when the version creation was initiated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateEvaluator`

- Creates a custom evaluator for agent quality assessment. Custom evaluators can use either LLM-as-a-Judge configurations with user-defined prompts, rating scales, and model settings, or code-based configurations with customer-managed Lambda functions to evaluate agent performance at tool call, trace, or session levels.
- HTTP: `POST /evaluators/create` (success 202)
- CLI: `aws bedrock-agentcore-control create-evaluator`
- boto3: `create_evaluator` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateEvaluator`, `bedrock-agentcore:TagResource`

Request (`CreateEvaluatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `evaluatorName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the evaluator. Must be unique within your account. |
| `description` | string | body | no | length 1..200; sensitive | The description of the evaluator that explains its purpose and evaluation criteria. |
| `evaluatorConfig` | [EvaluatorConfig](shapes-3.md#evaluatorconfig) | body | yes |  | The configuration for the evaluator. Specify either LLM-as-a-Judge settings with instructions, rating scale, and model configuration, or code-based settings with a customer-managed Lambda function. |
| `level` | [EvaluatorLevel](shapes-1.md#evaluatorlevel) | body | yes |  | The evaluation level that determines the scope of evaluation. Valid values are `TOOL_CALL` for individual tool invocations, `TRACE` for single request-response interactions, or `SESSION` for entire conversation sessions. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of a customer managed KMS key to use for encrypting sensitive evaluator data, including instructions and rating scale. If you don't specify a KMS key, the evaluator data is encrypted with an Amazon Web Services owned key. Only symmetric encryption KMS keys are supported. For more information, see [Encryption at rest for AgentCore Evaluations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations-encryption.html). |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to an AgentCore Evaluator. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateEvaluatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:evaluator\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the created evaluator. |
| `evaluatorId` | string | body | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the created evaluator. |
| `createdAt` | timestamp | body |  | The timestamp when the evaluator was created. |
| `status` | [EvaluatorStatus](shapes-1.md#evaluatorstatus) | body |  | The status of the evaluator creation operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateGateway`

- Creates a gateway for Amazon Bedrock Agent. A gateway serves as an integration point between your agent and external services.<br>If you specify `CUSTOM_JWT` as the `authorizerType`, you must provide an `authorizerConfiguration`.
- HTTP: `POST /gateways/` (success 202)
- CLI: `aws bedrock-agentcore-control create-gateway`
- boto3: `create_gateway` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateGateway`, `bedrock-agentcore:SynchronizeGatewayTargets`, `bedrock-agentcore:TagResource`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate`
- Idempotent

Request (`CreateGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][-]?){1,48}$` | The name of the gateway. The name must be unique within your account. |
| `description` | string | body | no | length 1..200; sensitive | The description of the gateway. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `roleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the gateway to access Amazon Web Services services. |
| `protocolType` | [GatewayProtocolType](shapes-1.md#gatewayprotocoltype) | body | no | model default `"MCP"` | The protocol type for the gateway. |
| `protocolConfiguration` | [GatewayProtocolConfiguration](shapes-4.md#gatewayprotocolconfiguration) | body | no |  | The configuration settings for the protocol specified in the `protocolType` parameter. |
| `authorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body | yes |  | The type of authorizer to use for the gateway.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials.<br>- `NONE` - No authorization |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  | The authorizer configuration for the gateway. Required if `authorizerType` is `CUSTOM_JWT`. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt data associated with the gateway. |
| `interceptorConfigurations` | list<[GatewayInterceptorConfiguration](shapes-3.md#gatewayinterceptorconfiguration)> | body | no | length 1..2 | A list of configuration settings for a gateway interceptor. Gateway interceptors allow custom code to be invoked during gateway invocations. |
| `policyEngineConfiguration` | [GatewayPolicyEngineConfiguration](shapes-1.md#gatewaypolicyengineconfiguration) | body | no |  | The policy engine configuration for the gateway. A policy engine is a collection of policies that evaluates and authorizes agent tool calls. When associated with a gateway, the policy engine intercepts all agent requests and determines whether to allow or deny each action based on the defined policies. |
| `exceptionLevel` | [ExceptionLevel](shapes-1.md#exceptionlevel) | body | no |  | The level of detail in error messages returned when invoking the gateway.<br>- If the value is `DEBUG`, granular exception messages are returned to help a user debug the gateway.<br>- If the value is omitted, a generic error message is returned to the end user. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of key-value pairs to associate with the gateway as metadata tags. |
| `domainOverride` | [DomainOverride](shapes-1.md#domainoverride) | body | no |  | The public domain names that the gateway advertises in its OAuth discovery URLs instead of the inbound Host header. Specify this when clients reach the gateway through your own proxy or custom domain. |
| `workloadIdentityTemplateArn` | string | body | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the IAM workload identity template for the gateway. The template defines the workload identity format of the gateway and grants permission for the gateway to render the workload identity. |

Response (`CreateGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the created gateway. |
| `gatewayId` | string | body | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the created gateway. |
| `gatewayUrl` | string | body | length 1..1024 | The URL endpoint for the created gateway. |
| `createdAt` | timestamp | body |  | The timestamp when the gateway was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the gateway was last updated. |
| `status` | [GatewayStatus](shapes-1.md#gatewaystatus) | body |  | The current status of the gateway. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the gateway. |
| `name` | string | body | pattern `^([0-9a-zA-Z][-]?){1,48}$` | The name of the gateway. |
| `description` | string | body | length 1..200; sensitive | The description of the gateway. |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with the gateway. |
| `protocolType` | [GatewayProtocolType](shapes-1.md#gatewayprotocoltype) | body | model default `"MCP"` | The protocol type of the gateway. |
| `protocolConfiguration` | [GatewayProtocolConfiguration](shapes-4.md#gatewayprotocolconfiguration) | body |  | The configuration settings for the protocol used by the gateway. |
| `authorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body |  | The type of authorizer used by the gateway. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  | The authorizer configuration for the created gateway. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt data associated with the gateway. |
| `customTransformConfiguration` | [CustomTransformConfiguration](shapes-2.md#customtransformconfiguration) | body |  | The custom transformation configuration for the gateway. This configuration defines how the gateway transforms requests and responses. |
| `interceptorConfigurations` | list<[GatewayInterceptorConfiguration](shapes-3.md#gatewayinterceptorconfiguration)> | body | length 1..2 | The list of interceptor configurations for the created gateway. |
| `policyEngineConfiguration` | [GatewayPolicyEngineConfiguration](shapes-1.md#gatewaypolicyengineconfiguration) | body |  | The policy engine configuration for the created gateway. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  | The workload identity details for the created gateway. |
| `exceptionLevel` | [ExceptionLevel](shapes-1.md#exceptionlevel) | body |  | The level of detail in error messages returned when invoking the gateway.<br>- If the value is `DEBUG`, granular exception messages are returned to help a user debug the gateway.<br>- If the value is omitted, a generic error message is returned to the end user. |
| `webAclArn` | string | body | length 1..2048; pattern `^arn:[a-z0-9\-]+:wafv2:[a-z0-9\-]+:[0-9]{12}:regional/webacl/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services WAF web ACL associated with the gateway. |
| `wafConfiguration` | [WafConfiguration](shapes-5.md#wafconfiguration) | body |  | The Amazon Web Services WAF configuration for the gateway. |
| `domainOverride` | [DomainOverride](shapes-1.md#domainoverride) | body |  | The public domain names that the gateway advertises in its OAuth discovery URLs instead of the inbound Host header. |
| `workloadIdentityTemplateArn` | string | body | length 1..1011; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[a-zA-Z0-9_+=,.@/-]+$` | The Amazon Resource Name (ARN) of the IAM workload identity template for the gateway. The template defines the workload identity format of the gateway and grants permission for the gateway to render the workload identity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateGatewayRateLimit`

- Creates a rate limit for a gateway. Rate limits define throttling rules for each dimension that control request rates, token consumption rates, and concurrent connections through the gateway.
- HTTP: `POST /gateways/{gatewayIdentifier}/rate-limits` (success 201)
- CLI: `aws bedrock-agentcore-control create-gateway-rate-limit`
- boto3: `create_gateway_rate_limit` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateGatewayRateLimit`
- Idempotent

Request (`CreateGatewayRateLimitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway to create the rate limit for. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `rateLimitId` | string | body | no | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | An optional customer-defined identifier for the rate limit. If not provided, the system generates one. |
| `description` | string | body | no | length 0..512 | An optional human-readable description for this rate limit. If not provided, the rate limit is created without a description. |
| `dimensionKeys` | list<string> | body | yes | length 1..10 | The ordered list of dimension key names that define the scope of this rate limit. Must be unique per gateway—no two rate limits can share the same dimension keys. |
| `entries` | list<[LimitEntry](shapes-3.md#limitentry)> | body | yes | length 1..1000 | The rule entries that map dimension values to rate configurations. |

Response (`CreateGatewayRateLimitResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rateLimitId` | string | body | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the created rate limit. |
| `gatewayIdentifier` | string | body | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `description` | string | body | length 0..512 | The human-readable description of the rate limit. |
| `dimensionKeys` | list<string> | body | length 1..10 | The ordered list of dimension key names that define the scope of this rate limit. |
| `entries` | list<[LimitEntry](shapes-3.md#limitentry)> | body | length 1..1000 | The list of rule entries that map dimension values to rate configurations. |
| `status` | [GatewayRateLimitStatus](shapes-1.md#gatewayratelimitstatus) | body |  | The current status of the rate limit. |
| `createdAt` | timestamp | body |  | The timestamp when the rate limit was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the rate limit was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateGatewayRule`

- Creates a rule for a gateway. Rules define conditions and actions that control how requests are routed and processed through the gateway, including principal-based access control and path-based routing.
- HTTP: `POST /gateways/{gatewayIdentifier}/rules` (success 202)
- CLI: `aws bedrock-agentcore-control create-gateway-rule`
- boto3: `create_gateway_rule` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateGatewayRule`
- Idempotent

Request (`CreateGatewayRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway to create a rule for. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `priority` | integer | body | yes | range 1..1000000 | The priority of the rule. Rules are evaluated in order of priority, with lower numbers evaluated first. Must be between 1 and 1,000,000. |
| `conditions` | list<[Condition](shapes-3.md#condition)> | body | no | length 0..3 | The conditions that must be met for the rule to apply. Conditions can match on principals (IAM ARNs) or request paths. |
| `actions` | list<[Action](shapes-5.md#action)> | body | yes | length 1..2 | The actions to take when the rule conditions are met. Actions can route to a specific target or apply a configuration bundle override. |
| `description` | string | body | no | length 1..256 | The description of the gateway rule. |

Response (`CreateGatewayRuleResponse`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateGatewayTarget`

- Creates a target for a gateway. A target defines an endpoint that the gateway can connect to.
- HTTP: `POST /gateways/{gatewayIdentifier}/targets/` (success 202)
- CLI: `aws bedrock-agentcore-control create-gateway-target`
- boto3: `create_gateway_target` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateGatewayTarget`, `bedrock-agentcore:SynchronizeGatewayTargets`
- Idempotent

Request (`CreateGatewayTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway to create a target for. |
| `name` | string | body | no | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the gateway target. The name must be unique within the gateway. |
| `description` | string | body | no | length 1..200; sensitive | The description of the gateway target. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `targetConfiguration` | [TargetConfiguration](shapes-4.md#targetconfiguration) | body | yes |  | The configuration settings for the target, including endpoint information and schema definitions. |
| `credentialProviderConfigurations` | list<[CredentialProviderConfiguration](shapes-5.md#credentialproviderconfiguration)> | body | no | length 1..1 | The credential provider configurations for the target. These configurations specify how the gateway authenticates with the target endpoint. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-2.md#metadataconfiguration) | body | no |  | Optional configuration for HTTP header and query parameter propagation to and from the gateway target. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | body | no |  | The private endpoint configuration for the gateway target. Use this to connect the gateway to private resources in your VPC. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | body | no | length 1..1 | The private certificate authority (CA) configurations for the gateway target. Use this to have the gateway trust a private CA when it establishes TLS connections to the target endpoint. Provide each certificate by reference to an Amazon S3 object or an Amazon Web Services Secrets Manager secret. You can specify only one certificate authority configuration in this list. |

Response (`CreateGatewayTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway. |
| `targetId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the created target. |
| `createdAt` | timestamp | body |  | The timestamp when the target was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the target was last updated. |
| `status` | [TargetStatus](shapes-4.md#targetstatus) | body |  | The current status of the target. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the target. |
| `name` | string | body | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the target. |
| `description` | string | body | length 1..200; sensitive | The description of the target. |
| `targetConfiguration` | [TargetConfiguration](shapes-4.md#targetconfiguration) | body |  | The configuration settings for the target. |
| `credentialProviderConfigurations` | list<[CredentialProviderConfiguration](shapes-5.md#credentialproviderconfiguration)> | body | length 1..1 | The credential provider configurations for the target. |
| `lastSynchronizedAt` | timestamp | body |  | The last synchronization of the target. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-2.md#metadataconfiguration) | body |  | The metadata configuration that was applied to the created gateway target. |
| `privateEndpoint` | [PrivateEndpoint](shapes-4.md#privateendpoint) | body |  | The private endpoint configuration for the gateway target. |
| `privateEndpointManagedResources` | list<[ManagedResourceDetails](shapes-2.md#managedresourcedetails)> | body |  | The managed resources created by the gateway for private endpoint connectivity. |
| `authorizationData` | [AuthorizationData](shapes-2.md#authorizationdata) | body |  | OAuth2 authorization data for the created gateway target. This data is returned when a target is configured with a credential provider with authorization code grant type and requires user federation. |
| `protocolType` | [TargetProtocolType](shapes-4.md#targetprotocoltype) | body |  | The protocol type of the created gateway target. |
| `certificateConfigurations` | list<[CertificateConfiguration](shapes-4.md#certificateconfiguration)> | body | length 1..1 | The private certificate authority (CA) configurations for the gateway target. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateHarness`

- Operation to create a harness.
- HTTP: `POST /harnesses` (success 201)
- CLI: `aws bedrock-agentcore-control create-harness`
- boto3: `create_harness` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateAgentRuntime`, `bedrock-agentcore:CreateAgentRuntimeEndpoint`, `bedrock-agentcore:CreateHarness`, `bedrock-agentcore:CreateMemory`, `bedrock-agentcore:GetMemory`, `bedrock-agentcore:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateHarnessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}$` | The name of the harness. Must start with a letter and contain only alphanumeric characters and underscores. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `executionRoleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The ARN of the IAM role that the harness assumes when running. This role must have permissions for the services the agent needs to access, such as Amazon Bedrock for model invocation. |
| `environment` | [HarnessEnvironmentProviderRequest](shapes-5.md#harnessenvironmentproviderrequest) | body | no |  | The compute environment configuration for the harness, including network and lifecycle settings. |
| `environmentArtifact` | [HarnessEnvironmentArtifact](shapes-2.md#harnessenvironmentartifact) | body | no |  | The environment artifact for the harness, such as a custom container image containing additional dependencies. |
| `environmentVariables` | map<string, string> | body | no | length 0..50; sensitive | Environment variables to set in the harness runtime environment. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  |  |
| `model` | [HarnessModelConfiguration](shapes-2.md#harnessmodelconfiguration) | body | no |  | The model configuration for the harness. Supports Amazon Bedrock, OpenAI, and Google Gemini model providers. |
| `systemPrompt` | list<[HarnessSystemContentBlock](shapes-2.md#harnesssystemcontentblock)> | body | no |  | The system prompt that defines the agent's behavior and instructions. |
| `tools` | list<[HarnessTool](shapes-2.md#harnesstool)> | body | no |  | The tools available to the agent, such as remote MCP servers, AgentCore Gateway, AgentCore Browser, Code Interpreter, or inline functions. |
| `skills` | list<[HarnessSkill](shapes-2.md#harnessskill)> | body | no |  | The skills available to the agent. Skills are bundles of files that the agent can pull into its context on demand. |
| `allowedTools` | list<string> | body | no |  | The tools that the agent is allowed to use. Supports glob patterns such as \* for all tools, @builtin for all built-in tools, or @serverName/toolName for specific MCP server tools. |
| `memory` | [HarnessMemoryConfiguration](shapes-2.md#harnessmemoryconfiguration) | body | no |  | The AgentCore Memory configuration for persisting conversation context across sessions. |
| `truncation` | [HarnessTruncationConfiguration](shapes-2.md#harnesstruncationconfiguration) | body | no |  | The truncation configuration for managing conversation context when it exceeds model limits. |
| `hooks` | list<[HarnessHook](shapes-2.md#harnesshook)> | body | no | length ..20 | The lifecycle hooks to run at defined points in the agent loop. |
| `maxIterations` | integer | body | no |  | The maximum number of iterations the agent loop can execute per invocation. |
| `maxTokens` | integer | body | no |  | The maximum total number of output tokens the agent can generate across all model calls within a single invocation. |
| `timeoutSeconds` | integer | body | no |  | The maximum duration in seconds for the agent loop execution per invocation. |
| `tags` | map<string, string> | body | no | length 0..50 | Tags to apply to the harness resource. |

Response (`CreateHarnessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `harness` | [Harness](shapes-5.md#harness) | body |  | The harness that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateHarnessEndpoint`

- Operation to create a harness endpoint.
- HTTP: `POST /harnesses/{harnessId}/endpoints` (success 201)
- CLI: `aws bedrock-agentcore-control create-harness-endpoint`
- boto3: `create_harness_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateHarnessEndpoint`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreateHarnessEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness to create an endpoint for. |
| `endpointName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the endpoint. Must start with a letter and contain only alphanumeric characters and underscores. |
| `targetVersion` | string | body | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The harness version that the endpoint points to and serves invocations from. |
| `description` | string | body | no | length 1..256 | A description of the endpoint. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `tags` | map<string, string> | body | no | length 0..50 | Tags to apply to the endpoint resource. |

Response (`CreateHarnessEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | [HarnessEndpoint](shapes-2.md#harnessendpoint) | body |  | The endpoint that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateMemory`

- Creates a new Amazon Bedrock AgentCore Memory resource.
- HTTP: `POST /memories/create` (success 202)
- CLI: `aws bedrock-agentcore-control create-memory`
- boto3: `create_memory` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateMemory`, `bedrock-agentcore:TagResource`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification`, `iam:PassRole`
- Idempotent

Request (`CreateMemoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length ..500 | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request but does not return an error. |
| `name` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the memory. The name must be unique within your account. |
| `description` | string | body | no | length 1..4096; sensitive | The description of the memory. |
| `encryptionKeyArn` | string | body | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the memory data. |
| `memoryExecutionRoleArn` | string | body | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the memory to access Amazon Web Services services. |
| `eventExpiryDuration` | integer | body | yes | range 3..3650 | The number of days after which memory events expire, between 7 and 3650 days. |
| `memoryStrategies` | list<[MemoryStrategyInput](shapes-5.md#memorystrategyinput)> | body | no |  | The memory strategies to use for this memory. Strategies define how information is extracted, processed, and consolidated. |
| `indexedKeys` | list<[IndexedKey](shapes-2.md#indexedkey)> | body | no | length 1..10 | Metadata keys to index for filtering. Once declared, indexed keys cannot be removed. |
| `namespaceKeys` | list<[NamespaceKeyEntry](shapes-2.md#namespacekeyentry)> | body | no | length ..5 | The namespace variable key definitions with optional validation rules. Use these `namespaceKeys` in `namespaceTemplates` to control namespace hierarchy. |
| `streamDeliveryResources` | [StreamDeliveryResources](shapes-4.md#streamdeliveryresources) | body | no |  | Configuration for streaming memory record data to external resources. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to an AgentCore Memory. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateMemoryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memory` | [Memory](shapes-5.md#memory) | body |  | The details of the created memory, including its ID, ARN, name, description, and configuration settings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-4.md#serviceexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottledException`](shapes-4.md#throttledexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateOauth2CredentialProvider`

- Creates a new OAuth2 credential provider.
- HTTP: `POST /identities/CreateOauth2CredentialProvider` (success 201)
- CLI: `aws bedrock-agentcore-control create-oauth2-credential-provider`
- boto3: `create_oauth2_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateOauth2CredentialProvider`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreateOauth2CredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider. The name must be unique within your account. |
| `credentialProviderVendor` | [CredentialProviderVendorType](shapes-1.md#credentialprovidervendortype) | body | yes |  | The vendor of the OAuth2 credential provider. This specifies which OAuth2 implementation to use. |
| `oauth2ProviderConfigInput` | [Oauth2ProviderConfigInput](shapes-4.md#oauth2providerconfiginput) | body | yes |  | The configuration settings for the OAuth2 provider, including client ID, client secret, and other vendor-specific settings. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the OAuth2 credential provider. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateOauth2CredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientSecretArn` | [Secret](shapes-3.md#secret) | body |  | The Amazon Resource Name (ARN) of the client secret in Amazon Web Services Secrets Manager. |
| `clientSecretJsonKey` | string | body | length 1..128 | The JSON key used to extract the client secret value from the Amazon Web Services Secrets Manager secret. |
| `clientSecretSource` | [SecretSourceType](shapes-4.md#secretsourcetype) | body |  | The source type of the client secret. Either `MANAGED` if the secret is managed by the service, or `EXTERNAL` if managed by the user in Amazon Web Services Secrets Manager. |
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the OAuth2 credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/oauth2credentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the OAuth2 credential provider. |
| `callbackUrl` | string | body |  | Callback URL to register on the OAuth2 credential provider as an allowed callback URL. This URL is where the OAuth2 authorization server redirects users after they complete the authorization flow. |
| `oauth2ProviderConfigOutput` | [Oauth2ProviderConfigOutput](shapes-4.md#oauth2providerconfigoutput) | body |  |  |
| `status` | [Status](shapes-4.md#status) | body |  | The current status of the OAuth2 credential provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateOnlineEvaluationConfig`

- Creates an online evaluation configuration for continuous monitoring of agent performance. Online evaluation automatically samples live traffic from CloudWatch logs at specified rates and applies evaluators to assess agent quality in production.
- HTTP: `POST /online-evaluation-configs/create` (success 202)
- CLI: `aws bedrock-agentcore-control create-online-evaluation-config`
- boto3: `create_online_evaluation_config` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateOnlineEvaluationConfig`, `bedrock-agentcore:TagResource`, `iam:PassRole`

Request (`CreateOnlineEvaluationConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `onlineEvaluationConfigName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the online evaluation configuration. Must be unique within your account. |
| `description` | string | body | no | length 1..200; pattern `^.+$`; sensitive | The description of the online evaluation configuration that explains its monitoring purpose and scope. |
| `rule` | [Rule](shapes-4.md#rule) | body | yes |  | The evaluation rule that defines sampling configuration, filters, and session detection settings for the online evaluation. |
| `dataSourceConfig` | [DataSourceConfig](shapes-1.md#datasourceconfig) | body | yes |  | The data source configuration that specifies CloudWatch log groups and service names to monitor for agent traces. |
| `evaluators` | list<[EvaluatorReference](shapes-1.md#evaluatorreference)> | body | no | length 0..25 | The list of evaluators to apply during online evaluation. Can include both built-in evaluators and custom evaluators created with `CreateEvaluator`. |
| `insights` | list<[Insight](shapes-2.md#insight)> | body | no | length 0..10 | The list of insight types to run against agent sessions. |
| `clusteringConfig` | [ClusteringConfig](shapes-1.md#clusteringconfig) | body | no |  | Configuration for periodic batch evaluation clustering of insight results. |
| `outputConfig` | [OutputConfig](shapes-3.md#outputconfig) | body | no |  |  |
| `evaluationExecutionRoleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants permissions to read from CloudWatch logs, write evaluation results, and invoke Amazon Bedrock models for evaluation. If the configuration references evaluators encrypted with a customer managed KMS key, this role must also have `kms:Decrypt` permission on the KMS key. The service validates this permission at configuration creation time. For more information, see [Encryption at rest for AgentCore Evaluations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations-encryption.html). |
| `enableOnCreate` | boolean | body | yes |  | Whether to enable the online evaluation configuration immediately upon creation. If true, evaluation begins automatically. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to an AgentCore Online Evaluation Config. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateOnlineEvaluationConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the created online evaluation configuration. |
| `onlineEvaluationConfigId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the created online evaluation configuration. |
| `createdAt` | timestamp | body |  | The timestamp when the online evaluation configuration was created. |
| `outputConfig` | [OutputConfig](shapes-3.md#outputconfig) | body |  |  |
| `status` | [OnlineEvaluationConfigStatus](shapes-3.md#onlineevaluationconfigstatus) | body |  | The status of the online evaluation configuration. |
| `executionStatus` | [OnlineEvaluationExecutionStatus](shapes-3.md#onlineevaluationexecutionstatus) | body |  | The execution status indicating whether the online evaluation is currently running. |
| `failureReason` | string | body |  | The reason for failure if the online evaluation configuration creation or execution failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreatePaymentConnector`

- Creates a new payment connector for a payment manager. A payment connector integrates with a supported payment provider to enable payment processing capabilities.
- HTTP: `POST /payments/managers/{paymentManagerId}/connectors` (success 202)
- CLI: `aws bedrock-agentcore-control create-payment-connector`
- boto3: `create_payment_connector` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreatePaymentConnector`, `bedrock-agentcore:GetPaymentCredentialProvider`
- Idempotent

Request (`CreatePaymentConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment manager to create the connector for. |
| `name` | string | body | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the payment connector. |
| `description` | string | body | no | length 1..4096; pattern `^[^\p{C}]*$` | A description of the payment connector. |
| `type` | [PaymentConnectorType](shapes-3.md#paymentconnectortype) | body | yes |  | The type of payment connector, which determines the payment provider integration. |
| `credentialProviderConfigurations` | list<[CredentialsProviderConfiguration](shapes-3.md#credentialsproviderconfiguration)> | body | no | length 0..1; model default `[]` | The credential provider configurations for the payment connector. These configurations specify how the connector authenticates with the payment provider.<br>For an `AwsBilling` payment connector, omit this parameter or specify an empty list. The service uses the Amazon Web Services Marketplace service-linked role in your account, which must exist before you create the connector, and you must have permission to call `iam:GetRole` on it. |
| `provisionMode` | [PaymentConnectorProvisionMode](shapes-3.md#paymentconnectorprovisionmode) | body | no |  | The provision mode for creating the payment connector. If you don't specify a value, the default is `MANUAL`.<br>- `MANUAL` - You provide the credential provider configurations directly.<br>- `QUICK_CREATE` - The service orchestrates OAuth consent and provisions the credential provider for you. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`CreatePaymentConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentConnectorId` | string | body | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the created payment connector. |
| `paymentManagerId` | string | body | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the parent payment manager. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the created payment connector. |
| `type` | [PaymentConnectorType](shapes-3.md#paymentconnectortype) | body |  | The type of the created payment connector. |
| `credentialProviderConfigurations` | list<[CredentialsProviderConfiguration](shapes-3.md#credentialsproviderconfiguration)> | body | length 0..1 | The credential provider configurations for the created payment connector. |
| `createdAt` | timestamp | body |  | The timestamp when the payment connector was created. |
| `status` | [PaymentConnectorStatus](shapes-3.md#paymentconnectorstatus) | body |  | The current status of the payment connector. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `authorizationUrl` | string | body | length 1..4096; pattern `^https://[^\p{C}]*$` | The URL that the user must open to complete OAuth consent. This field is only present when the payment connector status is `PENDING_AUTHENTICATION`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`SubscriptionRequiredException`](shapes-4.md#subscriptionrequiredexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreatePaymentCredentialProvider`

- Creates a new payment credential provider for storing authentication credentials used by payment connectors to communicate with external payment providers.
- HTTP: `POST /identities/CreatePaymentCredentialProvider` (success 201)
- CLI: `aws bedrock-agentcore-control create-payment-credential-provider`
- boto3: `create_payment_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreatePaymentCredentialProvider`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreatePaymentCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | Unique name for the payment credential provider. |
| `credentialProviderVendor` | [PaymentCredentialProviderVendorType](shapes-3.md#paymentcredentialprovidervendortype) | body | yes |  | The vendor type for the payment credential provider (e.g., CoinbaseCDP, StripePrivy). |
| `providerConfigurationInput` | [PaymentProviderConfigurationInput](shapes-4.md#paymentproviderconfigurationinput) | body | yes |  | Configuration specific to the vendor, including API credentials. |
| `tags` | map<string, string> | body | no | length 0..50 | Optional tags for resource organization. |

Response (`CreatePaymentCredentialProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the created payment credential provider. |
| `credentialProviderVendor` | [PaymentCredentialProviderVendorType](shapes-3.md#paymentcredentialprovidervendortype) | body |  | The vendor type for the created payment credential provider. |
| `credentialProviderArn` | string | body | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/paymentcredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the created payment credential provider. |
| `providerConfigurationOutput` | [PaymentProviderConfigurationOutput](shapes-4.md#paymentproviderconfigurationoutput) | body |  | Output configuration (contains secret ARNs, excludes actual secret values). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreatePaymentManager`

- Creates a new payment manager in your Amazon Web Services account. A payment manager serves as the top-level resource for managing payment processing capabilities, including payment connectors that integrate with supported payment providers.<br>If you specify `CUSTOM_JWT` as the `authorizerType`, you must provide an `authorizerConfiguration`.
- HTTP: `POST /payments/managers` (success 202)
- CLI: `aws bedrock-agentcore-control create-payment-manager`
- boto3: `create_payment_manager` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreatePaymentManager`, `bedrock-agentcore:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreatePaymentManagerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9]{0,47}$` | The name of the payment manager. |
| `description` | string | body | no | length 1..4096; pattern `^[^\p{C}]*$` | A description of the payment manager. |
| `authorizerType` | [PaymentsAuthorizerType](shapes-3.md#paymentsauthorizertype) | body | yes |  | The type of authorizer to use for the payment manager.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  | The authorizer configuration for the payment manager. |
| `roleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that the payment manager assumes to access resources on your behalf. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the payment manager. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the customer managed KMS key to use for encrypting sensitive payment manager data at rest. If you don't specify a key, the data is encrypted with an Amazon Web Services owned key. |

Response (`CreatePaymentManagerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentManagerArn` | string | body | length 66..2048; pattern `^arn:(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the created payment manager. |
| `paymentManagerId` | string | body | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the created payment manager. |
| `name` | string | body | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9]{0,47}$` | The name of the created payment manager. |
| `authorizerType` | [PaymentsAuthorizerType](shapes-3.md#paymentsauthorizertype) | body |  | The type of authorizer for the created payment manager. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body |  |  |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with the created payment manager. |
| `workloadIdentityDetails` | [WorkloadIdentityDetails](shapes-5.md#workloadidentitydetails) | body |  |  |
| `createdAt` | timestamp | body |  | The timestamp when the payment manager was created. |
| `status` | [PaymentManagerStatus](shapes-3.md#paymentmanagerstatus) | body |  | The current status of the payment manager. Possible values include `CREATING`, `READY`, `UPDATING`, `DELETING`, `CREATE_FAILED`, `UPDATE_FAILED`, and `DELETE_FAILED`. |
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the created payment manager. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if configured. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreatePolicy`

- Creates a policy within the AgentCore Policy system. Policies provide real-time, deterministic control over agentic interactions with AgentCore Gateway. Using Cedar or Dogwood, you can define fine-grained policies that specify which interactions with Gateway tools are permitted based on input parameters and OAuth claims, ensuring agents operate within defined boundaries and business rules. The policy is validated during creation against the Cedar schema generated from the Gateway's tools' input schemas, which defines the available tools, their parameters, and expected data types. This is an asynchronous operation. Use the [GetPolicy](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_GetPolicy.html) operation to poll the `status` field to track completion.<br>If the new policy is a temporal policy, creating it invalidates the policy engine's active temporal sessions. For more information about temporal policy sessions, see [session-based temporal policies](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-session-based-temporal.html). The policy engine returns an HTTP 409 `ConflictException` to in-flight sessions. To resume, you must start a new session with a new session ID.
- HTTP: `POST /policy-engines/{policyEngineId}/policies` (success 202)
- CLI: `aws bedrock-agentcore-control create-policy`
- boto3: `create_policy` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreatePolicy`

Request (`CreatePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned immutable name for the policy. Must be unique within the account. This name is used for policy identification and cannot be changed after creation. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | body | yes |  | The Cedar or Dogwood policy statement that defines the access control rules. This contains the actual policy logic written in Cedar or Dogwood, specifying effect (permit or forbid), principals, actions, resources, and conditions for agent behavior control. |
| `description` | string | body | no | length 1..4096; sensitive | A human-readable description of the policy's purpose and functionality (1-4,096 characters). This helps policy administrators understand the policy's intent, business rules, and operational scope. Use this field to document why the policy exists, what business requirement it addresses, and any special considerations for maintenance. Clear descriptions are essential for policy governance, auditing, and troubleshooting. |
| `validationMode` | [PolicyValidationMode](shapes-3.md#policyvalidationmode) | body | no | model default `"FAIL_ON_ANY_FINDINGS"` | The validation mode for the policy creation. Determines how Cedar analyzer validation results are handled during policy creation. FAIL_ON_ANY_FINDINGS (default) runs the Cedar analyzer to validate the policy against the Cedar schema and tool context, failing creation if the analyzer detects any validation issues to ensure strict conformance. IGNORE_ALL_FINDINGS runs the Cedar analyzer but allows policy creation even if validation issues are detected, useful for testing or when the policy schema is evolving. Use FAIL_ON_ANY_FINDINGS for production policies to ensure correctness, and IGNORE_ALL_FINDINGS only when you understand and accept the analyzer findings. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | body | no | model default `"ACTIVE"` | The enforcement mode for the policy. Run this policy in `LOG_ONLY` mode to collect data on how it affects your application. Once you are satisfied with the data gathered, switch the policy to `ACTIVE`. Defaults to `ACTIVE`. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine which contains this policy. Policy engines group related policies and provide the execution context for policy evaluation. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure the idempotency of the request. The Amazon Web Services SDK automatically generates this token, so you don't need to provide it in most cases. If you retry a request with the same client token, the service returns the same response without creating a duplicate policy. |

Response (`CreatePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for the created policy. This is a system-generated identifier consisting of the user name plus a 10-character generated suffix, used for all subsequent policy operations. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the created policy. This matches the name provided in the request and serves as the human-readable identifier for the policy. |
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that manages this policy. This confirms the policy engine assignment and is used for policy evaluation routing. |
| `createdAt` | timestamp | body |  | The timestamp when the policy was created. This is automatically set by the service and used for auditing and lifecycle management. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy was last updated. For newly created policies, this matches the createdAt timestamp. |
| `policyArn` | string | body | length 95..202; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the created policy. This globally unique identifier can be used for cross-service references and IAM policy statements. |
| `status` | [PolicyStatus](shapes-3.md#policystatus) | body |  | The current status of the policy. A status of `ACTIVE` indicates the policy is ready for use. |
| `enforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | body | model default `"ACTIVE"` | The enforcement mode of the created policy. |
| `definition` | [PolicyDefinition](shapes-3.md#policydefinition) | body |  | The Cedar or Dogwood policy statement that was created. This is the validated policy definition that will be used for agent behavior control and access decisions. |
| `description` | string | body | length 1..4096; sensitive | The human-readable description of the policy's purpose and functionality. This helps administrators understand and manage the policy. |
| `statusReasons` | list<string> | body |  | Additional information about the policy status. This provides details about any failures or the current state of the policy creation process. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreatePolicyEngine`

- Creates a new policy engine within the AgentCore Policy system. A policy engine is a collection of policies that evaluates and authorizes agent tool calls. When associated with Gateways (each Gateway can be associated with at most one policy engine, but multiple Gateways can be associated with the same engine), the policy engine intercepts all agent requests and determines whether to allow or deny each action based on the defined policies. This is an asynchronous operation. Use the [GetPolicyEngine](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_GetPolicyEngine.html) operation to poll the `status` field to track completion.
- HTTP: `POST /policy-engines` (success 202)
- CLI: `aws bedrock-agentcore-control create-policy-engine`
- boto3: `create_policy_engine` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreatePolicyEngine`

Request (`CreatePolicyEngineRequest`):

Adapted (not in the official docs): the `policyInformationProviderConfiguration` row shows each valid provider ID and its display name on one line (`ID: display name`).

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned immutable name for the policy engine. This name identifies the policy engine and cannot be changed after creation. |
| `description` | string | body | no | length 1..4096; sensitive | A human-readable description of the policy engine's purpose and scope (1-4,096 characters). This helps administrators understand the policy engine's role in the overall governance strategy. Document which Gateway this engine will be associated with, what types of tools or workflows it governs, and the team or service responsible for maintaining it. Clear descriptions are essential when managing multiple policy engines across different services or environments. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token, the service returns the same response without creating a duplicate policy engine. |
| `encryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to an AgentCore Policy. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |
| `policyInformationProviderConfiguration` | map<string, [CreatePolicyInformationProviderConfiguration](shapes-5.md#createpolicyinformationproviderconfiguration)> | body | no | length 1..7 | The third-party guardrail providers to register on the policy engine, keyed by provider ID. After you register a provider, the policies in the policy engine can call its checks in a guardrails condition block (`when guardrails` or `unless guardrails`). Valid provider IDs:<br>CheckPoint: Check Point AI Guardrails<br>Netskope: Netskope AI Guardrails<br>PromptSecurity: Prompt Security<br>Rubrik: Rubrik Agent Cloud<br>Zscaler: Zscaler AI Guard<br>For more information about each provider, see [Supported providers](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-third-party-guardrails.html#policy-3p-supported-providers). Amazon Bedrock Guardrails (`BedrockGuardrails`) is a built-in provider on every policy engine. You can't include it in this map. |

Response (`CreatePolicyEngineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier for the created policy engine. This system-generated identifier consists of the user name plus a 10-character generated suffix and is used for all subsequent policy engine operations. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name of the created policy engine. This matches the name provided in the request and serves as the human-readable identifier. |
| `createdAt` | timestamp | body |  | The timestamp when the policy engine was created. This is automatically set by the service and used for auditing and lifecycle management. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy engine was last updated. For newly created policy engines, this matches the `createdAt` timestamp. |
| `policyEngineArn` | string | body | length 75..135; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The Amazon Resource Name (ARN) of the created policy engine. This globally unique identifier can be used for cross-service references and IAM policy statements. |
| `status` | [PolicyEngineStatus](shapes-3.md#policyenginestatus) | body |  | The current status of the policy engine. A status of `ACTIVE` indicates the policy engine is ready for use. |
| `encryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data. |
| `description` | string | body | length 1..4096; sensitive | A human-readable description of the policy engine's purpose. |
| `statusReasons` | list<string> | body |  | Additional information about the policy engine status. This provides details about any failures or the current state of the policy engine creation process. |
| `policyInformationProviderConfiguration` | map<string, [PolicyInformationProviderConfiguration](shapes-5.md#policyinformationproviderconfiguration)> | body | length 0..7 | The guardrail providers registered on the new policy engine, keyed by provider ID. They include the third-party providers from the request and the built-in `BedrockGuardrails` provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateRegistry`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Creates a new registry in your Amazon Web Services account. A registry serves as a centralized catalog for organizing and managing registry records, including MCP servers, A2A agents, agent skills, and custom resource types.<br>If you specify `CUSTOM_JWT` as the `authorizerType`, you must provide an `authorizerConfiguration`.
- HTTP: `POST /registries` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_registry` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateRegistry`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreateRegistryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry. The name must be unique within your account and can contain alphanumeric characters and underscores. |
| `description` | string | body | no | length 1..4096; sensitive | A description of the registry. |
| `authorizerType` | [RegistryAuthorizerType](shapes-3.md#registryauthorizertype) | body | no |  | The type of authorizer to use for the registry. This controls the authorization method for the Search and Invoke APIs used by consumers, and does not affect the standard CRUDL APIs for registry and registry record management used by administrators.<br>- `CUSTOM_JWT` - Authorize with a bearer token.<br>- `AWS_IAM` - Authorize with your Amazon Web Services IAM credentials. |
| `authorizerConfiguration` | [AuthorizerConfiguration](shapes-4.md#authorizerconfiguration) | body | no |  | The authorizer configuration for the registry. Required if `authorizerType` is `CUSTOM_JWT`. For details, see the `AuthorizerConfiguration` data type. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `approvalConfiguration` | [ApprovalConfiguration](shapes-1.md#approvalconfiguration) | body | no |  | The approval configuration for registry records. Controls whether records require explicit approval before becoming active. See the `ApprovalConfiguration` data type for supported configuration options. |

Response (`CreateRegistryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the created registry. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateRegistryRecord`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Creates a new registry record within the specified registry. A registry record represents an individual AI resource's metadata in the registry. This could be an MCP server (and associated tools), A2A agent, agent skill, or a custom resource with a custom schema.<br>The record is processed asynchronously and returns HTTP 202 Accepted.
- HTTP: `POST /registries/{registryId}/records` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_registry_record` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateRegistryRecord`, `bedrock-agentcore:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry where the record will be created. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `name` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. |
| `description` | string | body | no | length 1..4096; sensitive | A description of the registry record. |
| `descriptorType` | [DescriptorType](shapes-1.md#descriptortype) | body | yes |  | The descriptor type of the registry record.<br>- `MCP` - Model Context Protocol descriptor for MCP-compatible servers and tools.<br>- `A2A` - Agent-to-Agent protocol descriptor.<br>- `CUSTOM` - Custom descriptor type for resources such as APIs, Lambda functions, or servers not conforming to a standard protocol.<br>- `AGENT_SKILLS` - Agent skills descriptor for defining agent skill definitions. |
| `descriptors` | [Descriptors](shapes-4.md#descriptors) | body | no |  | The descriptor-type-specific configuration containing the resource schema and metadata. The structure of this field depends on the `descriptorType` you specify. |
| `recordVersion` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version of the registry record. Use this to track different versions of the record's content. |
| `synchronizationType` | [SynchronizationType](shapes-4.md#synchronizationtype) | body | no |  | The type of synchronization to use for keeping the record metadata up to date from an external source. Possible values include `FROM_URL` and `NONE`. |
| `synchronizationConfiguration` | [SynchronizationConfiguration](shapes-4.md#synchronizationconfiguration) | body | no |  | The configuration for synchronizing registry record metadata from an external source, such as a URL-based MCP server. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`CreateRegistryRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the created registry record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | body |  | The status of the registry record. Set to `CREATING` while the asynchronous workflow is in progress. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `CreateWorkloadIdentity`

- Creates a new workload identity.
- HTTP: `POST /identities/CreateWorkloadIdentity` (success 201)
- CLI: `aws bedrock-agentcore-control create-workload-identity`
- boto3: `create_workload_identity` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:CreateWorkloadIdentity`, `bedrock-agentcore:TagResource`
- Idempotent

Request (`CreateWorkloadIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity. The name must be unique within your account. |
| `allowedResourceOauth2ReturnUrls` | list<string> | body | no |  | The list of allowed OAuth2 return URLs for resources associated with this workload identity. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to assign to the workload identity. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment. |

Response (`CreateWorkloadIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity. |
| `workloadIdentityArn` | string | body | length 1..1024 | The Amazon Resource Name (ARN) of the workload identity. |
| `allowedResourceOauth2ReturnUrls` | list<string> | body |  | The list of allowed OAuth2 return URLs for resources associated with this workload identity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteAgentRuntime`

- Deletes an Amazon Bedrock AgentCore Runtime, or a single version of an AgentCore Runtime when you provide the version qualifier.
- HTTP: `DELETE /runtimes/{agentRuntimeId}/` (success 202)
- CLI: `aws bedrock-agentcore-control delete-agent-runtime`
- boto3: `delete_agent_runtime` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteAgentRuntime`, `bedrock-agentcore:DeleteAgentRuntimeEndpoint`, `bedrock-agentcore:DeleteWorkloadIdentity`
- Idempotent

Request (`DeleteAgentRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime to delete. |
| `agentRuntimeVersion` | string | query `version` | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the AgentCore Runtime to delete. When you provide this value, only that version is deleted. When you omit it, the entire AgentCore Runtime and all of its versions are deleted. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error. |

Response (`DeleteAgentRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AgentRuntimeStatus](shapes-1.md#agentruntimestatus) | body |  | The current status of the AgentCore Runtime deletion. |
| `agentRuntimeId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime. |
| `agentRuntimeVersion` | string | body | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the AgentCore Runtime that was deleted. This value is present only when you delete a single version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception)

### `DeleteAgentRuntimeEndpoint`

- Deletes an AgentCore Runtime endpoint.
- HTTP: `DELETE /runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/` (success 202)
- CLI: `aws bedrock-agentcore-control delete-agent-runtime-endpoint`
- boto3: `delete_agent_runtime_endpoint` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteAgentRuntimeEndpoint`
- Idempotent

Request (`DeleteAgentRuntimeEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime associated with the endpoint. |
| `endpointName` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the AgentCore Runtime endpoint to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteAgentRuntimeEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AgentRuntimeEndpointStatus](shapes-1.md#agentruntimeendpointstatus) | body |  | The current status of the AgentCore Runtime endpoint deletion. |
| `agentRuntimeId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime. |
| `endpointName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the AgentCore Runtime endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception)

### `DeleteApiKeyCredentialProvider`

- Deletes an API key credential provider.
- HTTP: `POST /identities/DeleteApiKeyCredentialProvider` (success 204)
- CLI: `aws bedrock-agentcore-control delete-api-key-credential-provider`
- boto3: `delete_api_key_credential_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteApiKeyCredentialProvider`
- Idempotent

Request (`DeleteApiKeyCredentialProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the API key credential provider to delete. |

Response (`DeleteApiKeyCredentialProviderResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteBrowser`

- Deletes a custom browser.
- HTTP: `DELETE /browsers/{browserId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-browser`
- boto3: `delete_browser` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteBrowser`
- Idempotent

Request (`DeleteBrowserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `browserId` | string | uri | yes | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the browser to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteBrowserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserId` | string | body | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the deleted browser. |
| `status` | [BrowserStatus](shapes-1.md#browserstatus) | body |  | The current status of the browser deletion. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the browser was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteBrowserProfile`

- Deletes a browser profile.
- HTTP: `DELETE /browser-profiles/{profileId}` (success 200)
- CLI: `aws bedrock-agentcore-control delete-browser-profile`
- boto3: `delete_browser_profile` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteBrowserProfile`
- Idempotent

Request (`DeleteBrowserProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the browser profile to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteBrowserProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the deleted browser profile. |
| `profileArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:browser-profile/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the deleted browser profile. |
| `status` | [BrowserProfileStatus](shapes-1.md#browserprofilestatus) | body |  | The current status of the browser profile deletion. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the browser profile was last updated. |
| `lastSavedAt` | timestamp | body |  | The timestamp when browser session data was last saved to this profile before deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteCapacityProvider`

- Deletes a capacity provider. Before you delete a capacity provider, disassociate all agent runtimes and runtime versions that reference it. If any references remain, the operation fails.
- HTTP: `DELETE /capacity-providers/{capacityProviderId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-capacity-provider`
- boto3: `delete_capacity_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteCapacityProvider`
- Idempotent

Request (`DeleteCapacityProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capacityProviderId` | string | uri | yes | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`DeleteCapacityProviderOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderId` | string | body | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the deleted capacity provider. |
| `status` | [CapacityProviderStatus](shapes-1.md#capacityproviderstatus) | body |  | The current status of the capacity provider. For possible values, see `CapacityProviderStatus`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteCodeInterpreter`

- Deletes a custom code interpreter.
- HTTP: `DELETE /code-interpreters/{codeInterpreterId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-code-interpreter`
- boto3: `delete_code_interpreter` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteCodeInterpreter`
- Idempotent

Request (`DeleteCodeInterpreterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeInterpreterId` | string | uri | yes | pattern `^(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the code interpreter to delete. |
| `clientToken` | string | query `clientToken` | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteCodeInterpreterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterId` | string | body | pattern `^(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the deleted code interpreter. |
| `status` | [CodeInterpreterStatus](shapes-1.md#codeinterpreterstatus) | body |  | The current status of the code interpreter deletion. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the code interpreter was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteConfigurationBundle`

- Deletes a configuration bundle and all of its versions.
- HTTP: `DELETE /configuration-bundles/{bundleId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-configuration-bundle`
- boto3: `delete_configuration_bundle` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteConfigurationBundle`
- Idempotent

Request (`DeleteConfigurationBundleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bundleId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle to delete. |

Response (`DeleteConfigurationBundleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the deleted configuration bundle. |
| `bundleId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the deleted configuration bundle. |
| `status` | [ConfigurationBundleStatus](shapes-1.md#configurationbundlestatus) | body |  | The status of the configuration bundle deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteConsentPortal`

- Deletes a consent portal.
- HTTP: `POST /identities/DeleteConsentPortal` (success 204)
- CLI: `aws bedrock-agentcore-control delete-consent-portal`
- boto3: `delete_consent_portal` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteConsentPortal`
- Idempotent

Request (`DeleteConsentPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `consentPortalIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The identifier of the consent portal. You can specify either the consent portal ID or its Amazon Resource Name (ARN). |

Response (`DeleteConsentPortalResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteDataset`

- Deletes a dataset version or an entire dataset asynchronously. If `datasetVersion` is absent, deletes all versions and the dataset record itself. If provided, deletes only that specific version.
- HTTP: `DELETE /datasets/{datasetId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-dataset`
- boto3: `delete_dataset` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteDataset`
- Idempotent

Request (`DeleteDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset to delete. |
| `datasetVersion` | string | query `datasetVersion` | no | pattern `^(DRAFT\|[0-9]+)$` | Optional version to delete. If absent, deletes the entire dataset. If provided, deletes only that specific version. |

Response (`DeleteDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | body |  | The current status of the dataset after the delete request. |
| `datasetVersion` | string | body | pattern `^(DRAFT\|[0-9]+)$` | The version that was deleted. |
| `updatedAt` | timestamp | body |  | The timestamp when the delete was initiated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteDatasetExamples`

- Deletes specific examples by ID from DRAFT. All example IDs are validated before any deletes occur. If any ID does not exist in DRAFT, the entire batch is rejected (all-or-nothing semantics).
- HTTP: `POST /datasets/{datasetId}/examples/delete` (success 202)
- CLI: `aws bedrock-agentcore-control delete-dataset-examples`
- boto3: `delete_dataset_examples` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteDatasetExamples`

Request (`DeleteDatasetExamplesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `exampleIds` | list<string> | body | yes | length 1..1000 | The IDs of the examples to delete. |

Response (`DeleteDatasetExamplesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | body |  | The current status of the dataset. |
| `deletedCount` | long | body |  | The number of examples deleted. |
| `updatedAt` | timestamp | body |  | The timestamp when the examples were deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteEvaluator`

- Deletes a custom evaluator. Builtin evaluators cannot be deleted. The evaluator must not be referenced by any active online evaluation configurations.
- HTTP: `DELETE /evaluators/{evaluatorId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-evaluator`
- boto3: `delete_evaluator` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteEvaluator`
- Idempotent

Request (`DeleteEvaluatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `evaluatorId` | string | uri | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator to delete. |

Response (`DeleteEvaluatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:evaluator\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$\|^arn:aws[a-zA-Z-]*:bedrock-agentcore:::evaluator/(Builtin\|ThirdParty)\.[a-zA-Z0-9._-]+$` | The Amazon Resource Name (ARN) of the deleted evaluator. |
| `evaluatorId` | string | body | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the deleted evaluator. |
| `status` | [EvaluatorStatus](shapes-1.md#evaluatorstatus) | body |  | The status of the evaluator deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteGateway`

- Deletes a gateway.
- HTTP: `DELETE /gateways/{gatewayIdentifier}/` (success 202)
- CLI: `aws bedrock-agentcore-control delete-gateway`
- boto3: `delete_gateway` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteGateway`
- Idempotent

Request (`DeleteGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway to delete. |

Response (`DeleteGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayId` | string | body | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the deleted gateway. |
| `status` | [GatewayStatus](shapes-1.md#gatewaystatus) | body |  | The current status of the gateway deletion. |
| `statusReasons` | list<string> | body | length ..100 | The reasons for the current status of the gateway deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteGatewayRateLimit`

- Deletes a gateway rate limit.
- HTTP: `DELETE /gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}` (success 200)
- CLI: `aws bedrock-agentcore-control delete-gateway-rate-limit`
- boto3: `delete_gateway_rate_limit` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteGatewayRateLimit`
- Idempotent

Request (`DeleteGatewayRateLimitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `rateLimitId` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the rate limit to delete. |

Response (`DeleteGatewayRateLimitResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rateLimitId` | string | body | length 2..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_\.]{0,62}[a-zA-Z0-9]$` | The unique identifier of the deleted rate limit. |
| `status` | [GatewayRateLimitStatus](shapes-1.md#gatewayratelimitstatus) | body |  | The current status of the rate limit deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `DeleteGatewayRule`

- Deletes a gateway rule.
- HTTP: `DELETE /gateways/{gatewayIdentifier}/rules/{ruleId}` (success 202)
- CLI: `aws bedrock-agentcore-control delete-gateway-rule`
- boto3: `delete_gateway_rule` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:DeleteGatewayRule`
- Idempotent

Request (`DeleteGatewayRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway containing the rule. |
| `ruleId` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the rule to delete. |

Response (`DeleteGatewayRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the deleted rule. |
| `status` | [GatewayRuleStatus](shapes-1.md#gatewayrulestatus) | body |  | The status of the rule deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `CreateRegistry` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `CreateRegistryRecord` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agentcore-control/2023-06-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Adapted from the official docs: the model lists the valid provider IDs of `CreatePolicyEngineRequest.policyInformationProviderConfiguration` as a definition list (term: provider ID, description: display name); flattened into a table cell, the IDs and the display names cannot be told apart, so each pair is shown as `ID: display name`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
