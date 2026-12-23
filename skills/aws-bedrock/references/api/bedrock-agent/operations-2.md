---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json
---

# Agents for Amazon Bedrock operations (bedrock-agent) (part 2/2)

## Signature / Usage

Operations of `bedrock-agent` (sdkId `Bedrock Agent`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListAgentCollaborators`, built from the `smithy.api#http` trait; no values or body.

```http
POST /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/ HTTP/1.1
```

## Options / Props

### `ListAgentCollaborators`

- Retrieve a list of an agent's collaborators.
- HTTP: `POST /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/` (success 200)
- CLI: `aws bedrock-agent list-agent-collaborators`
- boto3: `list_agent_collaborators` (client `bedrock-agent`)
- IAM actions: `bedrock:ListAgentCollaborators`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentCollaboratorSummaries`
- Read-only

Request (`ListAgentCollaboratorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The agent's ID. |
| `agentVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The agent's version. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of agent collaborators to return in one page of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Specify the pagination token from a previous request to retrieve the next page of results. |

Response (`ListAgentCollaboratorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentCollaboratorSummaries` | list<[AgentCollaboratorSummary](shapes-2.md#agentcollaboratorsummary)> | body | length ..10 | A list of collaborator summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Specify the pagination token from a previous request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAgentKnowledgeBases`

- Lists knowledge bases associated with an agent and information about each one.
- HTTP: `POST /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/` (success 200)
- CLI: `aws bedrock-agent list-agent-knowledge-bases`
- boto3: `list_agent_knowledge_bases` (client `bedrock-agent`)
- IAM actions: `bedrock:ListAgentKnowledgeBases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentKnowledgeBaseSummaries`
- Read-only

Request (`ListAgentKnowledgeBasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent for which to return information about knowledge bases associated with it. |
| `agentVersion` | string | uri | yes | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent for which to return information about knowledge bases associated with it. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListAgentKnowledgeBasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentKnowledgeBaseSummaries` | list<[AgentKnowledgeBaseSummary](shapes-1.md#agentknowledgebasesummary)> | body | length ..10 | A list of objects, each of which contains information about a knowledge base associated with the agent. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAgentVersions`

- Lists the versions of an agent and information about each version.
- HTTP: `POST /agents/{agentId}/agentversions/` (success 200)
- CLI: `aws bedrock-agent list-agent-versions`
- boto3: `list_agent_versions` (client `bedrock-agent`)
- IAM actions: `bedrock:ListAgentVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentVersionSummaries`
- Read-only

Request (`ListAgentVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListAgentVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentVersionSummaries` | list<[AgentVersionSummary](shapes-1.md#agentversionsummary)> | body | length ..10 | A list of objects, each of which contains information about a version of the agent. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAgents`

- Lists the agents belonging to an account and information about each agent.
- HTTP: `POST /agents/` (success 200)
- CLI: `aws bedrock-agent list-agents`
- boto3: `list_agents` (client `bedrock-agent`)
- IAM actions: `bedrock:ListAgents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentSummaries`
- Read-only

Request (`ListAgentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListAgentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentSummaries` | list<[AgentSummary](shapes-1.md#agentsummary)> | body | length ..10 | A list of objects, each of which contains information about an agent. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDataSources`

- Lists the data sources in a knowledge base and information about each one.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/` (success 200)
- CLI: `aws bedrock-agent list-data-sources`
- boto3: `list_data_sources` (client `bedrock-agent`)
- IAM actions: `bedrock:ListDataSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dataSourceSummaries`
- Read-only

Request (`ListDataSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for which to return a list of information. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListDataSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataSourceSummaries` | list<[DataSourceSummary](shapes-1.md#datasourcesummary)> | body |  | A list of objects, each of which contains information about a data source. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFlowAliases`

- Returns a list of aliases for a flow.
- HTTP: `GET /flows/{flowIdentifier}/aliases` (success 200)
- CLI: `aws bedrock-agent list-flow-aliases`
- boto3: `list_flow_aliases` (client `bedrock-agent`)
- IAM actions: `bedrock:ListFlowAliases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `flowAliasSummaries`
- Read-only

Request (`ListFlowAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow for which aliases are being returned. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListFlowAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowAliasSummaries` | list<[FlowAliasSummary](shapes-1.md#flowaliassummary)> | body | length ..10 | A list, each member of which contains information about an alias. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFlowVersions`

- Returns a list of information about each flow. For more information, see [Deploy a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html) in the Amazon Bedrock User Guide.
- HTTP: `GET /flows/{flowIdentifier}/versions` (success 200)
- CLI: `aws bedrock-agent list-flow-versions`
- boto3: `list_flow_versions` (client `bedrock-agent`)
- IAM actions: `bedrock:ListFlowVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `flowVersionSummaries`
- Read-only

Request (`ListFlowVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListFlowVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowVersionSummaries` | list<[FlowVersionSummary](shapes-1.md#flowversionsummary)> | body | length ..10 | A list, each member of which contains information about a flow. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFlows`

- Returns a list of flows and information about each flow. For more information, see [Manage a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-manage.html) in the Amazon Bedrock User Guide.
- HTTP: `GET /flows/` (success 200)
- CLI: `aws bedrock-agent list-flows`
- boto3: `list_flows` (client `bedrock-agent`)
- IAM actions: `bedrock:ListFlows`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `flowSummaries`
- Read-only

Request (`ListFlowsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListFlowsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowSummaries` | list<[FlowSummary](shapes-1.md#flowsummary)> | body | length ..10 | A list, each member of which contains information about a flow. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIngestionJobs`

- Lists the data ingestion jobs for a data source. The list also includes information about each job.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/` (success 200)
- CLI: `aws bedrock-agent list-ingestion-jobs`
- boto3: `list_ingestion_jobs` (client `bedrock-agent`)
- IAM actions: `bedrock:ListIngestionJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `ingestionJobSummaries`
- Read-only

Request (`ListIngestionJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for the list of data ingestion jobs. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source for the list of data ingestion jobs. |
| `filters` | list<[IngestionJobFilter](shapes-1.md#ingestionjobfilter)> | body | no | length 1..1 | Contains information about the filters for filtering the data. |
| `sortBy` | [IngestionJobSortBy](shapes-2.md#ingestionjobsortby) | body | no |  | Contains details about how to sort the data. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListIngestionJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ingestionJobSummaries` | list<[IngestionJobSummary](shapes-1.md#ingestionjobsummary)> | body |  | A list of data ingestion jobs with information about each job. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListKnowledgeBaseDocuments`

- Retrieves all the documents contained in a data source that is connected to a knowledge base. For more information, see [Ingest changes directly into a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents` (success 200)
- CLI: `aws bedrock-agent list-knowledge-base-documents`
- boto3: `list_knowledge_base_documents` (client `bedrock-agent`)
- IAM actions: `bedrock:ListKnowledgeBaseDocuments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `documentDetails`
- Read-only

Request (`ListKnowledgeBaseDocumentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that is connected to the data source. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source that contains the documents. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListKnowledgeBaseDocumentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentDetails` | list<[KnowledgeBaseDocumentDetail](shapes-2.md#knowledgebasedocumentdetail)> | body |  | A list of objects, each of which contains information about the documents that were retrieved. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListKnowledgeBases`

- Lists the knowledge bases in an account. The list also includesinformation about each knowledge base.
- HTTP: `POST /knowledgebases/` (success 200)
- CLI: `aws bedrock-agent list-knowledge-bases`
- boto3: `list_knowledge_bases` (client `bedrock-agent`)
- IAM actions: `bedrock:ListKnowledgeBases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `knowledgeBaseSummaries`
- Read-only

Request (`ListKnowledgeBasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListKnowledgeBasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBaseSummaries` | list<[KnowledgeBaseSummary](shapes-1.md#knowledgebasesummary)> | body |  | A list of knowledge bases with information about each knowledge base. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListPrompts`

- Returns either information about the working draft (`DRAFT` version) of each prompt in an account, or information about of all versions of a prompt, depending on whether you include the `promptIdentifier` field or not. For more information, see [View information about prompts using Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-view.html) in the Amazon Bedrock User Guide.
- HTTP: `GET /prompts/` (success 200)
- CLI: `aws bedrock-agent list-prompts`
- boto3: `list_prompts` (client `bedrock-agent`)
- IAM actions: `bedrock:ListPrompts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `promptSummaries`
- Read-only

Request (`ListPromptsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `promptIdentifier` | string | query `promptIdentifier` | no | pattern `^([0-9a-zA-Z]{10})\|(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10})(?::[0-9]{1,5})?$` | The unique identifier of the prompt for whose versions you want to return information. Omit this field to list information about all prompts in an account. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListPromptsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `promptSummaries` | list<[PromptSummary](shapes-2.md#promptsummary)> | body | length ..10 | A list, each member of which contains information about a prompt using Prompt management. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListRetrievalInstructionVersions`

- Lists the numbered versions of a retrieval instruction, newest first. DRAFT is not listed; read it with GetRetrievalInstruction without retrievalInstructionVersion. Results are paginated. Use the nextToken parameter to retrieve additional results.
- HTTP: `GET /retrievalinstructions/{retrievalInstructionId}/versions` (success 200)
- CLI: `aws bedrock-agent list-retrieval-instruction-versions`
- boto3: `list_retrieval_instruction_versions` (client `bedrock-agent`)
- IAM actions: `bedrock:ListRetrievalInstructionVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `retrievalInstructionVersionSummaries`
- Read-only

Request (`ListRetrievalInstructionVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `retrievalInstructionId` | string | uri | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction whose versions to list. |
| `maxResults` | integer | query `maxResults` | no | range 1.. | Specifies the maximum number of versions to return in a single page. The service enforces the effective upper bound. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The pagination token from a previous ListRetrievalInstructionVersions response. |

Response (`ListRetrievalInstructionVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionVersionSummaries` | list<[RetrievalInstructionVersionSummary](shapes-2.md#retrievalinstructionversionsummary)> | body |  | The version summaries in this page, newest first. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The pagination token to pass to the next ListRetrievalInstructionVersions call, absent on the last page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListRetrievalInstructions`

- Lists the retrieval instructions in the caller's account. Results are paginated. Use the nextToken parameter to retrieve additional results.
- HTTP: `GET /retrievalinstructions/` (success 200)
- CLI: `aws bedrock-agent list-retrieval-instructions`
- boto3: `list_retrieval_instructions` (client `bedrock-agent`)
- IAM actions: `bedrock:ListRetrievalInstructions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `retrievalInstructionSummaries`
- Read-only

Request (`ListRetrievalInstructionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `status` | [RetrievalInstructionStatus](shapes-2.md#retrievalinstructionstatus) | query `status` | no |  | Return only instructions with this availability status. |
| `maxResults` | integer | query `maxResults` | no | range 1.. | The maximum number of results to return in a single page. The effective upper bound is enforced service-side. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The pagination token from a previous ListRetrievalInstructions response. |

Response (`ListRetrievalInstructionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionSummaries` | list<[RetrievalInstructionSummary](shapes-2.md#retrievalinstructionsummary)> | body |  | The retrieval instruction summaries in this page. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The pagination token to pass to the next ListRetrievalInstructions call, absent on the last page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTagsForResource`

- List all the tags for the resource you specify.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bedrock-agent`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `(^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:(agent\|agent-alias\|knowledge-base\|flow\|prompt)/[A-Z0-9]{10}(?:/[A-Z0-9]{10})?$\|^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:flow/([A-Z0-9]{10})/alias/([A-Z0-9]{10})$\|^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:prompt/([A-Z0-9]{10})?(?::/d+)?$\|^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-zA-Z0-9-]+:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$)` | The Amazon Resource Name (ARN) of the resource for which to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The key-value pairs for the tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListVpcConfigurations`

- Returns a paginated list of the VPC configurations for a knowledge base. You can optionally filter by status. Use the `nextToken` parameter to retrieve additional results.
- HTTP: `GET /knowledgebases/{knowledgeBaseId}/vpcconfigurations/` (success 200)
- CLI: `aws bedrock-agent list-vpc-configurations`
- boto3: `list_vpc_configurations` (client `bedrock-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListVpcConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base whose VPC configurations you want to list. |
| `statusFilter` | [VpcConfigurationStatus](shapes-3.md#vpcconfigurationstatus) | query `status` | no |  | The status to filter the results by. Only VPC configurations with the specified status are returned. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If more results are available, the response returns a `nextToken`. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token to retrieve the next page of results, returned in a previous response when more results are available. |

Response (`ListVpcConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[VpcConfigurationSummary](shapes-3.md#vpcconfigurationsummary)> | body |  | A list of VPC configuration summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token to retrieve the next page of results, present when the total number of results exceeds the maximum number of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PrepareAgent`

- Creates a `DRAFT` version of the agent that can be used for internal testing.
- HTTP: `POST /agents/{agentId}/` (success 202)
- CLI: `aws bedrock-agent prepare-agent`
- boto3: `prepare_agent` (client `bedrock-agent`)
- IAM actions: `bedrock:PrepareAgent`

Request (`PrepareAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent for which to create a `DRAFT` version. |

Response (`PrepareAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent for which the `DRAFT` version was created. |
| `agentStatus` | [AgentStatus](shapes-1.md#agentstatus) | body |  | The status of the `DRAFT` version and whether it is ready for use. |
| `agentVersion` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the agent. |
| `preparedAt` | timestamp | body |  | The time at which the `DRAFT` version of the agent was last prepared. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PrepareFlow`

- Prepares the `DRAFT` version of a flow so that it can be invoked. For more information, see [Test a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-test.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /flows/{flowIdentifier}/` (success 202)
- CLI: `aws bedrock-agent prepare-flow`
- boto3: `prepare_flow` (client `bedrock-agent`)
- IAM actions: `bedrock:PrepareFlow`

Request (`PrepareFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |

Response (`PrepareFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | body |  | The status of the flow. When you submit this request, the status will be `NotPrepared`. If preparation succeeds, the status becomes `Prepared`. If it fails, the status becomes `FAILED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutResourcePolicy`

- Associates a resource policy with a knowledge base. A resource policy allows other AWS accounts to access the knowledge base. For more information, see [Cross-account access for knowledge bases](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-cross-account.html).
- HTTP: `PUT /resourcepolicy/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent put-resource-policy`
- boto3: `put_resource_policy` (client `bedrock-agent`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the knowledge base to attach the resource policy to. |
| `policy` | string | body | yes | length 1..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON-formatted resource policy to associate with the knowledge base. |
| `expectedRevisionId` | string | body | no | length 1..255 | The expected revision identifier of the resource policy. Use this to prevent conflicts when multiple users update the same policy concurrently. Specify the `revisionId` from the most recent `GetResourcePolicy` or `PutResourcePolicy` response. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The ARN of the knowledge base that the resource policy was attached to. |
| `revisionId` | string | body | length 1..255 | The revision identifier of the resource policy. Use this value in the `expectedRevisionId` field of a subsequent `PutResourcePolicy` or `DeleteResourcePolicy` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartIngestionJob`

- Begins a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models (LLMs) can use your data.
- HTTP: `PUT /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/` (success 202)
- CLI: `aws bedrock-agent start-ingestion-job`
- boto3: `start_ingestion_job` (client `bedrock-agent`)
- IAM actions: `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:StartIngestionJob`
- Idempotent

Request (`StartIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for the data ingestion job. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source you want to ingest into your knowledge base. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `description` | string | body | no | length 1..200 | A description of the data ingestion job. |

Response (`StartIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ingestionJob` | [IngestionJob](shapes-1.md#ingestionjob) | body |  | Contains information about the data ingestion job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopIngestionJob`

- Stops a currently running data ingestion job. You can send a `StartIngestionJob` request again to ingest the rest of your data when you are ready.
- HTTP: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}/stop` (success 202)
- CLI: `aws bedrock-agent stop-ingestion-job`
- boto3: `stop_ingestion_job` (client `bedrock-agent`)
- IAM actions: `bedrock:StopIngestionJob`
- Idempotent

Request (`StopIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for the data ingestion job you want to stop. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source for the data ingestion job you want to stop. |
| `ingestionJobId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data ingestion job you want to stop. |

Response (`StopIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ingestionJob` | [IngestionJob](shapes-1.md#ingestionjob) | body |  | Contains information about the stopped data ingestion job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `TagResource`

- Associate tags with a resource. For more information, see [Tagging resources](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html) in the Amazon Bedrock User Guide.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent tag-resource`
- boto3: `tag_resource` (client `bedrock-agent`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `(^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:(agent\|agent-alias\|knowledge-base\|flow\|prompt)/[A-Z0-9]{10}(?:/[A-Z0-9]{10})?$\|^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:flow/([A-Z0-9]{10})/alias/([A-Z0-9]{10})$\|^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:prompt/([A-Z0-9]{10})?(?::/d+)?$\|^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-zA-Z0-9-]+:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$)` | The Amazon Resource Name (ARN) of the resource to tag. |
| `tags` | map<string, string> | body | yes |  | An object containing key-value pairs that define the tags to attach to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UntagResource`

- Remove tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws bedrock-agent untag-resource`
- boto3: `untag_resource` (client `bedrock-agent`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1011; pattern `(^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:(agent\|agent-alias\|knowledge-base\|flow\|prompt)/[A-Z0-9]{10}(?:/[A-Z0-9]{10})?$\|^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:flow/([A-Z0-9]{10})/alias/([A-Z0-9]{10})$\|^arn:aws:bedrock:[a-zA-Z0-9-]+:/d{12}:prompt/([A-Z0-9]{10})?(?::/d+)?$\|^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-zA-Z0-9-]+:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$)` | The Amazon Resource Name (ARN) of the resource from which to remove tags. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | A list of keys of the tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAgent`

- Updates the configuration of an agent.
- HTTP: `PUT /agents/{agentId}/` (success 202)
- CLI: `aws bedrock-agent update-agent`
- boto3: `update_agent` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateAgent`, `iam:PassRole`
- Idempotent

Request (`UpdateAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | Specifies a new name for the agent. |
| `instruction` | string | body | no | length 40..4000; sensitive | Specifies new instructions that tell the agent what it should do and how it should interact with users. |
| `foundationModel` | string | body | yes | length 1..2048; pattern `^(arn:aws(-[^:]{1,12})?:(bedrock\|sagemaker):[a-z0-9-]{1,20}:([0-9]{12})?:([a-z-]+/)?)?([a-zA-Z0-9.-]{1,63}){0,2}(([:][a-z0-9-]{1,63}){0,2})?(/[a-z0-9]{1,12})?$` | The identifier for the model that you want to be used for orchestration by the agent you create.<br>The `modelId` to provide depends on the type of model or throughput that you use:<br>- If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see [Amazon Bedrock base model IDs (on-demand throughput)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns) in the Amazon Bedrock User Guide.<br>- If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see [Supported Regions and models for cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html) in the Amazon Bedrock User Guide.<br>- If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see [Run inference using a Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html) in the Amazon Bedrock User Guide.<br>- If you use a custom model, first purchase Provisioned Throughput for it. Then specify the ARN of the resulting provisioned model. For more information, see [Use a custom model in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html) in the Amazon Bedrock User Guide.<br>- If you use an [imported model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html), specify the ARN of the imported model. You can get the model ARN from a successful call to [CreateModelImportJob](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateModelImportJob.html) or from the Imported models page in the Amazon Bedrock console. |
| `description` | string | body | no | length 1..200 | Specifies a new description of the agent. |
| `orchestrationType` | [OrchestrationType](shapes-2.md#orchestrationtype) | body | no |  | Specifies the type of orchestration strategy for the agent. This is set to `DEFAULT` orchestration type, by default. |
| `customOrchestration` | [CustomOrchestration](shapes-2.md#customorchestration) | body | no |  | Contains details of the custom orchestration configured for the agent. |
| `idleSessionTTLInSeconds` | integer | body | no | range 60..5400 | The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent.<br>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout. |
| `agentResourceRoleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent. |
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key with which to encrypt the agent. |
| `promptOverrideConfiguration` | [PromptOverrideConfiguration](shapes-2.md#promptoverrideconfiguration) | body | no | sensitive | Contains configurations to override prompts in different parts of an agent sequence. For more information, see [Advanced prompts](https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html). |
| `guardrailConfiguration` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | body | no |  | The unique Guardrail configuration assigned to the agent when it is updated. |
| `memoryConfiguration` | [MemoryConfiguration](shapes-2.md#memoryconfiguration) | body | no |  | Specifies the new memory configuration for the agent. |
| `agentCollaboration` | [AgentCollaboration](shapes-1.md#agentcollaboration) | body | no |  | The agent's collaboration role. |

Response (`UpdateAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agent` | [Agent](shapes-2.md#agent) | body |  | Contains details about the agent that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAgentActionGroup`

- Updates the configuration for an action group for an agent.
- HTTP: `PUT /agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/` (success 200)
- CLI: `aws bedrock-agent update-agent-action-group`
- boto3: `update_agent_action_group` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateAgentActionGroup`
- Idempotent

Request (`UpdateAgentActionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent for which to update the action group. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The unique identifier of the agent version for which to update the action group. |
| `actionGroupId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the action group. |
| `actionGroupName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | Specifies a new name for the action group. |
| `description` | string | body | no | length 1..200 | Specifies a new name for the action group. |
| `parentActionGroupSignature` | [ActionGroupSignature](shapes-1.md#actiongroupsignature) | body | no |  | Update the built-in or computer use action for this action group. If you specify a value, you must leave the `description`, `apiSchema`, and `actionGroupExecutor` fields empty for this action group.<br>- To allow your agent to request the user for additional information when trying to complete a task, set this field to `AMAZON.UserInput`.<br>- To allow your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to `AMAZON.CodeInterpreter`.<br>- To allow your agent to use an Anthropic computer use tool, specify one of the following values.<br>Important:<br>Computer use is a new Anthropic Claude model capability (in beta) available with Anthropic Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. When operating computer use functionality, we recommend taking additional security precautions, such as executing computer actions in virtual environments with restricted data access and limited internet connectivity. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html).<br>- `ANTHROPIC.Computer` - Gives the agent permission to use the mouse and keyboard and take screenshots.<br>- `ANTHROPIC.TextEditor` - Gives the agent permission to view, create and edit files.<br>- `ANTHROPIC.Bash` - Gives the agent permission to run commands in a bash shell.<br>During orchestration, if your agent determines that it needs to invoke an API in an action group, but doesn't have enough information to complete the API request, it will invoke this action group instead and return an [Observation](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Observation.html) reprompting the user for more information. |
| `parentActionGroupSignatureParams` | map<string, string> | body | no |  | The configuration settings for a computer use action.<br>Important:<br>Computer use is a new Anthropic Claude model capability (in beta) available with Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see [Configure an Amazon Bedrock Agent to complete tasks with computer use tools](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html). |
| `actionGroupExecutor` | [ActionGroupExecutor](shapes-1.md#actiongroupexecutor) | body | no |  | The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action. |
| `actionGroupState` | [ActionGroupState](shapes-1.md#actiongroupstate) | body | no |  | Specifies whether the action group is available for the agent to invoke or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |
| `apiSchema` | [APISchema](shapes-2.md#apischema) | body | no |  | Contains either details about the S3 object containing the OpenAPI schema for the action group or the JSON or YAML-formatted payload defining the schema. For more information, see [Action group OpenAPI schemas](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html). |
| `functionSchema` | [FunctionSchema](shapes-3.md#functionschema) | body | no |  | Contains details about the function schema for the action group or the JSON or YAML-formatted payload defining the schema. |

Response (`UpdateAgentActionGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentActionGroup` | [AgentActionGroup](shapes-3.md#agentactiongroup) | body |  | Contains details about the action group that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAgentAlias`

- Updates configurations for an alias of an agent.
- HTTP: `PUT /agents/{agentId}/agentaliases/{agentAliasId}/` (success 202)
- CLI: `aws bedrock-agent update-agent-alias`
- boto3: `update_agent_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateAgentAlias`
- Idempotent

Request (`UpdateAgentAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent. |
| `agentAliasId` | string | uri | yes | length 10..10; pattern `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` | The unique identifier of the alias. |
| `agentAliasName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | Specifies a new name for the alias. |
| `description` | string | body | no | length 1..200 | Specifies a new description for the alias. |
| `routingConfiguration` | list<[AgentAliasRoutingConfigurationListItem](shapes-1.md#agentaliasroutingconfigurationlistitem)> | body | no | length ..1 | Contains details about the routing configuration of the alias. |
| `aliasInvocationState` | [AliasInvocationState](shapes-1.md#aliasinvocationstate) | body | no |  | The invocation state for the agent alias. To pause the agent alias, set the value to `REJECT_INVOCATIONS`. To start the agent alias running again, set the value to `ACCEPT_INVOCATIONS`. Use the `GetAgentAlias`, or `ListAgentAliases`, operation to get the invocation state of an agent alias. |

Response (`UpdateAgentAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentAlias` | [AgentAlias](shapes-1.md#agentalias) | body |  | Contains details about the alias that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAgentCollaborator`

- Updates an agent's collaborator.
- HTTP: `PUT /agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/` (success 200)
- CLI: `aws bedrock-agent update-agent-collaborator`
- boto3: `update_agent_collaborator` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateAgentCollaborator`
- Idempotent

Request (`UpdateAgentCollaboratorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The agent's ID. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The agent's version. |
| `collaboratorId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The collaborator's ID. |
| `agentDescriptor` | [AgentDescriptor](shapes-1.md#agentdescriptor) | body | yes |  | An agent descriptor for the agent collaborator. |
| `collaboratorName` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The collaborator's name. |
| `collaborationInstruction` | string | body | yes | length 1..4000; sensitive | Instruction for the collaborator. |
| `relayConversationHistory` | [RelayConversationHistory](shapes-2.md#relayconversationhistory) | body | no |  | A relay conversation history for the collaborator. |

Response (`UpdateAgentCollaboratorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentCollaborator` | [AgentCollaborator](shapes-2.md#agentcollaborator) | body |  | Details about the collaborator. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAgentKnowledgeBase`

- Updates the configuration for a knowledge base that has been associated with an agent.
- HTTP: `PUT /agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/` (success 200)
- CLI: `aws bedrock-agent update-agent-knowledge-base`
- boto3: `update_agent_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateAgentKnowledgeBase`
- Idempotent

Request (`UpdateAgentKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `agentId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the agent associated with the knowledge base that you want to update. |
| `agentVersion` | string | uri | yes | length 5..5; pattern `^DRAFT$` | The version of the agent associated with the knowledge base that you want to update. |
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base that has been associated with an agent. |
| `description` | string | body | no | length 1..200 | Specifies a new description for the knowledge base associated with an agent. |
| `knowledgeBaseState` | [KnowledgeBaseState](shapes-1.md#knowledgebasestate) | body | no |  | Specifies whether the agent uses the knowledge base or not when sending an [InvokeAgent](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html) request. |

Response (`UpdateAgentKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentKnowledgeBase` | [AgentKnowledgeBase](shapes-1.md#agentknowledgebase) | body |  | Contains details about the knowledge base that has been associated with an agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateDataSource`

- Updates the configurations for a data source connector.<br>Important:<br>You can't change the `chunkingConfiguration` after you create the data source connector. Specify the existing `chunkingConfiguration`.
- HTTP: `PUT /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}` (success 200)
- CLI: `aws bedrock-agent update-data-source`
- boto3: `update_data_source` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateDataSource`
- Idempotent

Request (`UpdateDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base for the data source. |
| `dataSourceId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the data source. |
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | Specifies a new name for the data source. |
| `description` | string | body | no | length 1..200 | Specifies a new description for the data source. |
| `dataSourceConfiguration` | [DataSourceConfiguration](shapes-3.md#datasourceconfiguration) | body | yes |  | The connection configuration for the data source that you want to update. |
| `dataDeletionPolicy` | [DataDeletionPolicy](shapes-1.md#datadeletionpolicy) | body | no |  | The data deletion policy for the data source that you want to update. |
| `serverSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) | body | no |  | Contains details about server-side encryption of the data source. |
| `vectorIngestionConfiguration` | [VectorIngestionConfiguration](shapes-3.md#vectoringestionconfiguration) | body | no |  | Contains details about how to ingest the documents in the data source. |

Response (`UpdateDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataSource` | [DataSource](shapes-3.md#datasource) | body |  | Contains details about the data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateFlow`

- Modifies a flow. Include both fields that you want to keep and fields that you want to change. For more information, see [How it works](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-how-it-works.html) and [Create a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-create.html) in the Amazon Bedrock User Guide.
- HTTP: `PUT /flows/{flowIdentifier}/` (success 200)
- CLI: `aws bedrock-agent update-flow`
- boto3: `update_flow` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateFlow`, `iam:PassRole`
- Idempotent

Request (`UpdateFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the flow. |
| `description` | string | body | no | length 1..200 | A description for the flow. |
| `executionRoleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the service role with permissions to create and manage a flow. For more information, see [Create a service role for flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html) in the Amazon Bedrock User Guide. |
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key to encrypt the flow. |
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | no | sensitive | A definition of the nodes and the connections between the nodes in the flow. |
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |

Response (`UpdateFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the flow. |
| `description` | string | body | length 1..200 | The description of the flow. |
| `executionRoleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/(service-role/)?.+$` | The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see [Create a service role for flows in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html) in the Amazon Bedrock User Guide. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key that the flow was encrypted with. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}$` | The Amazon Resource Name (ARN) of the flow. |
| `status` | [FlowStatus](shapes-1.md#flowstatus) | body |  | The status of the flow. When you submit this request, the status will be `NotPrepared`. If updating fails, the status becomes `Failed`. |
| `createdAt` | timestamp | body |  | The time at which the flow was created. |
| `updatedAt` | timestamp | body |  | The time at which the flow was last updated. |
| `version` | string | body | length 5..5; pattern `^DRAFT$` | The version of the flow. When you update a flow, the version updated is the `DRAFT` version. |
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | sensitive | A definition of the nodes and the connections between nodes in the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateFlowAlias`

- Modifies the alias of a flow. Include both fields that you want to keep and ones that you want to change. For more information, see [Deploy a flow in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html) in the Amazon Bedrock User Guide.
- HTTP: `PUT /flows/{flowIdentifier}/aliases/{aliasIdentifier}` (success 200)
- CLI: `aws bedrock-agent update-flow-alias`
- boto3: `update_flow_alias` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateFlowAlias`
- Idempotent

Request (`UpdateFlowAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias. |
| `description` | string | body | no | length 1..200 | A description for the alias. |
| `routingConfiguration` | list<[FlowAliasRoutingConfigurationListItem](shapes-1.md#flowaliasroutingconfigurationlistitem)> | body | yes | length 1..1 | Contains information about the version to which to map the alias. |
| `concurrencyConfiguration` | [FlowAliasConcurrencyConfiguration](shapes-1.md#flowaliasconcurrencyconfiguration) | body | no |  | The configuration that specifies how nodes in the flow are executed in parallel. |
| `flowIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10})\|([0-9a-zA-Z]{10})$` | The unique identifier of the flow. |
| `aliasIdentifier` | string | uri | yes | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/[0-9a-zA-Z]{10})\|(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the alias. |

Response (`UpdateFlowAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the alias. |
| `description` | string | body | length 1..200 | The description of the flow. |
| `routingConfiguration` | list<[FlowAliasRoutingConfigurationListItem](shapes-1.md#flowaliasroutingconfigurationlistitem)> | body | length 1..1 | Contains information about the version that the alias is mapped to. |
| `concurrencyConfiguration` | [FlowAliasConcurrencyConfiguration](shapes-1.md#flowaliasconcurrencyconfiguration) | body |  | The configuration that specifies how nodes in the flow are executed in parallel. |
| `flowId` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the flow. |
| `id` | string | body | pattern `^(TSTALIASID\|[0-9a-zA-Z]{10})$` | The unique identifier of the alias. |
| `arn` | string | body | pattern `^arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:flow/[0-9a-zA-Z]{10}/alias/(TSTALIASID\|[0-9a-zA-Z]{10})$` | The Amazon Resource Name (ARN) of the flow. |
| `createdAt` | timestamp | body |  | The time at which the flow was created. |
| `updatedAt` | timestamp | body |  | The time at which the alias was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateKnowledgeBase`

- Updates the configuration of a knowledge base with the fields that you specify. Because all fields will be overwritten, you must include the same values for fields that you want to keep the same.<br>You can change the following fields:<br>- `name`<br>- `description`<br>- `roleArn`<br>You can't change the `knowledgeBaseConfiguration` or `storageConfiguration` fields, so you must specify the same configurations as when you created the knowledge base. You can send a [GetKnowledgeBase](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetKnowledgeBase.html) request and copy the same configurations.
- HTTP: `PUT /knowledgebases/{knowledgeBaseId}` (success 202)
- CLI: `aws bedrock-agent update-knowledge-base`
- boto3: `update_knowledge_base` (client `bedrock-agent`)
- IAM actions: `bedrock:AssociateThirdPartyKnowledgeBase`, `bedrock:UpdateKnowledgeBase`, `iam:PassRole`
- Idempotent

Request (`UpdateKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `knowledgeBaseId` | string | uri | yes | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the knowledge base to update. |
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | Specifies a new name for the knowledge base. |
| `description` | string | body | no | length 1..200 | Specifies a new description for the knowledge base. |
| `roleArn` | string | body | yes | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | Specifies a different Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge base. |
| `knowledgeBaseConfiguration` | [KnowledgeBaseConfiguration](shapes-3.md#knowledgebaseconfiguration) | body | yes |  | Specifies the configuration for the embeddings model used for the knowledge base. You must use the same configuration as when the knowledge base was created. |
| `storageConfiguration` | [StorageConfiguration](shapes-2.md#storageconfiguration) | body | no |  | Specifies the configuration for the vector store used for the knowledge base. You must use the same configuration as when the knowledge base was created. |
| `metadataConfigurations` | list<[MetadataConfiguration](shapes-2.md#metadataconfiguration)> | body | no | length ..30 | Specifies up to 30 custom metadata field configurations for a managed knowledge base.<br>The list that you specify replaces the existing configurations. The update removes any configuration that you leave out, and its field is no longer searchable. An empty list removes all configurations. If you don't specify a list, the existing configurations don't change. |
| `userContextModeForRetrieval` | [UserContextModeForRetrieval](shapes-3.md#usercontextmodeforretrieval) | body | no |  | Specifies the end-user identity that you want the knowledge base to use to filter retrieval results by document access controls. If you don't specify a value, the knowledge base keeps its current value. |
| `trustedIdentitySources` | list<[TrustedIdentitySource](shapes-3.md#trustedidentitysource)> | body | no | length ..5 | Specifies up to 5 identity sources that you want the knowledge base to trust for identity-enhanced sessions. An identity source is an AWS IAM Identity Center identity store or an AWS Identity and Access Management (IAM) identity provider.<br>The list that you specify replaces the existing list. To remove all identity sources, specify an empty list. If you don't specify a list, the knowledge base keeps its current identity sources. |

Response (`UpdateKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `knowledgeBase` | [KnowledgeBase](shapes-3.md#knowledgebase) | body |  | Contains details about the knowledge base. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdatePrompt`

- Modifies a prompt in your prompt library. Include both fields that you want to keep and fields that you want to replace. For more information, see [Prompt management in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html) and [Edit prompts in your prompt library](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-edit) in the Amazon Bedrock User Guide.
- HTTP: `PUT /prompts/{promptIdentifier}/` (success 200)
- CLI: `aws bedrock-agent update-prompt`
- boto3: `update_prompt` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdatePrompt`
- Idempotent

Request (`UpdatePromptRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | A name for the prompt. |
| `description` | string | body | no | length 1..200 | A description for the prompt. |
| `customerEncryptionKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key to encrypt the prompt. |
| `defaultVariant` | string | body | no | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the default variant for the prompt. This value must match the `name` field in the relevant [PromptVariant](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptVariant.html) object. |
| `variants` | list<[PromptVariant](shapes-3.md#promptvariant)> | body | no | length ..1; sensitive | A list of objects, each containing details about a variant of the prompt. |
| `promptIdentifier` | string | uri | yes | pattern `^([0-9a-zA-Z]{10})\|(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10})(?::[0-9]{1,5})?$` | The unique identifier of the prompt. |

Response (`UpdatePromptResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the prompt. |
| `description` | string | body | length 1..200 | The description of the prompt. |
| `customerEncryptionKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key to encrypt the prompt. |
| `defaultVariant` | string | body | pattern `^([0-9a-zA-Z][_-]?){1,100}$` | The name of the default variant for the prompt. This value must match the `name` field in the relevant [PromptVariant](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptVariant.html) object. |
| `variants` | list<[PromptVariant](shapes-3.md#promptvariant)> | body | length ..1; sensitive | A list of objects, each containing details about a variant of the prompt. |
| `id` | string | body | pattern `^[0-9a-zA-Z]{10}$` | The unique identifier of the prompt. |
| `arn` | string | body | pattern `^(arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?)$` | The Amazon Resource Name (ARN) of the prompt. |
| `version` | string | body | length 1..5; pattern `^(DRAFT\|[0-9]{0,4}[1-9][0-9]{0,4})$` | The version of the prompt. When you update a prompt, the version updated is the `DRAFT` version. |
| `createdAt` | timestamp | body |  | The time at which the prompt was created. |
| `updatedAt` | timestamp | body |  | The time at which the prompt was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateRetrievalInstruction`

- Updates the content of a retrieval instruction. The update is processed asynchronously; the stored content is a candidate until content review passes, and the served content does not change while the update is in flight. The service rejects the request with ConflictException while lastTransitionStatus is CREATING or UPDATING.
- HTTP: `PUT /retrievalinstructions/{retrievalInstructionId}` (success 202)
- CLI: `aws bedrock-agent update-retrieval-instruction`
- boto3: `update_retrieval_instruction` (client `bedrock-agent`)
- IAM actions: `bedrock:UpdateRetrievalInstruction`
- Idempotent

Request (`UpdateRetrievalInstructionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `retrievalInstructionId` | string | uri | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction to update. |
| `instruction` | [RetrievalInstructionContent](shapes-2.md#retrievalinstructioncontent) | body | yes | sensitive | The replacement instruction content. This is a full replacement of all four fields, not a patch. During UPDATING, Get continues to return the previously-served content until the update review passes. |
| `description` | string | body | no | length 1..200; sensitive | A replacement description; applied together with the content when the review passes. Omit to clear. |

Response (`UpdateRetrievalInstructionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrievalInstructionId` | string | body | length 10..10; pattern `^[a-z0-9]{10}$` | The identifier of the retrieval instruction. |
| `retrievalInstructionArn` | string | body | pattern `^arn:aws(-cn\|-us-gov\|-eusc\|-iso(-[b-f])?)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:retrieval-instruction/[a-z0-9]{10}$` | The ARN of the retrieval instruction. |
| `name` | string | body | length 1..100; pattern `^([0-9a-zA-Z][_-]?){1,100}$`; sensitive | The name of the retrieval instruction. |
| `status` | [RetrievalInstructionStatus](shapes-2.md#retrievalinstructionstatus) | body |  | Whether the instruction can be used. An update never lowers status. Unchanged from the previous value on this response. |
| `lastTransitionStatus` | [RetrievalInstructionLastTransitionStatus](shapes-2.md#retrievalinstructionlasttransitionstatus) | body |  | Always UPDATING on this response. Poll GetRetrievalInstruction until this member is neither CREATING nor UPDATING, then read the outcome from it. |
| `createdAt` | timestamp | body |  | When you created the retrieval instruction. |
| `updatedAt` | timestamp | body |  | When the retrieval instruction was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ValidateFlowDefinition`

- Validates the definition of a flow.
- HTTP: `POST /flows/validate-definition` (success 200)
- CLI: `aws bedrock-agent validate-flow-definition`
- boto3: `validate_flow_definition` (client `bedrock-agent`)
- IAM actions: `bedrock:ValidateFlowDefinition`
- Read-only

Request (`ValidateFlowDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `definition` | [FlowDefinition](shapes-3.md#flowdefinition) | body | yes | sensitive | The definition of a flow to validate. |

Response (`ValidateFlowDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `validations` | list<[FlowValidation](shapes-3.md#flowvalidation)> | body | length ..100 | Contains an array of objects, each of which contains an error identified by validation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Availability: the model description of the service `AmazonBedrockAgentBuildTimeLambda` says "Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see [Amazon Bedrock Agents Classic availability change](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agent/service/2023-06-05/bedrock-agent-2023-06-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `PutResourcePolicy`: the entry lists `bedrock:PutResourcePolicy`; the actions table links `bedrock:PutResourcePolicy` to https://docs.aws.amazon.com/bedrock/latest/APIReference/API_PutResourcePolicy.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agent/2023-06-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the `smithy.api#pattern` of `ListTagsForResourceRequest.resourceArn` in the model contains `:/d{12}:` in its first three alternatives and `(?::/d+)?` in the third (shape `TaggableResourcesArn`); the Service Authorization Reference (Amazon Bedrock, resource type `agent`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonbedrock.html, retrieved 2026-12-01) states "arn:${Partition}:bedrock:${Region}:${Account}:agent/${AgentId}"; in a regular expression `/d` matches the two characters `/` and `d`, not a digit, so the first three alternatives do not match an ARN with a 12-digit account ID in the format above, while the fourth alternative of the same pattern writes the account ID as `[0-9]{12}`; the Amazon Bedrock API Reference pages of TagResource, ListTagsForResource and UntagResource (https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_TagResource.html, retrieved 2026-12-14, and the pages of the other two operations) show the same `/d` in their `resourceArn` patterns. The table keeps the model text.
- Source inconsistency: the `smithy.api#pattern` of `TagResourceRequest.resourceArn` in the model contains `:/d{12}:` in its first three alternatives and `(?::/d+)?` in the third (shape `TaggableResourcesArn`); the Service Authorization Reference (Amazon Bedrock, resource type `agent`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonbedrock.html, retrieved 2026-12-01) states "arn:${Partition}:bedrock:${Region}:${Account}:agent/${AgentId}"; in a regular expression `/d` matches the two characters `/` and `d`, not a digit, so the first three alternatives do not match an ARN with a 12-digit account ID in the format above, while the fourth alternative of the same pattern writes the account ID as `[0-9]{12}`; the Amazon Bedrock API Reference pages of TagResource, ListTagsForResource and UntagResource (https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_TagResource.html, retrieved 2026-12-14, and the pages of the other two operations) show the same `/d` in their `resourceArn` patterns. The table keeps the model text.
- Source inconsistency: the `smithy.api#pattern` of `UntagResourceRequest.resourceArn` in the model contains `:/d{12}:` in its first three alternatives and `(?::/d+)?` in the third (shape `TaggableResourcesArn`); the Service Authorization Reference (Amazon Bedrock, resource type `agent`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonbedrock.html, retrieved 2026-12-01) states "arn:${Partition}:bedrock:${Region}:${Account}:agent/${AgentId}"; in a regular expression `/d` matches the two characters `/` and `d`, not a digit, so the first three alternatives do not match an ARN with a 12-digit account ID in the format above, while the fourth alternative of the same pattern writes the account ID as `[0-9]{12}`; the Amazon Bedrock API Reference pages of TagResource, ListTagsForResource and UntagResource (https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_TagResource.html, retrieved 2026-12-14, and the pages of the other two operations) show the same `/d` in their `resourceArn` patterns. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agent/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
