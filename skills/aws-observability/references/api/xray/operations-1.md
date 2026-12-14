---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json
---

# AWS X-Ray operations (xray)

## Signature / Usage

Operations of `xray` (sdkId `XRay`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetTraces`, built from the `smithy.api#http` trait; no values or body.

```http
POST /Traces HTTP/1.1
```

## Options / Props

### `BatchGetTraces`

- Note:<br>You cannot find traces through this API if Transaction Search is enabled since trace is not indexed in X-Ray.<br>Retrieves a list of traces specified by ID. Each trace is a collection of segment documents that originates from a single request. Use `GetTraceSummaries` to get a list of trace IDs.
- HTTP: `POST /Traces` (success 200)
- CLI: `aws xray batch-get-traces`
- boto3: `batch_get_traces` (client `xray`)
- IAM actions: `xray:BatchGetTraces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Traces`

Request (`BatchGetTracesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TraceIds` | list<string> | body | yes |  | Specify the trace IDs of requests for which to retrieve segments. |
| `NextToken` | string | body | no |  | Pagination token. |

Response (`BatchGetTracesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Traces` | list<[Trace](shapes-1.md#trace)> | body |  | Full traces for the specified requests. |
| `UnprocessedTraceIds` | list<string> | body |  | Trace IDs of requests that haven't been processed. |
| `NextToken` | string | body |  | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `CancelTraceRetrieval`

- Cancels an ongoing trace retrieval job initiated by `StartTraceRetrieval` using the provided `RetrievalToken`. A successful cancellation will return an HTTP 200 response.
- HTTP: `POST /CancelTraceRetrieval` (success 200)
- CLI: `aws xray cancel-trace-retrieval`
- boto3: `cancel_trace_retrieval` (client `xray`)
- IAM actions: `xray:CancelTraceRetrieval`

Request (`CancelTraceRetrievalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RetrievalToken` | string | body | yes | length 0..1020 | Retrieval token. |

Response (`CancelTraceRetrievalResult`):

(no members)

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `CreateGroup`

- Creates a group resource with a name and a filter expression.
- HTTP: `POST /CreateGroup` (success 200)
- CLI: `aws xray create-group`
- boto3: `create_group` (client `xray`)
- IAM actions: `xray:CreateGroup`, `xray:TagResource`

Request (`CreateGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | yes | length 1..32 | The case-sensitive name of the new group. Default is a reserved name and names must be unique. |
| `FilterExpression` | string | body | no |  | The filter expression defining criteria by which to group traces. |
| `InsightsConfiguration` | [InsightsConfiguration](shapes-1.md#insightsconfiguration) | body | no |  | The structure containing configurations related to insights.<br>- The InsightsEnabled boolean can be set to true to enable insights for the new group or false to disable insights for the new group.<br>- The NotificationsEnabled boolean can be set to true to enable insights notifications for the new group. Notifications may only be enabled on a group with InsightsEnabled set to true. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A map that contains one or more tag keys and tag values to attach to an X-Ray group. For more information about ways to use tags, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.<br>The following restrictions apply to tags:<br>- Maximum number of user-applied tags per resource: 50<br>- Maximum tag key length: 128 Unicode characters<br>- Maximum tag value length: 256 Unicode characters<br>- Valid values for key and value: a-z, A-Z, 0-9, space, and the following characters: \_ . : / = + - and @<br>- Tag keys and values are case sensitive.<br>- Don't use `aws:` as a prefix for keys; it's reserved for Amazon Web Services use. |

Response (`CreateGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | The group that was created. Contains the name of the group that was created, the Amazon Resource Name (ARN) of the group that was generated based on the group name, the filter expression, and the insight configuration that was assigned to the group. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `CreateSamplingRule`

- Creates a rule to control sampling behavior for instrumented applications. Services retrieve rules with [GetSamplingRules](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingRules.html), and evaluate each rule in ascending order of priority for each request. If a rule matches, the service records a trace, borrowing it from the reservoir size. After 10 seconds, the service reports back to X-Ray with [GetSamplingTargets](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingTargets.html) to get updated versions of each in-use rule. The updated rule contains a trace quota that the service can use instead of borrowing from the reservoir.
- HTTP: `POST /CreateSamplingRule` (success 200)
- CLI: `aws xray create-sampling-rule`
- boto3: `create_sampling_rule` (client `xray`)
- IAM actions: `xray:CreateSamplingRule`, `xray:TagResource`

Request (`CreateSamplingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SamplingRule` | [SamplingRule](shapes-1.md#samplingrule) | body | yes |  | The rule definition. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A map that contains one or more tag keys and tag values to attach to an X-Ray sampling rule. For more information about ways to use tags, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.<br>The following restrictions apply to tags:<br>- Maximum number of user-applied tags per resource: 50<br>- Maximum tag key length: 128 Unicode characters<br>- Maximum tag value length: 256 Unicode characters<br>- Valid values for key and value: a-z, A-Z, 0-9, space, and the following characters: \_ . : / = + - and @<br>- Tag keys and values are case sensitive.<br>- Don't use `aws:` as a prefix for keys; it's reserved for Amazon Web Services use. |

Response (`CreateSamplingRuleResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SamplingRuleRecord` | [SamplingRuleRecord](shapes-1.md#samplingrulerecord) | body |  | The saved rule definition and metadata. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`RuleLimitExceededException`](shapes-1.md#rulelimitexceededexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `DeleteGroup`

- Deletes a group resource.
- HTTP: `POST /DeleteGroup` (success 200)
- CLI: `aws xray delete-group`
- boto3: `delete_group` (client `xray`)
- IAM actions: `xray:DeleteGroup`

Request (`DeleteGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..32 | The case-sensitive name of the group. |
| `GroupARN` | string | body | no | length 1..400 | The ARN of the group that was generated on creation. |

Response (`DeleteGroupResult`):

(no members)

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `DeleteResourcePolicy`

- Deletes a resource policy from the target Amazon Web Services account.
- HTTP: `POST /DeleteResourcePolicy` (success 200)
- CLI: `aws xray delete-resource-policy`
- boto3: `delete_resource_policy` (client `xray`)
- IAM actions: `xray:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyName` | string | body | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the resource policy to delete. |
| `PolicyRevisionId` | string | body | no |  | Specifies a specific policy revision to delete. Provide a `PolicyRevisionId` to ensure an atomic delete operation. If the provided revision id does not match the latest policy revision id, an `InvalidPolicyRevisionIdException` exception is returned. |

Response (`DeleteResourcePolicyResult`):

(no members)

Errors: [`InvalidPolicyRevisionIdException`](shapes-1.md#invalidpolicyrevisionidexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `DeleteSamplingRule`

- Deletes a sampling rule.
- HTTP: `POST /DeleteSamplingRule` (success 200)
- CLI: `aws xray delete-sampling-rule`
- boto3: `delete_sampling_rule` (client `xray`)
- IAM actions: `xray:DeleteSamplingRule`

Request (`DeleteSamplingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleName` | string | body | no |  | The name of the sampling rule. Specify a rule by either name or ARN, but not both. |
| `RuleARN` | string | body | no |  | The ARN of the sampling rule. Specify a rule by either name or ARN, but not both. |

Response (`DeleteSamplingRuleResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SamplingRuleRecord` | [SamplingRuleRecord](shapes-1.md#samplingrulerecord) | body |  | The deleted rule definition and metadata. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetEncryptionConfig`

- Retrieves the current encryption configuration for X-Ray data.
- HTTP: `POST /EncryptionConfig` (success 200)
- CLI: `aws xray get-encryption-config`
- boto3: `get_encryption_config` (client `xray`)
- IAM actions: `xray:GetEncryptionConfig`

Request (`GetEncryptionConfigRequest`):

(no members)

Response (`GetEncryptionConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | body |  | The encryption configuration document. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetGroup`

- Retrieves group resource details.
- HTTP: `POST /GetGroup` (success 200)
- CLI: `aws xray get-group`
- boto3: `get_group` (client `xray`)
- IAM actions: `xray:GetGroup`

Request (`GetGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..32 | The case-sensitive name of the group. |
| `GroupARN` | string | body | no | length 1..400 | The ARN of the group that was generated on creation. |

Response (`GetGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | The group that was requested. Contains the name of the group, the ARN of the group, the filter expression, and the insight configuration assigned to the group. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetGroups`

- Retrieves all active group details.
- HTTP: `POST /Groups` (success 200)
- CLI: `aws xray get-groups`
- boto3: `get_groups` (client `xray`)
- IAM actions: `xray:GetGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Groups`

Request (`GetGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..100 | Pagination token. |

Response (`GetGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Groups` | list<[GroupSummary](shapes-1.md#groupsummary)> | body |  | The collection of all active groups. |
| `NextToken` | string | body |  | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetIndexingRules`

- Retrieves all indexing rules.<br>Indexing rules are used to determine the server-side sampling rate for spans ingested through the CloudWatchLogs destination and indexed by X-Ray. For more information, see [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html).
- HTTP: `POST /GetIndexingRules` (success 200)
- CLI: `aws xray get-indexing-rules`
- boto3: `get_indexing_rules` (client `xray`)
- IAM actions: `xray:GetIndexingRules`

Request (`GetIndexingRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | Specify the pagination token returned by a previous request to retrieve the next page of indexes. |

Response (`GetIndexingRulesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IndexingRules` | list<[IndexingRule](shapes-1.md#indexingrule)> | body | length 1..10 | Retrieves all indexing rules. |
| `NextToken` | string | body |  | Specify the pagination token returned by a previous request to retrieve the next page of indexes. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetInsight`

- Retrieves the summary information of an insight. This includes impact to clients and root cause services, the top anomalous services, the category, the state of the insight, and the start and end time of the insight.
- HTTP: `POST /Insight` (success 200)
- CLI: `aws xray get-insight`
- boto3: `get_insight` (client `xray`)
- IAM actions: `xray:GetInsight`

Request (`GetInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightId` | string | body | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The insight's unique identifier. Use the GetInsightSummaries action to retrieve an InsightId. |

Response (`GetInsightResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Insight` | [Insight](shapes-1.md#insight) | body |  | The summary information of an insight. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetInsightEvents`

- X-Ray reevaluates insights periodically until they're resolved, and records each intermediate state as an event. You can review an insight's events in the Impact Timeline on the Inspect page in the X-Ray console.
- HTTP: `POST /InsightEvents` (success 200)
- CLI: `aws xray get-insight-events`
- boto3: `get_insight_events` (client `xray`)
- IAM actions: `xray:GetInsightEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetInsightEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightId` | string | body | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The insight's unique identifier. Use the GetInsightSummaries action to retrieve an InsightId. |
| `MaxResults` | integer | body | no | range 1..50 | Used to retrieve at most the specified value of events. |
| `NextToken` | string | body | no | length 1..2000 | Specify the pagination token returned by a previous request to retrieve the next page of events. |

Response (`GetInsightEventsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightEvents` | list<[InsightEvent](shapes-1.md#insightevent)> | body |  | A detailed description of the event. This includes the time of the event, client and root cause impact statistics, and the top anomalous service at the time of the event. |
| `NextToken` | string | body | length 1..2000 | Use this token to retrieve the next page of insight events. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetInsightImpactGraph`

- Retrieves a service graph structure filtered by the specified insight. The service graph is limited to only structural information. For a complete service graph, use this API with the GetServiceGraph API.
- HTTP: `POST /InsightImpactGraph` (success 200)
- CLI: `aws xray get-insight-impact-graph`
- boto3: `get_insight_impact_graph` (client `xray`)
- IAM actions: `xray:GetInsightImpactGraph`

Request (`GetInsightImpactGraphRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightId` | string | body | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The insight's unique identifier. Use the GetInsightSummaries action to retrieve an InsightId. |
| `StartTime` | timestamp | body | yes |  | The estimated start time of the insight, in Unix time seconds. The StartTime is inclusive of the value provided and can't be more than 30 days old. |
| `EndTime` | timestamp | body | yes |  | The estimated end time of the insight, in Unix time seconds. The EndTime is exclusive of the value provided. The time range between the start time and end time can't be more than six hours. |
| `NextToken` | string | body | no | length 1..2000 | Specify the pagination token returned by a previous request to retrieve the next page of results. |

Response (`GetInsightImpactGraphResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightId` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The insight's unique identifier. |
| `StartTime` | timestamp | body |  | The provided start time. |
| `EndTime` | timestamp | body |  | The provided end time. |
| `ServiceGraphStartTime` | timestamp | body |  | The time, in Unix seconds, at which the service graph started. |
| `ServiceGraphEndTime` | timestamp | body |  | The time, in Unix seconds, at which the service graph ended. |
| `Services` | list<[InsightImpactGraphService](shapes-1.md#insightimpactgraphservice)> | body |  | The Amazon Web Services instrumented services related to the insight. |
| `NextToken` | string | body | length 1..2000 | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetInsightSummaries`

- Retrieves the summaries of all insights in the specified group matching the provided filter values.
- HTTP: `POST /InsightSummaries` (success 200)
- CLI: `aws xray get-insight-summaries`
- boto3: `get_insight_summaries` (client `xray`)
- IAM actions: `xray:GetInsightSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetInsightSummariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `States` | list<[InsightState](shapes-1.md#insightstate)> | body | no | length 0..1 | The list of insight states. |
| `GroupARN` | string | body | no | length 1..400 | The Amazon Resource Name (ARN) of the group. Required if the GroupName isn't provided. |
| `GroupName` | string | body | no | length 1..32 | The name of the group. Required if the GroupARN isn't provided. |
| `StartTime` | timestamp | body | yes |  | The beginning of the time frame in which the insights started. The start time can't be more than 30 days old. |
| `EndTime` | timestamp | body | yes |  | The end of the time frame in which the insights ended. The end time can't be more than 30 days old. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to display. |
| `NextToken` | string | body | no | length 1..2000 | Pagination token. |

Response (`GetInsightSummariesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightSummaries` | list<[InsightSummary](shapes-1.md#insightsummary)> | body |  | The summary of each insight within the group matching the provided filters. The summary contains the InsightID, start and end time, the root cause service, the root cause and client impact statistics, the top anomalous services, and the status of the insight. |
| `NextToken` | string | body | length 1..2000 | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetRetrievedTracesGraph`

- Retrieves a service graph for traces based on the specified `RetrievalToken` from the CloudWatch log group generated by Transaction Search. This API does not initiate a retrieval job. You must first execute `StartTraceRetrieval` to obtain the required `RetrievalToken`.<br>The trace graph describes services that process incoming requests and any downstream services they call, which may include Amazon Web Services resources, external APIs, or databases.<br>The response is empty until the `RetrievalStatus` is COMPLETE. Retry the request after the status changes from RUNNING or SCHEDULED to COMPLETE to access the full service graph.<br>When CloudWatch log is the destination, this API can support cross-account observability and service graph retrieval across linked accounts.<br>For retrieving graphs from X-Ray directly as opposed to the Transaction-Search Log group, see [GetTraceGraph](https://docs.aws.amazon.com/xray/latest/api/API_GetTraceGraph.html).
- HTTP: `POST /GetRetrievedTracesGraph` (success 200)
- CLI: `aws xray get-retrieved-traces-graph`
- boto3: `get_retrieved_traces_graph` (client `xray`)
- IAM actions: `xray:GetRetrievedTracesGraph`

Request (`GetRetrievedTracesGraphRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RetrievalToken` | string | body | yes | length 0..1020 | Retrieval token. |
| `NextToken` | string | body | no |  | Specify the pagination token returned by a previous request to retrieve the next page of indexes. |

Response (`GetRetrievedTracesGraphResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RetrievalStatus` | [RetrievalStatus](shapes-1.md#retrievalstatus) | body |  | Status of the retrieval. |
| `Services` | list<[RetrievedService](shapes-1.md#retrievedservice)> | body | length 0..1000 | Retrieved services. |
| `NextToken` | string | body |  | Specify the pagination token returned by a previous request to retrieve the next page of indexes. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetSamplingRules`

- Retrieves all sampling rules.
- HTTP: `POST /GetSamplingRules` (success 200)
- CLI: `aws xray get-sampling-rules`
- boto3: `get_sampling_rules` (client `xray`)
- IAM actions: `xray:GetSamplingRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SamplingRuleRecords`

Request (`GetSamplingRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | Pagination token. |

Response (`GetSamplingRulesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SamplingRuleRecords` | list<[SamplingRuleRecord](shapes-1.md#samplingrulerecord)> | body |  | Rule definitions and metadata. |
| `NextToken` | string | body |  | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetSamplingStatisticSummaries`

- Retrieves information about recent sampling results for all sampling rules.
- HTTP: `POST /SamplingStatisticSummaries` (success 200)
- CLI: `aws xray get-sampling-statistic-summaries`
- boto3: `get_sampling_statistic_summaries` (client `xray`)
- IAM actions: `xray:GetSamplingStatisticSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SamplingStatisticSummaries`

Request (`GetSamplingStatisticSummariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | Pagination token. |

Response (`GetSamplingStatisticSummariesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SamplingStatisticSummaries` | list<[SamplingStatisticSummary](shapes-1.md#samplingstatisticsummary)> | body |  | Information about the number of requests instrumented for each sampling rule. |
| `NextToken` | string | body |  | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetSamplingTargets`

- Requests a sampling quota for rules that the service is using to sample requests.
- HTTP: `POST /SamplingTargets` (success 200)
- CLI: `aws xray get-sampling-targets`
- boto3: `get_sampling_targets` (client `xray`)
- IAM actions: `xray:GetSamplingTargets`

Request (`GetSamplingTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SamplingStatisticsDocuments` | list<[SamplingStatisticsDocument](shapes-1.md#samplingstatisticsdocument)> | body | yes | length 0..25 | Information about rules that the service is using to sample requests. |
| `SamplingBoostStatisticsDocuments` | list<[SamplingBoostStatisticsDocument](shapes-1.md#samplingbooststatisticsdocument)> | body | no | length 0..25 | Information about rules that the service is using to boost sampling rate. |

Response (`GetSamplingTargetsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SamplingTargetDocuments` | list<[SamplingTargetDocument](shapes-1.md#samplingtargetdocument)> | body |  | Updated rules that the service should use to sample requests. |
| `LastRuleModification` | timestamp | body |  | The last time a user changed the sampling rule configuration. If the sampling rule configuration changed since the service last retrieved it, the service should call [GetSamplingRules](https://docs.aws.amazon.com/xray/latest/api/API_GetSamplingRules.html) to get the latest version. |
| `UnprocessedStatistics` | list<[UnprocessedStatistics](shapes-1.md#unprocessedstatistics)> | body |  | Information about [SamplingStatisticsDocument](https://docs.aws.amazon.com/xray/latest/api/API_SamplingStatisticsDocument.html) that X-Ray could not process. |
| `UnprocessedBoostStatistics` | list<[UnprocessedStatistics](shapes-1.md#unprocessedstatistics)> | body |  | Information about [SamplingBoostStatisticsDocument](https://docs.aws.amazon.com/xray/latest/api/API_SamplingBoostStatisticsDocument.html) that X-Ray could not process. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetServiceGraph`

- Retrieves a document that describes services that process incoming requests, and downstream services that they call as a result. Root services process incoming requests and make calls to downstream services. Root services are applications that use the [Amazon Web Services X-Ray SDK](https://docs.aws.amazon.com/xray/index.html). Downstream services can be other applications, Amazon Web Services resources, HTTP web APIs, or SQL databases.
- HTTP: `POST /ServiceGraph` (success 200)
- CLI: `aws xray get-service-graph`
- boto3: `get_service_graph` (client `xray`)
- IAM actions: `xray:GetServiceGraph`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Services`

Request (`GetServiceGraphRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | body | yes |  | The start of the time frame for which to generate a graph. |
| `EndTime` | timestamp | body | yes |  | The end of the timeframe for which to generate a graph. |
| `GroupName` | string | body | no | length 1..32 | The name of a group based on which you want to generate a graph. |
| `GroupARN` | string | body | no | length 1..400 | The Amazon Resource Name (ARN) of a group based on which you want to generate a graph. |
| `NextToken` | string | body | no |  | Pagination token. |

Response (`GetServiceGraphResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | body |  | The start of the time frame for which the graph was generated. |
| `EndTime` | timestamp | body |  | The end of the time frame for which the graph was generated. |
| `Services` | list<[Service](shapes-1.md#service)> | body |  | The services that have processed a traced request during the specified time frame. |
| `ContainsOldGroupVersions` | boolean | body | model default `false` | A flag indicating whether the group's filter expression has been consistent, or if the returned service graph may show traces from an older version of the group's filter expression. |
| `NextToken` | string | body |  | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetTimeSeriesServiceStatistics`

- Get an aggregation of service statistics defined by a specific time range.
- HTTP: `POST /TimeSeriesServiceStatistics` (success 200)
- CLI: `aws xray get-time-series-service-statistics`
- boto3: `get_time_series_service_statistics` (client `xray`)
- IAM actions: `xray:GetTimeSeriesServiceStatistics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TimeSeriesServiceStatistics`

Request (`GetTimeSeriesServiceStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | body | yes |  | The start of the time frame for which to aggregate statistics. |
| `EndTime` | timestamp | body | yes |  | The end of the time frame for which to aggregate statistics. |
| `GroupName` | string | body | no | length 1..32 | The case-sensitive name of the group for which to pull statistics from. |
| `GroupARN` | string | body | no | length 1..400 | The Amazon Resource Name (ARN) of the group for which to pull statistics from. |
| `EntitySelectorExpression` | string | body | no | length 1..500 | A filter expression defining entities that will be aggregated for statistics. Supports ID, service, and edge functions. If no selector expression is specified, edge statistics are returned. |
| `Period` | integer | body | no |  | Aggregation period in seconds. |
| `ForecastStatistics` | boolean | body | no |  | The forecasted high and low fault count values. Forecast enabled requests require the EntitySelectorExpression ID be provided. |
| `NextToken` | string | body | no |  | Pagination token. |

Response (`GetTimeSeriesServiceStatisticsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TimeSeriesServiceStatistics` | list<[TimeSeriesServiceStatistics](shapes-1.md#timeseriesservicestatistics)> | body |  | The collection of statistics. |
| `ContainsOldGroupVersions` | boolean | body | model default `false` | A flag indicating whether or not a group's filter expression has been consistent, or if a returned aggregation might show statistics from an older version of the group's filter expression. |
| `NextToken` | string | body |  | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetTraceGraph`

- Retrieves a service graph for one or more specific trace IDs.
- HTTP: `POST /TraceGraph` (success 200)
- CLI: `aws xray get-trace-graph`
- boto3: `get_trace_graph` (client `xray`)
- IAM actions: `xray:GetTraceGraph`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Services`

Request (`GetTraceGraphRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TraceIds` | list<string> | body | yes |  | Trace IDs of requests for which to generate a service graph. |
| `NextToken` | string | body | no |  | Pagination token. |

Response (`GetTraceGraphResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Services` | list<[Service](shapes-1.md#service)> | body |  | The services that have processed one of the specified requests. |
| `NextToken` | string | body |  | Pagination token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetTraceSegmentDestination`

- Retrieves the current destination of data sent to `PutTraceSegments` and OpenTelemetry protocol (OTLP) endpoint. The Transaction Search feature requires a CloudWatchLogs destination. For more information, see [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html) and [OpenTelemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-OpenTelemetry-Sections.html).
- HTTP: `POST /GetTraceSegmentDestination` (success 200)
- CLI: `aws xray get-trace-segment-destination`
- boto3: `get_trace_segment_destination` (client `xray`)
- IAM actions: `xray:GetTraceSegmentDestination`

Request (`GetTraceSegmentDestinationRequest`):

(no members)

Response (`GetTraceSegmentDestinationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Destination` | [TraceSegmentDestination](shapes-1.md#tracesegmentdestination) | body |  | Retrieves the current destination. |
| `Status` | [TraceSegmentDestinationStatus](shapes-1.md#tracesegmentdestinationstatus) | body |  | Status of the retrieval. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetTraceSummaries`

- Retrieves IDs and annotations for traces available for a specified time frame using an optional filter. To get the full traces, pass the trace IDs to `BatchGetTraces`.<br>A filter expression can target traced requests that hit specific service nodes or edges, have errors, or come from a known user. For example, the following filter expression targets traces that pass through `api.example.com`:<br>`service("api.example.com")`<br>This filter expression finds traces that have an annotation named `account` with the value `12345`:<br>`annotation.account = "12345"`<br>For a full list of indexed fields and keywords that you can use in filter expressions, see [Use filter expressions](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html#xray-console-filters) in the Amazon Web Services X-Ray Developer Guide.
- HTTP: `POST /TraceSummaries` (success 200)
- CLI: `aws xray get-trace-summaries`
- boto3: `get_trace_summaries` (client `xray`)
- IAM actions: `xray:GetTraceSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TraceSummaries`

Request (`GetTraceSummariesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartTime` | timestamp | body | yes |  | The start of the time frame for which to retrieve traces. |
| `EndTime` | timestamp | body | yes |  | The end of the time frame for which to retrieve traces. |
| `TimeRangeType` | [TimeRangeType](shapes-1.md#timerangetype) | body | no |  | Query trace summaries by TraceId (trace start time), Event (trace update time), or Service (trace segment end time). |
| `Sampling` | boolean | body | no |  | Set to `true` to get summaries for only a subset of available traces. |
| `SamplingStrategy` | [SamplingStrategy](shapes-1.md#samplingstrategy) | body | no |  | A parameter to indicate whether to enable sampling on trace summaries. Input parameters are Name and Value. |
| `FilterExpression` | string | body | no |  | Specify a filter expression to retrieve trace summaries for services or requests that meet certain requirements. |
| `NextToken` | string | body | no |  | Specify the pagination token returned by a previous request to retrieve the next page of results. |

Response (`GetTraceSummariesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TraceSummaries` | list<[TraceSummary](shapes-1.md#tracesummary)> | body |  | Trace IDs and annotations for traces that were found in the specified time frame. |
| `ApproximateTime` | timestamp | body |  | The start time of this page of results. |
| `TracesProcessedCount` | long | body |  | The total number of traces processed, including traces that did not match the specified filter expression. |
| `NextToken` | string | body |  | If the requested time frame contained more than one page of results, you can use this token to retrieve the next page. The first page contains the most recent results, closest to the end of the time frame. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `ListResourcePolicies`

- Returns the list of resource policies in the target Amazon Web Services account.
- HTTP: `POST /ListResourcePolicies` (success 200)
- CLI: `aws xray list-resource-policies`
- boto3: `list_resource_policies` (client `xray`)
- IAM actions: `xray:ListResourcePolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourcePolicies`

Request (`ListResourcePoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..100 | Not currently supported. |

Response (`ListResourcePoliciesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourcePolicies` | list<[ResourcePolicy](shapes-1.md#resourcepolicy)> | body |  | The list of resource policies in the target Amazon Web Services account. |
| `NextToken` | string | body | length 1..100 | Pagination token. Not currently supported. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `ListRetrievedTraces`

- Retrieves a list of traces for a given `RetrievalToken` from the CloudWatch log group generated by Transaction Search. For information on what each trace returns, see [BatchGetTraces](https://docs.aws.amazon.com/xray/latest/api/API_BatchGetTraces.html).<br>This API does not initiate a retrieval process. To start a trace retrieval, use `StartTraceRetrieval`, which generates the required `RetrievalToken`.<br>When the `RetrievalStatus` is not COMPLETE, the API will return an empty response. Retry the request once the retrieval has completed to access the full list of traces.<br>For cross-account observability, this API can retrieve traces from linked accounts when CloudWatch log is set as the destination across relevant accounts. For more details, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).<br>For retrieving data from X-Ray directly as opposed to the Transaction Search generated log group, see [BatchGetTraces](https://docs.aws.amazon.com/xray/latest/api/API_BatchGetTraces.html).
- HTTP: `POST /ListRetrievedTraces` (success 200)
- CLI: `aws xray list-retrieved-traces`
- boto3: `list_retrieved_traces` (client `xray`)
- IAM actions: `xray:ListRetrievedTraces`

Request (`ListRetrievedTracesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RetrievalToken` | string | body | yes | length 0..1020 | Retrieval token. |
| `TraceFormat` | [TraceFormatType](shapes-1.md#traceformattype) | body | no |  | Format of the requested traces. |
| `NextToken` | string | body | no |  | Specify the pagination token returned by a previous request to retrieve the next page of indexes. |

Response (`ListRetrievedTracesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RetrievalStatus` | [RetrievalStatus](shapes-1.md#retrievalstatus) | body |  | Status of the retrieval. |
| `TraceFormat` | [TraceFormatType](shapes-1.md#traceformattype) | body |  | Format of the requested traces. |
| `Traces` | list<[RetrievedTrace](shapes-1.md#retrievedtrace)> | body | length 0..5 | Full traces for the specified requests. |
| `NextToken` | string | body |  | Specify the pagination token returned by a previous request to retrieve the next page of indexes. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `ListTagsForResource`

- Returns a list of tags that are applied to the specified Amazon Web Services X-Ray group or sampling rule.
- HTTP: `POST /ListTagsForResource` (success 200)
- CLI: `aws xray list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `xray`)
- IAM actions: `xray:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011 | The Amazon Resource Number (ARN) of an X-Ray group or sampling rule. |
| `NextToken` | string | body | no |  | A pagination token. If multiple pages of results are returned, use the `NextToken` value returned with the current page of results as the value of this parameter to get the next page of results. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | A list of tags, as key and value pairs, that is associated with the specified X-Ray group or sampling rule. |
| `NextToken` | string | body |  | A pagination token. If multiple pages of results are returned, use the `NextToken` value returned with the current page of results to get the next page of results. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `PutEncryptionConfig`

- Updates the encryption configuration for X-Ray data.
- HTTP: `POST /PutEncryptionConfig` (success 200)
- CLI: `aws xray put-encryption-config`
- boto3: `put_encryption_config` (client `xray`)
- IAM actions: `xray:PutEncryptionConfig`

Request (`PutEncryptionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyId` | string | body | no | length 1..3000 | An Amazon Web Services KMS key in one of the following formats:<br>- Alias - The name of the key. For example, `alias/MyKey`.<br>- Key ID - The KMS key ID of the key. For example, `ae4aa6d49-a4d8-9df9-a475-4ff6d7898456`. Amazon Web Services X-Ray does not support asymmetric KMS keys.<br>- ARN - The full Amazon Resource Name of the key ID or alias. For example, `arn:aws:kms:us-east-2:123456789012:key/ae4aa6d49-a4d8-9df9-a475-4ff6d7898456`. Use this format to specify a key in a different account.<br>Omit this key if you set `Type` to `NONE`. |
| `Type` | [EncryptionType](shapes-1.md#encryptiontype) | body | yes |  | The type of encryption. Set to `KMS` to use your own key for encryption. Set to `NONE` for default encryption. |

Response (`PutEncryptionConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EncryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | body |  | The new encryption configuration. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `PutResourcePolicy`

- Sets the resource policy to grant one or more Amazon Web Services services and accounts permissions to access X-Ray. Each resource policy will be associated with a specific Amazon Web Services account. Each Amazon Web Services account can have a maximum of 5 resource policies, and each policy name must be unique within that account. The maximum size of each resource policy is 5KB.
- HTTP: `POST /PutResourcePolicy` (success 200)
- CLI: `aws xray put-resource-policy`
- boto3: `put_resource_policy` (client `xray`)
- IAM actions: `xray:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyName` | string | body | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the resource policy. Must be unique within a specific Amazon Web Services account. |
| `PolicyDocument` | string | body | yes |  | The resource policy document, which can be up to 5kb in size. |
| `PolicyRevisionId` | string | body | no |  | Specifies a specific policy revision, to ensure an atomic create operation. By default the resource policy is created if it does not exist, or updated with an incremented revision id. The revision id is unique to each policy in the account.<br>If the policy revision id does not match the latest revision id, the operation will fail with an `InvalidPolicyRevisionIdException` exception. You can also provide a `PolicyRevisionId` of 0. In this case, the operation will fail with an `InvalidPolicyRevisionIdException` exception if a resource policy with the same name already exists. |
| `BypassPolicyLockoutCheck` | boolean | body | no | model default `false` | A flag to indicate whether to bypass the resource policy lockout safety check.<br>Important:<br>Setting this value to true increases the risk that the policy becomes unmanageable. Do not set this value to true indiscriminately.<br>Use this parameter only when you include a policy in the request and you intend to prevent the principal that is making the request from making a subsequent `PutResourcePolicy` request.<br>The default value is false. |

Response (`PutResourcePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourcePolicy` | [ResourcePolicy](shapes-1.md#resourcepolicy) | body |  | The resource policy document, as provided in the `PutResourcePolicyRequest`. |

Errors: [`InvalidPolicyRevisionIdException`](shapes-1.md#invalidpolicyrevisionidexception), [`LockoutPreventionException`](shapes-1.md#lockoutpreventionexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PolicyCountLimitExceededException`](shapes-1.md#policycountlimitexceededexception), [`PolicySizeLimitExceededException`](shapes-1.md#policysizelimitexceededexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `PutTelemetryRecords`

- Used by the Amazon Web Services X-Ray daemon to upload telemetry.
- HTTP: `POST /TelemetryRecords` (success 200)
- CLI: `aws xray put-telemetry-records`
- boto3: `put_telemetry_records` (client `xray`)
- IAM actions: `xray:PutTelemetryRecords`

Request (`PutTelemetryRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TelemetryRecords` | list<[TelemetryRecord](shapes-1.md#telemetryrecord)> | body | yes |  |  |
| `EC2InstanceId` | string | body | no | length 0..20 |  |
| `Hostname` | string | body | no | length 0..255 |  |
| `ResourceARN` | string | body | no | length 0..500 |  |

Response (`PutTelemetryRecordsResult`):

(no members)

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `PutTraceSegments`

- Uploads segment documents to Amazon Web Services X-Ray. A segment document can be a completed segment, an in-progress segment, or an array of subsegments.<br>Segments must include the following fields. For the full segment document schema, see [Amazon Web Services X-Ray Segment Documents](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-api.html#xray-api-segmentdocuments.html) in the Amazon Web Services X-Ray Developer Guide.<br>Required segment document fields<br>- `name` - The name of the service that handled the request.<br>- `id` - A 64-bit identifier for the segment, unique among segments in the same trace, in 16 hexadecimal digits.<br>- `trace_id` - A unique identifier that connects all segments and subsegments originating from a single client request.<br>- `start_time` - Time the segment or subsegment was created, in floating point seconds in epoch time, accurate to milliseconds. For example, `1480615200.010` or `1.480615200010E9`.<br>- `end_time` - Time the segment or subsegment was closed. For example, `1480615200.090` or `1.480615200090E9`. Specify either an `end_time` or `in_progress`.<br>- `in_progress` - Set to `true` instead of specifying an `end_time` to record that a segment has been started, but is not complete. Send an in-progress segment when your application receives a request that will take a long time to serve, to trace that the request was received. When the response is sent, send the complete segment to overwrite the in-progress segment.<br>A `trace_id` consists of three numbers separated by hyphens. For example, 1-58406520-a006649127e371903a2de979. For trace IDs created by an X-Ray SDK, or by Amazon Web Services services integrated with X-Ray, a trace ID includes:<br>Trace ID Format<br>- The version number, for instance, `1`.<br>- The time of the original request, in Unix epoch time, in 8 hexadecimal digits. For example, 10:00AM December 2nd, 2016 PST in epoch time is `1480615200` seconds, or `58406520` in hexadecimal.<br>- A 96-bit identifier for the trace, globally unique, in 24 hexadecimal digits.<br>Note:<br>Trace IDs created via OpenTelemetry have a different format based on the [W3C Trace Context specification](https://www.w3.org/TR/trace-context/). A W3C trace ID must be formatted in the X-Ray trace ID format when sending to X-Ray. For example, a W3C trace ID `4efaaf4d1e8720b39541901950019ee5` should be formatted as `1-4efaaf4d-1e8720b39541901950019ee5` when sending to X-Ray. While X-Ray trace IDs include the original request timestamp in Unix epoch time, this is not required or validated.
- HTTP: `POST /TraceSegments` (success 200)
- CLI: `aws xray put-trace-segments`
- boto3: `put_trace_segments` (client `xray`)
- IAM actions: `xray:PutTraceSegments`

Request (`PutTraceSegmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TraceSegmentDocuments` | list<string> | body | yes |  | A string containing a JSON document defining one or more segments or subsegments. |

Response (`PutTraceSegmentsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedTraceSegments` | list<[UnprocessedTraceSegment](shapes-1.md#unprocessedtracesegment)> | body |  | Segments that failed processing. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `StartTraceRetrieval`

- Initiates a trace retrieval process using the specified time range and for the given trace IDs in the Transaction Search generated CloudWatch log group. For more information, see [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html).<br>API returns a `RetrievalToken`, which can be used with `ListRetrievedTraces` or `GetRetrievedTracesGraph` to fetch results. Retrievals will time out after 60 minutes. To execute long time ranges, consider segmenting into multiple retrievals.<br>If you are using [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html), you can use this operation in a monitoring account to retrieve data from a linked source account, as long as both accounts have transaction search enabled.<br>For retrieving data from X-Ray directly as opposed to the Transaction-Search Log group, see [BatchGetTraces](https://docs.aws.amazon.com/xray/latest/api/API_BatchGetTraces.html).
- HTTP: `POST /StartTraceRetrieval` (success 200)
- CLI: `aws xray start-trace-retrieval`
- boto3: `start_trace_retrieval` (client `xray`)
- IAM actions: `xray:StartTraceRetrieval`

Request (`StartTraceRetrievalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TraceIds` | list<string> | body | yes | length 0..100 | Specify the trace IDs of the traces to be retrieved. |
| `StartTime` | timestamp | body | yes |  | The start of the time range to retrieve traces. The range is inclusive, so the specified start time is included in the query. Specified as epoch time, the number of seconds since January 1, 1970, 00:00:00 UTC. |
| `EndTime` | timestamp | body | yes |  | The end of the time range to retrieve traces. The range is inclusive, so the specified end time is included in the query. Specified as epoch time, the number of seconds since January 1, 1970, 00:00:00 UTC. |

Response (`StartTraceRetrievalResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RetrievalToken` | string | body | length 0..1020 | Retrieval token. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `TagResource`

- Applies tags to an existing Amazon Web Services X-Ray group or sampling rule.
- HTTP: `POST /TagResource` (success 200)
- CLI: `aws xray tag-resource`
- boto3: `tag_resource` (client `xray`)
- IAM actions: `xray:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011 | The Amazon Resource Number (ARN) of an X-Ray group or sampling rule. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | A map that contains one or more tag keys and tag values to attach to an X-Ray group or sampling rule. For more information about ways to use tags, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.<br>The following restrictions apply to tags:<br>- Maximum number of user-applied tags per resource: 50<br>- Maximum tag key length: 128 Unicode characters<br>- Maximum tag value length: 256 Unicode characters<br>- Valid values for key and value: a-z, A-Z, 0-9, space, and the following characters: \_ . : / = + - and @<br>- Tag keys and values are case sensitive.<br>- Don't use `aws:` as a prefix for keys; it's reserved for Amazon Web Services use. You cannot edit or delete system tags. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Removes tags from an Amazon Web Services X-Ray group or sampling rule. You cannot edit or delete system tags (those with an `aws:` prefix).
- HTTP: `POST /UntagResource` (success 200)
- CLI: `aws xray untag-resource`
- boto3: `untag_resource` (client `xray`)
- IAM actions: `xray:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | body | yes | length 1..1011 | The Amazon Resource Number (ARN) of an X-Ray group or sampling rule. |
| `TagKeys` | list<string> | body | yes | length 0..200 | Keys for one or more tags that you want to remove from an X-Ray group or sampling rule. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `UpdateGroup`

- Updates a group resource.
- HTTP: `POST /UpdateGroup` (success 200)
- CLI: `aws xray update-group`
- boto3: `update_group` (client `xray`)
- IAM actions: `xray:UpdateGroup`

Request (`UpdateGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..32 | The case-sensitive name of the group. |
| `GroupARN` | string | body | no | length 1..400 | The ARN that was generated upon creation. |
| `FilterExpression` | string | body | no |  | The updated filter expression defining criteria by which to group traces. |
| `InsightsConfiguration` | [InsightsConfiguration](shapes-1.md#insightsconfiguration) | body | no |  | The structure containing configurations related to insights.<br>- The InsightsEnabled boolean can be set to true to enable insights for the group or false to disable insights for the group.<br>- The NotificationsEnabled boolean can be set to true to enable insights notifications for the group. Notifications can only be enabled on a group with InsightsEnabled set to true. |

Response (`UpdateGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | The group that was updated. Contains the name of the group that was updated, the ARN of the group that was updated, the updated filter expression, and the updated insight configuration assigned to the group. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `UpdateIndexingRule`

- Modifies an indexing rule’s configuration.<br>Indexing rules are used for determining the sampling rate for spans indexed from CloudWatch Logs. For more information, see [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html).
- HTTP: `POST /UpdateIndexingRule` (success 200)
- CLI: `aws xray update-indexing-rule`
- boto3: `update_indexing_rule` (client `xray`)
- IAM actions: `xray:UpdateIndexingRule`

Request (`UpdateIndexingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes |  | Name of the indexing rule to be updated. |
| `Rule` | [IndexingRuleValueUpdate](shapes-1.md#indexingrulevalueupdate) | body | yes |  | Rule configuration to be updated. |

Response (`UpdateIndexingRuleResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IndexingRule` | [IndexingRule](shapes-1.md#indexingrule) | body |  | Updated indexing rule. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `UpdateSamplingRule`

- Modifies a sampling rule's configuration.
- HTTP: `POST /UpdateSamplingRule` (success 200)
- CLI: `aws xray update-sampling-rule`
- boto3: `update_sampling_rule` (client `xray`)
- IAM actions: `xray:UpdateSamplingRule`

Request (`UpdateSamplingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SamplingRuleUpdate` | [SamplingRuleUpdate](shapes-1.md#samplingruleupdate) | body | yes |  | The rule and fields to change. |

Response (`UpdateSamplingRuleResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SamplingRuleRecord` | [SamplingRuleRecord](shapes-1.md#samplingrulerecord) | body |  | The updated rule definition and metadata. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `UpdateTraceSegmentDestination`

- Modifies the destination of data sent to `PutTraceSegments`. The Transaction Search feature requires the CloudWatchLogs destination. For more information, see [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html).
- HTTP: `POST /UpdateTraceSegmentDestination` (success 200)
- CLI: `aws xray update-trace-segment-destination`
- boto3: `update_trace_segment_destination` (client `xray`)
- IAM actions: `xray:UpdateTraceSegmentDestination`

Request (`UpdateTraceSegmentDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Destination` | [TraceSegmentDestination](shapes-1.md#tracesegmentdestination) | body | no |  | The configured destination of trace segments. |
| `CloudWatchLogsConfiguration` | [CloudWatchLogsConfiguration](shapes-1.md#cloudwatchlogsconfiguration) | body | no |  | Specifies settings for the CloudWatch Logs log groups that X-Ray creates for Transaction Search. Specify this only when `Destination` is `CloudWatchLogs`. |

Response (`UpdateTraceSegmentDestinationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Destination` | [TraceSegmentDestination](shapes-1.md#tracesegmentdestination) | body |  | The destination of the trace segments. |
| `Status` | [TraceSegmentDestinationStatus](shapes-1.md#tracesegmentdestinationstatus) | body |  | The status of the update. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottledException`](shapes-1.md#throttledexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/xray/2016-04-12/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/xray/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
