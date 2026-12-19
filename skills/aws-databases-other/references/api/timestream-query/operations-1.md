---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-query/service/2018-11-01/timestream-query-2018-11-01.json
---

# Amazon Timestream Query operations (timestream-query)

## Signature / Usage

Operations of `timestream-query` (sdkId `Timestream Query`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelQuery`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Timestream_20181101.CancelQuery
```

## Options / Props

### `CancelQuery`

- Cancels a query that has been issued. Cancellation is provided only if the query has not completed running before the cancellation request was issued. Because cancellation is an idempotent operation, subsequent cancellation requests will return a `CancellationMessage`, indicating that the query has already been canceled. See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.cancel-query.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.CancelQuery`
- CLI: `aws timestream-query cancel-query`
- boto3: `cancel_query` (client `timestream-query`)
- IAM actions: `timestream:CancelQuery`
- Idempotent

Request (`CancelQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]+$` | The ID of the query that needs to be cancelled. `QueryID` is returned as part of the query result. |

Response (`CancelQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CancellationMessage` | string |  | A `CancellationMessage` is returned when a `CancelQuery` request for the query specified by `QueryId` has already been issued. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScheduledQuery`

- Create a scheduled query that will be run on your behalf at the configured schedule. Timestream assumes the execution role provided as part of the `ScheduledQueryExecutionRoleArn` parameter to run the query. You can use the `NotificationConfiguration` parameter to configure notification for your scheduled query operations.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.CreateScheduledQuery`
- CLI: `aws timestream-query create-scheduled-query`
- boto3: `create_scheduled_query` (client `timestream-query`)
- IAM actions: `timestream:CreateScheduledQuery`, `timestream:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` | Name of the scheduled query. |
| `QueryString` | string | yes | length 1..262144; sensitive | The query string to run. Parameter names can be specified in the query string `@` character followed by an identifier. The named Parameter `@scheduled_runtime` is reserved and can be used in the query to get the time at which the query is scheduled to run.<br>The timestamp calculated according to the ScheduleConfiguration parameter, will be the value of `@scheduled_runtime` paramater for each query run. For example, consider an instance of a scheduled query executing on 2021-12-01 00:00:00. For this instance, the `@scheduled_runtime` parameter is initialized to the timestamp 2021-12-01 00:00:00 when invoking the query. |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | yes |  | The schedule configuration for the query. |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | yes |  | Notification configuration for the scheduled query. A notification is sent by Timestream when a query run finishes, when the state is updated or when you delete it. |
| `TargetConfiguration` | [TargetConfiguration](shapes-1.md#targetconfiguration) | no |  | Configuration used for writing the result of a query. |
| `ClientToken` | string | no | length 32..128; sensitive | Using a ClientToken makes the call to CreateScheduledQuery idempotent, in other words, making the same request repeatedly will produce the same result. Making multiple identical CreateScheduledQuery requests has the same effect as making a single request.<br>- If CreateScheduledQuery is called without a `ClientToken`, the Query SDK generates a `ClientToken` on your behalf.<br>- After 8 hours, any request with the same `ClientToken` is treated as a new request. |
| `ScheduledQueryExecutionRoleArn` | string | yes | length 1..2048 | The ARN for the IAM role that Timestream will assume when running the scheduled query. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of key-value pairs to label the scheduled query. |
| `KmsKeyId` | string | no | length 1..2048 | The Amazon KMS key used to encrypt the scheduled query resource, at-rest. If the Amazon KMS key is not specified, the scheduled query resource will be encrypted with a Timestream owned Amazon KMS key. To specify a KMS key, use the key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix the name with alias/<br>If ErrorReportConfiguration uses `SSE_KMS` as encryption type, the same KmsKeyId is used to encrypt the error report at rest. |
| `ErrorReportConfiguration` | [ErrorReportConfiguration](shapes-1.md#errorreportconfiguration) | yes |  | Configuration for error reporting. Error reports will be generated when a problem is encountered when writing the query results. |

Response (`CreateScheduledQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..2048 | ARN for the created scheduled query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteScheduledQuery`

- Deletes a given scheduled query. This is an irreversible operation.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DeleteScheduledQuery`
- CLI: `aws timestream-query delete-scheduled-query`
- boto3: `delete_scheduled_query` (client `timestream-query`)
- IAM actions: `timestream:DeleteScheduledQuery`
- Idempotent

Request (`DeleteScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledQueryArn` | string | yes | length 1..2048 | The ARN of the scheduled query. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAccountSettings`

- Describes the settings for your account that include the query pricing model and the configured maximum TCUs the service can use for your query workload.<br>You're charged only for the duration of compute units used for your workloads.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DescribeAccountSettings`
- CLI: `aws timestream-query describe-account-settings`
- boto3: `describe_account_settings` (client `timestream-query`)
- IAM actions: `timestream:DescribeAccountSettings`

Request (`DescribeAccountSettingsRequest`):

(no members)

Response (`DescribeAccountSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MaxQueryTCU` | integer |  | The maximum number of [Timestream compute units](https://docs.aws.amazon.com/timestream/latest/developerguide/tcu.html) (TCUs) the service will use at any point in time to serve your queries. To run queries, you must set a minimum capacity of 4 TCU. You can set the maximum number of TCU in multiples of 4, for example, 4, 8, 16, 32, and so on. This configuration is applicable only for on-demand usage of (TCUs). |
| `QueryPricingModel` | [QueryPricingModel](shapes-1.md#querypricingmodel) |  | The pricing model for queries in your account.<br>Note:<br>The `QueryPricingModel` parameter is used by several Timestream operations; however, the `UpdateAccountSettings` API operation doesn't recognize any values other than `COMPUTE_UNITS`. |
| `QueryCompute` | [QueryComputeResponse](shapes-1.md#querycomputeresponse) |  | An object that contains the usage settings for Timestream Compute Units (TCUs) in your account for the query workload. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeEndpoints`

- DescribeEndpoints returns a list of available endpoints to make Timestream API calls against. This API is available through both Write and Query.<br>Because the Timestream SDKs are designed to transparently work with the service’s architecture, including the management and mapping of the service endpoints, it is not recommended that you use this API unless:<br>- You are using [VPC endpoints (Amazon Web Services PrivateLink) with Timestream](https://docs.aws.amazon.com/timestream/latest/developerguide/VPCEndpoints)<br>- Your application uses a programming language that does not yet have SDK support<br>- You require better control over the client-side implementation<br>For detailed information on how and when to use and implement DescribeEndpoints, see [The Endpoint Discovery Pattern](https://docs.aws.amazon.com/timestream/latest/developerguide/Using.API.html#Using-API.endpoint-discovery).
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DescribeEndpoints`
- CLI: `aws timestream-query describe-endpoints`
- boto3: `describe_endpoints` (client `timestream-query`)
- IAM actions: `timestream:DescribeEndpoints`

Request (`DescribeEndpointsRequest`):

(no members)

Response (`DescribeEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoints` | list<[Endpoint](shapes-1.md#endpoint)> |  | An `Endpoints` object is returned when a `DescribeEndpoints` request is made. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeScheduledQuery`

- Provides detailed information about a scheduled query.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DescribeScheduledQuery`
- CLI: `aws timestream-query describe-scheduled-query`
- boto3: `describe_scheduled_query` (client `timestream-query`)
- IAM actions: `timestream:DescribeScheduledQuery`

Request (`DescribeScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledQueryArn` | string | yes | length 1..2048 | The ARN of the scheduled query. |

Response (`DescribeScheduledQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduledQuery` | [ScheduledQueryDescription](shapes-1.md#scheduledquerydescription) |  | The scheduled query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExecuteScheduledQuery`

- You can use this API to run a scheduled query manually.<br>If you enabled `QueryInsights`, this API also returns insights and metrics related to the query that you executed as part of an Amazon SNS notification. `QueryInsights` helps with performance tuning of your query. For more information about `QueryInsights`, see [Using query insights to optimize queries in Amazon Timestream](https://docs.aws.amazon.com/timestream/latest/developerguide/using-query-insights.html).
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ExecuteScheduledQuery`
- CLI: `aws timestream-query execute-scheduled-query`
- boto3: `execute_scheduled_query` (client `timestream-query`)
- IAM actions: `timestream:ExecuteScheduledQuery`
- Idempotent

Request (`ExecuteScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledQueryArn` | string | yes | length 1..2048 | ARN of the scheduled query. |
| `InvocationTime` | timestamp | yes |  | The timestamp in UTC. Query will be run as if it was invoked at this timestamp. |
| `ClientToken` | string | no | length 32..128; sensitive | Not used. |
| `QueryInsights` | [ScheduledQueryInsights](shapes-1.md#scheduledqueryinsights) | no |  | Encapsulates settings for enabling `QueryInsights`.<br>Enabling `QueryInsights` returns insights and metrics as a part of the Amazon SNS notification for the query that you executed. You can use `QueryInsights` to tune your query performance and cost. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListScheduledQueries`

- Gets a list of all scheduled queries in the caller's Amazon account and Region. `ListScheduledQueries` is eventually consistent.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ListScheduledQueries`
- CLI: `aws timestream-query list-scheduled-queries`
- boto3: `list_scheduled_queries` (client `timestream-query`)
- IAM actions: `timestream:ListScheduledQueries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScheduledQueries`, pageSize `MaxResults`

Request (`ListScheduledQueriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return in the output. If the total number of items available is more than the value specified, a `NextToken` is provided in the output. To resume pagination, provide the `NextToken` value as the argument to the subsequent call to `ListScheduledQueriesRequest`. |
| `NextToken` | string | no |  | A pagination token to resume pagination. |

Response (`ListScheduledQueriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduledQueries` | list<[ScheduledQuery](shapes-1.md#scheduledquery)> |  | A list of scheduled queries. |
| `NextToken` | string |  | A token to specify where to start paginating. This is the NextToken from a previously truncated response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List all tags on a Timestream query resource.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ListTagsForResource`
- CLI: `aws timestream-query list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `timestream-query`)
- IAM actions: `timestream:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048 | The Timestream resource with tags to be listed. This value is an Amazon Resource Name (ARN). |
| `MaxResults` | integer | no | range 1..200 | The maximum number of tags to return. |
| `NextToken` | string | no |  | A pagination token to resume pagination. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags currently associated with the Timestream resource. |
| `NextToken` | string |  | A pagination token to resume pagination with a subsequent call to `ListTagsForResourceResponse`. |

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PrepareQuery`

- A synchronous operation that allows you to submit a query with parameters to be stored by Timestream for later running. Timestream only supports using this operation with `ValidateOnly` set to `true`.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.PrepareQuery`
- CLI: `aws timestream-query prepare-query`
- boto3: `prepare_query` (client `timestream-query`)
- IAM actions: `timestream:Select`
- Idempotent

Request (`PrepareQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryString` | string | yes | length 1..262144; sensitive | The Timestream query string that you want to use as a prepared statement. Parameter names can be specified in the query string `@` character followed by an identifier. |
| `ValidateOnly` | boolean | no |  | By setting this value to `true`, Timestream will only validate that the query string is a valid Timestream query, and not store the prepared query for later use. |

Response (`PrepareQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryString` | string | length 1..262144; sensitive | The query string that you want prepare. |
| `Columns` | list<[SelectColumn](shapes-1.md#selectcolumn)> |  | A list of SELECT clause columns of the submitted query string. |
| `Parameters` | list<[ParameterMapping](shapes-1.md#parametermapping)> |  | A list of parameters used in the submitted query string. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `Query`

- `Query` is a synchronous operation that enables you to run a query against your Amazon Timestream data.<br>If you enabled `QueryInsights`, this API also returns insights and metrics related to the query that you executed. `QueryInsights` helps with performance tuning of your query. For more information about `QueryInsights`, see [Using query insights to optimize queries in Amazon Timestream](https://docs.aws.amazon.com/timestream/latest/developerguide/using-query-insights.html).<br>Note:<br>The maximum number of `Query` API requests you're allowed to make with `QueryInsights` enabled is 1 query per second (QPS). If you exceed this query rate, it might result in throttling.<br>`Query` will time out after 60 seconds. You must update the default timeout in the SDK to support a timeout of 60 seconds. See the [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.run-query.html) for details.<br>Your query request will fail in the following cases:<br>- If you submit a `Query` request with the same client token outside of the 5-minute idempotency window.<br>- If you submit a `Query` request with the same client token, but change other parameters, within the 5-minute idempotency window.<br>- If the size of the row (including the query metadata) exceeds 1 MB, then the query will fail with the following error message:<br>`Query aborted as max page response size has been exceeded by the output result row`<br>- If the IAM principal of the query initiator and the result reader are not the same and/or the query initiator and the result reader do not have the same query string in the query requests, the query will fail with an `Invalid pagination token` error.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.Query`
- CLI: `aws timestream-query query`
- boto3: `query` (client `timestream-query`)
- IAM actions: `timestream:DescribeTable`, `timestream:ListDatabases`, `timestream:ListMeasures`, `timestream:ListTables`, `timestream:Select`, `timestream:SelectValues`, `timestream:Unload`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rows`, pageSize `MaxRows`
- Idempotent

Request (`QueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryString` | string | yes | length 1..262144; sensitive | The query to be run by Timestream. |
| `ClientToken` | string | no | length 32..128; sensitive | Unique, case-sensitive string of up to 64 ASCII characters specified when a `Query` request is made. Providing a `ClientToken` makes the call to `Query` idempotent. This means that running the same query repeatedly will produce the same result. In other words, making multiple identical `Query` requests has the same effect as making a single request. When using `ClientToken` in a query, note the following:<br>- If the Query API is instantiated without a `ClientToken`, the Query SDK generates a `ClientToken` on your behalf.<br>- If the `Query` invocation only contains the `ClientToken` but does not include a `NextToken`, that invocation of `Query` is assumed to be a new query run.<br>- If the invocation contains `NextToken`, that particular invocation is assumed to be a subsequent invocation of a prior call to the Query API, and a result set is returned.<br>- After 4 hours, any request with the same `ClientToken` is treated as a new request. |
| `NextToken` | string | no | length 1..2048 | A pagination token used to return a set of results. When the `Query` API is invoked using `NextToken`, that particular invocation is assumed to be a subsequent invocation of a prior call to `Query`, and a result set is returned. However, if the `Query` invocation only contains the `ClientToken`, that invocation of `Query` is assumed to be a new query run.<br>Note the following when using NextToken in a query:<br>- A pagination token can be used for up to five `Query` invocations, OR for a duration of up to 1 hour – whichever comes first.<br>- Using the same `NextToken` will return the same set of records. To keep paginating through the result set, you must to use the most recent `nextToken`.<br>- Suppose a `Query` invocation returns two `NextToken` values, `TokenA` and `TokenB`. If `TokenB` is used in a subsequent `Query` invocation, then `TokenA` is invalidated and cannot be reused.<br>- To request a previous result set from a query after pagination has begun, you must re-invoke the Query API.<br>- The latest `NextToken` should be used to paginate until `null` is returned, at which point a new `NextToken` should be used.<br>- If the IAM principal of the query initiator and the result reader are not the same and/or the query initiator and the result reader do not have the same query string in the query requests, the query will fail with an `Invalid pagination token` error. |
| `MaxRows` | integer | no | range 1..1000 | The total number of rows to be returned in the `Query` output. The initial run of `Query` with a `MaxRows` value specified will return the result set of the query in two cases:<br>- The size of the result is less than `1MB`.<br>- The number of rows in the result set is less than the value of `maxRows`.<br>Otherwise, the initial invocation of `Query` only returns a `NextToken`, which can then be used in subsequent calls to fetch the result set. To resume pagination, provide the `NextToken` value in the subsequent command.<br>If the row size is large (e.g. a row has many columns), Timestream may return fewer rows to keep the response size from exceeding the 1 MB limit. If `MaxRows` is not provided, Timestream will send the necessary number of rows to meet the 1 MB limit. |
| `QueryInsights` | [QueryInsights](shapes-1.md#queryinsights) | no |  | Encapsulates settings for enabling `QueryInsights`.<br>Enabling `QueryInsights` returns insights and metrics in addition to query results for the query that you executed. You can use `QueryInsights` to tune your query performance. |

Response (`QueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryId` | string | length 1..64; pattern `^[a-zA-Z0-9]+$` | A unique ID for the given query. |
| `NextToken` | string | length 1..2048 | A pagination token that can be used again on a `Query` call to get the next set of results. |
| `Rows` | list<[Row](shapes-1.md#row)> |  | The result set rows returned by the query. |
| `ColumnInfo` | list<[ColumnInfo](shapes-1.md#columninfo)> |  | The column data types of the returned result set. |
| `QueryStatus` | [QueryStatus](shapes-1.md#querystatus) |  | Information about the status of the query, including progress and bytes scanned. |
| `QueryInsightsResponse` | [QueryInsightsResponse](shapes-1.md#queryinsightsresponse) |  | Encapsulates `QueryInsights` containing insights and metrics related to the query that you executed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`QueryExecutionException`](shapes-1.md#queryexecutionexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associate a set of tags with a Timestream resource. You can then activate these user-defined tags so that they appear on the Billing and Cost Management console for cost allocation tracking.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.TagResource`
- CLI: `aws timestream-query tag-resource`
- boto3: `tag_resource` (client `timestream-query`)
- IAM actions: `timestream:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048 | Identifies the Timestream resource to which tags should be added. This value is an Amazon Resource Name (ARN). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to be assigned to the Timestream resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the association of tags from a Timestream query resource.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.UntagResource`
- CLI: `aws timestream-query untag-resource`
- boto3: `untag_resource` (client `timestream-query`)
- IAM actions: `timestream:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048 | The Timestream resource that the tags will be removed from. This value is an Amazon Resource Name (ARN). |
| `TagKeys` | list<string> | yes | length 0..200 | A list of tags keys. Existing tags of the resource whose keys are members of this list will be removed from the Timestream resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccountSettings`

- Transitions your account to use TCUs for query pricing and modifies the maximum query compute units that you've configured. If you reduce the value of `MaxQueryTCU` to a desired configuration, the new value can take up to 24 hours to be effective.<br>Note:<br>After you've transitioned your account to use TCUs for query pricing, you can't transition to using bytes scanned for query pricing.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.UpdateAccountSettings`
- CLI: `aws timestream-query update-account-settings`
- boto3: `update_account_settings` (client `timestream-query`)
- IAM actions: `timestream:UpdateAccountSettings`, `iam:PassRole`
- Idempotent

Request (`UpdateAccountSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxQueryTCU` | integer | no |  | The maximum number of compute units the service will use at any point in time to serve your queries. To run queries, you must set a minimum capacity of 4 TCU. You can set the maximum number of TCU in multiples of 4, for example, 4, 8, 16, 32, and so on. The maximum value supported for `MaxQueryTCU` is 1000. To request an increase to this soft limit, contact Amazon Web Services Support. For information about the default quota for maxQueryTCU, see Default quotas. This configuration is applicable only for on-demand usage of Timestream Compute Units (TCUs).<br>The maximum value supported for `MaxQueryTCU` is 1000. To request an increase to this soft limit, contact Amazon Web Services Support. For information about the default quota for `maxQueryTCU`, see [Default quotas](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html#limits.default). |
| `QueryPricingModel` | [QueryPricingModel](shapes-1.md#querypricingmodel) | no |  | The pricing model for queries in an account.<br>Note:<br>The `QueryPricingModel` parameter is used by several Timestream operations; however, the `UpdateAccountSettings` API operation doesn't recognize any values other than `COMPUTE_UNITS`. |
| `QueryCompute` | [QueryComputeRequest](shapes-1.md#querycomputerequest) | no |  | Modifies the query compute settings configured in your account, including the query pricing model and provisioned Timestream Compute Units (TCUs) in your account.<br>Note:<br>This API is idempotent, meaning that making the same request multiple times will have the same effect as making the request once. |

Response (`UpdateAccountSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MaxQueryTCU` | integer |  | The configured maximum number of compute units the service will use at any point in time to serve your queries. |
| `QueryPricingModel` | [QueryPricingModel](shapes-1.md#querypricingmodel) |  | The pricing model for an account. |
| `QueryCompute` | [QueryComputeResponse](shapes-1.md#querycomputeresponse) |  | Confirms the updated account settings for querying data in your account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateScheduledQuery`

- Update a scheduled query.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.UpdateScheduledQuery`
- CLI: `aws timestream-query update-scheduled-query`
- boto3: `update_scheduled_query` (client `timestream-query`)
- IAM actions: `timestream:UpdateScheduledQuery`

Request (`UpdateScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledQueryArn` | string | yes | length 1..2048 | ARN of the scheuled query. |
| `State` | [ScheduledQueryState](shapes-1.md#scheduledquerystate) | yes |  | State of the scheduled query. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-query/service/2018-11-01/timestream-query-2018-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/timestream-query/2018-11-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/timestream-query/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
