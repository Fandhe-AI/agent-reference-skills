---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control operations (bedrock-agentcore-control) (part 3/4)

## Signature / Usage

Operations of `bedrock-agentcore-control` (sdkId `Bedrock AgentCore Control`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetRegistryRecord`, built from the `smithy.api#http` trait; no values or body.

```http
GET /registries/{registryId}/records/{recordId} HTTP/1.1
```

## Options / Props

### `GetRegistryRecord`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Retrieves information about a specific registry record.
- HTTP: `GET /registries/{registryId}/records/{recordId}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_registry_record` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetRegistryRecord`
- Read-only

Request (`GetRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to retrieve. You can specify either the Amazon Resource Name (ARN) or the ID of the record. |

Response (`GetRegistryRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry that contains the record. |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `name` | string | body | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | The name of the registry record. |
| `description` | string | body | length 1..4096; sensitive | The description of the registry record. |
| `descriptorType` | [DescriptorType](shapes-1.md#descriptortype) | body |  | The descriptor type of the registry record. Possible values are `MCP`, `A2A`, `CUSTOM`, and `AGENT_SKILLS`. |
| `descriptors` | [Descriptors](shapes-4.md#descriptors) | body |  | The descriptor-type-specific configuration containing the resource schema and metadata. For details, see the `Descriptors` data type. |
| `recordVersion` | string | body | length 1..255; pattern `^[a-zA-Z0-9.-]+$` | The version of the registry record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | body |  | The current status of the registry record. Possible values include `CREATING`, `DRAFT`, `APPROVED`, `PENDING_APPROVAL`, `REJECTED`, `DEPRECATED`, `UPDATING`, `CREATE_FAILED`, and `UPDATE_FAILED`. A record transitions from `CREATING` to `DRAFT`, then to `PENDING_APPROVAL` (via `SubmitRegistryRecordForApproval`), and finally to `APPROVED` upon approval. |
| `createdAt` | timestamp | body |  | The timestamp when the registry record was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the registry record was last updated. |
| `statusReason` | string | body |  | The reason for the current status, typically set when the status is a failure state. |
| `synchronizationType` | [SynchronizationType](shapes-4.md#synchronizationtype) | body |  | The type of synchronization used for this record. |
| `synchronizationConfiguration` | [SynchronizationConfiguration](shapes-4.md#synchronizationconfiguration) | body |  | The configuration for synchronizing registry record metadata from an external source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetResourcePolicy`

- Retrieves the resource-based policy for a specified resource.<br>Note:<br>This feature is currently available only for AgentCore Runtime and Gateway.
- HTTP: `GET /resourcepolicy/{resourceArn}` (success 200)
- CLI: `aws bedrock-agentcore-control get-resource-policy`
- boto3: `get_resource_policy` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011 | The Amazon Resource Name (ARN) of the resource for which to retrieve the resource policy. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length 1..20480 | The resource policy associated with the specified resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetTokenVault`

- Retrieves information about a token vault.
- HTTP: `POST /identities/get-token-vault`
- CLI: `aws bedrock-agentcore-control get-token-vault`
- boto3: `get_token_vault` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetTokenVault`
- Read-only

Request (`GetTokenVaultRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tokenVaultId` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier of the token vault to retrieve. |

Response (`GetTokenVaultResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tokenVaultId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the token vault. |
| `kmsConfiguration` | [KmsConfiguration](shapes-2.md#kmsconfiguration) | body |  | The KMS configuration for the token vault. |
| `lastModifiedDate` | timestamp | body |  | The timestamp when the token vault was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `GetWorkloadIdentity`

- Retrieves information about a workload identity.
- HTTP: `POST /identities/GetWorkloadIdentity`
- CLI: `aws bedrock-agentcore-control get-workload-identity`
- boto3: `get_workload_identity` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:GetWorkloadIdentity`
- Read-only

Request (`GetWorkloadIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity to retrieve. |

Response (`GetWorkloadIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload identity. |
| `workloadIdentityArn` | string | body | length 1..1024 | The Amazon Resource Name (ARN) of the workload identity. |
| `allowedResourceOauth2ReturnUrls` | list<string> | body |  | The list of allowed OAuth2 return URLs for resources associated with this workload identity. |
| `createdTime` | timestamp | body |  | The timestamp when the workload identity was created. |
| `lastUpdatedTime` | timestamp | body |  | The timestamp when the workload identity was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListAgentInsightStores`

- Lists the account's service-defined default Agent Insight Store. The singleton backing state may be initialized on first access.
- HTTP: `POST /agent-insight-stores`
- CLI: `aws bedrock-agentcore-control list-agent-insight-stores`
- boto3: `list_agent_insight_stores` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListAgentInsightStores`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentInsightStores`
- Read-only

Request (`ListAgentInsightStoresRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..2048 | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |

Response (`ListAgentInsightStoresResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentInsightStores` | list<[AgentInsightStoreSummary](shapes-1.md#agentinsightstoresummary)> | body |  | The Agent Insight Store summaries. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListAgentRuntimeEndpoints`

- Lists all endpoints for a specific Amazon Secure Agent.
- HTTP: `POST /runtimes/{agentRuntimeId}/runtime-endpoints/` (success 200)
- CLI: `aws bedrock-agentcore-control list-agent-runtime-endpoints`
- boto3: `list_agent_runtime_endpoints` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListAgentRuntimeEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `runtimeEndpoints`
- Read-only

Request (`ListAgentRuntimeEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime to list endpoints for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Response (`ListAgentRuntimeEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `runtimeEndpoints` | list<[AgentRuntimeEndpoint](shapes-1.md#agentruntimeendpoint)> | body |  | The list of AgentCore Runtime endpoints. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListAgentRuntimeVersions`

- Lists all versions of a specific Amazon Secure Agent.
- HTTP: `POST /runtimes/{agentRuntimeId}/versions/` (success 200)
- CLI: `aws bedrock-agentcore-control list-agent-runtime-versions`
- boto3: `list_agent_runtime_versions` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListAgentRuntimeVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentRuntimes`
- Read-only

Request (`ListAgentRuntimeVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentRuntimeId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the AgentCore Runtime to list versions for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Response (`ListAgentRuntimeVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimes` | list<[AgentRuntime](shapes-1.md#agentruntime)> | body |  | The list of AgentCore Runtime versions. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListAgentRuntimeVersionsByCapacityProvider`

- Lists the agent runtime versions that are associated with a capacity provider. Use this operation to identify the runtimes you must disassociate before you can delete the capacity provider. Results are paginated; use the `nextToken` parameter to retrieve additional results.
- HTTP: `POST /capacity-providers/{capacityProviderId}/runtime-versions` (success 200)
- CLI: `aws bedrock-agentcore-control list-agent-runtime-versions-by-capacity-provider`
- boto3: `list_agent_runtime_versions_by_capacity_provider` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListAgentRuntimeVersionsByCapacityProvider`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentRuntimes`
- Read-only

Request (`ListAgentRuntimeVersionsByCapacityProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capacityProviderId` | string | uri | yes | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListAgentRuntimeVersionsByCapacityProviderOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimes` | list<[AgentRuntimeVersionSummary](shapes-1.md#agentruntimeversionsummary)> | body |  | The list of agent runtime versions that are associated with the capacity provider. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListAgentRuntimes`

- Lists all Amazon Secure Agents in your account.
- HTTP: `POST /runtimes/` (success 200)
- CLI: `aws bedrock-agentcore-control list-agent-runtimes`
- boto3: `list_agent_runtimes` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListAgentRuntimes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentRuntimes`
- Read-only

Request (`ListAgentRuntimesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Response (`ListAgentRuntimesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentRuntimes` | list<[AgentRuntime](shapes-1.md#agentruntime)> | body |  | The list of AgentCore Runtime resources. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListApiKeyCredentialProviders`

- Lists all API key credential providers in your account.
- HTTP: `POST /identities/ListApiKeyCredentialProviders`
- CLI: `aws bedrock-agentcore-control list-api-key-credential-providers`
- boto3: `list_api_key_credential_providers` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListApiKeyCredentialProviders`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `credentialProviders`
- Read-only

Request (`ListApiKeyCredentialProvidersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | Pagination token. |
| `maxResults` | integer | body | no | range 1..100; model default `10` | Maximum number of results to return. |

Response (`ListApiKeyCredentialProvidersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviders` | list<[ApiKeyCredentialProviderItem](shapes-1.md#apikeycredentialprovideritem)> | body |  | The list of API key credential providers. |
| `nextToken` | string | body |  | Pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListBrowserProfiles`

- Lists all browser profiles in your account.
- HTTP: `POST /browser-profiles` (success 200)
- CLI: `aws bedrock-agentcore-control list-browser-profiles`
- boto3: `list_browser_profiles` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListBrowserProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `profileSummaries`
- Read-only

Request (`ListBrowserProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |
| `name` | string | body | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the browser profile to filter results by. |

Response (`ListBrowserProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileSummaries` | list<[BrowserProfileSummary](shapes-1.md#browserprofilesummary)> | body |  | The list of browser profile summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListBrowsers`

- Lists all custom browsers in your account.
- HTTP: `POST /browsers` (success 200)
- CLI: `aws bedrock-agentcore-control list-browsers`
- boto3: `list_browsers` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListBrowsers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `browserSummaries`
- Read-only

Request (`ListBrowsersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. The default value is 10. The maximum value is 50. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `type` | [ResourceType](shapes-3.md#resourcetype) | query `type` | no |  | The type of browsers to list. If not specified, all browser types are returned. |

Response (`ListBrowsersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserSummaries` | list<[BrowserSummary](shapes-1.md#browsersummary)> | body |  | The list of browser summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListCapacityProviders`

- Lists the capacity providers in your account and returns summary information for each one. To retrieve the full configuration for a specific capacity provider, use `GetCapacityProvider`. Results are paginated; use the `nextToken` parameter to retrieve additional results.
- HTTP: `POST /capacity-providers` (success 200)
- CLI: `aws bedrock-agentcore-control list-capacity-providers`
- boto3: `list_capacity_providers` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListCapacityProviders`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `capacityProviders`
- Read-only

Request (`ListCapacityProvidersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListCapacityProvidersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacityProviders` | list<[CapacityProviderSummary](shapes-1.md#capacityprovidersummary)> | body |  | The list of capacity provider summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListCodeInterpreters`

- Lists all custom code interpreters in your account.
- HTTP: `POST /code-interpreters` (success 200)
- CLI: `aws bedrock-agentcore-control list-code-interpreters`
- boto3: `list_code_interpreters` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListCodeInterpreters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `codeInterpreterSummaries`
- Read-only

Request (`ListCodeInterpretersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |
| `type` | [ResourceType](shapes-3.md#resourcetype) | query `type` | no |  | The type of code interpreters to list. |

Response (`ListCodeInterpretersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterSummaries` | list<[CodeInterpreterSummary](shapes-1.md#codeinterpretersummary)> | body |  | The list of code interpreter summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListConfigurationBundleVersions`

- Lists all versions of a configuration bundle, with optional filtering by branch name or creation source.
- HTTP: `POST /configuration-bundles/{bundleId}/versions`
- CLI: `aws bedrock-agentcore-control list-configuration-bundle-versions`
- boto3: `list_configuration_bundle_versions` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListConfigurationBundleVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `versions`
- Read-only

Request (`ListConfigurationBundleVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bundleId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the configuration bundle to list versions for. |
| `nextToken` | string | query `nextToken` | no |  | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `filter` | [VersionFilter](shapes-5.md#versionfilter) | body | no |  | An optional filter for listing versions, including branch name, creation source, and whether to return only the latest version per branch. |

Response (`ListConfigurationBundleVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `versions` | list<[ConfigurationBundleVersionSummary](shapes-5.md#configurationbundleversionsummary)> | body |  | The list of configuration bundle version summaries. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListConfigurationBundles`

- Lists all configuration bundles in the account.
- HTTP: `POST /configuration-bundles`
- CLI: `aws bedrock-agentcore-control list-configuration-bundles`
- boto3: `list_configuration_bundles` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListConfigurationBundles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `bundles`
- Read-only

Request (`ListConfigurationBundlesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |

Response (`ListConfigurationBundlesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `bundles` | list<[ConfigurationBundleSummary](shapes-1.md#configurationbundlesummary)> | body |  | The list of configuration bundle summaries. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListConsentPortals`

- Lists all of the consent portals in your account.
- HTTP: `POST /identities/ListConsentPortals`
- CLI: `aws bedrock-agentcore-control list-consent-portals`
- boto3: `list_consent_portals` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListConsentPortals`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `consentPortals`
- Read-only

Request (`ListConsentPortalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of consent portals to return in a single call. |
| `nextToken` | string | body | no |  | A token to retrieve the next page of results. Use the value returned in a previous response to request the next page. |

Response (`ListConsentPortalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `consentPortals` | list<[ConsentPortalSummary](shapes-1.md#consentportalsummary)> | body |  | The list of consent portals. |
| `nextToken` | string | body |  | The token to use in a subsequent request to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListDatasetExamples`

- Returns paginated examples from the dataset. The server embeds the resolved version in the pagination token. Once pagination begins, all subsequent pages are pinned to that version regardless of concurrent mutations. A request with a pagination token can omit `datasetVersion`. If it sets a version that differs from the token's version, the request fails with a `ValidationException`.
- HTTP: `POST /datasets/{datasetId}/examples/list` (success 200)
- CLI: `aws bedrock-agentcore-control list-dataset-examples`
- boto3: `list_dataset_examples` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListDatasetExamples`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `examples`
- Read-only

Request (`ListDatasetExamplesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `datasetVersion` | string | body | no | pattern `^(DRAFT\|[0-9]+)$` | Version to paginate: "DRAFT" or a version number. Defaults to DRAFT if absent on the first request. With a pagination token, the version comes from the token: you can omit this member, and a value that differs from the token's version is rejected with a `ValidationException`. |
| `filter` | [ListDatasetExamplesFilter](shapes-2.md#listdatasetexamplesfilter) | body | no |  | A filter to apply to the examples. |
| `maxResults` | integer | body | no | range 1..1000 | Maximum number of examples to return per page. |
| `nextToken` | string | body | no | length ..2048 | The token for the next page of results. |

Response (`ListDatasetExamplesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | body | pattern `^arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:dataset/[a-zA-Z0-9_-]{1,110}$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `datasetVersion` | string | body | pattern `^(DRAFT\|[0-9]+)$` | The version returned. |
| `examples` | list<document> | body |  | Paginated example content. Each element is a JSON object containing at least an `exampleId` field plus the schema-specific content fields. |
| `nextToken` | string | body |  | The token for the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListDatasetVersions`

- Lists all published versions of a dataset, sorted by version number descending (newest first). Does not include the DRAFT working copy.
- HTTP: `POST /datasets/{datasetId}/versions/list` (success 200)
- CLI: `aws bedrock-agentcore-control list-dataset-versions`
- boto3: `list_dataset_versions` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListDatasetVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `versions`
- Read-only

Request (`ListDatasetVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `filter` | [ListDatasetVersionsFilter](shapes-2.md#listdatasetversionsfilter) | body | no |  | A filter to apply to the dataset versions. |
| `nextToken` | string | body | no | length ..2048 | The token for the next page of results. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of versions to return per page. |

Response (`ListDatasetVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `versions` | list<[DatasetVersionSummary](shapes-1.md#datasetversionsummary)> | body |  | The list of published dataset versions. |
| `nextToken` | string | body |  | The token for the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListDatasets`

- Lists all datasets in the caller's account, paginated.
- HTTP: `POST /datasets/list` (success 200)
- CLI: `aws bedrock-agentcore-control list-datasets`
- boto3: `list_datasets` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListDatasets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `datasets`
- Read-only

Request (`ListDatasetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [ListDatasetsFilter](shapes-2.md#listdatasetsfilter) | body | no |  | A filter to apply to the datasets. |
| `nextToken` | string | body | no | length ..2048 | The token for the next page of results. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of datasets to return per page. |

Response (`ListDatasetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasets` | list<[DatasetSummary](shapes-1.md#datasetsummary)> | body |  | The list of datasets. |
| `nextToken` | string | body |  | The token for the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListEvaluators`

- Lists all available evaluators, including both builtin evaluators provided by the service and custom evaluators created by the user.
- HTTP: `POST /evaluators`
- CLI: `aws bedrock-agentcore-control list-evaluators`
- boto3: `list_evaluators` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListEvaluators`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `evaluators`
- Read-only

Request (`ListEvaluatorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of evaluators to return in a single response. |

Response (`ListEvaluatorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evaluators` | list<[EvaluatorSummary](shapes-3.md#evaluatorsummary)> | body |  | The list of evaluator summaries containing basic information about each evaluator. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListGatewayRateLimits`

- Lists all rate limits for a gateway. Results are paginated. Use the `nextToken` parameter to retrieve additional results.
- HTTP: `GET /gateways/{gatewayIdentifier}/rate-limits` (success 200)
- CLI: `aws bedrock-agentcore-control list-gateway-rate-limits`
- boto3: `list_gateway_rate_limits` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListGatewayRateLimits`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `rateLimits`
- Read-only

Request (`ListGatewayRateLimitsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the gateway. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token to use to retrieve the next page of results. Use the value returned in a previous `ListGatewayRateLimits` response. |

Response (`ListGatewayRateLimitsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rateLimits` | list<[GatewayRateLimitDetail](shapes-3.md#gatewayratelimitdetail)> | body |  | The list of rate limits for the gateway. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for the next page of results. If this value is absent, there are no more results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListGatewayRules`

- Lists all rules for a gateway.
- HTTP: `GET /gateways/{gatewayIdentifier}/rules` (success 200)
- CLI: `aws bedrock-agentcore-control list-gateway-rules`
- boto3: `list_gateway_rules` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListGatewayRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `gatewayRules`
- Read-only

Request (`ListGatewayRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway to list rules for. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The pagination token from a previous request. |

Response (`ListGatewayRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayRules` | list<[GatewayRuleDetail](shapes-5.md#gatewayruledetail)> | body |  | The list of gateway rules. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The pagination token to use in a subsequent request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListGatewayTargets`

- Lists all targets for a specific gateway.
- HTTP: `GET /gateways/{gatewayIdentifier}/targets/` (success 200)
- CLI: `aws bedrock-agentcore-control list-gateway-targets`
- boto3: `list_gateway_targets` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListGatewayTargets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListGatewayTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The identifier of the gateway to list targets for. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListGatewayTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[TargetSummary](shapes-4.md#targetsummary)> | body |  | The list of gateway target summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListGateways`

- Lists all gateways in the account.
- HTTP: `GET /gateways/` (success 200)
- CLI: `aws bedrock-agentcore-control list-gateways`
- boto3: `list_gateways` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListGateways`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListGatewaysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListGatewaysResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[GatewaySummary](shapes-2.md#gatewaysummary)> | body |  | The list of gateway summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListHarnessEndpoints`

- Operation to list the endpoints of a harness.
- HTTP: `GET /harnesses/{harnessId}/endpoints` (success 200)
- CLI: `aws bedrock-agentcore-control list-harness-endpoints`
- boto3: `list_harness_endpoints` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListHarnessEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `endpoints`
- Read-only

Request (`ListHarnessEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness whose endpoints are listed. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. |

Response (`ListHarnessEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoints` | list<[HarnessEndpoint](shapes-2.md#harnessendpoint)> | body |  | The list of harness endpoints. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListHarnessVersions`

- Operation to list the versions of a Harness.
- HTTP: `GET /harnesses/{harnessId}/versions` (success 200)
- CLI: `aws bedrock-agentcore-control list-harness-versions`
- boto3: `list_harness_versions` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListHarnessVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `harnessVersions`
- Read-only

Request (`ListHarnessVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ID of the harness whose versions are listed. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. |

Response (`ListHarnessVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `harnessVersions` | list<[HarnessVersionSummary](shapes-2.md#harnessversionsummary)> | body |  | The list of harness version summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListHarnesses`

- Operation to list harnesses.
- HTTP: `GET /harnesses` (success 200)
- CLI: `aws bedrock-agentcore-control list-harnesses`
- boto3: `list_harnesses` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListHarnesses`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `harnesses`
- Read-only

Request (`ListHarnessesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. |

Response (`ListHarnessesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `harnesses` | list<[HarnessSummary](shapes-2.md#harnesssummary)> | body |  | The list of harness summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListMemories`

- Lists the available Amazon Bedrock AgentCore Memory resources in the current Amazon Web Services Region.
- HTTP: `POST /memories/`
- CLI: `aws bedrock-agentcore-control list-memories`
- boto3: `list_memories` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListMemories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `memories`
- Read-only

Request (`ListMemoriesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of results to return in a single call. The default value is 10. The maximum value is 50. |
| `nextToken` | string | body | no |  | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListMemoriesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memories` | list<[MemorySummary](shapes-2.md#memorysummary)> | body |  | The list of AgentCore Memory resource summaries. |
| `nextToken` | string | body |  | A token to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-4.md#serviceexception), [`ThrottledException`](shapes-4.md#throttledexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListOauth2CredentialProviders`

- Lists all OAuth2 credential providers in your account.
- HTTP: `POST /identities/ListOauth2CredentialProviders`
- CLI: `aws bedrock-agentcore-control list-oauth2-credential-providers`
- boto3: `list_oauth2_credential_providers` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListOauth2CredentialProviders`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `credentialProviders`
- Read-only

Request (`ListOauth2CredentialProvidersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | Pagination token. |
| `maxResults` | integer | body | no | range 1..20; model default `10` | Maximum number of results to return. |

Response (`ListOauth2CredentialProvidersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviders` | list<[Oauth2CredentialProviderItem](shapes-2.md#oauth2credentialprovideritem)> | body |  | The list of OAuth2 credential providers. |
| `nextToken` | string | body |  | Pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListOnlineEvaluationConfigs`

- Lists all online evaluation configurations in the account, providing summary information about each configuration's status and settings.
- HTTP: `POST /online-evaluation-configs`
- CLI: `aws bedrock-agentcore-control list-online-evaluation-configs`
- boto3: `list_online_evaluation_configs` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListOnlineEvaluationConfigs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `onlineEvaluationConfigs`
- Read-only

Request (`ListOnlineEvaluationConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of online evaluation configurations to return in a single response. |

Response (`ListOnlineEvaluationConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `onlineEvaluationConfigs` | list<[OnlineEvaluationConfigSummary](shapes-3.md#onlineevaluationconfigsummary)> | body |  | The list of online evaluation configuration summaries containing basic information about each configuration. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPaymentConnectors`

- Lists all payment connectors for a specified payment manager.
- HTTP: `POST /payments/managers/{paymentManagerId}/connectors-list` (success 200)
- CLI: `aws bedrock-agentcore-control list-payment-connectors`
- boto3: `list_payment_connectors` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPaymentConnectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `paymentConnectors`
- Read-only

Request (`ListPaymentConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment manager whose connectors to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListPaymentConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentConnectors` | list<[PaymentConnectorSummary](shapes-3.md#paymentconnectorsummary)> | body |  | The list of payment connector summaries. For details about the fields in each summary, see the `PaymentConnectorSummary` data type. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPaymentCredentialProviders`

- Lists all payment credential providers in the account.
- HTTP: `POST /identities/ListPaymentCredentialProviders`
- CLI: `aws bedrock-agentcore-control list-payment-credential-providers`
- boto3: `list_payment_credential_providers` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPaymentCredentialProviders`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `credentialProviders`
- Read-only

Request (`ListPaymentCredentialProvidersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | Pagination token. |
| `maxResults` | integer | body | no | range 1..20; model default `10` | Maximum number of results to return. |

Response (`ListPaymentCredentialProvidersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `credentialProviders` | list<[PaymentCredentialProviderItem](shapes-3.md#paymentcredentialprovideritem)> | body |  | The list of payment credential providers. |
| `nextToken` | string | body |  | Pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPaymentManagers`

- Lists all payment managers in the account.
- HTTP: `POST /payments/managers-list` (success 200)
- CLI: `aws bedrock-agentcore-control list-payment-managers`
- boto3: `list_payment_managers` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPaymentManagers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `paymentManagers`
- Read-only

Request (`ListPaymentManagersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListPaymentManagersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentManagers` | list<[PaymentManagerSummary](shapes-3.md#paymentmanagersummary)> | body |  | The list of payment manager summaries. For details about the fields in each summary, see the `PaymentManagerSummary` data type. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPolicies`

- Retrieves a list of policies within the AgentCore Policy engine. This operation supports pagination and filtering to help administrators manage and discover policies across policy engines. Results can be filtered by policy engine or resource associations.
- HTTP: `GET /policy-engines/{policyEngineId}/policies` (success 200)
- CLI: `aws bedrock-agentcore-control list-policies`
- boto3: `list_policies` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `policies`, pageSize `maxResults`
- Read-only

Request (`ListPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token returned from a previous [ListPolicies](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicies.html) call. Use this token to retrieve the next page of results when the response is paginated. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policies to return in a single response. If not specified, the default is 10 policies per page, with a maximum of 100 per page. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine whose policies to retrieve. |
| `targetResourceScope` | string | query `targetResourceScope` | no | length 20..1011 | Optional filter to list policies that apply to a specific resource scope or resource type. This helps narrow down policy results to those relevant for particular Amazon Web Services resources, agent tools, or operational contexts within the policy engine ecosystem. |

Response (`ListPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policies` | list<[Policy](shapes-3.md#policy)> | body | length 0..100 | An array of policy objects that match the specified criteria. Each policy object contains the policy metadata, status, and key identifiers for further operations. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token that can be used in subsequent ListPolicies calls to retrieve additional results. This token is only present when there are more results available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPolicyEngineSummaries`

- Retrieves a paginated list of metadata-only policy engine summaries without decrypting customer content. This lightweight read operation returns resource identifiers, status, and timestamps for each policy engine, but does not include descriptions or status reasons. Because this operation does not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.
- HTTP: `GET /policy-engine-summaries` (success 200)
- CLI: `aws bedrock-agentcore-control list-policy-engine-summaries`
- boto3: `list_policy_engine_summaries` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPolicyEngineSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `policyEngines`, pageSize `maxResults`
- Read-only

Request (`ListPolicyEngineSummariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token returned from a previous [ListPolicyEngineSummaries](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyEngineSummaries.html) call. Use this token to retrieve the next page of results when the response is paginated. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policy engine summaries to return in a single response. |

Response (`ListPolicyEngineSummariesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngines` | list<[PolicyEngineSummary](shapes-3.md#policyenginesummary)> | body | length 0..100 | An array of policy engine summary objects that exist in the account. Each summary contains resource identifiers, status, and timestamps without customer-encrypted content. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token that can be used in subsequent [ListPolicyEngineSummaries](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyEngineSummaries.html) calls to retrieve additional results. This token is only present when there are more results available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPolicyEngines`

- Retrieves a list of policy engines within the AgentCore Policy system. This operation supports pagination to help administrators discover and manage policy engines across their account. Each policy engine serves as a container for related policies.
- HTTP: `GET /policy-engines` (success 200)
- CLI: `aws bedrock-agentcore-control list-policy-engines`
- boto3: `list_policy_engines` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPolicyEngines`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `policyEngines`, pageSize `maxResults`
- Read-only

Request (`ListPolicyEnginesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token returned from a previous [ListPolicyEngines](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyEngines.html) call. Use this token to retrieve the next page of results when the response is paginated. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policy engines to return in a single response. If not specified, the default is 10 policy engines per page, with a maximum of 100 per page. |

Response (`ListPolicyEnginesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngines` | list<[PolicyEngine](shapes-3.md#policyengine)> | body | length 0..100 | An array of policy engine objects that exist in the account. Each policy engine object contains the engine metadata, status, and key identifiers for further operations. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token that can be used in subsequent [ListPolicyEngines](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyEngines.html) calls to retrieve additional results. This token is only present when there are more results available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPolicyGenerationAssets`

- Retrieves a list of generated policy assets from a policy generation request within the AgentCore Policy system. This operation returns the actual Dogwood policies and related artifacts produced by the AI-powered policy generation process, allowing users to review and select from multiple generated policy options.
- HTTP: `GET /policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}/assets`
- CLI: `aws bedrock-agentcore-control list-policy-generation-assets`
- boto3: `list_policy_generation_assets` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPolicyGenerationAssets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `policyGenerationAssets`, pageSize `maxResults`
- Read-only

Request (`ListPolicyGenerationAssetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyGenerationId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy generation request whose assets are to be retrieved. This must be a valid generation ID from a previous [StartPolicyGeneration](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_StartPolicyGeneration.html) call that has completed processing. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier of the policy engine associated with the policy generation request. This provides the context for the generation operation and ensures assets are retrieved from the correct policy engine. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token returned from a previous [ListPolicyGenerationAssets](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyGenerationAssets.html) call. Use this token to retrieve the next page of assets when the response is paginated due to large numbers of generated policy options. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policy generation assets to return in a single response. If not specified, the default is 10 assets per page, with a maximum of 100 per page. This helps control response size when dealing with policy generations that produce many alternative policy options. |

Response (`ListPolicyGenerationAssetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyGenerationAssets` | list<[PolicyGenerationAsset](shapes-3.md#policygenerationasset)> | body |  | An array of generated policy assets including Dogwood policies and related artifacts from the AI-powered policy generation process. Each asset represents a different policy option or variation generated from the original natural language input. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token that can be used in subsequent [ListPolicyGenerationAssets](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyGenerationAssets.html) calls to retrieve additional assets. This token is only present when there are more generated policy assets available beyond the current response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPolicyGenerationSummaries`

- Retrieves a paginated list of metadata-only policy generation summaries within a policy engine without decrypting customer content. This lightweight read operation returns resource identifiers, status, timestamps, and findings for each policy generation, but does not include status reasons. Because this operation does not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.
- HTTP: `GET /policy-engines/{policyEngineId}/policy-generation-summaries` (success 200)
- CLI: `aws bedrock-agentcore-control list-policy-generation-summaries`
- boto3: `list_policy_generation_summaries` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPolicyGenerationSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `policyGenerations`, pageSize `maxResults`
- Read-only

Request (`ListPolicyGenerationSummariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token returned from a previous [ListPolicyGenerationSummaries](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyGenerationSummaries.html) call. Use this token to retrieve the next page of results when the response is paginated. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policy generation summaries to return in a single response. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine whose policy generation summaries to retrieve. |

Response (`ListPolicyGenerationSummariesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyGenerations` | list<[PolicyGenerationSummary](shapes-3.md#policygenerationsummary)> | body | length 0..100 | An array of policy generation summary objects that match the specified criteria. Each summary contains resource identifiers, status, timestamps, and findings without customer-encrypted content. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token that can be used in subsequent [ListPolicyGenerationSummaries](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyGenerationSummaries.html) calls to retrieve additional results. This token is only present when there are more results available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPolicyGenerations`

- Retrieves a list of policy generation requests within the AgentCore Policy system. This operation supports pagination and filtering to help track and manage AI-powered policy generation operations.
- HTTP: `GET /policy-engines/{policyEngineId}/policy-generations`
- CLI: `aws bedrock-agentcore-control list-policy-generations`
- boto3: `list_policy_generations` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPolicyGenerations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `policyGenerations`, pageSize `maxResults`
- Read-only

Request (`ListPolicyGenerationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token for retrieving additional policy generations when results are paginated. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policy generations to return in a single response. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine whose policy generations to retrieve. |

Response (`ListPolicyGenerationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyGenerations` | list<[PolicyGeneration](shapes-3.md#policygeneration)> | body | length 0..100 | An array of policy generation objects that match the specified criteria. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token for retrieving additional policy generations if more results are available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListPolicySummaries`

- Retrieves a paginated list of metadata-only policy summaries within a policy engine without decrypting customer content. This lightweight read operation returns resource identifiers, status, and timestamps for each policy, but does not include policy definitions, descriptions, or status reasons. Because this operation does not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.
- HTTP: `GET /policy-engines/{policyEngineId}/policy-summaries` (success 200)
- CLI: `aws bedrock-agentcore-control list-policy-summaries`
- boto3: `list_policy_summaries` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListPolicySummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `policies`, pageSize `maxResults`
- Read-only

Request (`ListPolicySummariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token returned from a previous [ListPolicySummaries](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicySummaries.html) call. Use this token to retrieve the next page of results when the response is paginated. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of policy summaries to return in a single response. |
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine whose policy summaries to retrieve. |
| `targetResourceScope` | string | query `targetResourceScope` | no | length 20..1011 | Optional filter to list policy summaries that apply to a specific resource scope or resource type. This helps narrow down results to those relevant for particular Amazon Web Services resources, agent tools, or operational contexts within the policy engine ecosystem. |

Response (`ListPolicySummariesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policies` | list<[PolicySummary](shapes-3.md#policysummary)> | body | length 0..100 | An array of policy summary objects that match the specified criteria. Each summary contains resource identifiers, status, and timestamps without customer-encrypted content. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token that can be used in subsequent [ListPolicySummaries](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicySummaries.html) calls to retrieve additional results. This token is only present when there are more results available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListRegistries`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Lists all registries in the account. You can optionally filter results by status using the `status` parameter, or by authorizer type using the `authorizerType` parameter.
- HTTP: `GET /registries` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_registries` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListRegistries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `registries`
- Read-only

Request (`ListRegistriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `status` | [RegistryStatus](shapes-3.md#registrystatus) | query `status` | no |  | Filter registries by their current status. Possible values include `CREATING`, `READY`, `UPDATING`, `CREATE_FAILED`, `UPDATE_FAILED`, `DELETING`, and `DELETE_FAILED`. |
| `authorizerType` | [RegistryAuthorizerType](shapes-3.md#registryauthorizertype) | query `authorizerType` | no |  | Filter registries by their authorizer type. Possible values are `CUSTOM_JWT` and `AWS_IAM`. For more information about authorizer types, see the `RegistryAuthorizerType` enum. |

Response (`ListRegistriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registries` | list<[RegistrySummary](shapes-3.md#registrysummary)> | body |  | The list of registry summaries. For details about the fields in each summary, see the `RegistrySummary` data type. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListRegistryRecords`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Lists registry records within a registry. You can optionally filter results using the `name`, `status`, and `descriptorType` parameters. When multiple filters are specified, they are combined using AND logic.
- HTTP: `GET /registries/{registryId}/records` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_registry_records` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListRegistryRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `registryRecords`
- Read-only

Request (`ListRegistryRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry to list records from. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `name` | string | query `name` | no | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*$` | Filter registry records by name. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | query `status` | no |  | Filter registry records by their current status. Possible values include `CREATING`, `DRAFT`, `APPROVED`, `PENDING_APPROVAL`, `REJECTED`, `DEPRECATED`, `UPDATING`, `CREATE_FAILED`, and `UPDATE_FAILED`. |
| `descriptorType` | [DescriptorType](shapes-1.md#descriptortype) | query `descriptorType` | no |  | Filter registry records by their descriptor type. Possible values are `MCP`, `A2A`, `CUSTOM`, and `AGENT_SKILLS`. |

Response (`ListRegistryRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryRecords` | list<[RegistryRecordSummary](shapes-3.md#registryrecordsummary)> | body |  | The list of registry record summaries. For details about the fields in each summary, see the `RegistryRecordSummary` data type. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with the specified resource.<br>Note:<br>This feature is currently available only for AgentCore Runtime, Browser, Browser Profile, Code Interpreter tool, and Gateway.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws bedrock-agentcore-control list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `^arn:(?:[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:([a-z-]+/[^/]+)(?:/[a-z-]+/[^/]+)*$` | The Amazon Resource Name (ARN) of the resource for which you want to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ListWorkloadIdentities`

- Lists all workload identities in your account.
- HTTP: `POST /identities/ListWorkloadIdentities`
- CLI: `aws bedrock-agentcore-control list-workload-identities`
- boto3: `list_workload_identities` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ListWorkloadIdentities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workloadIdentities`
- Read-only

Request (`ListWorkloadIdentitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | Pagination token. |
| `maxResults` | integer | body | no | range 1..20; model default `10` | Maximum number of results to return. |

Response (`ListWorkloadIdentitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workloadIdentities` | list<[WorkloadIdentityType](shapes-5.md#workloadidentitytype)> | body |  | The list of workload identities. |
| `nextToken` | string | body |  | Pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `PutResourcePolicy`

- Creates or updates a resource-based policy for a resource with the specified resourceArn.<br>Note:<br>This feature is currently available only for AgentCore Runtime and Gateway.
- HTTP: `PUT /resourcepolicy/{resourceArn}` (success 201)
- CLI: `aws bedrock-agentcore-control put-resource-policy`
- boto3: `put_resource_policy` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011 | The Amazon Resource Name (ARN) of the resource for which to create or update the resource policy. |
| `policy` | string | body | yes | length 1..20480 | The resource policy to create or update. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length 1..20480 | The resource policy that was created or updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `ResetTokenVaultKeyMaterial`

- Resets the key material for a token vault whose customer managed KMS key has been deleted, and re-encrypts the token vault with an Amazon Web Services managed key so that you can use the token vault again.<br>Important:<br>This operation can't be undone. The reset permanently deletes the OAuth2 access tokens and refresh tokens stored in the token vault, including tokens obtained through all supported flows. After the reset, your agents must complete these flows again to get new tokens, and for user-delegated flows your users must authorize access again. The reset doesn't delete your credential providers or their configuration.<br>You can reset a token vault only if its customer managed key has been deleted. If the key still exists, including when it's disabled or scheduled for deletion, this operation returns a `ValidationException`. To use the token vault again, enable the key or cancel its scheduled deletion in KMS. To switch to a different key, use `SetTokenVaultCMK`.
- HTTP: `POST /identities/reset-token-vault-key-material`
- CLI: `aws bedrock-agentcore-control reset-token-vault-key-material`
- boto3: `reset_token_vault_key_material` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:ResetTokenVaultKeyMaterial`

Request (`ResetTokenVaultKeyMaterialRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tokenVaultId` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier of the token vault to reset. To reset your account's default token vault, specify `default`. |

Response (`ResetTokenVaultKeyMaterialResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tokenVaultId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the token vault. |
| `kmsConfiguration` | [KmsConfiguration](shapes-2.md#kmsconfiguration) | body |  | The KMS configuration for the token vault after the reset. The token vault uses an Amazon Web Services managed key. |
| `lastModifiedDate` | timestamp | body |  | The timestamp when the token vault was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `RotatePaymentConnectorCredentials`

- Replaces the service-managed credentials of a payment connector with newly issued credentials.<br>Use this operation only for payment connectors with a `provisionMode` of `QUICK_CREATE`. For payment connectors with a `provisionMode` of `MANUAL`, call `UpdatePaymentCredentialProvider` instead after rotating credentials with the payment provider directly.<br>The rotation finishes before the response is returned, and only one rotation runs at a time for a given payment connector. When it succeeds, the new credential is in effect and the payment connector stays in the `READY` state. When it fails, an error is returned, the payment connector and its existing credential are left unchanged, and you can retry the request.<br>Rotation replaces the credential on the connector's credential provider, so every payment connector that uses that provider is affected. Replace any copy of the previous credential that you use outside AgentCore.
- HTTP: `POST /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}/rotate-credentials` (success 202)
- CLI: `aws bedrock-agentcore-control rotate-payment-connector-credentials`
- boto3: `rotate_payment_connector_credentials` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:RotatePaymentConnectorCredentials`
- Idempotent

Request (`RotatePaymentConnectorCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `paymentManagerId` | string | uri | yes | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the parent payment manager. |
| `paymentConnectorId` | string | uri | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment connector whose credentials you want to rotate. |
| `credentialsToRotate` | [CredentialRotationConfig](shapes-1.md#credentialrotationconfig) | body | yes |  | The credentials to rotate. Specify the member that matches the payment connector's `type`. Each credential that you select is rotated independently. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`RotatePaymentConnectorCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentConnectorId` | string | body | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the payment connector. |
| `paymentManagerId` | string | body | length 12..211; pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The unique identifier of the parent payment manager. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the payment connector was last updated, which is when the rotation completed. |
| `status` | [PaymentConnectorStatus](shapes-3.md#paymentconnectorstatus) | body |  | The current status of the payment connector, which is `READY` after a successful rotation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `SetTokenVaultCMK`

- Sets the customer master key (CMK) for a token vault.
- HTTP: `POST /identities/set-token-vault-cmk`
- CLI: `aws bedrock-agentcore-control set-token-vault-cmk`
- boto3: `set_token_vault_cmk` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:SetTokenVaultCMK`

Request (`SetTokenVaultCMKRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tokenVaultId` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier of the token vault to update. |
| `kmsConfiguration` | [KmsConfiguration](shapes-2.md#kmsconfiguration) | body | yes |  | The KMS configuration for the token vault, including the key type and KMS key ARN. |

Response (`SetTokenVaultCMKResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tokenVaultId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the token vault. |
| `kmsConfiguration` | [KmsConfiguration](shapes-2.md#kmsconfiguration) | body |  | The KMS configuration for the token vault. |
| `lastModifiedDate` | timestamp | body |  | The timestamp when the token vault was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-5.md#validationexception)

### `StartPolicyGeneration`

- Initiates the AI-powered generation of Dogwood policies from natural language descriptions within the AgentCore Policy system. This feature enables both technical and non-technical users to create policies by describing their authorization requirements in plain English, which is then automatically translated into formal Dogwood policy statements. The generation process analyzes the natural language input along with the Gateway's tool context to produce validated policy options. Generated policy assets are automatically deleted after 7 days, so you should review and create policies from the generated assets within this timeframe. Once created, policies are permanent and not subject to this expiration. Generated policies should be reviewed and tested in log-only mode before deploying to production. Use this when you want to describe policy intent naturally rather than learning Dogwood syntax, though generated policies may require refinement for complex scenarios.
- HTTP: `POST /policy-engines/{policyEngineId}/policy-generations` (success 202)
- CLI: `aws bedrock-agentcore-control start-policy-generation`
- boto3: `start_policy_generation` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:StartPolicyGeneration`

Request (`StartPolicyGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyEngineId` | string | uri | yes | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine that provides the context for policy generation. This engine's schema and tool context are used to ensure generated policies are valid and applicable. |
| `resource` | [Resource](shapes-3.md#resource) | body | yes |  | The resource information that provides context for policy generation. This helps the AI understand the target resources and generate appropriate access control rules. |
| `content` | [Content](shapes-1.md#content) | body | yes |  | The natural language description of the desired policy behavior. This content is processed by AI to generate corresponding Dogwood policy statements that match the described intent. |
| `name` | string | body | yes | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | A customer-assigned name for the policy generation request. This helps track and identify generation operations, especially when running multiple generations simultaneously. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure the idempotency of the request. The Amazon Web Services SDK automatically generates this token, so you don't need to provide it in most cases. If you retry a request with the same client token, the service returns the same response without starting a duplicate generation. |

Response (`StartPolicyGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyEngineId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The identifier of the policy engine associated with the started policy generation. |
| `policyGenerationId` | string | body | length 12..59; pattern `^[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}$` | The unique identifier assigned to the policy generation request for tracking progress. |
| `name` | string | body | length 1..48; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The customer-assigned name for the policy generation request. |
| `policyGenerationArn` | string | body | length 106..213; pattern `^arn:aws[-a-z]{0,7}:bedrock-agentcore:[a-z0-9-]{9,15}:[0-9]{12}:policy-engine/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}/policy-generation/[a-zA-Z][a-zA-Z0-9-_]{0,47}-[a-zA-Z0-9_]{10}$` | The ARN of the created policy generation request. |
| `resource` | [Resource](shapes-3.md#resource) | body |  | The resource information associated with the policy generation request. |
| `createdAt` | timestamp | body |  | The timestamp when the policy generation request was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the policy generation was last updated. |
| `status` | [PolicyGenerationStatus](shapes-3.md#policygenerationstatus) | body |  | The initial status of the policy generation request. |
| `findings` | string | body |  | Initial findings from the policy generation process. |
| `statusReasons` | list<string> | body |  | Additional information about the generation status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `SubmitRegistryRecordForApproval`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Submits a registry record for approval. This transitions the record from `DRAFT` status to `PENDING_APPROVAL` status. If the registry has auto-approval enabled, the record is automatically approved.
- HTTP: `POST /registries/{registryId}/records/{recordId}/submit-for-approval` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `submit_registry_record_for_approval` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:SubmitRegistryRecordForApproval`

Request (`SubmitRegistryRecordForApprovalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry containing the record. You can specify either the Amazon Resource Name (ARN) or the ID of the registry. |
| `recordId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}$` | The identifier of the registry record to submit for approval. You can specify either the Amazon Resource Name (ARN) or the ID of the record. |

Response (`SubmitRegistryRecordForApprovalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}$` | The Amazon Resource Name (ARN) of the registry that contains the record. |
| `recordArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}$` | The Amazon Resource Name (ARN) of the registry record. |
| `recordId` | string | body | length 12..12; pattern `^[a-zA-Z0-9]{12}$` | The unique identifier of the registry record. |
| `status` | [RegistryRecordStatus](shapes-3.md#registryrecordstatus) | body |  | The resulting status of the registry record after submission. |
| `updatedAt` | timestamp | body |  | The timestamp when the record was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `SynchronizeGatewayTargets`

- Synchronizes the gateway targets by fetching the latest tool definitions from the target endpoints.<br>You cannot synchronize a target that is in a pending authorization state (`CREATE_PENDING_AUTH`, `UPDATE_PENDING_AUTH`, or `SYNCHRONIZE_PENDING_AUTH`). Wait for the authorization to complete or fail before synchronizing.<br>You cannot synchronize a target that has a static tool schema (`mcpToolSchema`) configured. Remove the static schema through an `UpdateGatewayTarget` call to enable dynamic tool synchronization.
- HTTP: `PUT /gateways/{gatewayIdentifier}/synchronizeTargets` (success 202)
- CLI: `aws bedrock-agentcore-control synchronize-gateway-targets`
- boto3: `synchronize_gateway_targets` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:SynchronizeGatewayTargets`
- Idempotent

Request (`SynchronizeGatewayTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayIdentifier` | string | uri | yes | pattern `^([0-9a-z][-]?){1,100}-[0-9a-z]{10}$` | The gateway Identifier. |
| `targetIdList` | list<string> | body | yes | length 1..1 | The target ID list. |

Response (`SynchronizeGatewayTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targets` | list<[GatewayTarget](shapes-4.md#gatewaytarget)> | body |  | The gateway targets for synchronization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `TagResource`

- Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource are not specified in the request parameters, they are not changed. When a resource is deleted, the tags associated with that resource are also deleted.<br>Note:<br>This feature is currently available only for AgentCore Runtime, Browser, Browser Profile, Code Interpreter tool, and Gateway.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws bedrock-agentcore-control tag-resource`
- boto3: `tag_resource` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `^arn:(?:[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:([a-z-]+/[^/]+)(?:/[a-z-]+/[^/]+)*$` | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags to add to the resource. A tag is a key-value pair. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-4.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

### `UntagResource`

- Removes the specified tags from the specified resource.<br>Note:<br>This feature is currently available only for AgentCore Runtime, Browser, Browser Profile, Code Interpreter tool, and Gateway.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws bedrock-agentcore-control untag-resource`
- boto3: `untag_resource` (client `bedrock-agentcore-control`)
- IAM actions: `bedrock-agentcore:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `^arn:(?:[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:([a-z-]+/[^/]+)(?:/[a-z-]+/[^/]+)*$` | The Amazon Resource Name (ARN) of the resource that you want to untag. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The tag keys of the tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-5.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `GetRegistryRecord` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `ListRegistries` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `ListRegistryRecords` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Deprecated: the operation `SubmitRegistryRecordForApproval` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Mentions deprecation: output members of the operation `GetRegistryRecord`: the model description of `status` says "The current status of the registry record. Possible values include CREATING, DRAFT, APPROVED, PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED. A record transitions from CREATING to DRAFT, then to PENDING_APPROVAL (via SubmitRegistryRecordForApproval), and finally to APPROVED upon approval." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `ListRegistryRecords`: the model description of `status` says "Filter registry records by their current status. Possible values include CREATING, DRAFT, APPROVED, PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agentcore-control/2023-06-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
