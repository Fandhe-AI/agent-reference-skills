---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control data types (bedrock-agentcore-control) (part 1/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json#L5474-L5484 (shape `ContentType`, lines 5474-5484 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcorecontrol#ContentType": {
      "type": "enum",
      "members": {
        "MEMORY_RECORDS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "MEMORY_RECORDS"
          }
        }
      }
    },
```

## Options / Props

### A2aDescriptor

- Kind: structure
- The Agent-to-Agent (A2A) protocol descriptor for a registry record. Contains the agent card definition as defined by the A2A protocol specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCard` | [AgentCardDefinition](shapes-1.md#agentcarddefinition) | no |  | The agent card definition for the A2A agent, as defined by the A2A protocol specification. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when a request is denied per access permissions

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ActorTokenContentType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `M2M` |  |
| `AWS_IAM_ID_TOKEN_JWT` |  |

### AgentCardDefinition

- Kind: structure
- The agent card definition for an A2A descriptor. Contains the schema version and inline content for the agent card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaVersion` | string | no | length 1..255 | The schema version of the agent card based on the A2A protocol specification. |
| `inlineContent` | string | no | length 1..102400 | The JSON content containing the A2A agent card definition, conforming to the A2A protocol specification. |

### AgentInsightStoreEnablementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AgentInsightStoreEncryptionConfiguration

- Kind: structure
- Contains the encryption mode and key configuration used to encrypt new Agent Insights in an Agent Insight Store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [AgentInsightStoreEncryptionMode](shapes-1.md#agentinsightstoreencryptionmode) | yes |  | Specifies the encryption mode used to protect new Agent Insights. |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Specifies the Amazon Resource Name (ARN) of the customer managed Amazon Web Services KMS key that you use to encrypt new Agent Insights. This field is required when `mode` is `CUSTOMER_MANAGED_KMS` and cannot be specified when `mode` is `AWS_OWNED_KMS_KEY`. |

### AgentInsightStoreEncryptionMode

- Kind: enum
- Specifies the encryption mode used to protect new Agent Insights. Valid values:<br>AWS_OWNED_KMS_KEY<br>Uses an Amazon Web Services owned key.<br>CUSTOMER_MANAGED_KMS<br>Uses a customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key.

| Value | Description |
|---|---|
| `AWS_OWNED_KMS_KEY` |  |
| `CUSTOMER_MANAGED_KMS` |  |

### AgentInsightStoreStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UPDATING` | The Store is applying a requested change asynchronously. After an encryption update, its existing Insights are being re-encrypted under its key, and they stay readable. |
| `INACTIVE` | The Store is retained but accepts no eligible output, and Insight cleanup is complete. |
| `ERROR` | The Store requires customer intervention, and `failureReason` says what failed. After a failed encryption update, another encryption update retries it and a disable is also accepted; after a failed disable, a disable retries it. |

### AgentInsightStoreSummary

- Kind: structure
- Contains summary information about an Agent Insight Store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentInsightStoreArn` | string | yes | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:agent-insight-store\/[a-z0-9-]{1,64}$` | The Amazon Resource Name (ARN) of the Agent Insight Store. |
| `agentInsightStoreId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The unique identifier of the Agent Insight Store. |
| `status` | [AgentInsightStoreStatus](shapes-1.md#agentinsightstorestatus) | yes |  | The current lifecycle status of the Agent Insight Store. Valid values:<br>ACTIVE<br>The store is available.<br>UPDATING<br>The service is applying a requested change.<br>INACTIVE<br>The store does not accept new Agent Insights.<br>ERROR<br>The store requires intervention. |
| `enablementStatus` | [AgentInsightStoreEnablementStatus](shapes-1.md#agentinsightstoreenablementstatus) | yes |  | Specifies whether the Agent Insight Store accepts new Agent Insights. The default value is enabled. |
| `encryptionConfiguration` | [AgentInsightStoreEncryptionConfiguration](shapes-1.md#agentinsightstoreencryptionconfiguration) | yes |  | Specifies the encryption mode and key configuration that encrypts new Agent Insights and protects the data at rest. |
| `createdAt` | timestamp | yes |  | The date and time when the Agent Insight Store was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the Agent Insight Store was last updated. |

### AgentManagedRuntimeType

- Kind: enum

| Value | Description |
|---|---|
| `PYTHON_3_10` |  |
| `PYTHON_3_11` |  |
| `PYTHON_3_12` |  |
| `PYTHON_3_13` |  |
| `PYTHON_3_14` |  |
| `NODE_22` |  |

### AgentRuntime

- Kind: structure
- Contains information about an agent runtime. An agent runtime is the execution environment for a Amazon Bedrock AgentCore Agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the agent runtime. |
| `agentRuntimeId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the agent runtime. |
| `agentRuntimeVersion` | string | yes | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the agent runtime. |
| `agentRuntimeName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the agent runtime. |
| `description` | string | yes | length 1..4096; sensitive | The description of the agent runtime. |
| `lastUpdatedAt` | timestamp | yes |  | The timestamp when the agent runtime was last updated. |
| `status` | [AgentRuntimeStatus](shapes-1.md#agentruntimestatus) | yes |  | The current status of the agent runtime. |

### AgentRuntimeArchitecture

- Kind: enum
- The CPU architecture the AgentCore Runtime runs on. Immutable after creation. The X86_64 architecture is supported only with Runtime platform version V2.

| Value | Description |
|---|---|
| `ARM64` |  |
| `X86_64` |  |

### AgentRuntimeEndpoint

- Kind: structure
- Contains information about an agent runtime endpoint. An endpoint provides a way to connect to and interact with an agent runtime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`; sensitive | The name of the agent runtime endpoint. |
| `liveVersion` | string | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The live version of the agent runtime endpoint. This is the version that is currently serving requests. |
| `targetVersion` | string | no | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The target version of the agent runtime endpoint. This is the version that the endpoint is being updated to. |
| `agentRuntimeEndpointArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}/runtime-endpoint/[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The Amazon Resource Name (ARN) of the agent runtime endpoint. |
| `agentRuntimeArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the agent runtime associated with the endpoint. |
| `status` | [AgentRuntimeEndpointStatus](shapes-1.md#agentruntimeendpointstatus) | yes |  | The current status of the agent runtime endpoint. |
| `id` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the agent runtime endpoint. |
| `description` | string | no | length 1..256 | The description of the agent runtime endpoint. |
| `createdAt` | timestamp | yes |  | The timestamp when the agent runtime endpoint was created. |
| `lastUpdatedAt` | timestamp | yes |  | The timestamp when the agent runtime endpoint was last updated. |

### AgentRuntimeEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### AgentRuntimeStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### AgentRuntimeVersionSummary

- Kind: structure
- Summary information about an agent runtime version associated with a capacity provider. This is returned by `ListAgentRuntimeVersionsByCapacityProvider`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimeArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the agent runtime. |
| `agentRuntimeVersion` | string | yes | length 1..5; pattern `^([1-9][0-9]{0,4})$` | The version of the agent runtime. |
| `status` | [AgentRuntimeStatus](shapes-1.md#agentruntimestatus) | yes |  | The current status of the agent runtime version. |

### AmazonPayEnvironmentType

- Kind: enum
- Amazon Pay API environment. LIVE for production (pay-api.amazon.com) and SANDBOX for test (pay-api.amazon.com/sandbox). The mode is not encoded in the delegated token, so the merchant declares it.

| Value | Description |
|---|---|
| `LIVE` | Production (pay-api.amazon.com). |
| `SANDBOX` | Test (pay-api.amazon.com/sandbox). |

### AmazonPayRegionType

- Kind: enum
- Amazon Pay region. Picks the API host and the x-amz-pay-region value.

| Value | Description |
|---|---|
| `NA` | North America (pay-api.amazon.com). |
| `EU` | Europe (pay-api.amazon.eu). |

### ApiKeyCredentialLocation

- Kind: enum

| Value | Description |
|---|---|
| `HEADER` |  |
| `QUERY_PARAMETER` |  |

### ApiKeyCredentialProviderItem

- Kind: structure
- Contains information about an API key credential provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the API key credential provider. |
| `credentialProviderArn` | string | yes | pattern `^arn:(aws\|aws-us-gov):acps:[A-Za-z0-9-]{1,64}:[0-9]{12}:token-vault/[a-zA-Z0-9-.]+/apikeycredentialprovider/[a-zA-Z0-9-.]+$` | The Amazon Resource Name (ARN) of the API key credential provider. |
| `createdTime` | timestamp | yes |  | The timestamp when the API key credential provider was created. |
| `lastUpdatedTime` | timestamp | yes |  | The timestamp when the API key credential provider was last updated. |

### ApprovalConfiguration

- Kind: structure
- Configuration for the registry record approval workflow. Controls whether records added to the registry require explicit approval before becoming active.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoApproval` | boolean | no | model default `false` | Whether registry records are auto-approved. When set to `true`, records are automatically approved upon creation. When set to `false` (the default), records require explicit approval for security purposes. |

### AuthorizerType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM_JWT` |  |
| `AWS_IAM` |  |
| `NONE` |  |
| `AUTHENTICATE_ONLY` |  |

### AuthorizingClaimMatchValueType

- Kind: structure
- Defines the value or values to match for and the relationship of the match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `claimMatchValue` | [ClaimMatchValueType](shapes-1.md#claimmatchvaluetype) | yes |  | The value or values to match for. |
| `claimMatchOperator` | [ClaimMatchOperatorType](shapes-1.md#claimmatchoperatortype) | yes |  | Defines the relationship between the claim field value and the value or values you're matching for. |

### AwsBillingConnectorConfiguration

- Kind: structure
- The configuration for an Amazon Web Services Billing payment connector. Payments made through an Amazon Web Services Billing payment connector are charged to the Amazon Web Services account that owns the payment manager, and appear on that account's Amazon Web Services bill as Amazon Web Services Marketplace charges.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamRoleArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Marketplace service-linked role in the account that owns the payment manager. The service sets this value when it creates the connector. |

### BrowserEnterprisePolicyType

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `RECOMMENDED` |  |

### BrowserNetworkMode

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `VPC` |  |

### BrowserProfileStatus

- Kind: enum
- The status of a browser profile.

| Value | Description |
|---|---|
| `READY` |  |
| `DELETING` |  |
| `DELETED` |  |
| `SAVING` |  |

### BrowserProfileSummary

- Kind: structure
- Contains summary information about a browser profile. A browser profile stores persistent browser data that can be reused across browser sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the browser profile. |
| `profileArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:browser-profile/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the browser profile. |
| `name` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the browser profile. |
| `description` | string | no | length 1..4096; sensitive | The description of the browser profile. |
| `status` | [BrowserProfileStatus](shapes-1.md#browserprofilestatus) | yes |  | The current status of the browser profile. Possible values include READY, SAVING, DELETING, and DELETED. |
| `createdAt` | timestamp | yes |  | The timestamp when the browser profile was created. |
| `lastUpdatedAt` | timestamp | yes |  | The timestamp when the browser profile was last updated. |
| `lastSavedAt` | timestamp | no |  | The timestamp when browser session data was last saved to this profile. |
| `lastSavedBrowserSessionId` | string | no | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the browser session from which data was last saved to this profile. |
| `lastSavedBrowserId` | string | no | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The identifier of the browser from which data was last saved to this profile. |

### BrowserSigningConfigInput

- Kind: structure
- Configuration for enabling browser signing capabilities that allow agents to cryptographically identify themselves to websites using HTTP message signatures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether browser signing is enabled. When enabled, the browser will cryptographically sign HTTP requests to identify itself as an AI agent to bot control vendors. |

### BrowserSigningConfigOutput

- Kind: structure
- The current browser signing configuration that shows whether cryptographic agent identification is enabled for web bot authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Indicates whether browser signing is currently enabled for cryptographic agent identification using HTTP message signatures. |

### BrowserStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `DELETED` |  |

### BrowserSummary

- Kind: structure
- Contains summary information about a browser. A browser enables Amazon Bedrock AgentCore Agent to interact with web content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `browserId` | string | yes | pattern `^(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the browser. |
| `browserArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):browser(-custom)?/(aws\.browser\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the browser. |
| `name` | string | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the browser. |
| `description` | string | no | length 1..4096; sensitive | The description of the browser. |
| `status` | [BrowserStatus](shapes-1.md#browserstatus) | yes |  | The current status of the browser. |
| `createdAt` | timestamp | yes |  | The timestamp when the browser was created. |
| `lastUpdatedAt` | timestamp | no |  | The timestamp when the browser was last updated. |

### CapacityProviderStatus

- Kind: enum
- The status of a capacity provider. Possible values:<br>- `CREATING` – The service is creating the capacity provider and validating its configuration.<br>- `CREATE_FAILED` – The service could not create the capacity provider. For details, see `statusCode` and `statusReason`.<br>- `UPDATING` – The service is updating the capacity provider.<br>- `UPDATE_FAILED` – The service could not update the capacity provider. For details, see `statusCode` and `statusReason`.<br>- `READY` – The capacity provider is available for use.<br>- `DELETING` – The service is deleting the capacity provider.<br>- `DELETE_FAILED` – The service could not delete the capacity provider. You can retry the deletion.

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### CapacityProviderStatusCode

- Kind: enum
- A reason code for a capacity provider that is not in the `READY` state. Possible values:<br>- `VALIDATION_ERROR` – A configuration error prevented the operation. For example, missing permissions, invalid parameters, or a naming conflict.<br>- `QUOTA_EXCEEDED` – An Amazon EC2 resource quota was exceeded. Request a limit increase or remove unused resources.<br>- `THROTTLED` – The request was throttled. Retry after a short delay.<br>- `INTERNAL_SERVER_EXCEPTION` – An internal error occurred.

| Value | Description |
|---|---|
| `VALIDATION_ERROR` |  |
| `QUOTA_EXCEEDED` |  |
| `THROTTLED` |  |
| `INTERNAL_SERVER_EXCEPTION` |  |

### CapacityProviderSummary

- Kind: structure
- A summary of a capacity provider, as returned by `ListCapacityProviders`. Each summary includes the capacity provider identifier, Amazon Resource Name (ARN), name, status, and last-updated timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderId` | string | yes | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider. |
| `capacityProviderArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:capacity-provider/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the capacity provider. |
| `name` | string | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the capacity provider. |
| `status` | [CapacityProviderStatus](shapes-1.md#capacityproviderstatus) | yes |  | The current status of the capacity provider. For possible values, see `CapacityProviderStatus`. |
| `lastUpdatedAt` | timestamp | yes |  | The timestamp when the capacity provider was last updated. |

### CapacityProviderVolumeConfiguration

- Kind: structure
- Configuration for a capacity provider volume mounted into the AgentCore Runtime. This references a persistent volume by its logical name, as defined in the capacity provider's list of volumes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `volumeName` | string | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The logical name of the capacity provider volume to mount. This name must match a volume that is defined in the capacity provider's list of volumes. |
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The mount path for the capacity provider volume inside the AgentCore Runtime. The path must be under `/mnt` with exactly one subdirectory level (for example, `/mnt/data`). |

### CapacityReservationPreference

- Kind: enum

| Value | Description |
|---|---|
| `capacity-reservations-only` |  |
| `open` |  |
| `none` |  |

### CapacityReservationSpecification

- Kind: structure
- The Capacity Reservation targeting option for the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityReservationPreference` | [CapacityReservationPreference](shapes-1.md#capacityreservationpreference) | no |  | The Capacity Reservation preference for the instances. |
| `capacityReservationTarget` | [CapacityReservationTarget](shapes-1.md#capacityreservationtarget) | no |  | The target Capacity Reservation or Capacity Reservation group for the instances. |

### CapacityReservationTarget

- Kind: structure
- Information about the target Capacity Reservation or Capacity Reservation group for the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityReservationId` | string | no | length 1..255; pattern `^cr-[0-9a-z]+$` | The ID of the Capacity Reservation in which to run the instances. |
| `capacityReservationResourceGroupArn` | string | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:resource-groups:[a-z0-9-]+:[0-9]{12}:group/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the Capacity Reservation resource group in which to run the instances. |

### CategoricalScaleDefinition

- Kind: structure
- The definition of a categorical rating scale option that provides a named category with its description for evaluation scoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `definition` | string | yes |  | The description that explains what this categorical rating represents and when it should be used. |
| `label` | string | yes | length 1..100 | The label or name of this categorical rating option. |

### CedarPolicy

- Kind: structure
- Represents a Cedar policy statement within the AgentCore Policy system. Cedar is a policy language designed for authorization that provides human-readable, analyzable, and high-performance policy evaluation for controlling agent behavior and access decisions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statement` | string | yes | length 35..10000 | The Cedar policy statement that defines the authorization logic. This statement follows Cedar syntax and specifies principals, actions, resources, and conditions that determine when access should be allowed or denied. |

### CircuitBreakerConfiguration

- Kind: structure
- Specifies whether the circuit breaker monitors failures for the targets in a fallback chain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [CircuitBreakerMode](shapes-1.md#circuitbreakermode) | no | model default `"ENABLED"` | Specifies whether you want the circuit breaker turned on. To turn it off, set this value to `DISABLED`. The default is `ENABLED`. |

### CircuitBreakerMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ClaimMatchOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `CONTAINS` |  |
| `CONTAINS_ANY` |  |

### ClaimMatchValueType

- Kind: union
- The value or values to match for.<br>- Include a `matchValueString` with the `EQUALS` operator to specify a string that matches the claim field value.<br>- Include a `matchValueArray` to specify an array of string values. You can use the following operators:<br>- Use `CONTAINS` to yield a match if the claim field value is in the array.<br>- Use `CONTAINS_ANY` to yield a match if the claim field value contains any of the strings in the array.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchValueString` | string | no | length 1..255; pattern `^[A-Za-z0-9_.-]+$` | The string value to match for. |
| `matchValueStringList` | list<string> | no | length 1.. | An array of strings to check for a match. |

### ClientAuthenticationMethodType

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_SECRET_BASIC` |  |
| `CLIENT_SECRET_POST` |  |
| `AWS_IAM_ID_TOKEN_JWT` |  |
| `PRIVATE_KEY_JWT` |  |

### CloudWatchLogsInputConfig

- Kind: structure
- The configuration for reading agent traces from CloudWatch logs as input for online evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupNames` | list<string> | no | length ..10; model default `[]` | The list of CloudWatch log group names to monitor for agent traces. |
| `logGroupNamePrefixes` | list<string> | no | length 1..5 | The list of CloudWatch log group name prefixes to monitor for agent traces. Specify this instead of `logGroupNames` to match log groups by prefix. Specify either `logGroupNames` or `logGroupNamePrefixes`, not both. One of the two is required. |
| `serviceNames` | list<string> | yes | length 1..1 | The list of service names to filter traces within the specified log groups. Used to identify relevant agent sessions. |

### ClusteringConfig

- Kind: structure
- Configuration for periodic batch evaluation clustering, specifying how often clustering jobs run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `frequencies` | list<[ClusteringFrequency](shapes-1.md#clusteringfrequency)> | yes | length 0..3 | The list of frequencies at which clustering batch evaluations are triggered. |

### ClusteringFrequency

- Kind: enum

| Value | Description |
|---|---|
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |

### CodeInterpreterNetworkMode

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `SANDBOX` |  |
| `VPC` |  |

### CodeInterpreterStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `READY` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `DELETED` |  |

### CodeInterpreterSummary

- Kind: structure
- Contains summary information about a code interpreter. A code interpreter enables Amazon Bedrock AgentCore Agent to execute code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterId` | string | yes | pattern `^(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The unique identifier of the code interpreter. |
| `codeInterpreterArn` | string | yes | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:(aws\|[0-9]{12}):code-interpreter(-custom)?/(aws\.codeinterpreter\.v1\|[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the code interpreter. |
| `name` | string | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the code interpreter. |
| `description` | string | no | length 1..4096; sensitive | The description of the code interpreter. |
| `status` | [CodeInterpreterStatus](shapes-1.md#codeinterpreterstatus) | yes |  | The current status of the code interpreter. |
| `createdAt` | timestamp | yes |  | The timestamp when the code interpreter was created. |
| `lastUpdatedAt` | timestamp | no |  | The timestamp when the code interpreter was last updated. |

### CoinbaseCdpRotationTargets

- Kind: structure
- Specifies the service-managed Coinbase CDP secrets to rotate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secrets` | list<[CoinbaseCdpSecret](shapes-1.md#coinbasecdpsecret)> | yes | length 1.. | The secrets to rotate. Specify at least one value. Each secret that you specify is rotated independently.<br>- `API_KEY` - The API key that the payment connector uses to call Coinbase CDP. Rotate it as routine maintenance, or if you suspect that it is compromised.<br>- `WALLET_SECRET` - The wallet secret that signs transactions. Rotate it only if it is lost or compromised. Coinbase CDP allows one wallet secret per project, so it is replaced in place and signing can be briefly interrupted. |

### CoinbaseCdpSecret

- Kind: enum

| Value | Description |
|---|---|
| `API_KEY` |  |
| `WALLET_SECRET` |  |

### ComponentConfiguration

- Kind: structure
- The configuration for a component within a configuration bundle. The component type is inferred from the component identifier ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | document | yes |  | The configuration values as a flexible JSON document. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- Exception thrown when a resource is modified concurrently by multiple requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ConfigurationBundleReference

- Kind: structure
- A reference to a specific version of a configuration bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `bundleVersion` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The version of the configuration bundle. |

### ConfigurationBundleStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### ConfigurationBundleSummary

- Kind: structure
- Summary information about a configuration bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:configuration-bundle/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the configuration bundle. |
| `bundleId` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle. |
| `bundleName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}$` | The name of the configuration bundle. |
| `description` | string | no | length 1..500; pattern `^.+$`; sensitive | The description of the configuration bundle. |
| `createdAt` | timestamp | no |  | The timestamp when the configuration bundle was created. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This exception is thrown when there is a conflict performing an operation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ConnectorConfiguration

- Kind: structure
- Configuration for a single tool within a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..64; pattern `^[a-zA-Z][a-zA-Z0-9_-]*$` | The tool or operation name (for example, `retrieve` or `webSearch`). |
| `description` | string | no | length ..2000 | An agent-facing description override for this tool. |
| `parameterValues` | document | no |  | Parameters to set as fixed or default values when provisioning this tool. |
| `parameterOverrides` | list<[ConnectorParameterOverride](shapes-1.md#connectorparameteroverride)> | no |  | Parameters to expose to the agent at runtime, with optional description overrides. |

### ConnectorParameterOverride

- Kind: structure
- Specifies a parameter override for a connector tool, allowing you to control parameter visibility and descriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | A JSON Pointer path identifying the parameter (for example, `/numberOfResults` or `/filter`). |
| `description` | string | no |  | An agent-facing description override for this parameter. |
| `visible` | boolean | no |  | Whether this parameter is visible to the agent. If not specified, uses the service default. |

### ConnectorSource

- Kind: structure
- The source identifying the connector integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorId` | string | yes | length 1..256 | The identifier for the connector integration (for example, `bedrock-knowledge-bases`). |
| `version` | string | no | length 5..32; pattern `^(?:0\|[1-9]\d*)\.(?:0\|[1-9]\d*)\.(?:0\|[1-9]\d*)$` | The version of the connector to use (for example, `1.1.0`). If you don't specify a version, the service uses the latest available version. |

### ConnectorTargetConfiguration

- Kind: structure
- Configuration for a connector integration target. Connectors provide pre-built integrations with Amazon Web Services services and third-party tools.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ConnectorSource](shapes-1.md#connectorsource) | yes |  | The source configuration identifying which connector to use. |
| `enabled` | list<string> | no | length 1..50 | A list of tool names to enable from this connector. If absent, all tools provided by the connector are enabled. |
| `configurations` | list<[ConnectorConfiguration](shapes-1.md#connectorconfiguration)> | no |  | A list of per-tool configurations for the connector. |

### ConsentPortalIdpConfig

- Kind: structure
- The identity provider configuration used to authenticate end users to the consent portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialProviderArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):bedrock-agentcore:[a-z0-9-]{1,32}:[0-9]{12}:token-vault/[a-zA-Z0-9_-]{1,64}/oauth2credentialprovider/[a-zA-Z0-9_-]{1,128}$` | The Amazon Resource Name (ARN) of the OAuth2 credential provider used to authenticate end users to the consent portal. |
| `scopes` | list<string> | yes | length 1.. | The OAuth2 scopes that the consent portal requests when authenticating end users. |
| `audience` | string | no |  | The audience value that the consent portal includes when requesting tokens from the identity provider. |

### ConsentPortalSource

- Kind: structure
- A resource served by the consent portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$\|^arn:aws(-[a-z-]+)?:bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The identifier of the source resource. For an `agentcore-gateway` source, this is the gateway ID or its Amazon Resource Name (ARN). |
| `type` | [ConsentPortalSourceType](shapes-1.md#consentportalsourcetype) | yes |  | The type of the source resource. |

### ConsentPortalSourceType

- Kind: enum
- The type of a consent portal source. Currently, we only support type `agentcore-gateway`.

| Value | Description |
|---|---|
| `agentcore-gateway` |  |

### ConsentPortalStatus

- Kind: enum
- The lifecycle status of a consent portal.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `FAILED` |  |

### ConsentPortalSummary

- Kind: structure
- Summary information about a consent portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sources` | list<[ConsentPortalSource](shapes-1.md#consentportalsource)> | yes | length 1..1 | The resources served by the consent portal. |
| `consentPortalArn` | string | yes | pattern `^arn:aws[^:]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:consent-portal/[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The Amazon Resource Name (ARN) of the consent portal. |
| `consentPortalId` | string | yes | pattern `^[a-zA-Z0-9\-_]{1,50}-[A-Za-z0-9]{10}$` | The unique identifier of the consent portal. |
| `createdAt` | timestamp | yes |  | The timestamp for when the consent portal was created. |
| `description` | string | no | length ..512 | The description of the consent portal. |
| `name` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_-]{1,50}$` | The name of the consent portal. |
| `portalUrl` | string | no | length 1..2000 | The URL used to access the consent portal. |
| `status` | [ConsentPortalStatus](shapes-1.md#consentportalstatus) | yes |  | The current status of the consent portal. |
| `updatedAt` | timestamp | yes |  | The timestamp for when the consent portal was last updated. |

### ContainerConfiguration

- Kind: structure
- Representation of a container configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerUri` | string | yes | length 1..1024; pattern `^(([0-9]{12})\.dkr\.ecr\.([a-z0-9-]+)\.amazonaws\.com(\.cn)?\|public\.ecr\.aws)/((?:[a-z0-9]+(?:[._-][a-z0-9]+)*/)*[a-z0-9]+(?:[._-][a-z0-9]+)*)(?::([^:@]{1,300}))?(?:@(.+))?$` | The ECR URI of the container. |

### Content

- Kind: union
- Represents content input for policy generation operations. This structure encapsulates the natural language descriptions or other content formats that are used as input for AI-powered policy generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rawText` | string | no | length 1..2000 | The raw text content containing natural language descriptions of desired policy behavior. This text is processed by AI to generate corresponding Dogwood policy statements that match the described intent. |

### ContentConfiguration

- Kind: structure
- Defines what content to stream and at what level of detail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ContentType](shapes-1.md#contenttype) | yes |  | Type of content to stream. |
| `level` | [ContentLevel](shapes-1.md#contentlevel) | no | model default `"METADATA_ONLY"` | Level of detail for streamed content. |

### ContentLevel

- Kind: enum

| Value | Description |
|---|---|
| `METADATA_ONLY` |  |
| `FULL_CONTENT` |  |

### ContentType

- Kind: enum

| Value | Description |
|---|---|
| `MEMORY_RECORDS` |  |

### CpuConfiguration

- Kind: structure
- The CPU configuration for an AgentCore Runtime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `architecture` | [AgentRuntimeArchitecture](shapes-1.md#agentruntimearchitecture) | yes |  | The CPU architecture for the AgentCore Runtime. |

### CredentialProviderType

- Kind: enum

| Value | Description |
|---|---|
| `GATEWAY_IAM_ROLE` |  |
| `OAUTH` |  |
| `API_KEY` |  |
| `CALLER_IAM_CREDENTIALS` |  |
| `JWT_PASSTHROUGH` |  |
| `JWT_SVID` |  |

### CredentialProviderVendorType

- Kind: enum

| Value | Description |
|---|---|
| `GoogleOauth2` |  |
| `GithubOauth2` |  |
| `SlackOauth2` |  |
| `SalesforceOauth2` |  |
| `MicrosoftOauth2` |  |
| `CustomOauth2` |  |
| `AtlassianOauth2` |  |
| `LinkedinOauth2` |  |
| `XOauth2` |  |
| `OktaOauth2` |  |
| `OneLoginOauth2` |  |
| `PingOneOauth2` |  |
| `FacebookOauth2` |  |
| `YandexOauth2` |  |
| `RedditOauth2` |  |
| `ZoomOauth2` |  |
| `TwitchOauth2` |  |
| `SpotifyOauth2` |  |
| `DropboxOauth2` |  |
| `NotionOauth2` |  |
| `HubspotOauth2` |  |
| `CyberArkOauth2` |  |
| `FusionAuthOauth2` |  |
| `Auth0Oauth2` |  |
| `CognitoOauth2` |  |

### CredentialRotationConfig

- Kind: union
- Specifies the service-managed credentials to rotate. Provide the member that matches the payment connector's `type`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coinbaseCDP` | [CoinbaseCdpRotationTargets](shapes-1.md#coinbasecdprotationtargets) | no |  | The credentials to rotate for a Coinbase CDP payment connector. |

### CustomDescriptor

- Kind: structure
- A custom descriptor for a registry record. Use this for resources such as APIs, Lambda functions, or servers that do not conform to a standard protocol like MCP or A2A.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inlineContent` | string | no | length 1..102400 | The custom descriptor content as a valid JSON document. You can define any custom schema that describes your resource. |

### DataSourceConfig

- Kind: union
- The configuration that specifies where to read agent traces for online evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogsInputConfig](shapes-1.md#cloudwatchlogsinputconfig) | no |  | The CloudWatch logs configuration for reading agent traces from log groups. |

### DatasetSchemaType

- Kind: enum
- Versioned schema type for dataset examples. Each value identifies both the source format and the version of that format's schema.

| Value | Description |
|---|---|
| `AGENTCORE_EVALUATION_PREDEFINED_V1` | AgentCore predefined evaluation schema, version 1. Dataset with pre-written inputs per conversation turn. |
| `AGENTCORE_EVALUATION_SIMULATED_V1` | AgentCore simulated evaluation schema, version 1. Dataset for synthetic data generation where each example is a scenario used to generate full conversations. |
| `THIRD_PARTY_EVALUATION_V1` | Third-party evaluation schema, version 1. Supports single-turn (string input) and multi-turn (message list input) across third-party evaluation frameworks. |

### DatasetStatus

- Kind: enum
- Dataset lifecycle and operation status.

| Value | Description |
|---|---|
| `CREATING` | CreateDataset async ingestion in progress. All writes are blocked. |
| `UPDATING` | An async example mutation or CreateDatasetVersion is in progress. All writes are blocked. |
| `DELETING` | Full or version-specific delete is in progress. Read operations are still allowed. |
| `ACTIVE` | Dataset is stable. All operations are allowed per operation-specific guards. |
| `CREATE_FAILED` | Initial ingestion failed. DRAFT record exists but contains no examples. |
| `UPDATE_FAILED` | Last example mutation or CreateDatasetVersion failed. DRAFT may be partially modified. |
| `DELETE_FAILED` | Delete failed after retries. Dataset record may be in an inconsistent state. |

### DatasetSummary

- Kind: structure
- Summary information about a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | yes | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `datasetName` | string | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the dataset. |
| `description` | string | no |  | The description of the dataset. |
| `status` | [DatasetStatus](shapes-1.md#datasetstatus) | yes |  | The current status of the dataset. |
| `draftStatus` | [DraftStatus](shapes-1.md#draftstatus) | no |  | Publish synchronization state. Only authoritative when status is ACTIVE. |
| `schemaType` | [DatasetSchemaType](shapes-1.md#datasetschematype) | no |  | The schema type of the dataset. |
| `exampleCount` | long | yes |  | The number of examples in the dataset. |
| `exampleCountByField` | [ExampleCountByField](shapes-1.md#examplecountbyfield) | no |  | The number of examples that have each field, for the DRAFT. Absent when the counts are unknown. |
| `createdAt` | timestamp | yes |  | The timestamp when the dataset was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the dataset was last updated. |

### DatasetVersionSummary

- Kind: structure
- Summary information about a published dataset version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetVersion` | string | yes | pattern `^(DRAFT\|[0-9]+)$` | The version number of this published snapshot. |
| `exampleCount` | long | yes |  | The number of examples in this version. |
| `exampleCountByField` | [ExampleCountByField](shapes-1.md#examplecountbyfield) | no |  | The number of examples that have each field, for this version. Absent when the counts are unknown. |
| `createdAt` | timestamp | yes |  | The timestamp when this version was published. |

### DecryptionFailure

- Kind: structure (error, client, HTTP 400)
- Exception thrown when decryption of a secret fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### DeleteMemoryStrategyInput

- Kind: structure
- Input for deleting a memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memoryStrategyId` | string | yes |  | The unique identifier of the memory strategy to delete. |

### DescriptorType

- Kind: enum

| Value | Description |
|---|---|
| `MCP` |  |
| `A2A` |  |
| `CUSTOM` |  |
| `AGENT_SKILLS` |  |

### DomainOverride

- Kind: structure
- The public domain names for a gateway that clients reach through your own proxy or custom domain. When you configure a domain override, the gateway advertises these domains instead of the inbound Host header in the URLs that it returns for OAuth discovery, such as the protected resource metadata and the `WWW-Authenticate` challenge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultDomain` | string | yes | length 1..253; pattern `^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)(?:\.(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?))+$` | The default public domain name for the gateway. The gateway advertises this domain when a request doesn't select a specific domain. |
| `alternateDomains` | list<string> | no | length 1..10 | Additional public domain names for the gateway, up to 10. Don't repeat the default domain or list a domain more than once. A request can select one of these domains, or the default domain, with the `x-amzn-bedrock-agentcore-gateway-domain` header. The gateway rejects a request that selects a domain that isn't configured. |

### DraftStatus

- Kind: enum
- Publish synchronization state of the DRAFT working copy.

| Value | Description |
|---|---|
| `MODIFIED` | DRAFT has changes not yet reflected in any published version, or no versions have been published yet. |
| `UNMODIFIED` | DRAFT content matches the latest published version exactly. |

### EbsVolumeConfiguration

- Kind: structure
- The configuration for an Amazon EBS-backed persistent volume. The service creates persistent volumes when a session first launches, and the volumes survive instance termination. The volumes persist until you delete the session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The logical name of the volume. Use this name to reference the volume when you mount it into an agent runtime. |
| `sizeGiB` | integer | yes | range 1..65536 | The size of the volume, in GiB. |
| `volumeType` | [EbsVolumeType](shapes-1.md#ebsvolumetype) | no | model default `"gp3"` | The Amazon EBS volume type. If you do not specify a type, the default is `gp3`. |
| `iops` | integer | no | range 100..256000 | The number of IOPS to provision. Valid only for `gp3`, `io1`, and `io2` volumes. |
| `throughput` | integer | no | range 125..2000 | The throughput, in MiB/s. Valid only for `gp3` volumes. |
| `encrypted` | boolean | no |  | Specifies whether to encrypt the volume. If `true`, the service encrypts the volume with the KMS key that you specify in `kmsKeyId`, or the default KMS key for Amazon EBS if you do not specify one. The default is `true`. |
| `kmsKeyId` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the KMS key to use for encryption. |
| `snapshotId` | string | no | length 13..64; pattern `^snap-[a-f0-9]{8,17}$` | An optional Amazon EBS snapshot ID. If provided, the volume is initialized from this snapshot the first time it is created. On subsequent restarts, the existing volume is used and the snapshot is ignored. |

### EbsVolumeType

- Kind: enum
- The type of Amazon EBS volume.

| Value | Description |
|---|---|
| `standard` |  |
| `io1` |  |
| `io2` |  |
| `gp2` |  |
| `sc1` |  |
| `st1` |  |
| `gp3` |  |

### EfsAccessPointConfiguration

- Kind: structure
- Configuration for an Amazon EFS access point filesystem mounted into the AgentCore Runtime. EFS access points provide shared file storage accessible from your AgentCore Runtime sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | yes | length ..128; pattern `^arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}$` | The ARN of the EFS access point to mount into the AgentCore Runtime. |
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The mount path for the EFS access point inside the AgentCore Runtime. The path must be under `/mnt` with exactly one subdirectory level (for example, `/mnt/data`). |

### EfsConfiguration

- Kind: structure
- The configuration for mounting an Amazon Elastic File System (Amazon EFS) access point that you own into a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | yes | length ..128; pattern `^arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}$` | The Amazon Resource Name (ARN) of the Amazon Elastic File System (Amazon EFS) access point to mount. |
| `mountPath` | string | yes | length 6..200; pattern `^/mnt/[a-zA-Z0-9._-]+/?$` | The absolute path within the session at which the access point is mounted, for example `/mnt/efs`. Each mount path must be unique across all file system configurations in the session. |
| `fileSystemArn` | string | yes | length ..256; pattern `^arn:aws[-a-z]*:elasticfilesystem:[a-z0-9-]+:[0-9]{12}:file-system/fs-[0-9a-f]{8,40}$` | The Amazon Resource Name (ARN) of the Amazon Elastic File System (Amazon EFS) file system that owns the access point. |

### EncryptionFailure

- Kind: structure (error, client, HTTP 400)
- Exception thrown when encryption of a secret fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### EndpointIpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |

### EnforcementMode

- Kind: enum
- The enforcement mode for a policy. Run this policy in `LOG_ONLY` mode to collect data on how it affects your application. Once you are satisfied with the data gathered, switch the policy to `ACTIVE`.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `LOG_ONLY` |  |

### EphemeralBlockDeviceMapping

- Kind: structure
- A block device mapping for an instance store (ephemeral) volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no | length 1..255; pattern `^[a-zA-Z0-9/._-]+$` | The device name, for example `/dev/sdh` or `xvdh`. |
| `virtualName` | string | no | length 1..255; pattern `^ephemeral[0-9]+$` | The virtual device name (`ephemeralN`). Instance store volumes are numbered starting from 0. The number of available instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume. |
| `ebs` | [EphemeralEBSVolumeConfiguration](shapes-1.md#ephemeralebsvolumeconfiguration) | no |  |  |

### EphemeralEBSVolumeConfiguration

- Kind: structure
- The shared Amazon EBS performance and encryption properties for a volume. These properties are common across the different volume configurations for a capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `volumeType` | [EbsVolumeType](shapes-1.md#ebsvolumetype) | no | model default `"gp3"` | The Amazon EBS volume type. If you do not specify a type, the default is `gp3`. |
| `iops` | integer | no | range 100..256000 | The number of IOPS to provision. For `gp3`, `io1`, and `io2` volumes, this is the number of IOPS provisioned for the volume. For `gp2` volumes, this sets the baseline IOPS performance. It also controls the rate at which the volume accumulates I/O credits for bursting. Supported values: `gp3`, 3,000–80,000; `io1`, 100–64,000; `io2`, 100–256,000. |
| `throughput` | integer | no | range 125..2000 | The throughput to provision, in MiB/s. Valid only for `gp3` volumes. Valid range: 125–2,000 MiB/s. |
| `encrypted` | boolean | no |  | Specifies whether to encrypt the volume. Encrypted volumes can be attached only to instances that support Amazon EBS encryption. If you create a volume from a snapshot, you cannot specify an encryption value. |
| `kmsKeyId` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for Amazon EBS encryption. |
| `snapshotId` | string | no | length 13..64; pattern `^snap-[a-f0-9]{8,17}$` | The ID of the snapshot. |
| `volumeSize` | integer | no | range 1..65536 | The size of the volume, in GiB. You must specify either a snapshot ID or a volume size. Supported sizes: `gp2`, 1–16,384; `gp3`, 1–65,536; `io1`, 4–16,384; `io2`, 4–65,536. |
| `volumeInitializationRate` | integer | no | range 100..300 | The rate at which the volume is initialized after creation, in MiB/s. Supported only for volumes created from snapshots. Valid range: 100–300 MiB/s. |
| `ebsCardIndex` | integer | no | range 0.. | The index of the Amazon EBS card. Applies to instances with multiple Amazon EBS cards. |

### EpisodicConsolidationOverride

- Kind: structure
- Contains configurations to override the default consolidation step for the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text appended to the prompt for the consolidation step of the episodic memory strategy. |
| `modelId` | string | yes |  | The model ID used for the consolidation step of the episodic memory strategy. |

### EpisodicExtractionOverride

- Kind: structure
- Contains configurations to override the default extraction step for the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text appended to the prompt for the extraction step of the episodic memory strategy. |
| `modelId` | string | yes |  | The model ID used for the extraction step of the episodic memory strategy. |

### EpisodicOverrideConsolidationConfigurationInput

- Kind: structure
- Configurations for overriding the consolidation step of the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for the consolidation step of the episodic memory strategy. |
| `modelId` | string | yes |  | The model ID to use for the consolidation step of the episodic memory strategy. |

### EpisodicOverrideExtractionConfigurationInput

- Kind: structure
- Configurations for overriding the extraction step of the episodic memory strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appendToPrompt` | string | yes | length 1..30000; sensitive | The text to append to the prompt for the extraction step of the episodic memory strategy. |
| `modelId` | string | yes |  | The model ID to use for the extraction step of the episodic memory strategy. |

### EvaluatorLevel

- Kind: enum

| Value | Description |
|---|---|
| `TOOL_CALL` |  |
| `TRACE` |  |
| `SESSION` |  |

### EvaluatorReference

- Kind: union
- The reference to an evaluator used in online evaluation configurations, containing the evaluator identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | no | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator. Can reference builtin evaluators (e.g., Builtin.Helpfulness) or custom evaluators. |

### EvaluatorStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |

### EvaluatorType

- Kind: enum

| Value | Description |
|---|---|
| `Builtin` |  |
| `ThirdParty` |  |
| `Custom` |  |
| `CustomCode` |  |
| `CustomDerived` |  |

### ExampleCountByField

- Kind: structure
- The number of examples that have each field. An example can have more than one of these fields, so the counts can add up to more than `exampleCount`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `turns` | long | yes |  | The number of examples that have `turns`. |
| `input` | long | yes |  | The number of examples that have `input`. |
| `actorProfile` | long | yes |  | The number of examples that have `actor_profile`. |

### ExampleCountByFieldCondition

- Kind: structure
- A condition on the number of examples that have the given fields. The count includes each example that has at least one of the fields in `anyOf`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anyOf` | list<[ExampleField](shapes-1.md#examplefield)> | no | length 1..3 | The fields to count. An example counts if it has at least one of these fields. Required. |
| `min` | long | no | range 0.. | The minimum count, inclusive. |
| `max` | long | no | range 0.. | The maximum count, inclusive. |

### ExampleField

- Kind: enum
- A field that a dataset example can have.

| Value | Description |
|---|---|
| `TURNS` | The example has `turns`. |
| `INPUT` | The example has `input`. |
| `ACTOR_PROFILE` | The example has `actor_profile`. |

### ExampleFieldCondition

- Kind: structure
- A condition on the fields of an example.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anyOf` | list<[ExampleField](shapes-1.md#examplefield)> | no | length 1..3 | Matches examples that have at least one of these fields. Required. |

### ExceptionLevel

- Kind: enum

| Value | Description |
|---|---|
| `DEBUG` |  |

### ExtractionType

- Kind: enum
- The extraction type for a metadata field, determining how the value is obtained during memory processing.

| Value | Description |
|---|---|
| `LLM_INFERRED` |  |
| `STRICTLY_CONSISTENT` |  |

### Fallback

- Kind: structure
- The fallback configuration for a route to an inference target. Defines an ordered list of fallback targets to try when a request to the route's target fails, and the conditions that trigger a fallback. A fallback can occur only before the gateway sends the first byte of the response to the caller. After a streaming response starts, the gateway doesn't fall back.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerOn` | [FallbackTriggers](shapes-1.md#fallbacktriggers) | no |  | The status codes and errors from the route's target that cause the gateway to send the request to the first fallback target. If you omit `triggerOn`, the gateway falls back on `5XX` status codes and on the `CONNECTION_ERROR`, `FIRST_BYTE_TIMEOUT`, and `UNROUTABLE` errors. If you specify `triggerOn`, only the status codes and errors that you list trigger a fallback. |
| `firstByteTimeoutMilliseconds` | integer | no | range 50..900000 | The maximum time, in milliseconds, from sending the request to the route's target until the first byte of the response body arrives. If the time expires, the gateway abandons the request and treats it as a `FIRST_BYTE_TIMEOUT` error. If you don't specify a value, no timeout is enforced. |
| `circuitBreaker` | [CircuitBreakerConfiguration](shapes-1.md#circuitbreakerconfiguration) | no |  | Specifies whether the gateway temporarily stops sending your requests to a failing target. The circuit breaker tracks each combination of target and model separately. With the circuit breaker enabled, the gateway skips one or more targets and models that fail repeatedly, and your requests go to the next target in the chain. The gateway always tries the last remaining target in the chain. The gateway enables the circuit breaker by default. |
| `targetFallback` | list<[FallbackTarget](shapes-1.md#fallbacktarget)> | yes | length 1..2 | The ordered list of fallback targets. The gateway tries each target in order until a response doesn't match that target's triggers, and returns that response to the caller. If every target fails, the gateway returns the last response. You can specify up to two fallback targets. Each combination of target and model, including the route's target, can appear only once. |

### FallbackError

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTION_ERROR` | The gateway could not establish a connection to the destination (connection refused/reset, or connection timeout) — the attempt never reached the provider. Feeds the circuit breaker. |
| `FIRST_BYTE_TIMEOUT` | The destination accepted the connection but did not return the first response byte within firstByteTimeoutMilliseconds; the attempt is abandoned before any byte reaches the client. Feeds the circuit breaker. |
| `UNROUTABLE` | Gateway-side: the target could not be routed to (target missing, or it does not support the request's API path). Deterministic — advances the chain but does NOT feed the breaker. |

### FallbackTarget

- Kind: structure
- Specifies a target to send the request to when the previous target in the fallback chain fails. Includes the target name, the model to send, and the conditions that trigger a fallback from this target to the next one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetName` | string | yes | pattern `^([0-9a-zA-Z][-]?){1,100}$`; sensitive | The name of the gateway target to fall back to. The target must be an inference target. |
| `model` | string | no | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-._/@:]*$` | The model ID to send to this fallback target. If you don't specify a model, the gateway sends the model from the original request. |
| `triggerOn` | [FallbackTriggers](shapes-1.md#fallbacktriggers) | no |  | The status codes and errors from this target that cause the gateway to send the request to the next fallback target. This setting isn't inherited from the route. If you omit it, the gateway uses the default triggers: `5XX` status codes and the `CONNECTION_ERROR`, `FIRST_BYTE_TIMEOUT`, and `UNROUTABLE` errors. |
| `firstByteTimeoutMilliseconds` | integer | no | range 50..900000 | The maximum time, in milliseconds, from sending the request to this target until the first byte of the response body arrives. This setting isn't inherited from the route. If you don't specify a value, no timeout is enforced. |

### FallbackTriggers

- Kind: structure
- The conditions that trigger a fallback to the next target. A fallback occurs if the response matches any of the specified status codes or errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCodes` | list<string> | no | length 1..10 | The HTTP status codes returned by the target that trigger a fallback. You can specify the following:<br>- An exact status code – A three-digit code, such as `429`.<br>- A class of status codes – The first digit followed by `XX`, such as `5XX`, which matches every code from 500 to 599.<br>Only 4XX and 5XX codes are supported. Throttling by the gateway itself doesn't trigger a fallback. |
| `errors` | list<[FallbackError](shapes-1.md#fallbackerror)> | no | length 1..3 | The errors that trigger a fallback. You can specify the following:<br>- `CONNECTION_ERROR` – The gateway couldn't connect to the target because the connection was refused, reset, or timed out. The request didn't reach the target.<br>- `FIRST_BYTE_TIMEOUT` – The target accepted the connection but didn't return the first byte of the response within `firstByteTimeoutMilliseconds`. The gateway abandons the request before any of the response reaches you.<br>- `UNROUTABLE` – The gateway couldn't route the request to the target, for example because the target doesn't exist or doesn't support the request path. These errors don't count toward the circuit breaker. |

### Filter

- Kind: structure
- The filter that applies conditions to agent traces during online evaluation to determine which traces should be evaluated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..256; pattern `^[a-zA-Z0-9._-]+$` | The key or field name to filter on within the agent trace data. |
| `operator` | [FilterOperator](shapes-1.md#filteroperator) | yes |  | The comparison operator to use for filtering. |
| `value` | [FilterValue](shapes-1.md#filtervalue) | yes |  | The value to compare against using the specified operator. |

### FilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `Equals` |  |
| `NotEquals` |  |
| `GreaterThan` |  |
| `LessThan` |  |
| `GreaterThanOrEqual` |  |
| `LessThanOrEqual` |  |
| `Contains` |  |
| `NotContains` |  |

### FilterValue

- Kind: union
- The value used in filter comparisons, supporting different data types for flexible filtering criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stringValue` | string | no | length 1..1024 | The string value for text-based filtering. |
| `doubleValue` | double | no |  | The numeric value for numerical filtering and comparisons. |
| `booleanValue` | boolean | no |  | The boolean value for true/false filtering conditions. |

### Finding

- Kind: structure
- Represents a finding or issue discovered during policy generation or validation. Findings provide insights about potential problems, recommendations, or validation results from policy analysis operations. Finding types include: VALID (policy is ready to use), INVALID (policy has validation errors that must be fixed), NOT_TRANSLATABLE (input couldn't be converted to policy), ALLOW_ALL (policy would allow all actions, potential security risk), ALLOW_NONE (policy would allow no actions, unusable), DENY_ALL (policy would deny all actions, may be too restrictive), and DENY_NONE (policy would deny no actions, ineffective). Review all findings before creating policies from generated assets to ensure they match your security requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FindingType](shapes-1.md#findingtype) | no |  | The type or category of the finding. This classifies the finding as an error, warning, recommendation, or informational message to help users understand the severity and nature of the issue. |
| `description` | string | no |  | A human-readable description of the finding. This provides detailed information about the issue, recommendation, or validation result to help users understand and address the finding. |

### FindingType

- Kind: enum

| Value | Description |
|---|---|
| `VALID` |  |
| `INVALID` |  |
| `NOT_TRANSLATABLE` |  |
| `ALLOW_ALL` |  |
| `ALLOW_NONE` |  |
| `DENY_ALL` |  |
| `DENY_NONE` |  |

### GatewayApiKeyCredentialProvider

- Kind: structure
- An API key credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint using an API key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerArn` | string | yes | pattern `^arn:([^:]*):([^:]*):([^:]*):([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the API key credential provider. This ARN identifies the provider in Amazon Web Services. |
| `credentialParameterName` | string | no | length 1..64 | The name of the credential parameter for the API key. This parameter name is used when sending the API key to the target endpoint. |
| `credentialPrefix` | string | no | length 1..64 | The prefix for the API key credential. This prefix is added to the API key when sending it to the target endpoint. |
| `credentialLocation` | [ApiKeyCredentialLocation](shapes-1.md#apikeycredentiallocation) | no |  | The location of the API key credential. This field specifies where in the request the API key should be placed. |

### GatewayInterceptionPoint

- Kind: enum

| Value | Description |
|---|---|
| `REQUEST` |  |
| `RESPONSE` |  |

### GatewayPolicyEngineConfiguration

- Kind: structure
- The configuration for a policy engine associated with a gateway. A policy engine is a collection of policies that evaluates and authorizes agent tool calls. When associated with a gateway, the policy engine intercepts all agent requests and determines whether to allow or deny each action based on the defined policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..170; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:policy-engine\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9_]{10}$` | The ARN of the policy engine. The policy engine contains Cedar or Dogwood policies that define fine-grained authorization rules specifying who can perform what actions on which resources as agents interact through the gateway. |
| `mode` | [GatewayPolicyEngineMode](shapes-1.md#gatewaypolicyenginemode) | yes |  | The enforcement mode for the policy engine. Valid values include:<br>- `LOG_ONLY` - The policy engine evaluates each action against your policies and adds traces on whether tool calls would be allowed or denied, but does not enforce the decision. Use this mode to test and validate policies before enabling enforcement.<br>- `ENFORCE` - The policy engine evaluates actions against your policies and enforces decisions by allowing or denying agent operations. Test and validate policies in `LOG_ONLY` mode before enabling enforcement to avoid unintended denials or adversely affecting production traffic. |

### GatewayPolicyEngineMode

- Kind: enum

| Value | Description |
|---|---|
| `LOG_ONLY` |  |
| `ENFORCE` |  |

### GatewayProtocolType

- Kind: enum

| Value | Description |
|---|---|
| `MCP` |  |

### GatewayRateLimitStatus

- Kind: enum
- The status of a gateway limit.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |

### GatewayRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |

### GatewayStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `UPDATE_UNSUCCESSFUL` |  |
| `DELETING` |  |
| `READY` |  |
| `FAILED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
