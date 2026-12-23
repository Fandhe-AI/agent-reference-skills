---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json
---

# AWS DevOps Agent Service operations (devops-agent) (part 1/2)

## Signature / Usage

Operations of `devops-agent` (sdkId `DevOps Agent`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateService`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/agentspaces/{agentSpaceId}/associations HTTP/1.1
```

## Options / Props

### `AssociateService`

- Adds a specific service association to an AgentSpace. It overwrites the existing association of the same service. Returns 201 Created on success.
- HTTP: `POST /v1/agentspaces/{agentSpaceId}/associations` (success 201)
- CLI: `aws devops-agent associate-service`
- boto3: `associate_service` (client `devops-agent`)
- IAM actions: `aidevops:AssociateService`, `iam:PassRole`

Request (`AssociateServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `serviceId` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | The unique identifier of the service. |
| `configuration` | [ServiceConfiguration](shapes-2.md#serviceconfiguration) | body | yes |  | The configuration that directs how AgentSpace interacts with the given service. |
| `capabilities` | map<[CapabilityType](shapes-1.md#capabilitytype), [CapabilityConfiguration](shapes-2.md#capabilityconfiguration)> | body | no |  | Enabled capabilities for this association. |
| `notificationPolicy` | [NotificationPolicy](shapes-2.md#notificationpolicy) | body | no |  | The notification policy to set on the new association. If you omit it, the association receives every notification. |

Response (`AssociateServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `association` | [Association](shapes-2.md#association) | body |  |  |
| `webhook` | [GenericWebhook](shapes-2.md#genericwebhook) | body |  | Generic webhook configuration |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAgentSpace`

- Creates a new AgentSpace with the specified name and description. Duplicate space names are allowed.
- HTTP: `POST /v1/agentspaces` (success 201)
- CLI: `aws devops-agent create-agent-space`
- boto3: `create_agent_space` (client `devops-agent`)
- IAM actions: `aidevops:CreateAgentSpace`, `aidevops:TagResource`
- Idempotent

Request (`CreateAgentSpaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..255; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$` | The name of the AgentSpace. |
| `description` | string | body | no | length 1..1000; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | The description of the AgentSpace. |
| `locale` | string | body | no | length 2..35; pattern `^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$` | The locale for the AgentSpace, which determines the language used in agent responses. |
| `kmsKeyArn` | string | body | no | length 20..; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources. |
| `clientToken` | string | body | no | length ..64; pattern `^[!-~]+$` | Client-provided token to ensure request idempotency. When the same token is provided in subsequent calls, the same response is returned within a 8-hour window. |
| `tags` | map<string, string> | body | no |  | Tags to add to the AgentSpace at creation time. |
| `preferences` | map<[AgentSpacePreferenceKey](shapes-1.md#agentspacepreferencekey), boolean> | body | no | length ..25 | The preferences to configure on the agent space. Preferences not provided take their default values. |
| `awsSourceMode` | [AwsSourceMode](shapes-1.md#awssourcemode) | body | no |  | Specifies whether the AgentSpace's Amazon Web Services source configuration targets an individual Amazon Web Services account or an Amazon Web Services Organization. |

Response (`CreateAgentSpaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpace` | [AgentSpace](shapes-1.md#agentspace) | body |  |  |
| `tags` | map<string, string> | body |  | Tags associated with the created AgentSpace. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAsset`

- Creates a new asset in the specified agent space
- HTTP: `POST /asset/agent-space/{agentSpaceId}/assets` (success 201)
- CLI: `aws devops-agent create-asset`
- boto3: `create_asset` (client `devops-agent`)
- IAM actions: `aidevops:CreateAsset`

Request (`CreateAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space where the asset will be created |
| `assetType` | string | body | yes | length 1..64 | The type of asset to create |
| `metadata` | document | body | no |  | The metadata describing this asset |
| `content` | [AssetContent](shapes-1.md#assetcontent) | body | yes |  | The content for the asset. Provide a single file, a zip bundle, or a sourceUrl to import from an external source. |
| `clientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier used for idempotent asset creation |

Response (`CreateAssetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `asset` | [Asset](shapes-1.md#asset) | body |  | The asset object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAssetFile`

- Creates a file in an asset
- HTTP: `POST /asset/agent-space/{agentSpaceId}/assets/{assetId}/files/{path+}` (success 201)
- CLI: `aws devops-agent create-asset-file`
- boto3: `create_asset_file` (client `devops-agent`)
- IAM actions: `aidevops:CreateAssetFile`

Request (`CreateAssetFileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset to create the file in |
| `path` | string | uri | yes | length 1..512; pattern `^[a-zA-Z0-9_./ ()-]+$` | The path of the file within the asset |
| `content` | [AssetFileBody](shapes-1.md#assetfilebody) | body | yes |  | The content of the file to create |
| `metadata` | document | body | no |  | Optional metadata describing this file |
| `clientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier used for idempotent asset file creation |

Response (`CreateAssetFileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `file` | [AssetFile](shapes-1.md#assetfile) | body |  | The asset file object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ContentSizeExceededException`](shapes-1.md#contentsizeexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateBacklogTask`

- Creates a new backlog task in the specified agent space
- HTTP: `POST /backlog/agent-space/{agentSpaceId}/tasks` (success 201)
- CLI: `aws devops-agent create-backlog-task`
- boto3: `create_backlog_task` (client `devops-agent`)
- IAM actions: `aidevops:CreateBacklogTask`
- Idempotent

Request (`CreateBacklogTaskRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space where the task will be created |
| `reference` | [ReferenceInput](shapes-1.md#referenceinput) | body | no |  | Optional reference information for the task |
| `taskType` | [TaskType](shapes-2.md#tasktype) | body | yes |  | The type of task being created |
| `title` | string | body | yes | length 1..400 | The title of the backlog task |
| `description` | string | body | no | length ..10000 | Optional detailed description of the task |
| `priority` | [Priority](shapes-1.md#priority) | body | yes |  | The priority level of the task |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | Client-provided token for idempotent operations |

Response (`CreateBacklogTaskResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `task` | [Task](shapes-2.md#task) | body |  | The newly created task object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateChat`

- Creates a new chat execution in the specified agent space
- HTTP: `POST /agents/agent-space/{agentSpaceId}/chat/create`
- CLI: `aws devops-agent create-chat`
- boto3: `create_chat` (client `devops-agent`)
- IAM actions: `aidevops:CreateChat`

Request (`CreateChatRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space where the chat will be created. |
| `userId` | string | query `userId` | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$`; deprecated: userId is managed by the service and should not be provided by the caller | The user identifier for the chat. This field is deprecated and will be ignored — the service resolves user identity from the authenticated session. |
| `userType` | [UserType](shapes-2.md#usertype) | query `userType` | no |  | The authentication type of the user |

Response (`CreateChatResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executionId` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier for the created execution |
| `createdAt` | timestamp | body |  | Timestamp when the chat was created |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreatePrivateConnection`

- Creates a Private Connection to a target resource.
- HTTP: `POST /v1/private-connections` (success 200)
- CLI: `aws devops-agent create-private-connection`
- boto3: `create_private_connection` (client `devops-agent`)
- IAM actions: `aidevops:CreatePrivateConnection`, `aidevops:TagResource`
- Idempotent

Request (`CreatePrivateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | Unique name for this Private Connection within the account. |
| `mode` | [PrivateConnectionMode](shapes-2.md#privateconnectionmode) | body | yes |  | Private Connection mode configuration. |
| `tags` | map<string, string> | body | no |  | Tags to add to the Private Connection at creation time. |

Response (`CreatePrivateConnectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |
| `type` | [PrivateConnectionType](shapes-1.md#privateconnectiontype) | body |  | The type of the Private Connection. |
| `resourceGatewayId` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The service-managed Resource Gateway ARN. Only present for service-managed Private Connections. |
| `hostAddress` | string | body | length 3..255; pattern `^[a-zA-Z0-9.:\-]+$` | IP address or DNS name of the target resource. Only present for service-managed Private Connections. |
| `vpcId` | string | body | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | VPC identifier of the service-managed Resource Gateway. Only present for service-managed Private Connections. |
| `resourceConfigurationId` | string | body | length 20..2048; pattern `^(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}\|rcfg-[0-9a-z]{17})$` | The Resource Configuration ARN. Only present for self-managed Private Connections. |
| `status` | [PrivateConnectionStatus](shapes-1.md#privateconnectionstatus) | body |  | The status of the Private Connection. |
| `certificateExpiryTime` | timestamp | body |  | The expiry time of the certificate associated with the Private Connection. Only present when a certificate is associated. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-2.md#resourceconfigdnsresolution) | body |  | DNS resolution mode for the Private Connection's resource gateway. |
| `failureMessage` | string | body | length 1..1000 | Message describing the reason for a failed Private Connection creation, if applicable. |
| `tags` | map<string, string> | body |  | Tags associated with the created Private Connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTrigger`

- Creates a new Trigger in the specified agent space
- HTTP: `POST /trigger/agent-space/{agentSpaceId}/triggers` (success 201)
- CLI: `aws devops-agent create-trigger`
- boto3: `create_trigger` (client `devops-agent`)
- IAM actions: `aidevops:CreateTrigger`

Request (`CreateTriggerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space where the Trigger will be created |
| `type` | string | body | yes | length 1..64 | How the new Trigger fires |
| `condition` | [TriggerCondition](shapes-2.md#triggercondition) | body | yes |  | The condition that fires the new Trigger |
| `action` | document | body | yes |  | The action the new Trigger performs when it fires |
| `status` | string | body | no | length 1..64 | The initial status of the Trigger |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier used for idempotent Trigger creation |

Response (`CreateTriggerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trigger` | [Trigger](shapes-2.md#trigger) | body |  | The Trigger object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAgentSpace`

- Deletes an AgentSpace. This operation is idempotent and returns a 204 No Content response on success.
- HTTP: `DELETE /v1/agentspaces/{agentSpaceId}` (success 204)
- CLI: `aws devops-agent delete-agent-space`
- boto3: `delete_agent_space` (client `devops-agent`)
- IAM actions: `aidevops:DeleteAgentSpace`
- Idempotent

Request (`DeleteAgentSpaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |

Response (`DeleteAgentSpaceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAsset`

- Deletes an asset and all its files from the specified agent space
- HTTP: `DELETE /asset/agent-space/{agentSpaceId}/assets/{assetId}` (success 200)
- CLI: `aws devops-agent delete-asset`
- boto3: `delete_asset` (client `devops-agent`)
- IAM actions: `aidevops:DeleteAsset`
- Idempotent

Request (`DeleteAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset to delete |

Response (`DeleteAssetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAssetFile`

- Deletes a file from an asset
- HTTP: `DELETE /asset/agent-space/{agentSpaceId}/assets/{assetId}/files/{path+}` (success 200)
- CLI: `aws devops-agent delete-asset-file`
- boto3: `delete_asset_file` (client `devops-agent`)
- IAM actions: `aidevops:DeleteAssetFile`
- Idempotent

Request (`DeleteAssetFileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset containing the file |
| `path` | string | uri | yes | length 1..512; pattern `^[a-zA-Z0-9_./ ()-]+$` | The path of the file within the asset to delete |

Response (`DeleteAssetFileResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeletePrivateConnection`

- Deletes a Private Connection. The deletion is asynchronous and returns DELETE_IN_PROGRESS status.
- HTTP: `DELETE /v1/private-connections/{name}` (success 200)
- CLI: `aws devops-agent delete-private-connection`
- boto3: `delete_private_connection` (client `devops-agent`)
- IAM actions: `aidevops:DeletePrivateConnection`
- Idempotent

Request (`DeletePrivateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |

Response (`DeletePrivateConnectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |
| `status` | [PrivateConnectionStatus](shapes-1.md#privateconnectionstatus) | body |  | The status of the Private Connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTrigger`

- Deletes a Trigger from the specified agent space
- HTTP: `DELETE /trigger/agent-space/{agentSpaceId}/triggers/{triggerId}` (success 200)
- CLI: `aws devops-agent delete-trigger`
- boto3: `delete_trigger` (client `devops-agent`)
- IAM actions: `aidevops:DeleteTrigger`

Request (`DeleteTriggerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the Trigger |
| `triggerId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the Trigger to delete |

Response (`DeleteTriggerResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeregisterService`

- Deregister a service
- HTTP: `DELETE /v1/services/{serviceId}` (success 200)
- CLI: `aws devops-agent deregister-service`
- boto3: `deregister_service` (client `devops-agent`)
- IAM actions: `aidevops:DeregisterService`
- Idempotent

Request (`DeregisterServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | The service id to deregister. A service can only be deregistered if it is not associated with any AgentSpace. |

Response (`DeregisterServiceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribePrivateConnection`

- Retrieves details of an existing Private Connection.
- HTTP: `GET /v1/private-connections/{name}` (success 200)
- CLI: `aws devops-agent describe-private-connection`
- boto3: `describe_private_connection` (client `devops-agent`)
- IAM actions: `aidevops:DescribePrivateConnection`
- Read-only

Request (`DescribePrivateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |

Response (`DescribePrivateConnectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the Private Connection. |
| `type` | [PrivateConnectionType](shapes-1.md#privateconnectiontype) | body |  | The type of the Private Connection. |
| `resourceGatewayId` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The service-managed Resource Gateway ARN. Only present for service-managed Private Connections. |
| `hostAddress` | string | body | length 3..255; pattern `^[a-zA-Z0-9.:\-]+$` | IP address or DNS name of the target resource. Only present for service-managed Private Connections. |
| `vpcId` | string | body | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | VPC identifier of the service-managed Resource Gateway. Only present for service-managed Private Connections. |
| `resourceConfigurationId` | string | body | length 20..2048; pattern `^(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}\|rcfg-[0-9a-z]{17})$` | The Resource Configuration ARN. Only present for self-managed Private Connections. |
| `status` | [PrivateConnectionStatus](shapes-1.md#privateconnectionstatus) | body |  | The status of the Private Connection. |
| `certificateExpiryTime` | timestamp | body |  | The expiry time of the certificate associated with the Private Connection. Only present when a certificate is associated. |
| `dnsResolution` | [ResourceConfigDnsResolution](shapes-2.md#resourceconfigdnsresolution) | body |  | DNS resolution mode for the Private Connection's resource gateway. |
| `failureMessage` | string | body | length 1..1000 | Message describing the reason for a failed Private Connection, if applicable. |
| `tags` | map<string, string> | body |  | Tags associated with the Private Connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisableOperatorApp`

- Disable the Operator App for the specified AgentSpace
- HTTP: `DELETE /v1/agentspaces/{agentSpaceId}/operator` (success 200)
- CLI: `aws devops-agent disable-operator-app`
- boto3: `disable_operator_app` (client `devops-agent`)
- IAM actions: `aidevops:DisableOperatorApp`
- Idempotent

Request (`DisableOperatorAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `authFlow` | [AuthFlow](shapes-1.md#authflow) | header `x-amzn-app-auth-flow` | no |  | The authentication flow configured for the operator App. e.g. idc |

Response: none

Errors: [`IdentityCenterServiceException`](shapes-1.md#identitycenterserviceexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateService`

- Deletes a specific service association from an AgentSpace. This operation is idempotent and returns a 204 No Content response on success.
- HTTP: `DELETE /v1/agentspaces/{agentSpaceId}/associations/{associationId}` (success 204)
- CLI: `aws devops-agent disassociate-service`
- boto3: `disassociate_service` (client `devops-agent`)
- IAM actions: `aidevops:DisassociateService`
- Idempotent

Request (`DisassociateServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `associationId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the given association. |

Response (`DisassociateServiceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `EnableOperatorApp`

- Enable the Operator App to access the given AgentSpace
- HTTP: `POST /v1/agentspaces/{agentSpaceId}/operator` (success 200)
- CLI: `aws devops-agent enable-operator-app`
- boto3: `enable_operator_app` (client `devops-agent`)
- IAM actions: `aidevops:EnableOperatorApp`, `iam:PassRole`

Request (`EnableOperatorAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `authFlow` | [AuthFlow](shapes-1.md#authflow) | body | yes |  | The authentication flow configured for the operator App. e.g. iam or idc |
| `operatorAppRoleArn` | string | body | yes | length 1..255; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The IAM role end users assume to access AIDevOps APIs |
| `idcInstanceArn` | string | body | no |  | The IdC instance Arn used to create an IdC auth application |
| `issuerUrl` | string | body | no |  | The OIDC issuer URL of the external Identity Provider |
| `idpClientId` | string | body | no | length 1..512 | The OIDC client ID for the IdP application |
| `idpClientSecret` | string | body | no | length 1..1024; sensitive | The OIDC client secret for the IdP application |
| `provider` | string | body | no |  | The Identity Provider name (e.g., Entra, Okta, Google) |

Response (`EnableOperatorAppOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | body | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `operatorAppUrl` | string | body | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(/.*)?$` | The URL for operators to access the Operator App |
| `iam` | [IamAuthConfiguration](shapes-1.md#iamauthconfiguration) | body |  |  |
| `idc` | [IdcAuthConfiguration](shapes-1.md#idcauthconfiguration) | body |  |  |
| `idp` | [IdpAuthConfiguration](shapes-1.md#idpauthconfiguration) | body |  |  |

Errors: [`IdentityCenterServiceException`](shapes-1.md#identitycenterserviceexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAccountUsage`

- Retrieves monthly account usage metrics and limits for the AWS account.
- HTTP: `GET /usage/account` (success 200)
- CLI: `aws devops-agent get-account-usage`
- boto3: `get_account_usage` (client `devops-agent`)
- IAM actions: `aidevops:GetAccountUsage`
- Read-only

Request (`GetAccountUsageInput`):

(no members)

Response (`GetAccountUsageOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monthlyAccountInvestigationHours` | [UsageMetric](shapes-2.md#usagemetric) | body |  | Monthly investigation hours usage and limit for an account |
| `monthlyAccountEvaluationHours` | [UsageMetric](shapes-2.md#usagemetric) | body |  | Monthly evaluation hours usage and limit for an account |
| `monthlyAccountSystemLearningHours` | [UsageMetric](shapes-2.md#usagemetric) | body |  | Monthly system learning hours usage and limit for an account |
| `monthlyAccountOnDemandHours` | [UsageMetric](shapes-2.md#usagemetric) | body |  | Monthly on-demand hours usage and limit for an account |
| `monthlyAccountGraderHours` | [UsageMetric](shapes-2.md#usagemetric) | body |  |  |
| `usagePeriodStartTime` | timestamp | body |  | The start time of the usage tracking period |
| `usagePeriodEndTime` | timestamp | body |  | The end time of the usage tracking period |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAgentSpace`

- Retrieves detailed information about a specific AgentSpace.
- HTTP: `GET /v1/agentspaces/{agentSpaceId}` (success 200)
- CLI: `aws devops-agent get-agent-space`
- boto3: `get_agent_space` (client `devops-agent`)
- IAM actions: `aidevops:GetAgentSpace`
- Read-only

Request (`GetAgentSpaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | query `includedData` | no |  | How much data to include in the response. |

Response (`GetAgentSpaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpace` | [AgentSpace](shapes-1.md#agentspace) | body |  |  |
| `tags` | map<string, string> | body |  | Tags associated with the AgentSpace. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAsset`

- Gets an asset from the specified agent space
- HTTP: `GET /asset/agent-space/{agentSpaceId}/assets/{assetId}` (success 200)
- CLI: `aws devops-agent get-asset`
- boto3: `get_asset` (client `devops-agent`)
- IAM actions: `aidevops:GetAsset`
- Read-only

Request (`GetAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset to retrieve |
| `assetVersion` | integer | query `assetVersion` | no | range 1.. | The specific version of the asset to retrieve. If omitted, the latest version is returned. |

Response (`GetAssetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `asset` | [Asset](shapes-1.md#asset) | body |  | The asset object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAssetContent`

- Gets an asset's content as a zip bundle
- HTTP: `GET /asset/agent-space/{agentSpaceId}/assets/{assetId}/content` (success 200)
- CLI: `aws devops-agent get-asset-content`
- boto3: `get_asset_content` (client `devops-agent`)
- IAM actions: `aidevops:GetAssetContent`
- Read-only

Request (`GetAssetContentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset |
| `assetVersion` | integer | query `assetVersion` | no | range 1.. | The specific asset version to export. If omitted, the latest version is returned. |

Response (`GetAssetContentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `content` | [AssetZipContent](shapes-1.md#assetzipcontent) | body |  | The asset content as a zip file |
| `version` | integer | body |  | The asset version this content belongs to |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAssetFile`

- Gets a file from an asset
- HTTP: `GET /asset/agent-space/{agentSpaceId}/assets/{assetId}/files/{path+}` (success 200)
- CLI: `aws devops-agent get-asset-file`
- boto3: `get_asset_file` (client `devops-agent`)
- IAM actions: `aidevops:GetAssetFile`
- Read-only

Request (`GetAssetFileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset containing the file |
| `path` | string | uri | yes | length 1..512; pattern `^[a-zA-Z0-9_./ ()-]+$` | The path of the file within the asset to retrieve |
| `assetVersion` | integer | query `assetVersion` | no | range 1.. | The specific asset version to retrieve the file from. If omitted, the latest version is returned. |

Response (`GetAssetFileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `file` | [AssetFile](shapes-1.md#assetfile) | body |  | The asset file object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAssociation`

- Retrieves given associations configured for a specific AgentSpace.
- HTTP: `GET /v1/agentspaces/{agentSpaceId}/associations/{associationId}` (success 200)
- CLI: `aws devops-agent get-association`
- boto3: `get_association` (client `devops-agent`)
- IAM actions: `aidevops:GetAssociation`
- Read-only

Request (`GetAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `associationId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the given association. |

Response (`GetAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `association` | [Association](shapes-2.md#association) | body |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetBacklogTask`

- Gets a backlog task for the specified agent space and task id
- HTTP: `GET /backlog/agent-space/{agentSpaceId}/tasks/{taskId}` (success 200)
- CLI: `aws devops-agent get-backlog-task`
- boto3: `get_backlog_task` (client `devops-agent`)
- IAM actions: `aidevops:GetBacklogTask`
- Read-only

Request (`GetBacklogTaskRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the task |
| `taskId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the task to retrieve |

Response (`GetBacklogTaskResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `task` | [Task](shapes-2.md#task) | body |  | The requested task object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetChat`

- Retrieves the details of a chat execution, including its execution ID, summary, timestamps, and archive status.
- HTTP: `GET /agents/agent-space/{agentSpaceId}/chat/get/{executionId}`
- CLI: `aws devops-agent get-chat`
- boto3: `get_chat` (client `devops-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetChatRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier of the agent space that contains the chat execution. |
| `executionId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the chat execution to retrieve. |

Response (`GetChatResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executionId` | string | body | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the chat execution. |
| `summary` | string | body |  | The summary of the chat execution. |
| `createdAt` | timestamp | body |  | The date and time at which the chat execution was created. |
| `updatedAt` | timestamp | body |  | The date and time at which the chat execution was last updated. |
| `archiveStatus` | [ChatArchiveStatus](shapes-1.md#chatarchivestatus) | body |  | Indicates whether the chat execution is archived or active. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetOperatorApp`

- Get the full auth configuration of operator including any enabled auth flow
- HTTP: `GET /v2/agentspaces/{agentSpaceId}/operator` (success 200)
- CLI: `aws devops-agent get-operator-app`
- boto3: `get_operator_app` (client `devops-agent`)
- IAM actions: `aidevops:GetOperatorApp`
- Read-only

Request (`GetOperatorAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |

Response (`GetOperatorAppOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operatorAppUrl` | string | body | length 1..2048; pattern `^https://[a-zA-Z0-9.-]+(/.*)?$` | The URL for operators to access the Operator App |
| `iam` | [IamAuthConfiguration](shapes-1.md#iamauthconfiguration) | body |  |  |
| `idc` | [IdcAuthConfiguration](shapes-1.md#idcauthconfiguration) | body |  |  |
| `idp` | [IdpAuthConfiguration](shapes-1.md#idpauthconfiguration) | body |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetRecommendation`

- Retrieves a specific recommendation by its ID
- HTTP: `GET /backlog/agent-space/{agentSpaceId}/recommendations/{recommendationId}` (success 200)
- CLI: `aws devops-agent get-recommendation`
- boto3: `get_recommendation` (client `devops-agent`)
- IAM actions: `aidevops:GetRecommendation`
- Read-only

Request (`GetRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the recommendation |
| `recommendationId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier for the recommendation to retrieve |
| `recommendationVersion` | long | query `recommendationVersion` | no |  | Specific version of the recommendation to retrieve. If not specified, returns the latest version. |

Response (`GetRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [Recommendation](shapes-1.md#recommendation) | body |  | The requested recommendation |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetService`

- Retrieves given service by it's unique identifier
- HTTP: `GET /v1/services/{serviceId}` (success 200)
- CLI: `aws devops-agent get-service`
- boto3: `get_service` (client `devops-agent`)
- IAM actions: `aidevops:GetService`
- Read-only

Request (`GetServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | The unique identifier of the given service. |

Response (`GetServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `service` | [RegisteredService](shapes-2.md#registeredservice) | body |  |  |
| `tags` | map<string, string> | body |  | Tags associated with the Service. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTrigger`

- Gets a Trigger from the specified agent space
- HTTP: `GET /trigger/agent-space/{agentSpaceId}/triggers/{triggerId}` (success 200)
- CLI: `aws devops-agent get-trigger`
- boto3: `get_trigger` (client `devops-agent`)
- IAM actions: `aidevops:GetTrigger`
- Read-only

Request (`GetTriggerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the Trigger |
| `triggerId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the Trigger to retrieve |

Response (`GetTriggerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trigger` | [Trigger](shapes-2.md#trigger) | body |  | The Trigger object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAgentSpaces`

- Lists all AgentSpaces with optional pagination.
- HTTP: `POST /v1/agentspaces/list` (success 200)
- CLI: `aws devops-agent list-agent-spaces`
- boto3: `list_agent_spaces` (client `devops-agent`)
- IAM actions: `aidevops:ListAgentSpaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentSpaces`
- Read-only

Request (`ListAgentSpacesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `20` | Maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for the next page of results. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | query `includedData` | no |  | How much data to include in the response. |

Response (`ListAgentSpacesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | Token to retrieve the next page of results, if there are more results. |
| `agentSpaces` | list<[AgentSpace](shapes-1.md#agentspace)> | body |  | The list of AgentSpaces. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssetFiles`

- Lists files in an asset
- HTTP: `GET /asset/agent-space/{agentSpaceId}/assets/{assetId}/files` (success 200)
- CLI: `aws devops-agent list-asset-files`
- boto3: `list_asset_files` (client `devops-agent`)
- IAM actions: `aidevops:ListAssetFiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAssetFilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset whose files to list |
| `assetVersion` | integer | query `assetVersion` | no | range 1.. | The specific asset version to list files from. If omitted, files from the latest version are returned. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token from a previous response to retrieve the next page of results |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response |

Response (`ListAssetFilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AssetFileSummary](shapes-1.md#assetfilesummary)> | body |  | The list of asset file summaries |
| `nextToken` | string | body | length 1..2048 | Pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssetTypes`

- Lists the supported asset types
- HTTP: `GET /asset/types` (success 200)
- CLI: `aws devops-agent list-asset-types`
- boto3: `list_asset_types` (client `devops-agent`)
- IAM actions: `aidevops:ListAssetTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAssetTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token from a previous response to retrieve the next page of results |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response |

Response (`ListAssetTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AssetTypeSummary](shapes-1.md#assettypesummary)> | body |  | The list of supported asset types |
| `nextToken` | string | body | length 1..2048 | Pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssetVersions`

- Lists versions of an asset in the specified agent space
- HTTP: `GET /asset/agent-space/{agentSpaceId}/assets/{assetId}/versions` (success 200)
- CLI: `aws devops-agent list-asset-versions`
- boto3: `list_asset_versions` (client `devops-agent`)
- IAM actions: `aidevops:ListAssetVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAssetVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset whose versions to list |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token from a previous response to retrieve the next page of results |

Response (`ListAssetVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AssetVersionMetadata](shapes-1.md#assetversionmetadata)> | body |  | The list of version metadata for the asset |
| `nextToken` | string | body | length 1..2048 | Pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssets`

- Lists assets in the specified agent space
- HTTP: `GET /asset/agent-space/{agentSpaceId}/assets` (success 200)
- CLI: `aws devops-agent list-assets`
- boto3: `list_assets` (client `devops-agent`)
- IAM actions: `aidevops:ListAssets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAssetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space to list assets from |
| `assetType` | string | query `assetType` | no | length 1..64 | Filter results to only assets of this type |
| `updatedAfter` | timestamp | query `updatedAfter` | no |  | Filter results to only assets updated after this timestamp |
| `updatedBefore` | timestamp | query `updatedBefore` | no |  | Filter results to only assets updated before this timestamp |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token from a previous response to retrieve the next page of results |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response |

Response (`ListAssetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Asset](shapes-1.md#asset)> | body |  | The list of assets for the agent space |
| `nextToken` | string | body | length 1..2048 | Pagination token to retrieve the next page of results. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssociations`

- List all associations for given AgentSpace
- HTTP: `POST /v1/agentspaces/{agentSpaceId}/associations/list` (success 200)
- CLI: `aws devops-agent list-associations`
- boto3: `list_associations` (client `devops-agent`)
- IAM actions: `aidevops:ListAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `associations`
- Read-only

Request (`ListAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `20` | Maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for the next page of results. |
| `filterServiceTypes` | string | query `filterServiceTypes` | no | pattern `^\w+(?:,\s*\w+)*$` | A comma-separated list of service types to filter list associations output |

Response (`ListAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | Token to retrieve the next page of results, if there are more results. |
| `associations` | list<[Association](shapes-2.md#association)> | body |  | The list of associations. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListBacklogTasks`

- Lists backlog tasks in the specified agent space with optional filtering and sorting
- HTTP: `POST /backlog/agent-space/{agentSpaceId}/tasks/list` (success 200)
- CLI: `aws devops-agent list-backlog-tasks`
- boto3: `list_backlog_tasks` (client `devops-agent`)
- IAM actions: `aidevops:ListBacklogTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `tasks`

Request (`ListBacklogTasksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the tasks |
| `filter` | [TaskFilter](shapes-2.md#taskfilter) | body | no |  | Filter criteria to apply when listing tasks Filtering restrictions: - Each filter field list is limited to a single value - Filtering by Priority and Status at the same time when not filtering by Type is not permitted - Timestamp filters (createdAfter, createdBefore) can be combined with other filters when not sorting by priority |
| `limit` | integer | body | no | range 1..1000; model default `100` | Maximum number of tasks to return in a single response (1-1000, default: 100) |
| `nextToken` | string | body | no | length 1..2048 | Token for retrieving the next page of results |
| `sortField` | [TaskSortField](shapes-2.md#tasksortfield) | body | no |  | Field to sort by Sorting restrictions: - Only sorting on createdAt is supported when using priority or status filters alone. - Sorting by priority is not supported when using Timestamp filters (createdAfter, createdBefore) |
| `order` | [TaskSortOrder](shapes-2.md#tasksortorder) | body | no | model default `"DESC"` | Sort order for the tasks based on sortField (default: DESC) |

Response (`ListBacklogTasksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tasks` | list<[Task](shapes-2.md#task)> | body |  | List of backlog tasks |
| `nextToken` | string | body |  | Token for retrieving the next page of results, if more results are available |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListChats`

- Retrieves a paginated list of the user's recent chat executions
- HTTP: `GET /agents/agent-space/{agentSpaceId}/chat/list`
- CLI: `aws devops-agent list-chats`
- boto3: `list_chats` (client `devops-agent`)
- IAM actions: `aidevops:ListChats`

Request (`ListChatsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space to list chats from. |
| `userId` | string | query `userId` | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$`; deprecated: userId is managed by the service and should not be provided by the caller | The user identifier to list chats for. This field is deprecated and will be ignored — the service resolves user identity from the authenticated session. |
| `maxResults` | integer | query `maxResults` | no | range 1..20 | Maximum number of results to return |
| `nextToken` | string | query `nextToken` | no |  | Token for pagination |
| `archiveStatus` | [ChatArchiveStatus](shapes-1.md#chatarchivestatus) | query `archiveStatus` | no |  | The archive status to filter by. Use this parameter to list only archived chat executions or only active ones. |

Response (`ListChatsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executions` | list<[ChatExecution](shapes-1.md#chatexecution)> | body |  | List of recent chat executions |
| `nextToken` | string | body |  | Token for retrieving the next page of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListExecutions`

- List executions
- HTTP: `POST /journal/agent-space/{agentSpaceId}/executions` (success 200)
- CLI: `aws devops-agent list-executions`
- boto3: `list_executions` (client `devops-agent`)
- IAM actions: `aidevops:ListExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `executions`

Request (`ListExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space |
| `taskId` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the task whose executions to retrieve |
| `limit` | integer | body | no |  | Maximum number of executions to return |
| `nextToken` | string | body | no | length 1..2048 | Token for pagination to retrieve the next set of results |

Response (`ListExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executions` | list<[Execution](shapes-1.md#execution)> | body |  | List of executions |
| `nextToken` | string | body |  | Token for retrieving the next page of results, if available |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListGoals`

- Lists goals in the specified agent space with optional filtering
- HTTP: `POST /backlog/agent-space/{agentSpaceId}/goals/list` (success 200)
- CLI: `aws devops-agent list-goals`
- boto3: `list_goals` (client `devops-agent`)
- IAM actions: `aidevops:ListGoals`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `goals`

Request (`ListGoalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space |
| `status` | [GoalStatus](shapes-1.md#goalstatus) | body | no |  | Filter goals by goal status |
| `goalType` | [GoalType](shapes-1.md#goaltype) | body | no |  | Filter goals by goal type |
| `limit` | integer | body | no | range 1..100; model default `50` | Maximum number of goals to return |
| `nextToken` | string | body | no | length 1..2048 | Pagination token for the next set of results |

Response (`ListGoalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `goals` | list<[Goal](shapes-2.md#goal)> | body |  | List of goals matching the criteria |
| `nextToken` | string | body |  | Pagination token for the next set of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListJournalRecords`

- List journal records for a specific execution
- HTTP: `POST /journal/agent-space/{agentSpaceId}/journalRecords` (success 200)
- CLI: `aws devops-agent list-journal-records`
- boto3: `list_journal_records` (client `devops-agent`)
- IAM actions: `aidevops:ListJournalRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `records`

Request (`ListJournalRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the execution |
| `executionId` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the execution whose journal records to retrieve |
| `limit` | integer | body | no | range 1..100; model default `100` | Maximum number of records to return in a single response (1-100, default: 100) |
| `nextToken` | string | body | no | length 1..2048 | Token for retrieving the next page of results |
| `recordType` | string | body | no | model default `""` | Filter records by type (empty string returns all types) |
| `order` | [OrderType](shapes-1.md#ordertype) | body | no | model default `"DESC"` | Sort order for the records based on timestamp (default: DESC) |

Response (`ListJournalRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `records` | list<[JournalRecord](shapes-2.md#journalrecord)> | body |  | List of journal records matching the request criteria |
| `nextToken` | string | body |  | Token for retrieving the next page of results, if more results are available |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPendingMessages`

- List pending messages for a specific execution.
- HTTP: `POST /agents/agent-space/{agentSpaceId}/pendingMessages` (success 200)
- CLI: `aws devops-agent list-pending-messages`
- boto3: `list_pending_messages` (client `devops-agent`)
- IAM actions: `aidevops:ListPendingMessages`

Request (`ListPendingMessagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` |  |
| `executionId` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the execution whose journal records to retrieve |

Response (`ListPendingMessagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpaceId` | string | body | pattern `^[a-zA-Z0-9-]{1,64}$` |  |
| `executionId` | string | body |  | The unique identifier for the execution. |
| `messages` | list<[PendingMessage](shapes-2.md#pendingmessage)> | body | model default `[]` | The list of pending messages for the execution. |
| `createdAt` | timestamp | body |  | Timestamp when the pending messages were created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPrivateConnections`

- Lists all Private Connections in the caller's account.
- HTTP: `GET /v1/private-connections` (success 200)
- CLI: `aws devops-agent list-private-connections`
- boto3: `list_private_connections` (client `devops-agent`)
- IAM actions: `aidevops:ListPrivateConnections`
- Read-only

Request (`ListPrivateConnectionsInput`):

(no members)

Response (`ListPrivateConnectionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privateConnections` | list<[PrivateConnectionSummary](shapes-2.md#privateconnectionsummary)> | body |  | The list of Private Connections. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListRecommendations`

- Lists recommendations for the specified agent space
- HTTP: `POST /backlog/agent-space/{agentSpaceId}/recommendations/list`
- CLI: `aws devops-agent list-recommendations`
- boto3: `list_recommendations` (client `devops-agent`)
- IAM actions: `aidevops:ListRecommendations`

Request (`ListRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the recommendations |
| `taskId` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Optional task ID to filter recommendations by specific task |
| `goalId` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Optional goal ID to filter recommendations by specific goal |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | body | no |  | Optional status to filter recommendations by their current status |
| `priority` | [RecommendationPriority](shapes-1.md#recommendationpriority) | body | no |  | Optional priority to filter recommendations by priority level |
| `limit` | integer | body | no | range 1..100; model default `50` | Maximum number of recommendations to return in a single response |
| `nextToken` | string | body | no | length 1..2048 | Token for retrieving the next page of results |

Response (`ListRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendations` | list<[Recommendation](shapes-1.md#recommendation)> | body |  | List of recommendations matching the request criteria |
| `nextToken` | string | body |  | Token for retrieving the next page of results, if more results are available |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListServices`

- List a list of registered service on the account level.
- HTTP: `POST /v1/services/list` (success 200)
- CLI: `aws devops-agent list-services`
- boto3: `list_services` (client `devops-agent`)
- IAM actions: `aidevops:ListServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `services`
- Read-only

Request (`ListServicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `20` | Maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Token for the next page of results. |
| `filterServiceType` | [Service](shapes-2.md#service) | query `filterServiceType` | no |  | Optional filter to list only services of a specific type. |

Response (`ListServicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | Token to retrieve the next page of results, if there are more results. |
| `services` | list<[RegisteredService](shapes-2.md#registeredservice)> | body |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Lists tags for the specified AWS Ops Agent resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws devops-agent list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `devops-agent`)
- IAM actions: `aidevops:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:aws:aidevops:[a-z0-9-]+:\d{12}:(agentspace\|service\|private-connection)/[a-zA-Z0-9_-]+$` | The ARN of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | Tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTriggers`

- Lists Triggers in the specified agent space
- HTTP: `GET /trigger/agent-space/{agentSpaceId}/triggers` (success 200)
- CLI: `aws devops-agent list-triggers`
- boto3: `list_triggers` (client `devops-agent`)
- IAM actions: `aidevops:ListTriggers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListTriggersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space whose Triggers should be listed |
| `status` | string | query `status` | no | length 1..64 | Filter results to Triggers in this status |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token from a previous response to retrieve the next page of results |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response |

Response (`ListTriggersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Trigger](shapes-2.md#trigger)> | body |  | The list of Triggers |
| `nextToken` | string | body | length 1..2048 | Pagination token to retrieve the next page of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListWebhooks`

- List all webhooks for given Association
- HTTP: `POST /v1/agentspaces/{agentSpaceId}/associations/{associationId}/webhooks/list` (success 200)
- CLI: `aws devops-agent list-webhooks`
- boto3: `list_webhooks` (client `devops-agent`)
- IAM actions: `aidevops:ListWebhooks`
- Read-only

Request (`ListWebhooksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `associationId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the given association. |

Response (`ListWebhooksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webhooks` | list<[Webhook](shapes-2.md#webhook)> | body |  | The list of association webhooks. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `RegisterService`

- This operation registers the specified service
- HTTP: `POST /v1/register/{service}` (success 201)
- CLI: `aws devops-agent register-service`
- boto3: `register_service` (client `devops-agent`)
- IAM actions: `aidevops:RegisterService`, `aidevops:TagResource`, `iam:PassRole`

Request (`RegisterServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `service` | [PostRegisterServiceSupportedService](shapes-1.md#postregisterservicesupportedservice) | uri | yes |  |  |
| `serviceDetails` | [ServiceDetails](shapes-2.md#servicedetails) | body | yes |  | Service-specific authorization configuration parameters |
| `kmsKeyArn` | string | body | no | length 20..; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources. |
| `privateConnectionName` | string | body | no | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the private connection to use for VPC connectivity. |
| `targetUrlPrivateConnectionName` | string | body | no | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the private connection to use for API calls (target URL) only. Cannot be specified when privateConnectionName is provided. |
| `exchangeUrlPrivateConnectionName` | string | body | no | length 3..30; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the private connection to use for OAuth token exchange requests only. Cannot be specified when privateConnectionName is provided. |
| `name` | string | body | no | length 1..255; pattern `^[\p{L}\p{N} _-]+$` | The display name for the service registration. |
| `tags` | map<string, string> | body | no |  | Tags to add to the Service at registration time. |

Response (`RegisterServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceId` | string | body | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | Service ID - present when registration is complete, absent when additional steps are required |
| `additionalStep` | [AdditionalServiceRegistrationStep](shapes-1.md#additionalserviceregistrationstep) | body |  | Indicates if additional steps are required to complete service registration (e.g., 3-legged OAuth) |
| `kmsKeyArn` | string | body | length 20..; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources. |
| `tags` | map<string, string> | body |  | Tags associated with the registered Service. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `SendMessage`

- Sends a chat message and streams the response for the specified agent space execution
- HTTP: `POST /agents/agent-space/{agentSpaceId}/chat/sendMessage`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `send_message` (client `devops-agent`)
- IAM actions: `aidevops:SendMessage`

Request (`SendMessageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The agent space identifier |
| `executionId` | string | body | yes | length 32..50; pattern `^[A-Za-z0-9_-]+$` | The execution identifier for the chat session |
| `content` | string | body | yes | length ..32768 | The user message content |
| `context` | [SendMessageContext](shapes-2.md#sendmessagecontext) | body | no |  | Optional context for the message |
| `userId` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$`; deprecated: userId is managed by the service and should not be provided by the caller | User identifier. This field is deprecated and will be ignored — the service resolves user identity from the authenticated session. |
| `assetIds` | list<string> | body | no | length ..20 | Optional list of asset identifiers to attach to the message |
| `modelTier` | string | body | no |  | Optional model tier selection. Valid values: smart, balanced, fast. Absent or unrecognized values default to balanced. |

Response (`SendMessageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `events` | [SendMessageEvents](shapes-2.md#sendmessageevents) | payload |  | The stream of chat message events |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds or overwrites tags for the specified AWS Ops Agent resource.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws devops-agent tag-resource`
- boto3: `tag_resource` (client `devops-agent`)
- IAM actions: `aidevops:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:aws:aidevops:[a-z0-9-]+:\d{12}:(agentspace\|service\|private-connection)/[a-zA-Z0-9_-]+$` | The ARN of the resource to tag. |
| `tags` | map<string, string> | body | yes |  | Tags to add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes tags from the specified AWS Ops Agent resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws devops-agent untag-resource`
- boto3: `untag_resource` (client `devops-agent`)
- IAM actions: `aidevops:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:aws:aidevops:[a-z0-9-]+:\d{12}:(agentspace\|service\|private-connection)/[a-zA-Z0-9_-]+$` | The ARN of the resource to untag. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | Tag keys to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAgentSpace`

- Updates the information of an existing AgentSpace.
- HTTP: `PATCH /v1/agentspaces/{agentSpaceId}` (success 200)
- CLI: `aws devops-agent update-agent-space`
- boto3: `update_agent_space` (client `devops-agent`)
- IAM actions: `aidevops:UpdateAgentSpace`

Request (`UpdateAgentSpaceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The unique identifier of the AgentSpace |
| `name` | string | body | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$` | The updated name of the AgentSpace. |
| `description` | string | body | no | length 1..1000; pattern `^[\p{L}\p{N}\p{P}\p{S}\p{Z}]+$`; sensitive | The updated description of the AgentSpace. |
| `locale` | string | body | no | length 2..35; pattern `^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$` | The updated locale for the AgentSpace, which determines the language used in agent responses. |
| `preferences` | map<[AgentSpacePreferenceKey](shapes-1.md#agentspacepreferencekey), boolean> | body | no | length ..25 | The preferences to configure on the agent space. When provided, this replaces the full set of configured preferences; preferences not included revert to their default values. When omitted, the current preferences are left unchanged. |
| `awsSourceMode` | [AwsSourceMode](shapes-1.md#awssourcemode) | body | no |  | Specifies whether the AgentSpace's Amazon Web Services source configuration targets an individual Amazon Web Services account or an Amazon Web Services Organization. Use this parameter to switch an existing AgentSpace between source modes. |

Response (`UpdateAgentSpaceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSpace` | [AgentSpace](shapes-1.md#agentspace) | body |  |  |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateApprovalAction`

- Updates an approval request with the terminal decision (APPROVED or REJECTED). A single operation handles both verbs via the action enum.
- HTTP: `POST /agents/agent-space/{agentSpaceId}/approvals/{approvalId}/update-action`
- CLI: `aws devops-agent update-approval-action`
- boto3: `update_approval_action` (client `devops-agent`)
- IAM actions: `aidevops:UpdateApprovalAction`

Request (`UpdateApprovalActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The agent space identifier — multi-tenant workspace scope. Bound from the request URI. |
| `approvalId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-7[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | Identifier of the approval request being resolved. A UUID. Bound from the request URI. |
| `action` | [ApprovalActionType](shapes-1.md#approvalactiontype) | body | yes |  | The action to take on the approval request — APPROVED or REJECTED. |
| `finalPattern` | [ApprovalPattern](shapes-1.md#approvalpattern) | body | no |  | The finalized pattern (tool + argumentPins) that scopes the approval. Required when `action` is APPROVED; must be absent when `action` is REJECTED. The pattern narrows, and must not widen, the invocation originally requested by the agent. This cross-field invariant is enforced by service-side validation. |
| `reason` | string | body | no | length ..1024 | Optional free-text rationale for the decision. Permitted when `action` is REJECTED; ignored when `action` is APPROVED. |
| `ttlSeconds` | integer | body | no | range 1..14400 | Approval lifetime in seconds, starting from when the decision is submitted. Required when `action` is APPROVED AND `singleUse` is false; must be absent when `action` is REJECTED or when `singleUse` is true (a single-use approval backs one executed action and the redemption window collapses). Cross-field invariants are enforced by service-side validation; the @range bound here is the operation-boundary check that always applies (a maximum of 4 hours). |
| `singleUse` | boolean | body | no |  | Whether the approved action backs a single executed tool call (true) or is reusable within ttlSeconds (false). Required when `action` is APPROVED; must be absent when `action` is REJECTED. When true, ttlSeconds must be absent (the redemption window collapses to the single use). When false, ttlSeconds is required and bounds the reuse window. Cross-field invariants are enforced by service-side validation. |

Response (`UpdateApprovalActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `approvalId` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-7[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | Identifier of the approval request that was resolved. Echoed back so the client can correlate the response with the request. |
| `status` | [ApprovalStatus](shapes-1.md#approvalstatus) | body |  | Lifecycle status of the approval request immediately after submission. Expected post-submission states are APPROVED (when the action is APPROVED) or REJECTED (when the action is REJECTED); PENDING is not returned from this operation, and REVOKED and REDEEMED are reachable only via subsequent reads. |
| `expiresAt` | timestamp | body |  | Absolute timestamp at which the approval expires. Set when status is APPROVED (computed as the submission time plus ttlSeconds); absent when status is REJECTED. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAsset`

- Updates an asset in the specified agent space
- HTTP: `PATCH /asset/agent-space/{agentSpaceId}/assets/{assetId}` (success 200)
- CLI: `aws devops-agent update-asset`
- boto3: `update_asset` (client `devops-agent`)
- IAM actions: `aidevops:UpdateAsset`

Request (`UpdateAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentSpaceId` | string | uri | yes | length 1..2048 | The unique identifier for the agent space containing the asset |
| `assetId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the asset to update |
| `metadata` | document | body | no |  | Metadata fields to update. Only the fields present in this document are updated. Omitted fields retain their current values. |
| `content` | [AssetContent](shapes-1.md#assetcontent) | body | no |  | Optional content update. A single file adds or replaces one file; a zip replaces all files; a sourceUrl re-syncs from the original source. |
| `clientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier used for idempotent asset update |

Response (`UpdateAssetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `asset` | [Asset](shapes-1.md#asset) | body |  | The asset object |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/devops-agent/service/2026-01-01/devops-agent-2026-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateChat`: `userId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "userId is managed by the service and should not be provided by the caller", since "2026-04-15").
- Deprecated: input members of the operation `ListChats`: `userId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "userId is managed by the service and should not be provided by the caller", since "2026-04-15").
- Deprecated: input members of the operation `SendMessage`: `userId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "userId is managed by the service and should not be provided by the caller", since "2026-04-15").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-agent.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateAsset`: `aidevops:CreateAsset` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_CreateAsset.html) | `CreateAssetFile`: `aidevops:CreateAssetFile` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_CreateAssetFile.html) | `CreateBacklogTask`: `aidevops:CreateBacklogTask` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_CreateBacklogTask.html) | `CreateChat`: `aidevops:CreateChat` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_CreateChat.html) | `CreateTrigger`: `aidevops:CreateTrigger` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_CreateTrigger.html) | `DeleteAsset`: `aidevops:DeleteAsset` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_DeleteAsset.html) | `DeleteAssetFile`: `aidevops:DeleteAssetFile` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_DeleteAssetFile.html) | `DeleteTrigger`: `aidevops:DeleteTrigger` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_DeleteTrigger.html) | `GetAccountUsage`: `aidevops:GetAccountUsage` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_GetAccountUsage.html) | `GetAsset`: `aidevops:GetAsset` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_GetAsset.html) | `GetAssetContent`: `aidevops:GetAssetContent` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_GetAssetContent.html) | `GetAssetFile`: `aidevops:GetAssetFile` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_GetAssetFile.html) | `GetBacklogTask`: `aidevops:GetBacklogTask` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_GetBacklogTask.html) | `GetRecommendation`: `aidevops:GetRecommendation` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_GetRecommendation.html) | `GetTrigger`: `aidevops:GetTrigger` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_GetTrigger.html) | `ListAssetFiles`: `aidevops:ListAssetFiles` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListAssetFiles.html) | `ListAssetTypes`: `aidevops:ListAssetTypes` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListAssetTypes.html) | `ListAssetVersions`: `aidevops:ListAssetVersions` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListAssetVersions.html) | `ListAssets`: `aidevops:ListAssets` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListAssets.html) | `ListBacklogTasks`: `aidevops:ListBacklogTasks` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListBacklogTasks.html) | `ListChats`: `aidevops:ListChats` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListChats.html) | `ListExecutions`: `aidevops:ListExecutions` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListExecutions.html) | `ListGoals`: `aidevops:ListGoals` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListGoals.html) | `ListJournalRecords`: `aidevops:ListJournalRecords` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListJournalRecords.html) | `ListPendingMessages`: `aidevops:ListPendingMessages` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListPendingMessages.html) | `ListRecommendations`: `aidevops:ListRecommendations` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListRecommendations.html) | `ListTriggers`: `aidevops:ListTriggers` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_ListTriggers.html) | `SendMessage`: `aidevops:SendMessage` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_SendMessage.html) | `UpdateApprovalAction`: `aidevops:UpdateApprovalAction` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_UpdateApprovalAction.html) | `UpdateAsset`: `aidevops:UpdateAsset` (linked to https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_UpdateAsset.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/devops-agent/2026-01-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/devops-agent/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
