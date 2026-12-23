---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json
---

# Amazon Bedrock AgentCore operations (bedrock-agentcore) (part 2/2)

## Signature / Usage

Operations of `bedrock-agentcore` (sdkId `Bedrock AgentCore`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `InvokeWebSearch`

- Searches the web and returns a ranked list of results. Each result includes a text extract from the page.<br>You can filter the results by domain and by publication date.<br>To use this operation, you must have the `bedrock-agentcore:InvokeWebSearch` permission on the resource `arn:${Partition}:bedrock-agentcore:${Region}:aws:tool/web-search.v1`.
- HTTP: `POST /web-search/{webSearchId}/invoke` (success 200)
- CLI: `aws bedrock-agentcore invoke-web-search`
- boto3: `invoke_web_search` (client `bedrock-agentcore`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `bedrock-agentcore:InvokeWebSearch`

Request (`InvokeWebSearchInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `webSearchId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+([.-][a-z0-9]+)*$` | The identifier of the web search tool to invoke. The Amazon Web Services-managed web search tool is `web-search.v1`. |
| `searchQuery` | string | body | yes | length 1..200 | The text to search for. |
| `maxResults` | integer | body | no | range 1..25 | The maximum number of results to return. Defaults to 25. |
| `filters` | [WebSearchFilters](shapes-4.md#websearchfilters) | body | no |  | The filters to apply to the search results. |
| `userLocation` | [WebSearchUserLocation](shapes-4.md#websearchuserlocation) | body | no |  | `userLocation` may allow for Web Search results to be refined for that location. This is done by supplying a `country`. The field is optional.<br>The value is checked against assigned ISO 3166-1 alpha-2 codes, so unassigned and user-assigned codes such as `UK` and `XK`, empty or whitespace-only values are rejected. An omitted value is treated as absent. Without location, as a fallback Web Search may use your query to localize results or default to `en_US`. |

Response (`InvokeWebSearchOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `results` | list<[WebSearchResult](shapes-4.md#websearchresult)> | body |  | The search results, in ranked order. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-3.md#serviceunavailableexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

Example from the model (`smithy.api#examples` of `InvokeWebSearch`, lines 14739-14769 of the model file, verbatim): Search the web for recent pages from one domain

```json
          {
            "title": "Search the web for recent pages from one domain",
            "input": {
              "webSearchId": "web-search.v1",
              "searchQuery": "Amazon Bedrock AgentCore web search",
              "maxResults": 1,
              "filters": {
                "domainFilter": {
                  "include": [
                    "example.com"
                  ]
                },
                "publishedDateFilter": {
                  "publishedAfter": "2026-01-01T00:00:00Z"
                }
              },
              "userLocation": {
                "country": "US"
              }
            },
            "output": {
              "results": [
                {
                  "title": "Getting started with web search",
                  "url": "https://docs.example.com/web-search/getting-started",
                  "text": "Web search lets an agent find current information on the public web and cite its sources.",
                  "publishedAt": "2026-03-15T08:00:00Z"
                }
              ]
            }
          }
```

### `ListABTests`

- Lists all A/B tests in the account.
- HTTP: `GET /ab-tests`
- CLI: `aws bedrock-agentcore list-ab-tests`
- boto3: `list_ab_tests` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListABTests`
- Paginated: items `abTests`, inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListABTestsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no |  | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListABTestsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `abTests` | list<[ABTestSummary](shapes-1.md#abtestsummary)> | body |  | The list of A/B test summaries. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListActors`

- Lists all actors in an AgentCore Memory resource. We recommend using pagination to ensure that the operation returns quickly and successfully.<br>To use this operation, you must have the `bedrock-agentcore:ListActors` permission.
- HTTP: `POST /memories/{memoryId}/actors`
- CLI: `aws bedrock-agentcore list-actors`
- boto3: `list_actors` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListActors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `actorSummaries`
- Read-only

Request (`ListActorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource for which to list actors. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of results to return in a single call. The default value is 20. |
| `nextToken` | string | body | no |  | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListActorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `actorSummaries` | list<[ActorSummary](shapes-1.md#actorsummary)> | body |  | The list of actor summaries. |
| `nextToken` | string | body |  | The token to use in a subsequent request to get the next set of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListAgentInsights`

- Lists Amazon Bedrock AgentCore Agent Insight summaries in your account and Region. Use this operation to review patterns across sessions before you investigate or archive an insight. The response paginates the results. Use the `nextToken` parameter to retrieve additional results.
- HTTP: `GET /agentinsights`
- CLI: `aws bedrock-agentcore list-agent-insights`
- boto3: `list_agent_insights` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListAgentInsights`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `agentInsights`
- Read-only

Request (`ListAgentInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationName` | string | query `applicationName` | no | length 1..256 | Filters the results to Agent Insights for an application. |
| `batchEvaluationId` | string | query `batchEvaluationId` | no | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | Filters the results to Agent Insights produced by a batch evaluation. |
| `archiveStatus` | [AgentInsightArchiveStatus](shapes-1.md#agentinsightarchivestatus) | query `archiveStatus` | no |  | Filters the results by archive status. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of Agent Insight summaries to return in one response. If you don't specify a value, the operation returns up to 50 summaries. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A token to specify where to start paginating the results. This token is returned in a previous response. |

Response (`ListAgentInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentInsights` | list<[AgentInsightSummary](shapes-2.md#agentinsightsummary)> | body | length 0..50 | The Agent Insight summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A token to use to retrieve the next page of results. This value is present only when additional results are available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListBatchEvaluations`

- Lists all batch evaluations in the account, providing summary information about each evaluation's status and configuration.
- HTTP: `GET /evaluations/batch-evaluate`
- CLI: `aws bedrock-agentcore list-batch-evaluations`
- boto3: `list_batch_evaluations` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListBatchEvaluations`
- Paginated: items `batchEvaluations`, inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListBatchEvaluationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no |  | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListBatchEvaluationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluations` | list<[BatchEvaluationSummary](shapes-2.md#batchevaluationsummary)> | body |  | The list of batch evaluation summaries. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListBrowserSessions`

- Retrieves a list of browser sessions in Amazon Bedrock AgentCore that match the specified criteria. This operation returns summary information about each session, including identifiers, status, and timestamps.<br>You can filter the results by browser identifier and session status. The operation supports pagination to handle large result sets efficiently.<br>We recommend using pagination to ensure that the operation returns quickly and successfully when retrieving large numbers of sessions.<br>The following operations are related to `ListBrowserSessions`:<br>- [StartBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartBrowserSession.html)<br>- [GetBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetBrowserSession.html)
- HTTP: `POST /browsers/{browserIdentifier}/sessions/list` (success 200)
- CLI: `aws bedrock-agentcore list-browser-sessions`
- boto3: `list_browser_sessions` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListBrowserSessions`
- Read-only

Request (`ListBrowserSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `browserIdentifier` | string | uri | yes |  | The unique identifier of the browser to list sessions for. If specified, only sessions for this browser are returned. If not specified, sessions for all browsers are returned. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to return in a single call. The default value is 10. Valid values range from 1 to 100. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. If not specified, Amazon Bedrock AgentCore returns the first page of results. |
| `status` | [BrowserSessionStatus](shapes-1.md#browsersessionstatus) | body | no |  | The status of the browser sessions to list. Valid values include ACTIVE, STOPPING, and STOPPED. If not specified, sessions with any status are returned. |

Response (`ListBrowserSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[BrowserSessionSummary](shapes-1.md#browsersessionsummary)> | body |  | The list of browser sessions that match the specified criteria. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token to use in a subsequent `ListBrowserSessions` request to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListCodeInterpreterSessions`

- Retrieves a list of code interpreter sessions in Amazon Bedrock AgentCore that match the specified criteria. This operation returns summary information about each session, including identifiers, status, and timestamps.<br>You can filter the results by code interpreter identifier and session status. The operation supports pagination to handle large result sets efficiently.<br>We recommend using pagination to ensure that the operation returns quickly and successfully when retrieving large numbers of sessions.<br>The following operations are related to `ListCodeInterpreterSessions`:<br>- [StartCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartCodeInterpreterSession.html)<br>- [GetCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetCodeInterpreterSession.html)
- HTTP: `POST /code-interpreters/{codeInterpreterIdentifier}/sessions/list` (success 200)
- CLI: `aws bedrock-agentcore list-code-interpreter-sessions`
- boto3: `list_code_interpreter_sessions` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListCodeInterpreterSessions`
- Read-only

Request (`ListCodeInterpreterSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeInterpreterIdentifier` | string | uri | yes |  | The unique identifier of the code interpreter to list sessions for. If specified, only sessions for this code interpreter are returned. If not specified, sessions for all code interpreters are returned. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to return in a single call. The default value is 10. Valid values range from 1 to 100. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. If not specified, Amazon Bedrock AgentCore returns the first page of results. |
| `status` | [CodeInterpreterSessionStatus](shapes-1.md#codeinterpretersessionstatus) | body | no |  | The status of the code interpreter sessions to list. Valid values include ACTIVE, STOPPING, and STOPPED. If not specified, sessions with any status are returned. |

Response (`ListCodeInterpreterSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[CodeInterpreterSessionSummary](shapes-1.md#codeinterpretersessionsummary)> | body |  | The list of code interpreter sessions that match the specified criteria. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token to use in a subsequent `ListCodeInterpreterSessions` request to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDatasetGenerations`

- Lists the generations for a dataset. AgentCore keeps a generation until you delete it with `DeleteDatasetGeneration` or delete the dataset. To get a generation's counts and the request it was started with, call `GetDatasetGeneration`.
- HTTP: `GET /datasets/{datasetId}/generations`
- CLI: `aws bedrock-agentcore list-dataset-generations`
- boto3: `list_dataset_generations` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListDatasetGenerations`
- Paginated: items `datasetGenerations`, inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListDatasetGenerationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. The default is 20. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no |  | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |

Response (`ListDatasetGenerationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `datasetGenerations` | list<[DatasetGenerationSummary](shapes-3.md#datasetgenerationsummary)> | body |  | The dataset generations. |
| `nextToken` | string | body |  | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListEvents`

- Lists events in an AgentCore Memory resource based on specified criteria. We recommend using pagination to ensure that the operation returns quickly and successfully.<br>To use this operation, you must have the `bedrock-agentcore:ListEvents` permission.
- HTTP: `POST /memories/{memoryId}/actor/{actorId}/sessions/{sessionId}`
- CLI: `aws bedrock-agentcore list-events`
- boto3: `list_events` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`ListEventsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource for which to list events. |
| `sessionId` | string | uri | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the session for which to list events. |
| `actorId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor for which to list events. |
| `includePayloads` | boolean | body | no | model default `true` | Specifies whether to include event payloads in the response. Set to true to include payloads, or false to exclude them. |
| `filter` | [FilterInput](shapes-3.md#filterinput) | body | no |  | Filter criteria to apply when listing events. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of results to return in a single call. The default value is 20. |
| `nextToken` | string | body | no |  | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListEventsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[Event](shapes-3.md#event)> | body |  | The list of events that match the specified criteria. |
| `nextToken` | string | body |  | The token to use in a subsequent request to get the next set of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListMemoryExtractionJobs`

- Lists all long-term memory extraction jobs that are eligible to be started with optional filtering.<br>To use this operation, you must have the `bedrock-agentcore:ListMemoryExtractionJobs` permission.
- HTTP: `POST /memories/{memoryId}/extractionJobs`
- CLI: `aws bedrock-agentcore list-memory-extraction-jobs`
- boto3: `list_memory_extraction_jobs` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListMemoryExtractionJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobs`

Request (`ListMemoryExtractionJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory to list extraction jobs for. |
| `maxResults` | integer | body | no | range 1..50; model default `20` | The maximum number of results to return in a single call. The default value is 20. |
| `filter` | [ExtractionJobFilterInput](shapes-1.md#extractionjobfilterinput) | body | no |  | Filter criteria to apply when listing extraction jobs. |
| `nextToken` | string | body | no |  | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |

Response (`ListMemoryExtractionJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[ExtractionJobMetadata](shapes-2.md#extractionjobmetadata)> | body |  | List of extraction job metadata matching the specified criteria. |
| `nextToken` | string | body |  | Token to retrieve the next page of results, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListMemoryRecords`

- Lists memory records in an AgentCore Memory resource based on specified criteria. We recommend using pagination to ensure that the operation returns quickly and successfully.<br>To use this operation, you must have the `bedrock-agentcore:ListMemoryRecords` permission.
- HTTP: `POST /memories/{memoryId}/memoryRecords`
- CLI: `aws bedrock-agentcore list-memory-records`
- boto3: `list_memory_records` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListMemoryRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `memoryRecordSummaries`
- Read-only

Request (`ListMemoryRecordsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource for which to list memory records. |
| `namespace` | string | body | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9-_/*]*(?::[a-zA-Z0-9-_/*]+)*[a-zA-Z0-9-_/*]*$` | The exact namespace to filter memory records by. Returns all memory records that matches the provided namespace. Either `namespace` or `namespacePath` is required. |
| `namespacePath` | string | body | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9-_/*]*(?::[a-zA-Z0-9-_/*]+)*[a-zA-Z0-9-_/*]*$` | Use namespacePath for hierarchical retrievals. Return all memory records where namespace falls under the same parent hierarchy. Either `namespace` or `namespacePath` is required. |
| `memoryStrategyId` | string | body | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The memory strategy identifier to filter memory records by. If specified, only memory records with this strategy ID are returned. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of results to return in a single call. The default value is 20. |
| `nextToken` | string | body | no |  | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `metadataFilters` | list<[MemoryMetadataFilterExpression](shapes-2.md#memorymetadatafilterexpression)> | body | no | length 1..5 | A list of metadata filter expressions to scope the returned memory records. |

Response (`ListMemoryRecordsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordSummaries` | list<[MemoryRecordSummary](shapes-2.md#memoryrecordsummary)> | body |  | The list of memory record summaries that match the specified criteria. |
| `nextToken` | string | body |  | The token to use in a subsequent request to get the next set of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListPaymentInstruments`

- List payment instruments for a manager.
- HTTP: `POST /payments/listPaymentInstruments` (success 200)
- CLI: `aws bedrock-agentcore list-payment-instruments`
- boto3: `list_payment_instruments` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListPaymentInstruments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `paymentInstruments`
- Read-only

Request (`ListPaymentInstrumentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with the payment instruments. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns the payment instruments. |
| `paymentConnectorId` | string | body | no | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector to filter by. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Token for pagination to retrieve the next set of results. |
| `maxResults` | integer | body | no |  | Maximum number of results to return in a single response. |

Response (`ListPaymentInstrumentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentInstruments` | list<[PaymentInstrumentSummary](shapes-2.md#paymentinstrumentsummary)> | body |  | List of payment instrument summaries matching the request criteria. |
| `nextToken` | string | body |  | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListPaymentSessions`

- List payment sessions.
- HTTP: `POST /payments/listPaymentSessions` (success 200)
- CLI: `aws bedrock-agentcore list-payment-sessions`
- boto3: `list_payment_sessions` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListPaymentSessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `paymentSessions`
- Read-only

Request (`ListPaymentSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with the payment sessions. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns the sessions. |
| `nextToken` | string | body | no | length 1..2048; pattern `^\S*$` | Token for pagination to retrieve the next set of results. |
| `maxResults` | integer | body | no |  | Maximum number of results to return in a single response. |

Response (`ListPaymentSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentSessions` | list<[PaymentSessionSummary](shapes-2.md#paymentsessionsummary)> | body |  | List of payment session summaries matching the request criteria. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Token for pagination to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListRecommendations`

- Lists all recommendations in the account, with optional filtering by status.
- HTTP: `GET /recommendations`
- CLI: `aws bedrock-agentcore list-recommendations`
- boto3: `list_recommendations` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListRecommendations`
- Paginated: items `recommendationSummaries`, inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `statusFilter` | [RecommendationStatus](shapes-3.md#recommendationstatus) | query `status` | no |  | Optional filter to return only recommendations with the specified status. |

Response (`ListRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationSummaries` | list<[RecommendationSummary](shapes-3.md#recommendationsummary)> | body |  | The list of recommendation summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListSessions`

- Lists sessions in an AgentCore Memory resource based on specified criteria. We recommend using pagination to ensure that the operation returns quickly and successfully.<br>Empty sessions are automatically deleted after one day.<br>To use this operation, you must have the `bedrock-agentcore:ListSessions` permission.
- HTTP: `POST /memories/{memoryId}/actor/{actorId}/sessions`
- CLI: `aws bedrock-agentcore list-sessions`
- boto3: `list_sessions` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ListSessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `sessionSummaries`
- Read-only

Request (`ListSessionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource for which to list sessions. |
| `actorId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor for which to list sessions. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of results to return in a single call. The default value is 20. |
| `nextToken` | string | body | no |  | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `filter` | [SessionFilter](shapes-3.md#sessionfilter) | body | no |  | Filter criteria to apply when listing sessions. |

Response (`ListSessionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionSummaries` | list<[SessionSummary](shapes-3.md#sessionsummary)> | body |  | The list of session summaries that match the specified criteria. |
| `nextToken` | string | body |  | The token to use in a subsequent request to get the next set of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `ProcessPayment`

- Processes a payment using a payment instrument within a payment session.
- HTTP: `POST /payments/processPayment` (success 200)
- CLI: `aws bedrock-agentcore process-payment`
- boto3: `process_payment` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:ProcessPayment`
- Idempotent

Request (`ProcessPaymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager. |
| `paymentSessionId` | string | body | yes | length 31..31; pattern `^payment-session-[0-9a-zA-Z-]{15}$` | The ID of the payment session. |
| `paymentInstrumentId` | string | body | yes | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The ID of the payment instrument to use. For the `CRYPTO_X402` and `MPP` payment types, specify the ID of a payment instrument that you created. For the `AWS_BILLING_X402` payment type, specify the service-managed instrument ID `aws.agentcorepayments.awsbilling.v1`. You don't create this instrument; it's available for any payment manager that has an Amazon Web Services Billing payment connector. |
| `paymentType` | [PaymentType](shapes-2.md#paymenttype) | body | yes |  | The type of payment to process. |
| `paymentInput` | [PaymentInput](shapes-2.md#paymentinput) | body | yes |  | The payment input details specific to the payment type. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`ProcessPaymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `processPaymentId` | string | body | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The unique identifier of the processed payment. |
| `paymentManagerArn` | string | body | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager. |
| `paymentSessionId` | string | body | length 31..31; pattern `^payment-session-[0-9a-zA-Z-]{15}$` | The ID of the payment session used. |
| `paymentInstrumentId` | string | body | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The ID of the payment instrument used. For the `AWS_BILLING_X402` payment type, this is the service-managed instrument ID `aws.agentcorepayments.awsbilling.v1`. |
| `paymentType` | [PaymentType](shapes-2.md#paymenttype) | body |  | The type of payment processed. |
| `status` | [PaymentStatus](shapes-2.md#paymentstatus) | body |  | The status of the payment. |
| `paymentOutput` | [PaymentOutput](shapes-2.md#paymentoutput) | body |  | The payment output details specific to the payment type. |
| `createdAt` | timestamp | body |  | The timestamp when the payment was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the payment was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`SubscriptionRequiredException`](shapes-3.md#subscriptionrequiredexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `RetrieveMemoryRecords`

- Searches for and retrieves memory records from an AgentCore Memory resource based on specified search criteria. We recommend using pagination to ensure that the operation returns quickly and successfully.<br>To use this operation, you must have the `bedrock-agentcore:RetrieveMemoryRecords` permission.
- HTTP: `POST /memories/{memoryId}/retrieve`
- CLI: `aws bedrock-agentcore retrieve-memory-records`
- boto3: `retrieve_memory_records` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:RetrieveMemoryRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `memoryRecordSummaries`

Request (`RetrieveMemoryRecordsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource from which to retrieve memory records. |
| `namespace` | string | body | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9-_/*]*(?::[a-zA-Z0-9-_/*]+)*[a-zA-Z0-9-_/*]*$` | The exact namespace to filter memory records by. Searches for memory records that matches the provided namespace value. Either `namespace` or `namespacePath` is required. |
| `namespacePath` | string | body | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9-_/*]*(?::[a-zA-Z0-9-_/*]+)*[a-zA-Z0-9-_/*]*$` | Use namespacePath for hierarchical retrievals. Return all memory records where namespace falls under the same parent hierarchy. Either `namespace` or `namespacePath` is required. |
| `searchCriteria` | [SearchCriteria](shapes-3.md#searchcriteria) | body | yes |  | The search criteria to use for finding relevant memory records. This includes the search query, memory strategy ID, and other search parameters. |
| `nextToken` | string | body | no |  | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of results to return in a single call. The default value is 20. |

Response (`RetrieveMemoryRecordsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordSummaries` | list<[MemoryRecordSummary](shapes-2.md#memoryrecordsummary)> | body |  | The list of memory record summaries that match the search criteria, ordered by relevance. |
| `nextToken` | string | body |  | The token to use in a subsequent request to get the next set of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `SaveBrowserSessionProfile`

- Saves the current state of a browser session as a reusable profile in Amazon Bedrock AgentCore. A browser profile captures persistent browser data such as cookies and local storage from an active session, enabling you to reuse this data in future browser sessions.<br>To save a browser session profile, you must specify the profile identifier, browser identifier, and session ID. The session must be active when saving the profile. Once saved, the profile can be used with the `StartBrowserSession` operation to initialize new sessions with the stored browser state.<br>Browser profiles are useful for scenarios that require persistent authentication, maintaining user preferences across sessions, or continuing tasks that depend on previously stored browser data.<br>The following operations are related to `SaveBrowserSessionProfile`:<br>- [StartBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartBrowserSession.html)<br>- [GetBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetBrowserSession.html)
- HTTP: `PUT /browser-profiles/{profileIdentifier}/save` (success 200)
- CLI: `aws bedrock-agentcore save-browser-session-profile`
- boto3: `save_browser_session_profile` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:SaveBrowserSessionProfile`
- Idempotent

Request (`SaveBrowserSessionProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | The parent trace information for distributed tracing. |
| `profileIdentifier` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier for the browser profile. This identifier is used to reference the profile when starting new browser sessions. The identifier must follow the pattern of an alphanumeric name (up to 48 characters) followed by a hyphen and a 10-character alphanumeric suffix. |
| `browserIdentifier` | string | body | yes |  | The unique identifier of the browser associated with the session from which to save the profile. |
| `sessionId` | string | body | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the browser session from which to save the profile. The session must be active when saving the profile. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error. |

Response (`SaveBrowserSessionProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileIdentifier` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the saved browser profile. |
| `browserIdentifier` | string | body |  | The unique identifier of the browser associated with the session from which the profile was saved. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the browser session from which the profile was saved. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the browser profile was last updated. This value is in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `SearchRegistryRecords`

- Deprecated: Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.
- Searches for registry records using semantic, lexical, or hybrid queries. Returns metadata for matching records ordered by relevance within the specified registry.
- HTTP: `POST /registry-records/search` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `search_registry_records` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:SearchRegistryRecords`

Request (`SearchRegistryRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `searchQuery` | string | body | yes | length 1..256 | The search query to find matching registry records. |
| `registryIds` | list<string> | body | yes | length 1..1 | The list of registry identifiers to search within. Currently, you can specify exactly one registry identifier. You can provide either the full Amazon Web Services Resource Name (ARN) or the 12-character alphanumeric registry ID. |
| `maxResults` | integer | body | no | range 1..20; model default `10` | The maximum number of records to return in a single call. Valid values are 1 through 20. The default value is 10. |
| `filters` | document | body | no |  | A metadata filter expression to narrow search results. Uses structured JSON operators including field-level operators (`$eq`, `$ne`, `$in`) and logical operators (`$and`, `$or`) on filterable fields (`name`, `descriptorType`, `version`). For example, to filter by descriptor type: `{"descriptorType": {"$eq": "MCP"}}`. To combine filters: `{"$and": [{"descriptorType": {"$eq": "MCP"}}, {"name": {"$eq": "my-tool"}}]}`. |

Response (`SearchRegistryRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryRecords` | list<[RegistryRecordSummary](shapes-3.md#registryrecordsummary)> | body |  | The list of registry records that match the search query, ordered by relevance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartBatchEvaluation`

- Starts a batch evaluation job that evaluates agent performance across multiple sessions. Batch evaluations pull agent traces from CloudWatch Logs or an existing online evaluation configuration and run specified evaluators and insights against them.
- HTTP: `POST /evaluations/batch-evaluate` (success 202)
- CLI: `aws bedrock-agentcore start-batch-evaluation`
- boto3: `start_batch_evaluation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StartBatchEvaluation`
- Idempotent

Request (`StartBatchEvaluationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `batchEvaluationName` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the batch evaluation. Must be unique within your account. |
| `evaluators` | list<[Evaluator](shapes-1.md#evaluator)> | body | no | length ..10 | The list of evaluators to apply during the batch evaluation. Can include both built-in evaluators and custom evaluators. Maximum of 10 evaluators. |
| `insights` | list<[Insight](shapes-2.md#insight)> | body | no | length ..10 | The list of insight analyses to run against sessions during the batch evaluation. Maximum of 10 insights. |
| `dataSourceConfig` | [DataSourceConfig](shapes-3.md#datasourceconfig) | body | yes |  | The data source configuration that specifies where to pull agent session traces from for evaluation. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |
| `evaluationMetadata` | [EvaluationMetadata](shapes-3.md#evaluationmetadata) | body | no |  | Optional metadata for the evaluation, including session-specific ground truth data and test scenario identifiers. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to associate with the batch evaluation. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key used to encrypt evaluation data. If provided, customer data is encrypted at rest with the specified key. |
| `description` | string | body | no | length ..200 | The description of the batch evaluation. |
| `outputConfig` | [OutputConfig](shapes-3.md#outputconfig) | body | no |  |  |
| `datasetExecutionConfig` | [DatasetExecutionConfig](shapes-1.md#datasetexecutionconfig) | body | no |  | The configuration for running the scenarios in a dataset against an agent before evaluating the resulting sessions. When you specify this field, the batch evaluation runs each scenario in the dataset against the agent. It then evaluates the sessions that the agent produces. You must also specify `evaluators` and a `dataSourceConfig` that uses `cloudWatchLogs`. Configure `cloudWatchLogs` with the service name and log groups that the agent uses for its traces. You can't specify `insights` or an `onlineEvaluationConfigSource` data source with this field. |

Response (`StartBatchEvaluationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the created batch evaluation. |
| `batchEvaluationArn` | string | body |  | The Amazon Resource Name (ARN) of the created batch evaluation. |
| `batchEvaluationName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the batch evaluation. |
| `evaluators` | list<[Evaluator](shapes-1.md#evaluator)> | body |  | The list of evaluators applied during the batch evaluation. |
| `insights` | list<[Insight](shapes-2.md#insight)> | body | length 0..10 | The list of insight analyses applied during the batch evaluation. |
| `status` | [BatchEvaluationStatus](shapes-1.md#batchevaluationstatus) | body |  | The status of the batch evaluation. |
| `createdAt` | timestamp | body |  | The timestamp when the batch evaluation was created. |
| `outputConfig` | [OutputConfig](shapes-3.md#outputconfig) | body |  | The output configuration specifying where evaluation results are written. |
| `tags` | map<string, string> | body | length 0..50 | The tags associated with the batch evaluation. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key used to encrypt evaluation data. |
| `description` | string | body | length ..200 | The description of the batch evaluation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartBrowserSession`

- Creates and initializes a browser session in Amazon Bedrock AgentCore. The session enables agents to navigate and interact with web content, extract information from websites, and perform web-based tasks as part of their response generation.<br>To create a session, you must specify a browser identifier and a name. You can also configure the viewport dimensions to control the visible area of web content. The session remains active until it times out or you explicitly stop it using the `StopBrowserSession` operation.<br>The following operations are related to `StartBrowserSession`:<br>- [GetBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetBrowserSession.html)<br>- [UpdateBrowserStream](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_UpdateBrowserStream.html)<br>- [SaveBrowserSessionProfile](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_SaveBrowserSessionProfile.html)<br>- [StopBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StopBrowserSession.html)<br>- [InvokeBrowser](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_InvokeBrowser.html)
- HTTP: `PUT /browsers/{browserIdentifier}/sessions/start` (success 200)
- CLI: `aws bedrock-agentcore start-browser-session`
- boto3: `start_browser_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StartBrowserSession`
- Idempotent

Request (`StartBrowserSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | The parent trace information for distributed tracing. |
| `browserIdentifier` | string | uri | yes |  | The unique identifier of the browser to use for this session. This identifier specifies which browser environment to initialize for the session. |
| `name` | string | body | no | length 1..100 | The name of the browser session. This name helps you identify and manage the session. The name does not need to be unique. |
| `sessionTimeoutSeconds` | integer | body | no | range 1..28800; model default `3600` | The duration in seconds (time-to-live) after which the session automatically terminates, regardless of ongoing activity. Defaults to 3600 seconds (1 hour). Recommended minimum: 60 seconds. Maximum allowed: 28,800 seconds (8 hours). |
| `viewPort` | [ViewPort](shapes-4.md#viewport) | body | no |  | The dimensions of the browser viewport for this session. This determines the visible area of the web content and affects how web pages are rendered. If not specified, Amazon Bedrock AgentCore uses a default viewport size. |
| `extensions` | list<[BrowserExtension](shapes-3.md#browserextension)> | body | no | length 1..10 | A list of browser extensions to load into the browser session. |
| `profileConfiguration` | [BrowserProfileConfiguration](shapes-1.md#browserprofileconfiguration) | body | no |  | The browser profile configuration to use for this session. A browser profile contains persistent data such as cookies and local storage that can be reused across multiple browser sessions. If specified, the session initializes with the profile's stored data, enabling continuity for tasks that require authentication or personalized settings. |
| `proxyConfiguration` | [ProxyConfiguration](shapes-3.md#proxyconfiguration) | body | no |  | Optional proxy configuration for routing browser traffic through customer-specified proxy servers. When provided, enables HTTP Basic authentication via Amazon Web Services Secrets Manager and domain-based routing rules. Requires `secretsmanager:GetSecretValue` IAM permission for the specified secret ARNs. |
| `enterprisePolicies` | list<[BrowserEnterprisePolicy](shapes-3.md#browserenterprisepolicy)> | body | no | length 0..100 | A list of files containing enterprise policies for the browser. |
| `certificates` | list<[Certificate](shapes-3.md#certificate)> | body | no | length 1..200 | A list of certificates to install in the browser session. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | no | length 0..10 | The file system configurations to mount into the browser session. Use these configurations to mount your own Amazon Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your session can then read and write your data. If you don't specify this field, no additional file systems are mounted. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error. This parameter helps prevent the creation of duplicate sessions if there are temporary network issues. |

Response (`StartBrowserSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserIdentifier` | string | body |  | The identifier of the browser. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the created browser session. |
| `createdAt` | timestamp | body |  | The timestamp when the browser session was created. |
| `streams` | [BrowserSessionStream](shapes-2.md#browsersessionstream) | body |  | The streams associated with this browser session. These include the automation stream and live view stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartCodeInterpreterSession`

- Creates and initializes a code interpreter session in Amazon Bedrock AgentCore. The session enables agents to execute code as part of their response generation, supporting programming languages such as Python for data analysis, visualization, and computation tasks.<br>To create a session, you must specify a code interpreter identifier and a name. The session remains active until it times out or you explicitly stop it using the `StopCodeInterpreterSession` operation.<br>The following operations are related to `StartCodeInterpreterSession`:<br>- [InvokeCodeInterpreter](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_InvokeCodeInterpreter.html)<br>- [GetCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetCodeInterpreterSession.html)<br>- [StopCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StopCodeInterpreterSession.html)
- HTTP: `PUT /code-interpreters/{codeInterpreterIdentifier}/sessions/start` (success 200)
- CLI: `aws bedrock-agentcore start-code-interpreter-session`
- boto3: `start_code_interpreter_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StartCodeInterpreterSession`
- Idempotent

Request (`StartCodeInterpreterSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | The parent trace information for distributed tracing. |
| `codeInterpreterIdentifier` | string | uri | yes |  | The unique identifier of the code interpreter to use for this session. This identifier specifies which code interpreter environment to initialize for the session. |
| `name` | string | body | no | length 1..100 | The name of the code interpreter session. This name helps you identify and manage the session. The name does not need to be unique. |
| `sessionTimeoutSeconds` | integer | body | no | range 1..28800; model default `900` | The duration in seconds (time-to-live) after which the session automatically terminates, regardless of ongoing activity. Defaults to 900 seconds (15 minutes). Recommended minimum: 60 seconds. Maximum allowed: 28,800 seconds (8 hours). |
| `certificates` | list<[Certificate](shapes-3.md#certificate)> | body | no | length 1..200 | A list of certificates to install in the code interpreter session. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | no | length 0..10 | The file system configurations to mount into the code interpreter session. Use these configurations to mount your own Amazon Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your session can then read and write your data. If you don't specify this field, no additional file systems are mounted. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error. This parameter helps prevent the creation of duplicate sessions if there are temporary network issues. |

Response (`StartCodeInterpreterSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterIdentifier` | string | body |  | The identifier of the code interpreter. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the created code interpreter session. |
| `createdAt` | timestamp | body |  | The time at which the code interpreter session was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartDatasetGeneration`

- Starts a dataset generation, which creates examples for an existing dataset from your agent's traces. The dataset must be `ACTIVE`. Each generation produces one scenario type, set by `scenarioType`. When the generation finishes, AgentCore adds the examples to the dataset's draft. Examples that duplicate each other, or that duplicate examples already in the draft, are left out.<br>A dataset can have only one generation in progress at a time. While it runs, requests that change the dataset's draft or publish a version are rejected with a `ConflictException`.<br>AgentCore reads the traces with your credentials, so you need read access to the trace log groups, and to the dataset's KMS key if the dataset uses a customer managed key. The draft can hold at most 1,000 examples, including the examples this generation can add (`maxScenarios`).<br>The operation returns immediately. To track progress, call `GetDatasetGeneration`.
- HTTP: `POST /datasets/{datasetId}/generations` (success 202)
- CLI: `aws bedrock-agentcore start-dataset-generation`
- boto3: `start_dataset_generation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StartDatasetGeneration`
- Idempotent

Request (`StartDatasetGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset to add the generated examples to. The dataset must be `ACTIVE`. |
| `name` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the dataset generation. The generation ID starts with this name. |
| `description` | string | body | no | length ..200 | A description of the dataset generation. |
| `scenarioType` | [ScenarioType](shapes-3.md#scenariotype) | body | no |  | The type of scenario to generate. If you don't specify a value, the generation produces `DYNAMIC` scenarios. |
| `source` | [GenerationSource](shapes-4.md#generationsource) | body | yes |  | Where the generation reads sessions from, and how it selects, samples, labels and redacts them. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |

Response (`StartDatasetGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `generationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the dataset generation. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the dataset generation. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `status` | [DatasetGenerationStatus](shapes-1.md#datasetgenerationstatus) | body |  | The status of the dataset generation. |
| `createdAt` | timestamp | body |  | The time at which the dataset generation started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartMemoryExtractionJob`

- Starts a memory extraction job that processes events that failed extraction previously in an AgentCore Memory resource and produces structured memory records. When earlier extraction attempts have left events unprocessed, this job will pick up and extract those as well.<br>To use this operation, you must have the `bedrock-agentcore:StartMemoryExtractionJob` permission.
- HTTP: `POST /memories/{memoryId}/extractionJobs/start`
- CLI: `aws bedrock-agentcore start-memory-extraction-job`
- boto3: `start_memory_extraction_job` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StartMemoryExtractionJob`
- Idempotent

Request (`StartMemoryExtractionJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the memory for which to start extraction jobs. |
| `extractionJob` | [ExtractionJob](shapes-1.md#extractionjob) | body | yes |  | Extraction job to start in this operation. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier to ensure idempotent processing of the request. |

Response (`StartMemoryExtractionJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body |  | Extraction Job ID that was attempted to start. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartRecommendation`

- Starts a recommendation job that analyzes agent traces and generates optimization suggestions for system prompts or tool descriptions to improve agent performance.
- HTTP: `POST /recommendations` (success 202)
- CLI: `aws bedrock-agentcore start-recommendation`
- boto3: `start_recommendation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StartRecommendation`

Request (`StartRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length ..100; pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the recommendation. Must be unique within your account. |
| `description` | string | body | no | length ..4096 | The description of the recommendation. |
| `type` | [RecommendationType](shapes-3.md#recommendationtype) | body | yes |  | The type of recommendation to generate. Valid values are `SYSTEM_PROMPT_RECOMMENDATION` for system prompt optimization or `TOOL_DESCRIPTION_RECOMMENDATION` for tool description optimization. |
| `recommendationConfig` | [RecommendationConfig](shapes-3.md#recommendationconfig) | body | yes |  | The configuration for the recommendation, including the input to optimize, agent traces to analyze, and evaluation settings. |
| `kmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key used to encrypt recommendation data. If provided, customer data is encrypted at rest with the specified key. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to associate with the recommendation. |

Response (`StartRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | body | pattern `^[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The unique identifier of the created recommendation. |
| `recommendationArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:recommendation/[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The Amazon Resource Name (ARN) of the created recommendation. |
| `name` | string | body | length ..100; pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the recommendation. |
| `description` | string | body | length ..4096 | The description of the recommendation. |
| `type` | [RecommendationType](shapes-3.md#recommendationtype) | body |  | The type of recommendation. |
| `recommendationConfig` | [RecommendationConfig](shapes-3.md#recommendationconfig) | body |  | The configuration for the recommendation. |
| `status` | [RecommendationStatus](shapes-3.md#recommendationstatus) | body |  | The status of the recommendation. |
| `createdAt` | timestamp | body |  | The timestamp when the recommendation was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the recommendation was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StopBatchEvaluation`

- Stops a running batch evaluation. Sessions that have already been evaluated retain their results.
- HTTP: `POST /evaluations/batch-evaluate/{batchEvaluationId}/stop` (success 202)
- CLI: `aws bedrock-agentcore stop-batch-evaluation`
- boto3: `stop_batch_evaluation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StopBatchEvaluation`

Request (`StopBatchEvaluationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `batchEvaluationId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the batch evaluation to stop. |

Response (`StopBatchEvaluationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the stopped batch evaluation. |
| `batchEvaluationArn` | string | body |  | The Amazon Resource Name (ARN) of the stopped batch evaluation. |
| `status` | [BatchEvaluationStatus](shapes-1.md#batchevaluationstatus) | body |  | The status of the batch evaluation after the stop request. |
| `description` | string | body | length ..200 | The description of the batch evaluation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `StopBrowserSession`

- Terminates an active browser session in Amazon Bedrock AgentCore. This operation stops the session, releases associated resources, and makes the session unavailable for further use.<br>To stop a browser session, you must specify both the browser identifier and the session ID. Once stopped, a session cannot be restarted; you must create a new session using `StartBrowserSession`.<br>The following operations are related to `StopBrowserSession`:<br>- [StartBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartBrowserSession.html)<br>- [GetBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetBrowserSession.html)
- HTTP: `PUT /browsers/{browserIdentifier}/sessions/stop` (success 200)
- CLI: `aws bedrock-agentcore stop-browser-session`
- boto3: `stop_browser_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StopBrowserSession`
- Idempotent

Request (`StopBrowserSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | The parent trace information for distributed tracing. |
| `browserIdentifier` | string | uri | yes |  | The unique identifier of the browser associated with the session. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the browser session to stop. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error. |

Response (`StopBrowserSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserIdentifier` | string | body |  | The identifier of the browser. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the browser session. |
| `lastUpdatedAt` | timestamp | body |  | The time at which the browser session was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StopCodeInterpreterSession`

- Terminates an active code interpreter session in Amazon Bedrock AgentCore. This operation stops the session, releases associated resources, and makes the session unavailable for further use.<br>To stop a code interpreter session, you must specify both the code interpreter identifier and the session ID. Once stopped, a session cannot be restarted; you must create a new session using `StartCodeInterpreterSession`.<br>The following operations are related to `StopCodeInterpreterSession`:<br>- [StartCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartCodeInterpreterSession.html)<br>- [GetCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetCodeInterpreterSession.html)
- HTTP: `PUT /code-interpreters/{codeInterpreterIdentifier}/sessions/stop` (success 200)
- CLI: `aws bedrock-agentcore stop-code-interpreter-session`
- boto3: `stop_code_interpreter_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StopCodeInterpreterSession`
- Idempotent

Request (`StopCodeInterpreterSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | The parent trace information for distributed tracing. |
| `codeInterpreterIdentifier` | string | uri | yes |  | The unique identifier of the code interpreter associated with the session. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the code interpreter session to stop. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error. |

Response (`StopCodeInterpreterSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterIdentifier` | string | body |  | The identifier of the code interpreter. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the code interpreter session. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the code interpreter session was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StopRuntimeSession`

- Stops a session that is running in an running AgentCore Runtime agent.
- HTTP: `POST /runtimes/{agentRuntimeArn}/stopruntimesession` (success 200)
- CLI: `aws bedrock-agentcore stop-runtime-session`
- boto3: `stop_runtime_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:StopRuntimeSession`
- Idempotent

Request (`StopRuntimeSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | yes | length 33..256 | The ID of the session that you want to stop. |
| `agentRuntimeArn` | string | uri | yes |  | The ARN of the agent that contains the session that you want to stop. |
| `qualifier` | string | query `qualifier` | no |  | Optional qualifier to specify an agent alias, such as `prod`code> or `dev`. If you don't provide a value, the DEFAULT alias is used. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | Idempotent token used to identify the request. If you use the same token with multiple requests, the same response is returned. Use ClientToken to prevent the same request from being processed more than once. |

Response (`StopRuntimeSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the session that you requested to stop. |
| `statusCode` | integer | status code |  | The status code of the request to stop the session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`RuntimeClientError`](shapes-3.md#runtimeclienterror), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateABTest`

- Updates an A/B test's configuration, including variants, traffic allocation, evaluation settings, or execution status.
- HTTP: `PUT /ab-tests/{abTestId}` (success 202)
- CLI: `aws bedrock-agentcore update-ab-test`
- boto3: `update_ab_test` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:UpdateABTest`, `iam:PassRole`
- Idempotent

Request (`UpdateABTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `abTestId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the A/B test to update. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |
| `name` | string | body | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The updated name of the A/B test. |
| `description` | string | body | no | length 1..200 | The updated description of the A/B test. |
| `variants` | list<[Variant](shapes-4.md#variant)> | body | no | length 2..2 | The updated list of variants. |
| `gatewayFilter` | [GatewayFilter](shapes-1.md#gatewayfilter) | body | no |  | The updated gateway filter. |
| `evaluationConfig` | [ABTestEvaluationConfig](shapes-2.md#abtestevaluationconfig) | body | no |  | The updated evaluation configuration. |
| `roleArn` | string | body | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The updated IAM role ARN. |
| `executionStatus` | [ABTestExecutionStatus](shapes-1.md#abtestexecutionstatus) | body | no |  | The updated execution status to enable or disable the A/B test. |

Response (`UpdateABTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `abTestId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the updated A/B test. |
| `abTestArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:ab-test/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the updated A/B test. |
| `status` | [ABTestStatus](shapes-1.md#abteststatus) | body |  | The status of the A/B test. |
| `executionStatus` | [ABTestExecutionStatus](shapes-1.md#abtestexecutionstatus) | body |  | The execution status of the A/B test. |
| `updatedAt` | timestamp | body |  | The timestamp when the A/B test was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateAgentInsight`

- Updates the archive status of an Amazon Bedrock AgentCore Agent Insight.
- HTTP: `PUT /agentinsights/{agentInsightId}` (success 200)
- CLI: `aws bedrock-agentcore update-agent-insight`
- boto3: `update_agent_insight` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:UpdateAgentInsight`
- Idempotent

Request (`UpdateAgentInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationName` | string | query `applicationName` | yes | length 1..256 | The application that the Agent Insight belongs to. |
| `agentInsightId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Agent Insight to update. |
| `archiveStatus` | [AgentInsightArchiveStatus](shapes-1.md#agentinsightarchivestatus) | body | yes |  | The archive status to apply to the Agent Insight. Valid values:<br>- `ACTIVE` - Marks the insight as active.<br>- `ARCHIVED` - Marks the insight as archived. |

Response (`UpdateAgentInsightResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `agentInsightId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the updated Agent Insight. |
| `archiveStatus` | [AgentInsightArchiveStatus](shapes-1.md#agentinsightarchivestatus) | body |  | The archive status of the updated Agent Insight. Valid values:<br>- `ACTIVE` - The insight is active.<br>- `ARCHIVED` - The insight is archived. |
| `updatedAt` | timestamp | body |  | The date and time when the Agent Insight was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateBrowserStream`

- Updates a browser stream. To use this operation, you must have permissions to perform the bedrock:UpdateBrowserStream action.
- HTTP: `PUT /browsers/{browserIdentifier}/sessions/streams/update` (success 200)
- CLI: `aws bedrock-agentcore update-browser-stream`
- boto3: `update_browser_stream` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:UpdateBrowserStream`
- Idempotent

Request (`UpdateBrowserStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `browserIdentifier` | string | uri | yes |  | The identifier of the browser. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the browser session. |
| `streamUpdate` | [StreamUpdate](shapes-3.md#streamupdate) | body | yes |  | The update to apply to the browser stream. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. |

Response (`UpdateBrowserStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserIdentifier` | string | body |  | The identifier of the browser. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the browser session. |
| `streams` | [BrowserSessionStream](shapes-2.md#browsersessionstream) | body |  |  |
| `updatedAt` | timestamp | body |  | The time at which the browser stream was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `SearchRegistryRecords` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Legacy Amazon Bedrock AgentCore Registry reached end of support on 2026-10-30. Use AWS Agent Registry instead.", since "2026-10-30").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `StartDatasetGeneration`: `bedrock-agentcore:StartDatasetGeneration` (linked to https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartDatasetGeneration.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agentcore/2024-02-28/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
