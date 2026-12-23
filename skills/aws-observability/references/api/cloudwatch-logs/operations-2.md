---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json
---

# Amazon CloudWatch Logs operations (cloudwatch-logs) (part 2/2)

## Signature / Usage

Operations of `cloudwatch-logs` (sdkId `CloudWatch Logs`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetLogEvents`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Logs_20140328.GetLogEvents
```

## Options / Props

### `GetLogEvents`

- Lists log events from the specified log stream. You can list all of the log events or filter using a time range.<br>`GetLogEvents` is a paginated operation. Each page returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB.<br>Partially full or empty pages don't necessarily mean that pagination is finished. As long as the `nextBackwardToken` or `nextForwardToken` returned is NOT equal to the `nextToken` that you passed into the API call, there might be more log events available. The token that you use depends on the direction you want to move in along the log stream. The returned tokens are never null.<br>Note:<br>If you set `startFromHead` to `true` and you don’t include `endTime` in your request, you can end up in a situation where the pagination doesn't terminate. This can happen when the new log events are being added to the target log streams faster than they are being read. This situation is a good use case for the CloudWatch Logs [Live Tail](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs_LiveTail.html) feature.<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).<br>You can specify the log group to search by using either `logGroupIdentifier` or `logGroupName`. You must include one of these two parameters, but you can't include both.<br>Note:<br>If you are using [log transformation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html), the `GetLogEvents` operation returns only the original versions of log events, before they were transformed. To view the transformed versions, you must use a [CloudWatch Logs query.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html)
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetLogEvents`
- CLI: `aws logs get-log-events`
- boto3: `get_log_events` (client `logs`)
- IAM actions: `logs:GetLogEvents`, `logs:Unmask`
- Paginated: inputToken `nextToken`, outputToken `nextForwardToken`, items `events`, pageSize `limit`

Request (`GetLogEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the name or ARN of the log group to view events from. If the log group is in a source account and you are using a monitoring account, you must use the log group ARN.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |
| `logStreamName` | string | yes | length 1..512; pattern `^[^:*]*$` | The name of the log stream. |
| `startTime` | long | no | range 0.. | The start of the time range, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp equal to this time or later than this time are included. Events with a timestamp earlier than this time are not included.<br>Note:<br>Set `startTime` explicitly to reduce the chances of empty pages in the response. |
| `endTime` | long | no | range 0.. | The end of the time range, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp equal to or later than this time are not included. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..10000 | The maximum number of log events returned. If you don't specify a limit, the default is as many log events as can fit in a response size of 1 MB (up to 10,000 log events). |
| `startFromHead` | boolean | no |  | If the value is true, the earliest log events are returned first. If the value is false, the latest log events are returned first. The default value is false.<br>If you are using a previous `nextForwardToken` value as the `nextToken` in this operation, you must specify `true` for `startFromHead`. |
| `unmask` | boolean | no | model default `false` | Specify `true` to display the log event fields with all sensitive data unmasked and visible. The default is `false`.<br>To use this operation with this parameter, you must be signed into an account with the `logs:Unmask` permission. |

Response (`GetLogEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[OutputLogEvent](shapes-1.md#outputlogevent)> |  | The events. |
| `nextForwardToken` | string | length 1.. | The token for the next set of items in the forward direction. The token expires after 24 hours. If you have reached the end of the stream, it returns the same token you passed in. |
| `nextBackwardToken` | string | length 1.. | The token for the next set of items in the backward direction. The token expires after 24 hours. This token is not null. If you have reached the end of the stream, it returns the same token you passed in. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetLogFields`

- Discovers available fields for a specific data source and type. The response includes any field modifications introduced through pipelines, such as new fields or changed field types.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetLogFields`
- CLI: `aws logs get-log-fields`
- boto3: `get_log_fields` (client `logs`)
- IAM actions: `logs:GetLogFields`

Request (`GetLogFieldsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceName` | string | yes |  | The name of the data source to retrieve log fields for. |
| `dataSourceType` | string | yes |  | The type of the data source to retrieve log fields for. |

Response (`GetLogFieldsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logFields` | list<[LogFieldsListItem](shapes-1.md#logfieldslistitem)> |  | The list of log fields for the specified data source, including field names and their data types. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetLogGroupFields`

- Returns a list of the fields that are included in log events in the specified log group. Includes the percentage of log events that contain each field. The search is limited to a time period that you specify.<br>This operation is used for discovering fields within log group events. For discovering fields across data sources, use the GetLogFields operation.<br>You can specify the log group to search by using either `logGroupIdentifier` or `logGroupName`. You must specify one of these parameters, but you can't specify both.<br>In the results, fields that start with `@` are fields generated by CloudWatch Logs. For example, `@timestamp` is the timestamp of each log event. For more information about the fields that are generated by CloudWatch logs, see [Supported Logs and Discovered Fields](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData-discoverable-fields.html).<br>The response results are sorted by the frequency percentage, starting with the highest percentage.<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetLogGroupFields`
- CLI: `aws logs get-log-group-fields`
- boto3: `get_log_group_fields` (client `logs`)
- IAM actions: `logs:FilterLogEvents`, `logs:GetLogGroupFields`

Request (`GetLogGroupFieldsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group to search.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |
| `time` | long | no | range 0.. | The time to set as the center of the query. If you specify `time`, the 8 minutes before and 8 minutes after this time are searched. If you omit `time`, the most recent 15 minutes up to the current time are searched.<br>The `time` value is specified as epoch time, which is the number of seconds since `January 1, 1970, 00:00:00 UTC`. |
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the name or ARN of the log group to view. If the log group is in a source account and you are using a monitoring account, you must specify the ARN.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |

Response (`GetLogGroupFieldsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logGroupFields` | list<[LogGroupField](shapes-1.md#loggroupfield)> |  | The array of fields found in the query. Each object in the array contains the name of the field, along with the percentage of time it appeared in the log events that were queried. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetLogObject`

- Retrieves a large logging object (LLO) and streams it back. This API is used to fetch the content of large portions of log events that have been ingested through the PutOpenTelemetryLogs API. When log events contain fields that would cause the total event size to exceed 1MB, CloudWatch Logs automatically processes up to 10 fields, starting with the largest fields. Each field is truncated as needed to keep the total event size as close to 1MB as possible. The excess portions are stored as Large Log Objects (LLOs) and these fields are processed separately and LLO reference system fields (in the format `@ptr.$[path.to.field]`) are added. The path in the reference field reflects the original JSON structure where the large field was located. For example, this could be `@ptr.$['input']['message']`, `@ptr.$['AAA']['BBB']['CCC']['DDD']`, `@ptr.$['AAA']`, or any other path matching your log structure.<br>Note:<br>The `GetLogObject` API routes requests using SDK host prefix injection. SDK versions released before April 1, 2026 route to `streaming-logs.Region.amazonaws.com`, which does not support VPC endpoints. SDK versions released on or after April 1, 2026 route to `stream-logs.Region.amazonaws.com`, which supports VPC endpoints. To set up a VPC endpoint for this API, see [Creating a VPC endpoint for CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/cloudwatch-logs-and-interface-VPC.html#create-VPC-endpoint-for-CloudWatchLogs).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetLogObject`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_log_object` (client `logs`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetLogObjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unmask` | boolean | no | model default `false` | A boolean flag that indicates whether to unmask sensitive log data. When set to true, any masked or redacted data in the log object will be displayed in its original form. Default is false. |
| `logObjectPointer` | string | yes | length 1..512 | A pointer to the specific log object to retrieve. This is a required parameter that uniquely identifies the log object within CloudWatch Logs. The pointer is typically obtained from a previous query or filter operation. |

Response (`GetLogObjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `fieldStream` | [GetLogObjectResponseStream](shapes-1.md#getlogobjectresponsestream) |  | A stream of structured log data returned by the GetLogObject operation. This stream contains log events with their associated metadata and extracted fields. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `GetLogRecord`

- Retrieves all of the fields and values of a single log event. All fields are retrieved, even if the original query that produced the `logRecordPointer` retrieved only a subset of fields. Fields are returned as field name/field value pairs.<br>The full unparsed log event is returned within `@message`.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetLogRecord`
- CLI: `aws logs get-log-record`
- boto3: `get_log_record` (client `logs`)
- IAM actions: `logs:FilterLogEvents`, `logs:GetLogRecord`, `logs:Unmask`

Request (`GetLogRecordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logRecordPointer` | string | yes |  | The pointer corresponding to the log event record you want to retrieve. You get this from the response of a `GetQueryResults` operation. In that response, the value of the `@ptr` field for a log event is the value to use as `logRecordPointer` to retrieve that complete log event record. |
| `unmask` | boolean | no | model default `false` | Specify `true` to display the log event fields with all sensitive data unmasked and visible. The default is `false`.<br>To use this operation with this parameter, you must be signed into an account with the `logs:Unmask` permission. |

Response (`GetLogRecordResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logRecord` | map<string, string> |  | The requested log event, as a JSON string. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetLookupTable`

- Retrieves the full content of a lookup table, including the CSV data.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetLookupTable`
- CLI: `aws logs get-lookup-table`
- boto3: `get_lookup_table` (client `logs`)
- IAM actions: `logs:GetLookupTable`

Request (`GetLookupTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lookupTableArn` | string | yes |  | The ARN of the lookup table to retrieve. |

Response (`GetLookupTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lookupTableArn` | string |  | The ARN of the lookup table. |
| `lookupTableName` | string | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the lookup table. |
| `description` | string | length 0..1024 | The description of the lookup table. |
| `tableBody` | string | length 1..10485760 | The full CSV content of the lookup table. |
| `sizeBytes` | long | range 0.. | The size of the lookup table in bytes. |
| `lastUpdatedTime` | long | range 0.. | The time when the lookup table was last updated, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `kmsKeyId` | string | length 0..256 | The ARN of the KMS key used to encrypt the lookup table data, if applicable. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetQueryResults`

- Returns the results from the specified query.<br>Only the fields requested in the query are returned, along with a `@ptr` field, which is the identifier for the log record. You can use the value of `@ptr` in a [GetLogRecord](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogRecord.html) operation to get the full log record.<br>`GetQueryResults` does not start running a query. To run a query, use [StartQuery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartQuery.html). For more information about how long results of previous queries are available, see [CloudWatch Logs quotas](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/cloudwatch_limits_cwl.html).<br>If the value of the `Status` field in the output is `Running`, this operation returns only partial results. If you see a value of `Scheduled` or `Running` for the status, you can retry the operation later to see the final results.<br>This operation is used both for retrieving results from interactive queries and from automated scheduled query executions. Scheduled queries use `GetQueryResults` internally to retrieve query results for processing and delivery to configured destinations.<br>You can retrieve up to 100,000 log event results from a query, if available, by using pagination. Use the `nextToken` returned in the response to request additional pages of results, with each page returning up to 10,000 log events. This is only supported for Logs Insights QL and is currently not supported for PPL and SQL query languages.<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account to start queries in linked source accounts. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetQueryResults`
- CLI: `aws logs get-query-results`
- boto3: `get_query_results` (client `logs`)
- IAM actions: `logs:FilterLogEvents`, `logs:GetQueryResults`, `logs:Unmask`

Request (`GetQueryResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | yes | length 1..256 | The ID number of the query. |
| `nextToken` | string | no | length 0..1024 | The token for the next set of items to return. The token expires after 1 hour. |
| `maxItems` | integer | no | range 0..10000 | The maximum number of log events to return in the response. The maximum is 10,000 log events per request. You can retrieve up to 100,000 log event results from a query by paginating with the `nextToken`. |

Response (`GetQueryResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) |  | The query language used for this query. For more information about the query languages that CloudWatch Logs supports, see [Supported query languages](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData_Languages.html). |
| `results` | list<list<[ResultField](shapes-2.md#resultfield)>> |  | The log events that matched the query criteria during the most recent time it ran.<br>The `results` value is an array of arrays. Each log event is one object in the top-level array. Each of these log event objects is an array of `field`/`value` pairs. |
| `statistics` | [QueryStatistics](shapes-1.md#querystatistics) |  | Includes the number of log events scanned by the query, the number of log events that matched the query criteria, and the total number of bytes in the scanned log events. These values reflect the full raw results of the query. |
| `status` | [QueryStatus](shapes-1.md#querystatus) |  | The status of the most recent running of the query. Possible values are `Cancelled`, `Complete`, `Failed`, `Running`, `Scheduled`, `Timeout`, and `Unknown`.<br>Queries time out after 60 minutes of runtime. To avoid having your queries time out, reduce the time range being searched or partition your query into a number of queries. |
| `encryptionKey` | string | length 0..256 | If you associated an KMS key with the CloudWatch Logs Insights query results in this account, this field displays the ARN of the key that's used to encrypt the query results when [StartQuery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartQuery.html) stores them. |
| `nextToken` | string | length 0..1024 | If there are more log events remaining in the results, the response includes a `nextToken`. You can use this token in a subsequent `GetQueryResults` request to get the next set of results. You can retrieve up to 100,000 log event results from a query by paginating with this token. This is only supported for Logs Insights QL and is currently not supported for PPL and SQL query languages. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetScheduledQuery`

- Retrieves details about a specific scheduled query, including its configuration, execution status, and metadata.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetScheduledQuery`
- CLI: `aws logs get-scheduled-query`
- boto3: `get_scheduled_query` (client `logs`)
- IAM actions: `logs:GetScheduledQuery`

Request (`GetScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..300 | The ARN or name of the scheduled query to retrieve. |

Response (`GetScheduledQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledQueryArn` | string |  | The ARN of the scheduled query. |
| `name` | string | length 1..300 | The name of the scheduled query. |
| `description` | string | length 0..1024 | The description of the scheduled query. |
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) |  | The query language used by the scheduled query. |
| `queryString` | string | length 0..10000 | The query string executed by the scheduled query. |
| `logGroupIdentifiers` | list<string> | length 1..50 | The log groups queried by the scheduled query. |
| `scheduleExpression` | string | length 0..256 | The cron expression that defines when the scheduled query runs. |
| `timezone` | string | length 1.. | The timezone used for evaluating the schedule expression. |
| `startTimeOffset` | long |  | The time offset in seconds that defines the lookback period for the query. |
| `endTimeOffset` | long |  | The time offset in seconds that defines the end of the lookback period for the query. |
| `destinationConfiguration` | [DestinationConfiguration](shapes-2.md#destinationconfiguration) |  | Configuration for where query results are delivered. |
| `state` | [ScheduledQueryState](shapes-2.md#scheduledquerystate) |  | The current state of the scheduled query. |
| `scheduleType` | [ScheduleType](shapes-2.md#scheduletype) |  | The schedule type of the scheduled query. Valid values are `CUSTOMER_MANAGED` and `AWS_MANAGED`. |
| `lastTriggeredTime` | long | range 0.. | The timestamp when the scheduled query was last executed. |
| `lastExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) |  | The status of the most recent execution of the scheduled query. |
| `scheduleStartTime` | long | range 0.. | The start time for the scheduled query in Unix epoch format. |
| `scheduleEndTime` | long | range 0.. | The end time for the scheduled query in Unix epoch format. |
| `executionRoleArn` | string | length 1.. | The ARN of the IAM role used to execute the query and deliver results. |
| `creationTime` | long | range 0.. | The timestamp when the scheduled query was created. |
| `lastUpdatedTime` | long | range 0.. | The timestamp when the scheduled query was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetScheduledQueryHistory`

- Retrieves the execution history of a scheduled query within a specified time range, including query results and destination processing status.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetScheduledQueryHistory`
- CLI: `aws logs get-scheduled-query-history`
- boto3: `get_scheduled_query_history` (client `logs`)
- IAM actions: `logs:GetScheduledQueryHistory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `triggerHistory`, pageSize `maxResults`

Request (`GetScheduledQueryHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..300 | The ARN or name of the scheduled query to retrieve history for. |
| `startTime` | long | yes | range 0.. | The start time for the history query in Unix epoch format. |
| `endTime` | long | yes | range 0.. | The end time for the history query in Unix epoch format. |
| `executionStatuses` | list<[ExecutionStatus](shapes-1.md#executionstatus)> | no |  | An array of execution statuses to filter the history results. Only executions with the specified statuses are returned. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of history records to return. Valid range is 1 to 1000. |
| `nextToken` | string | no | length 1.. |  |

Response (`GetScheduledQueryHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `name` | string | length 1..300 | The name of the scheduled query. |
| `scheduledQueryArn` | string |  | The ARN of the scheduled query. |
| `triggerHistory` | list<[TriggerHistoryRecord](shapes-2.md#triggerhistoryrecord)> |  | An array of execution history records for the scheduled query. |
| `nextToken` | string | length 1.. |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetStorageTierPolicy`

- Returns the storage tier policy for the account.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetStorageTierPolicy`
- CLI: `aws logs get-storage-tier-policy`
- boto3: `get_storage_tier_policy` (client `logs`)
- IAM actions: `logs:GetStorageTierPolicy`

Request (`GetStorageTierPolicyRequest`):

(no members)

Response (`GetStorageTierPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `storageTier` | [StorageTier](shapes-2.md#storagetier) |  | The current storage tier for the account. |
| `lastUpdatedTime` | long | range 0.. | The time when the storage tier policy was last updated, expressed as the number of milliseconds after `January 1, 1970 00:00:00 UTC`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetTransformer`

- Returns the information about the log transformer associated with this log group.<br>This operation returns data only for transformers created at the log group level. To get information for an account-level transformer, use [DescribeAccountPolicies](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeAccountPolicies.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetTransformer`
- CLI: `aws logs get-transformer`
- boto3: `get_transformer` (client `logs`)
- IAM actions: `logs:GetTransformer`

Request (`GetTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the name or ARN of the log group to return transformer information for. If the log group is in a source account and you are using a monitoring account, you must use the log group ARN. |

Response (`GetTransformerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logGroupIdentifier` | string | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The ARN of the log group that you specified in your request. |
| `creationTime` | long | range 0.. | The creation time of the transformer, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |
| `lastModifiedTime` | long | range 0.. | The date and time when this transformer was most recently modified, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |
| `transformerConfig` | list<[Processor](shapes-2.md#processor)> | length 1..20 | This sructure contains the configuration of the requested transformer. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListAggregateLogGroupSummaries`

- Returns an aggregate summary of all log groups in the Region grouped by specified data source characteristics. Supports optional filtering by log group class, name patterns, and data sources. If you perform this action in a monitoring account, you can also return aggregated summaries of log groups from source accounts that are linked to the monitoring account. For more information about using cross-account observability to set up monitoring accounts and source accounts, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).<br>The operation aggregates log groups by data source name and type and optionally format, providing counts of log groups that share these characteristics. The operation paginates results. By default, it returns up to 50 results and includes a token to retrieve more results.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListAggregateLogGroupSummaries`
- CLI: `aws logs list-aggregate-log-group-summaries`
- boto3: `list_aggregate_log_group_summaries` (client `logs`)
- IAM actions: `logs:ListAggregateLogGroupSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `aggregateLogGroupSummaries`, pageSize `limit`

Request (`ListAggregateLogGroupSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIdentifiers` | list<string> | no | length 0..20 | When `includeLinkedAccounts` is set to `true`, use this parameter to specify the list of accounts to search. You can specify as many as 20 account IDs in the array. |
| `includeLinkedAccounts` | boolean | no |  | If you are using a monitoring account, set this to `true` to have the operation return log groups in the accounts listed in `accountIdentifiers`.<br>If this parameter is set to `true` and `accountIdentifiers` contains a null value, the operation returns all log groups in the monitoring account and all log groups in all source accounts that are linked to the monitoring account.<br>The default for this parameter is `false`. |
| `logGroupClass` | [LogGroupClass](shapes-1.md#loggroupclass) | no |  | Filters the results by log group class to include only log groups of the specified class. |
| `logGroupNamePattern` | string | no | length 3..129; pattern `^(\^?[\.\-_\/#A-Za-z0-9]{3,24})(\\|\^?[\.\-_\/#A-Za-z0-9]{3,24}){0,4}$` | Use this parameter to limit the returned log groups to only those with names that match the pattern that you specify. This parameter is a regular expression that can match prefixes and substrings, and supports wildcard matching and matching multiple patterns, as in the following examples.<br>- Use `^` to match log group names by prefix.<br>- For a substring match, specify the string to match. All matches are case sensitive<br>- To match multiple patterns, separate them with a `\|` as in the example `^/aws/lambda\|discovery`<br>You can specify as many as five different regular expression patterns in this field, each of which must be between 3 and 24 characters. You can include the `^` symbol as many as five times, and include the `\|` symbol as many as four times. |
| `dataSources` | list<[DataSourceFilter](shapes-1.md#datasourcefilter)> | no | length 1..5 | Filters the results by data source characteristics to include only log groups associated with the specified data sources. |
| `groupBy` | [ListAggregateLogGroupSummariesGroupBy](shapes-1.md#listaggregateloggroupsummariesgroupby) | yes |  | Specifies how to group the log groups in the summary. |
| `nextToken` | string | no | length 1.. |  |
| `limit` | integer | no | range 1..50 | The maximum number of aggregated summaries to return. If you omit this parameter, the default is up to 50 aggregated summaries. |

Response (`ListAggregateLogGroupSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `aggregateLogGroupSummaries` | list<[AggregateLogGroupSummary](shapes-1.md#aggregateloggroupsummary)> |  | The list of aggregate log group summaries grouped by the specified data source characteristics. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAnomalies`

- Returns a list of anomalies that log anomaly detectors have found. For details about the structure format of each anomaly object that is returned, see the example in this section.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListAnomalies`
- CLI: `aws logs list-anomalies`
- boto3: `list_anomalies` (client `logs`)
- IAM actions: `logs:ListAnomalies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `anomalies`, pageSize `limit`

Request (`ListAnomaliesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectorArn` | string | no | length 1..; pattern `^[\w#+=/:,.@-]*$` | Use this to optionally limit the results to only the anomalies found by a certain anomaly detector. |
| `suppressionState` | [SuppressionState](shapes-2.md#suppressionstate) | no |  | You can specify this parameter if you want to the operation to return only anomalies that are currently either suppressed or unsuppressed. |
| `limit` | integer | no | range 1..50 | The maximum number of items to return. If you don't specify a value, the default maximum value of 50 items is used. |
| `nextToken` | string | no | length 1.. |  |

Response (`ListAnomaliesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `anomalies` | list<[Anomaly](shapes-2.md#anomaly)> |  | An array of structures, where each structure contains information about one anomaly that a log anomaly detector has found. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListIntegrations`

- Returns a list of integrations between CloudWatch Logs and other services in this account. Currently, only one integration can be created in an account, and this integration must be with OpenSearch Service.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListIntegrations`
- CLI: `aws logs list-integrations`
- boto3: `list_integrations` (client `logs`)
- IAM actions: `logs:ListIntegrations`

Request (`ListIntegrationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationNamePrefix` | string | no | length 1..50; pattern `^[\.\-_/#A-Za-z0-9]+$` | To limit the results to integrations that start with a certain name prefix, specify that name prefix here. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | no |  | To limit the results to integrations of a certain type, specify that type here. |
| `integrationStatus` | [IntegrationStatus](shapes-1.md#integrationstatus) | no |  | To limit the results to integrations with a certain status, specify that status here. |

Response (`ListIntegrationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `integrationSummaries` | list<[IntegrationSummary](shapes-1.md#integrationsummary)> |  | An array, where each object in the array contains information about one CloudWatch Logs integration in this account. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListLogAnomalyDetectors`

- Retrieves a list of the log anomaly detectors in the account.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListLogAnomalyDetectors`
- CLI: `aws logs list-log-anomaly-detectors`
- boto3: `list_log_anomaly_detectors` (client `logs`)
- IAM actions: `logs:ListLogAnomalyDetectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `anomalyDetectors`, pageSize `limit`

Request (`ListLogAnomalyDetectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterLogGroupArn` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Use this to optionally filter the results to only include anomaly detectors that are associated with the specified log group. |
| `limit` | integer | no | range 1..50 | The maximum number of items to return. If you don't specify a value, the default maximum value of 50 items is used. |
| `nextToken` | string | no | length 1.. |  |

Response (`ListLogAnomalyDetectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `anomalyDetectors` | list<[AnomalyDetector](shapes-1.md#anomalydetector)> |  | An array of structures, where each structure in the array contains information about one anomaly detector. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListLogGroups`

- Returns a list of log groups in the Region in your account. If you are performing this action in a monitoring account, you can choose to also return log groups from source accounts that are linked to the monitoring account. For more information about using cross-account observability to set up monitoring accounts and source accounts, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).<br>You can optionally filter the results by log group class, log group name pattern, field indexes, data sources, field index names, or log group tags. If you specify more than one filter type, the results include log groups that satisfy all filters.<br>This operation is paginated. By default, your first use of this operation returns 50 results, and includes a token to use in a subsequent operation to return more results.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListLogGroups`
- CLI: `aws logs list-log-groups`
- boto3: `list_log_groups` (client `logs`)
- IAM actions: `logs:DescribeLogGroups`, `logs:ListLogGroups`

Request (`ListLogGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupNamePattern` | string | no | length 3..129; pattern `^(\^?[\.\-_\/#A-Za-z0-9]{3,24})(\\|\^?[\.\-_\/#A-Za-z0-9]{3,24}){0,4}$` | Use this parameter to limit the returned log groups to only those with names that match the pattern that you specify. This parameter is a regular expression that can match prefixes and substrings, and supports wildcard matching and matching multiple patterns, as in the following examples.<br>- Use `^` to match log group names by prefix.<br>- For a substring match, specify the string to match. All matches are case sensitive<br>- To match multiple patterns, separate them with a `\|` as in the example `^/aws/lambda\|discovery`<br>You can specify as many as five different regular expression patterns in this field, each of which must be between 3 and 24 characters. You can include the `^` symbol as many as five times, and include the `\|` symbol as many as four times. |
| `logGroupClass` | [LogGroupClass](shapes-1.md#loggroupclass) | no |  | Use this parameter to limit the results to only those log groups in the specified log group class. If you omit this parameter, log groups of all classes can be returned. |
| `includeLinkedAccounts` | boolean | no |  | If you are using a monitoring account, set this to `true` to have the operation return log groups in the accounts listed in `accountIdentifiers`.<br>If this parameter is set to `true` and `accountIdentifiers` contains a null value, the operation returns all log groups in the monitoring account and all log groups in all source accounts that are linked to the monitoring account.<br>The default for this parameter is `false`. |
| `accountIdentifiers` | list<string> | no | length 0..20 | When `includeLinkedAccounts` is set to `true`, use this parameter to specify the list of accounts to search. You can specify as many as 20 account IDs in the array. |
| `nextToken` | string | no | length 1.. |  |
| `limit` | integer | no | range 1..1000 | The maximum number of log groups to return. If you omit this parameter, the default is up to 50 log groups. |
| `dataSources` | list<[DataSourceFilter](shapes-1.md#datasourcefilter)> | no | length 1..5 | An array of data source filters to filter log groups by their associated data sources. You can filter by data source name, type, or both. Multiple filters within the same dimension are combined with OR logic, while filters across different dimensions are combined with AND logic. |
| `fieldIndexNames` | list<string> | no | length 1..20 | An array of field index names to filter log groups that have specific field indexes. Only log groups containing all specified field indexes are returned. You can specify 1 to 20 field index names, each with 1 to 512 characters. |
| `logGroupTags` | list<[TagFilter](shapes-2.md#tagfilter)> | no | length 1..5 | An array of tag filters to return only log groups that have specific tags. Multiple filters are combined with AND logic. |

Response (`ListLogGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logGroups` | list<[LogGroupSummary](shapes-1.md#loggroupsummary)> |  | An array of structures, where each structure contains the information about one log group. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListLogGroupsForQuery`

- Returns a list of the log groups that were analyzed during a single CloudWatch Logs Insights query. This can be useful for queries that use log group name prefixes or the `filterIndex` command, because the log groups are dynamically selected in these cases.<br>For more information about field indexes, see [Create field indexes to improve query performance and reduce costs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListLogGroupsForQuery`
- CLI: `aws logs list-log-groups-for-query`
- boto3: `list_log_groups_for_query` (client `logs`)
- IAM actions: `logs:ListLogGroupsForQuery`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `logGroupIdentifiers`, pageSize `maxResults`

Request (`ListLogGroupsForQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | yes | length 1..256 | The ID of the query to use. This query ID is from the response to your [StartQuery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartQuery.html) operation. |
| `nextToken` | string | no | length 1.. |  |
| `maxResults` | integer | no | range 50..500 | Limits the number of returned log groups to the specified number. |

Response (`ListLogGroupsForQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logGroupIdentifiers` | list<string> |  | An array of the names and ARNs of the log groups that were processed in the query. |
| `nextToken` | string | length 1.. |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListScheduledQueries`

- Lists all scheduled queries in your account and region. You can filter results by state to show only enabled or disabled queries.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListScheduledQueries`
- CLI: `aws logs list-scheduled-queries`
- boto3: `list_scheduled_queries` (client `logs`)
- IAM actions: `logs:ListScheduledQueries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `scheduledQueries`, pageSize `maxResults`

Request (`ListScheduledQueriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of scheduled queries to return. Valid range is 1 to 1000. |
| `nextToken` | string | no | length 1.. |  |
| `state` | [ScheduledQueryState](shapes-2.md#scheduledquerystate) | no |  | Filter scheduled queries by state. Valid values are `ENABLED` and `DISABLED`. If not specified, all scheduled queries are returned. |
| `scheduleType` | [ScheduleType](shapes-2.md#scheduletype) | no |  | Filter scheduled queries by schedule type. Valid values are `CUSTOMER_MANAGED` and `AWS_MANAGED`. If not specified, scheduled queries of all schedule types are returned. |

Response (`ListScheduledQueriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1.. |  |
| `scheduledQueries` | list<[ScheduledQuerySummary](shapes-2.md#scheduledquerysummary)> |  | An array of scheduled query summary information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSourcesForS3TableIntegration`

- Returns a list of data source associations for a specified S3 Table Integration, showing which data sources are currently associated for query access.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListSourcesForS3TableIntegration`
- CLI: `aws logs list-sources-for-s3-table-integration`
- boto3: `list_sources_for_s3_table_integration` (client `logs`)
- IAM actions: `logs:ListSourcesForS3TableIntegration`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `sources`, pageSize `maxResults`

Request (`ListSourcesForS3TableIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | yes |  | The Amazon Resource Name (ARN) of the S3 Table Integration to list associations for. |
| `maxResults` | integer | no | range 1..100 | The maximum number of associations to return in a single call. Valid range is 1 to 100. |
| `nextToken` | string | no | length 1.. |  |

Response (`ListSourcesForS3TableIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sources` | list<[S3TableIntegrationSource](shapes-2.md#s3tableintegrationsource)> |  | The list of data source associations for the specified S3 Table Integration. |
| `nextToken` | string | length 1.. |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSyslogConfigurations`

- Returns a list of syslog configurations. You can optionally filter the results by log group or VPC endpoint.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListSyslogConfigurations`
- CLI: `aws logs list-syslog-configurations`
- boto3: `list_syslog_configurations` (client `logs`)
- IAM actions: `logs:ListSyslogConfigurations`

Request (`ListSyslogConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group to filter syslog configurations for. |
| `vpcEndpointId` | string | no | pattern `^vpce-[0-9a-f]{1,64}$` | The ID of the VPC endpoint to filter syslog configurations for. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. You received this token from a previous call. |
| `maxResults` | integer | no | range 0..50; model default `0` | The maximum number of syslog configurations to return in the response. |

Response (`ListSyslogConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `syslogConfigurations` | list<[SyslogConfiguration](shapes-2.md#syslogconfiguration)> |  | The list of syslog configurations. |
| `nextToken` | string | length 1.. | The token for the next set of items to return. The token expires after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListTagsForResource`

- Displays the tags associated with a CloudWatch Logs resource. Currently, log groups and destinations support tagging.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListTagsForResource`
- CLI: `aws logs list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `logs`)
- IAM actions: `logs:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^[\w+=/:,.@-]*$` | The ARN of the resource that you want to view tags for.<br>The ARN format of a log group is `arn:aws:logs:Region:account-id:log-group:log-group-name`<br>The ARN format of a destination is `arn:aws:logs:Region:account-id:destination:destination-name`<br>For more information about ARN format, see [CloudWatch Logs resources and operations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/iam-access-control-overview-cwl.html). |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> | length 1..50 | The list of tags associated with the requested resource.> |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListTagsLogGroup`

- Deprecated: Please use the generic tagging API ListTagsForResource
- Important:<br>The ListTagsLogGroup operation is on the path to deprecation. We recommend that you use [ListTagsForResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListTagsForResource.html) instead.<br>Lists the tags for the specified log group.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.ListTagsLogGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_tags_log_group` (client `logs`)
- IAM actions: `logs:ListTagsLogGroup`

Request (`ListTagsLogGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |

Response (`ListTagsLogGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> | length 1..50 | The tags for the log group. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutAccountPolicy`

- Creates an account-level data protection policy, subscription filter policy, field index policy, transformer policy, metric extraction policy, or retention policy that applies to all log groups, a subset of log groups, or a data source name and type combination in the account. Account-level policies are Region-specific: a policy applies only to log groups in the Region where you create it. To apply a policy across multiple Regions, create the policy separately in each Region.<br>Important:<br>`PutAccountPolicy` is an account-wide administrative operation intended for CloudWatch Logs administrators. Because it affects all log groups (or a broad subset) in the account, you should grant `logs:PutAccountPolicy` permissions only to administrators who manage logging configuration across the account, not to application teams or individual log group owners.<br>Conflict resolution between account-level and log-group-level policies<br>When both an account-level policy and a log-group-level policy of the same type apply to a log group, the resolution depends on the policy type:<br>- Data protection — The two policies are cumulative. Any sensitive term specified in either the account-level or the log-group-level policy is masked.<br>- Subscription filters — Account-level and log-group-level subscription filters are additive. A log group can have up to 1 account-level and up to 5 log-group-level subscription filters.<br>- Transformers — A log-group-level transformer overrides the account-level transformer. If a log group has its own transformer, it ignores the account-level transformer policy.<br>- Field index policies — If a log group has its own field index policy (created with `PutIndexPolicy`), any account-level policy that uses `LogGroupNamePrefix` selection criteria or has no selection criteria is ignored for that log group. However, account-level policies that use `DataSourceName` and `DataSourceType` selection criteria still apply alongside the log-group-level policy.<br>- Metric extraction policies — Metric extraction policies are account-level only and have no log-group-level equivalent, so no conflict resolution applies.<br>- Retention policies — An account-level retention policy overrides the retention setting of the log group.<br>For field index policies, you can configure indexed fields as facets to enable interactive exploration of your logs. Facets provide value distributions and counts for indexed fields in the CloudWatch Logs Insights console without requiring query execution. For more information, see [Use facets to group and explore logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Facets.html).<br>To use this operation, you must be signed on with the correct permissions depending on the type of policy that you are creating.<br>- To create a data protection policy, you must have the `logs:PutDataProtectionPolicy` and `logs:PutAccountPolicy` permissions.<br>- To create a subscription filter policy, you must have the `logs:PutSubscriptionFilter` and `logs:PutAccountPolicy` permissions. For a policy that delivers to an OpenTelemetry Protocol (OTLP) endpoint, you must also have `secretsmanager:GetSecretValue` permission on the secret that the policy references. You must also have `kms:Decrypt` permission on its key. If you can't read the secret, the request fails with `AccessDeniedException`.<br>- To create a transformer policy, you must have the `logs:PutTransformer` and `logs:PutAccountPolicy` permissions.<br>- To create a field index policy, you must have the `logs:PutIndexPolicy` and `logs:PutAccountPolicy` permissions.<br>- To configure facets for field index policies, you must have the `logs:PutIndexPolicy` and `logs:PutAccountPolicy` permissions.<br>- To create a metric extraction policy, you must have the `logs:PutMetricExtractionPolicy` and `logs:PutAccountPolicy` permissions.<br>- To create a retention policy, you must have the `logs:PutRetentionPolicy` and `logs:PutAccountPolicy` permissions. A dry run requires the same permissions as the operation that it previews, and no additional permissions.<br>Data protection policy<br>A data protection policy can help safeguard sensitive data that's ingested by your log groups by auditing and masking the sensitive log data. Each account can have only one account-level data protection policy.<br>Important:<br>Sensitive data is detected and masked when it is ingested into a log group. When you set a data protection policy, log events ingested into the log groups before that time are not masked.<br>If you use `PutAccountPolicy` to create a data protection policy for your whole account, it applies to both existing log groups and all log groups that are created later in this account. The account-level policy is applied to existing log groups with eventual consistency. It might take up to 5 minutes before sensitive data in existing log groups begins to be masked.<br>By default, when a user views a log event that includes masked data, the sensitive data is replaced by asterisks. A user who has the `logs:Unmask` permission can use a [GetLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogEvents.html) or [FilterLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_FilterLogEvents.html) operation with the `unmask` parameter set to `true` to view the unmasked log events. Users with the `logs:Unmask` can also view unmasked data in the CloudWatch Logs console by running a CloudWatch Logs Insights query with the `unmask` query command.<br>For more information, including a list of types of data that can be audited and masked, see [Protect sensitive log data with masking](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html).<br>To use the `PutAccountPolicy` operation for a data protection policy, you must be signed on with the `logs:PutDataProtectionPolicy` and `logs:PutAccountPolicy` permissions.<br>The `PutAccountPolicy` operation applies to all log groups in the account. You can use [PutDataProtectionPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDataProtectionPolicy.html) to create a data protection policy that applies to just one log group. If a log group has its own data protection policy and the account also has an account-level data protection policy, then the two policies are cumulative. Any sensitive term specified in either policy is masked.<br>Subscription filter policy<br>A subscription filter policy sets up a real-time feed of log events from CloudWatch Logs to other Amazon Web Services services or to an OTLP endpoint. Account-level subscription filter policies apply to both existing log groups and log groups that are created later in this account. CloudWatch Logs Base64 encodes log events and compresses them with the GZIP format before it sends them to an Amazon Web Services destination. For an OTLP endpoint, CloudWatch Logs sends OTLP protobuf payloads compressed with the GZIP format.<br>The following destinations are supported for subscription filters:<br>- An Kinesis Data Streams data stream in the same account as the subscription policy, for same-account delivery.<br>- An Firehose data stream in the same account as the subscription policy, for same-account delivery.<br>- A Lambda function in the same account as the subscription policy, for same-account delivery.<br>- A logical destination in a different account created with [PutDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDestination.html), for cross-account delivery. Kinesis Data Streams and Firehose are supported as logical destinations.<br>- An HTTPS endpoint that accepts OTLP data, such as a third-party observability platform. Specify it with `OtlpDestination` instead of `DestinationArn`.<br>Each account can have one account-level subscription filter policy per Region. If you are updating an existing filter, you must specify the correct name in `PolicyName`. To perform a `PutAccountPolicy` subscription filter operation for any destination except a Lambda function or an OTLP endpoint, you must also have the `iam:PassRole` permission.<br>Transformer policy<br>Creates or updates a log transformer policy for your account. You use log transformers to transform log events into a different format, making them easier for you to process and analyze. You can also transform logs from different sources into standardized formats that contain relevant, source-specific information. After you have created a transformer, CloudWatch Logs performs this transformation at the time of log ingestion. You can then refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights or creating metric filters or subscription filters.<br>You can also use a transformer to copy metadata from metadata keys into the log events themselves. This metadata can include log group name, log stream name, account ID and Region.<br>A transformer for a log group is a series of processors, where each processor applies one type of transformation to the log events ingested into this log group. For more information about the available processors to use in a transformer, see [Processors that you can use](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html).<br>Having log events in standardized format enables visibility across your applications for your log analysis, reporting, and alarming needs. CloudWatch Logs provides transformation for common log types with out-of-the-box transformation templates for major Amazon Web Services log sources such as VPC flow logs, Lambda, and Amazon RDS. You can use pre-built transformation templates or create custom transformation policies.<br>You can create transformers only for the log groups in the Standard log class.<br>You can have one account-level transformer policy that applies to all log groups in the account. Or you can create as many as 20 account-level transformer policies that are each scoped to a subset of log groups with the `selectionCriteria` parameter. If you have multiple account-level transformer policies with selection criteria, no two of them can use the same or overlapping log group name prefixes. For example, if you have one policy filtered to log groups that start with `my-log`, you can't have another transformer policy filtered to `my-logpprod` or `my-logging`.<br>You can also set up a transformer at the log-group level. For more information, see [PutTransformer](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutTransformer.html). If there is both a log-group level transformer created with `PutTransformer` and an account-level transformer that could apply to the same log group, the log group uses only the log-group level transformer. It ignores the account-level transformer.<br>Field index policy<br>You can use field index policies to create indexes on fields found in log events for a log group or data source name and type combination. Creating field indexes can help lower the scan volume for CloudWatch Logs Insights queries that reference those fields, because these queries attempt to skip the processing of log events that are known to not match the indexed field. Good fields to index are fields that you often need to query for and fields or values that match only a small fraction of the total log events. Common examples of indexes include request ID, session ID, user IDs, or instance IDs. For more information, see [Create field indexes to improve query performance and reduce costs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing.html)<br>To find the fields that are in your log group events, use the [GetLogGroupFields](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogGroupFields.html) operation. To find the fields for a data source use the [GetLogFields](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogFields.html) operation.<br>For example, suppose you have created a field index for `requestId`. Then, any CloudWatch Logs Insights query on that log group that includes `requestId = value` or `requestId in [value, value, ...]` will attempt to process only the log events where the indexed field matches the specified value.<br>Matches of log events to the names of indexed fields are case-sensitive. For example, an indexed field of `RequestId` won't match a log event containing `requestId`.<br>You can have one account-level field index policy that applies to all log groups in the account. Or you can create as many as 20 account-level field index policies that are each scoped to a subset of log groups using `LogGroupNamePrefix` with the `selectionCriteria` parameter. You can have another 20 account-level field index policies using `DataSourceName` and `DataSourceType` for the `selectionCriteria` parameter. If you have multiple account-level index policies with `LogGroupNamePrefix` selection criteria, no two of them can use the same or overlapping log group name prefixes. For example, if you have one policy filtered to log groups that start with my-log, you can't have another field index policy filtered to my-logpprod or my-logging. Similarly, if you have multiple account-level index policies with `DataSourceName` and `DataSourceType` selection criteria, no two of them can use the same data source name and type combination. For example, if you have one policy filtered to the data source name `amazon_vpc` and data source type `flow` you cannot create another policy with this combination.<br>If you create an account-level field index policy in a monitoring account in cross-account observability, the policy is applied only to the monitoring account and not to any source accounts.<br>CloudWatch Logs provides default field indexes for all log groups in the Standard log class. Default field indexes are automatically available for the following fields:<br>- `@logStream`<br>- `@aws.region`<br>- `@aws.account`<br>- `@source.log`<br>- `@data_source_name`<br>- `@data_source_type`<br>- `@data_format`<br>- `traceId`<br>- `severityText`<br>- `attributes.session.id`<br>CloudWatch Logs provides default field indexes for certain data source name and type combinations as well. Default field indexes are automatically available for the following data source name and type combinations as identified in the following list:<br>`amazon_vpc.flow`<br>- `action`<br>- `logStatus`<br>- `region`<br>- `flowDirection`<br>- `type`<br>`amazon_route53.resolver_query`<br>- `transport`<br>- `rcode`<br>`aws_waf.access`<br>- `action`<br>- `httpRequest.country`<br>`aws_cloudtrail.data`, `aws_cloudtrail.management`<br>- `eventSource`<br>- `eventName`<br>- `awsRegion`<br>- `userAgent`<br>- `errorCode`<br>- `eventType`<br>- `managementEvent`<br>- `readOnly`<br>- `eventCategory`<br>- `requestId`<br>Default field indexes are in addition to any custom field indexes you define within your policy. Default field indexes are not counted towards your [field index quota](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing-Syntax).<br>If you want to create a field index policy for a single log group, you can use [PutIndexPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutIndexPolicy.html) instead of `PutAccountPolicy`. If you do so, that log group will use that log-group level policy and any account-level policies that match at the data source level; any account-level policy that matches at the log group level (for example, no selection criteria or log group name prefix selection criteria) will be ignored.<br>Metric extraction policy<br>A metric extraction policy controls whether CloudWatch Metrics can be created through the Embedded Metrics Format (EMF) for log groups in your account. By default, EMF metric creation is enabled for all log groups. You can use metric extraction policies to disable EMF metric creation for your entire account or specific log groups.<br>When a policy disables EMF metric creation for a log group, log events in the EMF format are still ingested, but no CloudWatch Metrics are created from them.<br>Important:<br>Creating a policy disables metrics for Amazon Web Services features that use EMF to create metrics, such as CloudWatch Container Insights and CloudWatch Application Signals. To prevent turning off those features by accident, we recommend that you exclude the underlying log-groups through a selection-criteria such as `LogGroupNamePrefix NOT IN ["/aws/containerinsights", "/aws/ecs/containerinsights", "/aws/application-signals/data"]`.<br>Each account can have either one account-level metric extraction policy that applies to all log groups, or up to 5 policies that are each scoped to a subset of log groups with the `selectionCriteria` parameter. The selection criteria supports filtering by `LogGroupName` and `LogGroupNamePrefix` using the operators `IN` and `NOT IN`. You can specify up to 50 values in each `IN` or `NOT IN` list.<br>The selection criteria can be specified in these formats:<br>`LogGroupName IN ["log-group-1", "log-group-2"]`<br>`LogGroupNamePrefix NOT IN ["/aws/prefix1", "/aws/prefix2"]`<br>If you have multiple account-level metric extraction policies with selection criteria, no two of them can have overlapping criteria. For example, if you have one policy with selection criteria `LogGroupNamePrefix IN ["my-log"]`, you can't have another metric extraction policy with selection criteria `LogGroupNamePrefix IN ["/my-log-prod"]` or `LogGroupNamePrefix IN ["/my-logging"]`, as the set of log groups matching these prefixes would be a subset of the log groups matching the first policy's prefix, creating an overlap.<br>When using `NOT IN`, only one policy with this operator is allowed per account.<br>When combining policies with `IN` and `NOT IN` operators, the overlap check ensures that policies don't have conflicting effects. Two policies with `IN` and `NOT IN` operators do not overlap if and only if every value in the `IN`policy is completely contained within some value in the `NOT IN` policy. For example:<br>- If you have a `NOT IN` policy for prefix `"/aws/lambda"`, you can create an `IN` policy for the exact log group name `"/aws/lambda/function1"` because the set of log groups matching `"/aws/lambda/function1"` is a subset of the log groups matching `"/aws/lambda"`.<br>- If you have a `NOT IN` policy for prefix `"/aws/lambda"`, you cannot create an `IN` policy for prefix `"/aws"` because the set of log groups matching `"/aws"` is not a subset of the log groups matching `"/aws/lambda"`.<br>Retention policy<br>A retention policy sets the retention period for log groups in your account. You can use an account-level retention policy to set a default retention period for all log groups in the account, or for a subset of log groups that you specify with the `selectionCriteria` parameter. CloudWatch Logs automatically deletes log events that are older than the retention period.<br>Each account can have up to 20 account-level retention policies in each Region. To scope a retention policy to a subset of log groups, use `LogGroupNamePrefix` in `selectionCriteria`. Retention policies support log group name prefixes only. If you omit `selectionCriteria`, the policy applies to all log groups in the account.<br>Unlike other account-level policy types, retention policies can have overlapping selection criteria. When more than one retention policy applies to a log group, the policy with the longest retention period is used. A policy that specifies `NEVER_EXPIRE` is treated as the longest retention period. This lets you set a baseline retention period for the account, apply longer retention periods to specific log groups, and exempt specific log groups from expiring at all. If two policies that apply to the same log group specify the same retention period, the policy that was created first is the one reported in `retentionPolicyName`.<br>Note:<br>Account-level retention policies require a minimum retention period of 30 days.<br>Note:<br>A retention policy takes effect 24 hours after you create it. If you update a policy, the new retention period takes effect 24 hours after the update, and the previous retention period stays in effect until then. During this period, `DescribeLogGroups` and log event expiration use the retention period that is currently in effect, but a dry run reports the impact as if the policy were already in effect.<br>Before you create, update, or delete a retention policy, you can specify `true` for `dryRun` to preview how many log groups would have a longer, shorter, or unchanged retention period. For more information, see [DryRunResult](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DryRunResult.html).<br>Important:<br>An account-level retention policy replaces the retention period set on a log group, including when the log group's own retention period is longer. For example, if a log group is set to retain log events for 10 years and you create a retention policy that sets a 90-day retention period for that log group, CloudWatch Logs deletes the log events in that log group that are older than 90 days. Specify `true` for `dryRun` to see which log groups would have a shorter retention period before you create or update the policy.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutAccountPolicy`
- CLI: `aws logs put-account-policy`
- boto3: `put_account_policy` (client `logs`)
- IAM actions: `logs:PutAccountPolicy`, `logs:PutDataProtectionPolicy`, `logs:PutIndexPolicy`, `logs:PutRetentionPolicy`, `logs:PutSubscriptionFilter`, `logs:PutTransformer`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `secretsmanager:GetSecretValue`, `kms:Decrypt`, `logs:Unmask`

Request (`PutAccountPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | yes |  | A name for the policy. This must be unique within the account and cannot start with `aws/`. |
| `policyDocument` | string | yes |  | Specify the policy, in JSON.<br>Data protection policy<br>A data protection policy must include two JSON blocks:<br>- The first block must include both a `DataIdentifer` array and an `Operation` property with an `Audit` action. The `DataIdentifer` array lists the types of sensitive data that you want to mask. For more information about the available options, see [Types of data that you can mask](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data-types.html).<br>The `Operation` property with an `Audit` action is required to find the sensitive data terms. This `Audit` action must contain a `FindingsDestination` object. You can optionally use that `FindingsDestination` object to list one or more destinations to send audit findings to. If you specify destinations such as log groups, Firehose streams, and S3 buckets, they must already exist.<br>- The second block must include both a `DataIdentifer` array and an `Operation` property with an `Deidentify` action. The `DataIdentifer` array must exactly match the `DataIdentifer` array in the first block of the policy.<br>The `Operation` property with the `Deidentify` action is what actually masks the data, and it must contain the `"MaskConfig": {}` object. The `"MaskConfig": {}` object must be empty.<br>For an example data protection policy, see the Examples section on this page.<br>Important:<br>The contents of the two `DataIdentifer` arrays must match exactly.<br>In addition to the two JSON blocks, the `policyDocument` can also include `Name`, `Description`, and `Version` fields. The `Name` is different than the operation's `policyName` parameter, and is used as a dimension when CloudWatch Logs reports audit findings metrics to CloudWatch.<br>The JSON specified in `policyDocument` can be up to 30,720 characters long.<br>Subscription filter policy<br>A subscription filter policy can include the following attributes in a JSON block:<br>- DestinationArn The ARN of the destination to deliver log events to. Specify either `DestinationArn` or `OtlpDestination`, not both. Supported destinations are:<br>- An Kinesis Data Streams data stream in the same account as the subscription policy, for same-account delivery.<br>- An Firehose data stream in the same account as the subscription policy, for same-account delivery.<br>- A Lambda function in the same account as the subscription policy, for same-account delivery.<br>- A logical destination in a different account created with [PutDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDestination.html), for cross-account delivery. Kinesis Data Streams and Firehose are supported as logical destinations.<br>- RoleArn The ARN of an IAM role that grants CloudWatch Logs permissions to deliver ingested log events to the destination stream. You don't need to provide the ARN when you are working with a logical destination for cross-account delivery. Don't specify `RoleArn` with `OtlpDestination`.<br>- OtlpDestination The OTLP endpoint to deliver log events to, instead of `DestinationArn`. It takes the same fields as [OtlpDestinationConfiguration](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_OtlpDestinationConfiguration.html), with names that start with an uppercase letter:<br>- `Endpoint`, `LogsEndpoint`, and `TracesEndpoint`.<br>- `MaxPayloadSizeInBytes`.<br>- `Headers`. The keys are header names, which you specify as you want them sent.<br>- `Authentication`, with exactly one of `ApiKey` (with `HeaderName` and `SecretArn`), `BearerToken` (with `SecretArn`), or `HttpBasic` (with `Username` and `SecretArn`).<br>The same rules apply as for `otlpDestination` in [PutSubscriptionFilter](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutSubscriptionFilter.html). The secret and its key must allow CloudWatch Logs to read them, as described in [HttpAuthentication](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_HttpAuthentication.html). Before it creates the policy, CloudWatch Logs validates the configuration, checks that both you and CloudWatch Logs can read the secret, and sends a test request to each endpoint. The policy is created only if all checks succeed.<br>- FilterPattern A filter pattern for subscribing to a filtered stream of log events.<br>- Distribution The method used to distribute log data to the destination. By default, log data is grouped by log stream, but the grouping can be set to `Random` for a more even distribution. This property is only applicable when the destination is an Kinesis Data Streams data stream.<br>- FieldSelectionCriteria To send only some signals to an OTLP endpoint, test `@data_format` in this field. For example, `@data_format = "AWS-OTEL-TRACE-V1"` sends only spans. If you specify only a `LogsEndpoint` or only a `TracesEndpoint`, this field is required and must exclude the signal that has no endpoint. `EmitSystemFields` can't be used with `OtlpDestination`.<br>Transformer policy<br>A transformer policy must include one JSON block with the array of processors and their configurations. For more information about available processors, see [Processors that you can use](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html).<br>Field index policy<br>A field index filter policy can include the following attribute in a JSON block:<br>- Fields The array of field indexes to create.<br>- FieldsV2 The object of field indexes to create along with it's type.<br>It must contain at least one field index.<br>The following is an example of an index policy document that creates indexes with different types.<br>`"policyDocument": "{ \"Fields\": [ \"TransactionId\" ], \"FieldsV2\": {\"RequestId\": {\"type\": \"FIELD_INDEX\"}, \"APIName\": {\"type\": \"FACET\"}, \"StatusCode\": {\"type\": \"FACET\"}}}"`<br>You can use `FieldsV2` to specify the type for each field. Supported types are `FIELD_INDEX` and `FACET`. Field names within `Fields` and `FieldsV2` must be mutually exclusive.<br>Retention policy<br>A retention policy must include the following attributes in a JSON block:<br>retentionInDays<br>The number of days to retain log events. Valid values are 30, 60, 90, 120, 150, 180, 365, 400, 545, 731, 1096, 1827, 2192, 2557, 2922, 3288, and 3653. To retain log events indefinitely, specify the string `NEVER_EXPIRE`.<br>enforcementMode<br>Specifies which log groups the policy applies to. Valid values are `NEW_ONLY` and `RETROACTIVE`.<br>`RETROACTIVE` applies the policy to every log group that matches the selection criteria, including log groups that existed before you created the policy.<br>`NEW_ONLY` applies the policy only to log groups that are created after you create the policy. Log groups that already existed when you created the policy keep their own retention period.<br>The following is an example of a retention policy document.<br>`"policyDocument": "{\"retentionInDays\": 90, \"enforcementMode\": \"RETROACTIVE\"}"` |
| `policyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of policy that you're creating or updating. |
| `scope` | [Scope](shapes-2.md#scope) | no |  | Currently the only valid value for this parameter is `ALL`, which specifies that the data protection policy applies to all log groups in the account. If you omit this parameter, the default of `ALL` is used. |
| `selectionCriteria` | string | no |  | Use this parameter to apply the new policy to a subset of log groups in the account or a data source name and type combination.<br>Specifying `selectionCriteria` is valid only when you specify `SUBSCRIPTION_FILTER_POLICY`, `FIELD_INDEX_POLICY`, `TRANSFORMER_POLICY`, or `RETENTION_POLICY` for `policyType`.<br>- If `policyType` is `SUBSCRIPTION_FILTER_POLICY`, the only supported `selectionCriteria` filter is `LogGroupName NOT IN []`<br>- If `policyType` is `TRANSFORMER_POLICY`, the only supported `selectionCriteria` filter is `LogGroupNamePrefix`<br>- If `policyType` is `FIELD_INDEX_POLICY`, the supported `selectionCriteria` filters are:<br>- `LogGroupNamePrefix`<br>- `DataSourceName` AND `DataSourceType`<br>When you specify `selectionCriteria` for a field index policy you can use either `LogGroupNamePrefix` by itself or `DataSourceName` and `DataSourceType` together.<br>- If `policyType` is `RETENTION_POLICY`, the only supported `selectionCriteria` filter is `LogGroupNamePrefix`. If you omit `selectionCriteria`, the retention policy applies to all log groups in the account.<br>The `selectionCriteria` string can be up to 25KB in length. The length is determined by using its UTF-8 bytes.<br>Using the `selectionCriteria` parameter with `SUBSCRIPTION_FILTER_POLICY` is useful to help prevent infinite loops. For more information, see [Log recursion prevention](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions-recursion-prevention.html). |
| `dryRun` | boolean | no | model default `false` | Specifies whether to preview the impact of the policy without creating or updating it. If you specify `true`, CloudWatch Logs validates the request, does not save the policy, and returns the estimated impact in `dryRunResult` instead of `accountPolicy`. The default is `false`.<br>Specifying `dryRun` is valid only when you specify `RETENTION_POLICY` for `policyType`. Only one dry run can be in progress for an account at a time. |

Response (`PutAccountPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountPolicy` | [AccountPolicy](shapes-2.md#accountpolicy) |  | The account policy that you created. |
| `dryRunResult` | [DryRunResult](shapes-1.md#dryrunresult) |  | The estimated impact of the policy on log groups in the account. This field is returned only when the request specifies `dryRun` as `true`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `PutBearerTokenAuthentication`

- Enables or disables bearer token authentication for the specified log group. When enabled on a log group, bearer token authentication is enabled on operations until it is explicitly disabled.<br>For information about the parameters that are common to all actions, see [Common Parameters](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/CommonParameters.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutBearerTokenAuthentication`
- CLI: `aws logs put-bearer-token-authentication`
- boto3: `put_bearer_token_authentication` (client `logs`)
- IAM actions: `logs:PutBearerTokenAuthentication`

Request (`PutBearerTokenAuthenticationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group.<br>Type: String<br>Length Constraints: Minimum length of 1. Maximum length of 512.<br>Pattern: `[\.\-_/#A-Za-z0-9]+`<br>Required: Yes |
| `bearerTokenAuthenticationEnabled` | boolean | yes |  | Whether to enable bearer token authentication.<br>Type: Boolean<br>Required: Yes |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutDataProtectionPolicy`

- Creates a data protection policy for the specified log group. A data protection policy can help safeguard sensitive data that's ingested by the log group by auditing and masking the sensitive log data.<br>Important:<br>Sensitive data is detected and masked when it is ingested into the log group. When you set a data protection policy, log events ingested into the log group before that time are not masked.<br>By default, when a user views a log event that includes masked data, the sensitive data is replaced by asterisks. A user who has the `logs:Unmask` permission can use a [GetLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogEvents.html) or [FilterLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_FilterLogEvents.html) operation with the `unmask` parameter set to `true` to view the unmasked log events. Users with the `logs:Unmask` can also view unmasked data in the CloudWatch Logs console by running a CloudWatch Logs Insights query with the `unmask` query command.<br>For more information, including a list of types of data that can be audited and masked, see [Protect sensitive log data with masking](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html).<br>The `PutDataProtectionPolicy` operation applies to only the specified log group. You can also use [PutAccountPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutAccountPolicy.html) to create an account-level data protection policy that applies to all log groups in the account, including both existing log groups and log groups that are created level. If a log group has its own data protection policy and the account also has an account-level data protection policy, then the two policies are cumulative. Any sensitive term specified in either policy is masked.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutDataProtectionPolicy`
- CLI: `aws logs put-data-protection-policy`
- boto3: `put_data_protection_policy` (client `logs`)
- IAM actions: `logs:PutDataProtectionPolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `logs:Unmask`

Request (`PutDataProtectionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the log group name or log group ARN. |
| `policyDocument` | string | yes |  | Specify the data protection policy, in JSON.<br>This policy must include two JSON blocks:<br>- The first block must include both a `DataIdentifer` array and an `Operation` property with an `Audit` action. The `DataIdentifer` array lists the types of sensitive data that you want to mask. For more information about the available options, see [Types of data that you can mask](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data-types.html).<br>The `Operation` property with an `Audit` action is required to find the sensitive data terms. This `Audit` action must contain a `FindingsDestination` object. You can optionally use that `FindingsDestination` object to list one or more destinations to send audit findings to. If you specify destinations such as log groups, Firehose streams, and S3 buckets, they must already exist.<br>- The second block must include both a `DataIdentifer` array and an `Operation` property with an `Deidentify` action. The `DataIdentifer` array must exactly match the `DataIdentifer` array in the first block of the policy.<br>The `Operation` property with the `Deidentify` action is what actually masks the data, and it must contain the `"MaskConfig": {}` object. The `"MaskConfig": {}` object must be empty.<br>For an example data protection policy, see the Examples section on this page.<br>Important:<br>The contents of the two `DataIdentifer` arrays must match exactly.<br>In addition to the two JSON blocks, the `policyDocument` can also include `Name`, `Description`, and `Version` fields. The `Name` is used as a dimension when CloudWatch Logs reports audit findings metrics to CloudWatch.<br>The JSON specified in `policyDocument` can be up to 30,720 characters. |

Response (`PutDataProtectionPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logGroupIdentifier` | string | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The log group name or ARN that you specified in your request. |
| `policyDocument` | string |  | The data protection policy used for this log group. |
| `lastUpdatedTime` | long | range 0.. | The date and time that this policy was most recently updated. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutDeliveryDestination`

- Creates or updates a logical delivery destination. A delivery destination is an Amazon Web Services resource that represents an Amazon Web Services service that logs can be sent to. CloudWatch Logs, Amazon S3, and Firehose are supported as logs delivery destinations and X-Ray as the trace delivery destination.<br>To configure logs delivery between a supported Amazon Web Services service and a destination, you must do the following:<br>- Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see [PutDeliverySource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html).<br>- Use `PutDeliveryDestination` to create a delivery destination in the same account of the actual delivery destination. The delivery destination that you create is a logical object that represents the actual delivery destination.<br>- If you are delivering logs cross-account, you must use [PutDeliveryDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestinationPolicy.html) in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination.<br>- Use `CreateDelivery` to create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html).<br>You can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries. You can also create multiple deliveries to configure multiple delivery sources to send logs to the same delivery destination.<br>Only some Amazon Web Services services support being configured as a delivery source. These services are listed as Supported [V2 Permissions] in the table at [Enabling logging from Amazon Web Services services.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html)<br>If you use this operation to update an existing delivery destination, all the current delivery destination parameters are overwritten with the new parameter values that you specify.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutDeliveryDestination`
- CLI: `aws logs put-delivery-destination`
- boto3: `put_delivery_destination` (client `logs`)
- IAM actions: `logs:PutDeliveryDestination`, `logs:TagResource`

Request (`PutDeliveryDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..60; pattern `^[\w-]*$` | A name for this delivery destination. This name must be unique for all delivery destinations in your account. |
| `outputFormat` | [OutputFormat](shapes-1.md#outputformat) | no |  | The format for the logs that this delivery destination will receive. |
| `deliveryDestinationConfiguration` | [DeliveryDestinationConfiguration](shapes-1.md#deliverydestinationconfiguration) | no |  | A structure that contains the ARN of the Amazon Web Services resource that will receive the logs.<br>Note:<br>`deliveryDestinationConfiguration` is required for CloudWatch Logs, Amazon S3, Firehose log delivery destinations and not required for X-Ray trace delivery destinations. `deliveryDestinationType` is needed for X-Ray trace delivery destinations but not required for other logs delivery destinations. |
| `deliveryDestinationType` | [DeliveryDestinationType](shapes-1.md#deliverydestinationtype) | no |  | The type of delivery destination. This parameter specifies the target service where log data will be delivered. Valid values include:<br>- `S3` - Amazon S3 for long-term storage and analytics<br>- `CWL` - CloudWatch Logs for centralized log management<br>- `FH` - Amazon Kinesis Data Firehose for real-time data streaming<br>- `XRAY` - Amazon Web Services X-Ray for distributed tracing and application monitoring<br>The delivery destination type determines the format and configuration options available for log delivery. |
| `roleArn` | string | no |  | The ARN of an IAM role in your account that CloudWatch Logs assumes to deliver to this delivery destination. The trust policy of the role must allow CloudWatch Logs to assume it. This parameter is supported only for X-Ray trace delivery destinations. |
| `tags` | map<string, string> | no | length 1..50 | An optional list of key-value pairs to associate with the resource.<br>For more information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) |

Response (`PutDeliveryDestinationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deliveryDestination` | [DeliveryDestination](shapes-1.md#deliverydestination) |  | A structure containing information about the delivery destination that you just created or updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutDeliveryDestinationPolicy`

- Creates and assigns an IAM policy that grants permissions to CloudWatch Logs to deliver logs cross-account to a specified destination in this account. To configure the delivery of logs from an Amazon Web Services service in another account to a logs delivery destination in the current account, you must do the following:<br>- Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see [PutDeliverySource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html).<br>- Create a delivery destination, which is a logical object that represents the actual delivery destination. For more information, see [PutDeliveryDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestination.html).<br>- Use this operation in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination.<br>- Create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html).<br>Only some Amazon Web Services services support being configured as a delivery source. These services are listed as Supported [V2 Permissions] in the table at [Enabling logging from Amazon Web Services services.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html)<br>The contents of the policy must include two statements. One statement enables general logs delivery, and the other allows delivery to the chosen destination. See the examples for the needed policies.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutDeliveryDestinationPolicy`
- CLI: `aws logs put-delivery-destination-policy`
- boto3: `put_delivery_destination_policy` (client `logs`)
- IAM actions: `logs:PutDeliveryDestinationPolicy`

Request (`PutDeliveryDestinationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryDestinationName` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery destination to assign this policy to. |
| `deliveryDestinationPolicy` | string | yes | length 1..51200 | The contents of the policy. |

Response (`PutDeliveryDestinationPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policy` | [Policy](shapes-1.md#policy) |  | The contents of the policy that you just created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutDeliverySource`

- Creates or updates a logical delivery source. A delivery source represents an Amazon Web Services resource that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or X-Ray for sending traces.<br>To configure logs delivery between a delivery destination and an Amazon Web Services service that is supported as a delivery source, you must do the following:<br>- Use `PutDeliverySource` to create a delivery source, which is a logical object that represents the resource that is actually sending the logs.<br>- Use `PutDeliveryDestination` to create a delivery destination, which is a logical object that represents the actual delivery destination. For more information, see [PutDeliveryDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestination.html).<br>- If you are delivering logs cross-account, you must use [PutDeliveryDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestinationPolicy.html) in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination.<br>- Use `CreateDelivery` to create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html).<br>You can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries. You can also create multiple deliveries to configure multiple delivery sources to send logs to the same delivery destination.<br>Only some Amazon Web Services services support being configured as a delivery source. These services are listed as Supported [V2 Permissions] in the table at [Enabling logging from Amazon Web Services services.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html)<br>If you use this operation to update an existing delivery source, all the current delivery source parameters are overwritten with the new parameter values that you specify.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutDeliverySource`
- CLI: `aws logs put-delivery-source`
- boto3: `put_delivery_source` (client `logs`)
- IAM actions: `logs:PutDeliverySource`, `logs:TagResource`

Request (`PutDeliverySourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..60; pattern `^[\w-]*$` | A name for this delivery source. This name must be unique for all delivery sources in your account. |
| `resourceArn` | string | yes |  | The ARN of the Amazon Web Services resource that is generating and sending logs. For example, `arn:aws:workmail:us-east-1:123456789012:organization/m-1234EXAMPLEabcd1234abcd1234abcd1234`<br>For the `SECURITY_FINDING_LOGS` logType, use a wildcard ARN for the hub resource. For Amazon Web Services Security Hub CSPM, use `arn:aws:securityhub:us-east-1:111122223333:hub/*` and for Amazon Web Services Security Hub, use `arn:aws:securityhub:us-east-1:111122223333:hubv2/*`<br>For the `INSIGHTS_QUERY_LOGS` log type, use a wildcard log group ARN, such as `arn:aws:logs:us-east-1:111122223333:log-group:*`. Amazon Web Services does not support a specific log group ARN for this log type. |
| `logType` | string | yes | length 1..255; pattern `^[\w]*$` | Defines the type of log that the source is sending.<br>- For Amazon Web Services Amplify, the valid values are `ACCESS_LOGS` and `WAF_LOGS`.<br>- For Application Load Balancer, the valid values are `ALB_ACCESS_LOGS`, `ALB_CONNECTION_LOGS`, and `ALB_HEALTH_CHECK_LOGS`.<br>- For Amazon Bedrock AgentCore Gateway, the valid values are `APPLICATION_LOGS` and `TRACES`.<br>- For Amazon Bedrock AgentCore Identity, the valid values are `APPLICATION_LOGS` and `TRACES`.<br>- For Amazon Bedrock AgentCore Memory, the valid values are `APPLICATION_LOGS` and `TRACES`.<br>- For Amazon Bedrock AgentCore Payments, the valid values are `APPLICATION_LOGS` and `TRACES`.<br>- For Amazon Bedrock AgentCore Runtime, the valid values are `APPLICATION_LOGS`, `USAGE_LOGS`, and `TRACES`.<br>- For Amazon Bedrock AgentCore Tools, the valid values are `APPLICATION_LOGS`, `USAGE_LOGS`, and `TRACES`.<br>- For Amazon Bedrock Agents, the valid values are `APPLICATION_LOGS` and `EVENT_LOGS`.<br>- For Amazon Bedrock Knowledge Bases, the valid values are `APPLICATION_LOGS` and `TRACES`.<br>- For Claude Managed Agents for Amazon Bedrock, the valid value is `TRACES`.<br>- For CloudFront, the valid value is `ACCESS_LOGS`.<br>- For query execution logs from CloudWatch Logs Insights, the valid value is `INSIGHTS_QUERY_LOGS`.<br>- For Amazon CodeWhisperer, the valid value is `EVENT_LOGS`.<br>- For Config, the valid value is `AWS_CONFIG_CONFIGURATION_ITEM_LOGS`.<br>- For DevOps Agent, the valid value is `APPLICATION_LOGS`.<br>- For Amazon EKS Auto Mode, the valid values are `AUTO_MODE_BLOCK_STORAGE_LOGS`, `AUTO_MODE_COMPUTE_LOGS`, `AUTO_MODE_IPAM_LOGS`, and `AUTO_MODE_LOAD_BALANCING_LOGS`.<br>- For Amazon EKS Capability Logs, the valid values are `EKS_CAPABILITY_ACK_LOGS`, `EKS_CAPABILITY_ARGOCD_APPLICATION_LOGS`, `EKS_CAPABILITY_ARGOCD_APPLICATIONSET_LOGS`, `EKS_CAPABILITY_ARGOCD_COMMITSERVER_LOGS`, `EKS_CAPABILITY_ARGOCD_REPOSERVER_LOGS`, `EKS_CAPABILITY_ARGOCD_SERVER_LOGS`, and `EKS_CAPABILITY_KRO_LOGS`.<br>- For Amazon Web Services Elemental Inference, the valid value is `APPLICATION_LOGS`.<br>- For Elemental MediaPackage, the valid values are `EGRESS_ACCESS_LOGS` and `INGRESS_ACCESS_LOGS`.<br>- For Elemental MediaTailor, the valid values are `AD_DECISION_SERVER_LOGS`, `MANIFEST_SERVICE_LOGS`, and `TRANSCODE_LOGS`.<br>- For Amazon ECS, the valid value is `ACTION_LOGS`.<br>- For Entity Resolution, the valid value is `WORKFLOW_LOGS`.<br>- For Amazon EventBridge Event Bus (Custom), the valid values are `INFO_LOGS` and `ERROR_LOGS`.<br>- For Amazon GameLift Servers, the valid value is `QUEUE_PLACEMENT_LOGS`.<br>- For IAM Identity Center, the valid value is `ERROR_LOGS`.<br>- For Network Firewall Proxy, the valid values are `ALERT_LOGS`, `ALLOW_LOGS`, and `DENY_LOGS`.<br>- For Network Load Balancer, the valid value is `NLB_ACCESS_LOGS`.<br>- For PCS, the valid values are `PCS_SCHEDULER_LOGS`, `PCS_JOBCOMP_LOGS`, `PCS_SCHEDULER_AUDIT_LOGS`, and `PCS_SCALING_LOGS`.<br>- For Amazon Q, the valid values are `EVENT_LOGS` and `SYNC_JOB_LOGS`.<br>- For Amazon Q in Connect AI agents, the valid value is `EVENT_LOGS`.<br>- For Quick, the valid values are `AGENT_HOURS_LOGS`, `AGENT_METADATA_LOGS`, `APPS_LOGS`, `CHAT_LOGS`, `DLP_LOGS`, `FEEDBACK_LOGS`, `INDEX_USAGE_LOGS`, and `KB_FILE_SYNC_LOGS`.<br>- For Route 53 Global Resolver, the valid value is `GLOBAL_RESOLVER_LOGS`.<br>- For Amazon Web Services RTB Fabric, the valid value is `APPLICATION_LOGS`.<br>- For Amazon S3, the valid value is `S3_SERVER_ACCESS_LOGS`.<br>- For Amazon Web Services Security Hub, the valid value is `SECURITY_FINDING_LOGS`.<br>- For Amazon Web Services Security Hub CSPM, the valid value is `SECURITY_FINDING_LOGS`.<br>- For Amazon SES mail manager, the valid values are `APPLICATION_LOGS` and `TRAFFIC_POLICY_DEBUG_LOGS`.<br>- For Amazon Web Services Shield Advanced, the valid value is `FLOW_LOGS`.<br>- For Amazon VPC Route Server, the valid value is `EVENT_LOGS`.<br>- For Amazon WorkMail, the valid values are `ACCESS_CONTROL_LOGS`, `AUTHENTICATION_LOGS`, `WORKMAIL_AVAILABILITY_PROVIDER_LOGS`, `WORKMAIL_MAILBOX_ACCESS_LOGS`, and `WORKMAIL_PERSONAL_ACCESS_TOKEN_LOGS`.<br>- For Amazon WorkSpaces, the valid value is `AGENTIC_WS_USAGE_LOGS`. |
| `tags` | map<string, string> | no | length 1..50 | An optional list of key-value pairs to associate with the resource.<br>For more information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) |
| `deliverySourceConfiguration` | map<string, string> | no |  | A map of key-value pairs to configure the delivery source. Both keys and values must be between 1 and 255 characters in length. For example, `{"samplingRate": "50"}`. |

Response (`PutDeliverySourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deliverySource` | [DeliverySource](shapes-1.md#deliverysource) |  | A structure containing information about the delivery source that was just created or updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutDestination`

- Creates or updates a destination. This operation is used only to create destinations for cross-account subscriptions.<br>A destination encapsulates a physical resource (such as an Amazon Kinesis stream). With a destination, you can subscribe to a real-time stream of log events for a different account, ingested using [PutLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutLogEvents.html).<br>Through an access policy, a destination controls what is written to it. By default, `PutDestination` does not set any access policy with the destination, which means a cross-account user cannot call [PutSubscriptionFilter](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutSubscriptionFilter.html) against this destination. To enable this, the destination owner must call [PutDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDestinationPolicy.html) after `PutDestination`.<br>To perform a `PutDestination` operation, you must also have the `iam:PassRole` permission.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutDestination`
- CLI: `aws logs put-destination`
- boto3: `put_destination` (client `logs`)
- IAM actions: `logs:PutDestination`, `logs:TagResource`, `iam:PassRole`

Request (`PutDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationName` | string | yes | length 1..512; pattern `^[^:*]*$` | A name for the destination. |
| `targetArn` | string | yes | length 1.. | The ARN of an Amazon Kinesis stream to which to deliver matching log events. |
| `roleArn` | string | yes | length 1.. | The ARN of an IAM role that grants CloudWatch Logs permissions to call the Amazon Kinesis `PutRecord` operation on the destination stream. |
| `tags` | map<string, string> | no | length 1..50 | An optional list of key-value pairs to associate with the resource.<br>For more information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) |

Response (`PutDestinationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `destination` | [Destination](shapes-1.md#destination) |  | The destination. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutDestinationPolicy`

- Creates or updates an access policy associated with an existing destination. An access policy is an [IAM policy document](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies_overview.html) that is used to authorize claims to register a subscription filter against a given destination.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutDestinationPolicy`
- CLI: `aws logs put-destination-policy`
- boto3: `put_destination_policy` (client `logs`)
- IAM actions: `logs:PutDestinationPolicy`

Request (`PutDestinationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationName` | string | yes | length 1..512; pattern `^[^:*]*$` | A name for an existing destination. |
| `accessPolicy` | string | yes | length 1.. | An IAM policy document that authorizes cross-account users to deliver their log events to the associated destination. This can be up to 5120 bytes. |
| `forceUpdate` | boolean | no |  | Specify true if you are updating an existing destination policy to grant permission to an organization ID instead of granting permission to individual Amazon Web Services accounts. Before you update a destination policy this way, you must first update the subscription filters in the accounts that send logs to this destination. If you do not, the subscription filters might stop working. By specifying `true` for `forceUpdate`, you are affirming that you have already updated the subscription filters. For more information, see [Updating an existing cross-account subscription](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Cross-Account-Log_Subscription-Update.html)<br>If you omit this parameter, the default of `false` is used. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutIndexPolicy`

- Creates or updates a field index policy for the specified log group. Only log groups in the Standard log class support field index policies. For more information about log classes, see [Log classes](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html).<br>You can use field index policies to create field indexes on fields found in log events in the log group. Creating field indexes speeds up and lowers the costs for CloudWatch Logs Insights queries that reference those field indexes, because these queries attempt to skip the processing of log events that are known to not match the indexed field. Good fields to index are fields that you often need to query for and fields or values that match only a small fraction of the total log events. Common examples of indexes include request ID, session ID, userID, and instance IDs. For more information, see [Create field indexes to improve query performance and reduce costs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing.html).<br>You can configure indexed fields as facets to enable interactive exploration and filtering of your logs in the CloudWatch Logs Insights console. Facets allow you to view value distributions and counts for indexed fields without running queries. When you create a field index, you can optionally set it as a facet to enable this interactive analysis capability. For more information, see [Use facets to group and explore logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Facets.html).<br>To find the fields that are in your log group events, use the [GetLogGroupFields](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogGroupFields.html) operation.<br>For example, suppose you have created a field index for `requestId`. Then, any CloudWatch Logs Insights query on that log group that includes `requestId = value` or `requestId IN [value, value, ...]` will process fewer log events to reduce costs, and have improved performance.<br>CloudWatch Logs provides default field indexes for all log groups in the Standard log class. Default field indexes are automatically available for the following fields:<br>- `@logStream`<br>- `@aws.region`<br>- `@aws.account`<br>- `@source.log`<br>- `traceId`<br>Default field indexes are in addition to any custom field indexes you define within your policy. Default field indexes are not counted towards your field index quota.<br>Each index policy has the following quotas and restrictions:<br>- As many as 20 fields can be included in the policy.<br>- Each field name can include as many as 100 characters.<br>Matches of log events to the names of indexed fields are case-sensitive. For example, a field index of `RequestId` won't match a log event containing `requestId`.<br>Log group-level field index policies created with `PutIndexPolicy` override account-level field index policies created with [PutAccountPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutAccountPolicy.html) that apply to log groups. If you use `PutIndexPolicy` to create a field index policy for a log group, that log group uses only that policy for log group-level indexing, including any facet configurations. The log group ignores any account-wide field index policy that applies to log groups, but data source-based account policies may still apply.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutIndexPolicy`
- CLI: `aws logs put-index-policy`
- boto3: `put_index_policy` (client `logs`)
- IAM actions: `logs:PutIndexPolicy`

Request (`PutIndexPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the log group name or log group ARN to apply this field index policy to. If you specify an ARN, use the format arn:aws:logs:region:account-id:log-group:log_group_name Don't include an \* at the end. |
| `policyDocument` | string | yes | length 1..51200 | The index policy document, in JSON format. The following is an example of an index policy document that creates indexes with different types.<br>`"policyDocument": "{"Fields": [ "TransactionId" ], "FieldsV2": {"RequestId": {"type": "FIELD_INDEX"}, "APIName": {"type": "FACET"}, "StatusCode": {"type": "FACET"}}}"`<br>You can use `FieldsV2` to specify the type for each field. Supported types are `FIELD_INDEX` and `FACET`. Field names within `Fields` and `FieldsV2` must be mutually exclusive.<br>The policy document must include at least one field index. For more information about the fields that can be included and other restrictions, see [Field index syntax and quotas](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing-Syntax.html). |

Response (`PutIndexPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `indexPolicy` | [IndexPolicy](shapes-1.md#indexpolicy) |  | The index policy that you just created or updated. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutIntegration`

- Creates an integration between CloudWatch Logs and another service in this account. Currently, only integrations with OpenSearch Service are supported, and currently you can have only one integration in your account.<br>Integrating with OpenSearch Service makes it possible for you to create curated vended logs dashboards, powered by OpenSearch Service analytics. For more information, see [Vended log dashboards powered by Amazon OpenSearch Service](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-OpenSearch-Dashboards.html).<br>You can use this operation only to create a new integration. You can't modify an existing integration.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutIntegration`
- CLI: `aws logs put-integration`
- boto3: `put_integration` (client `logs`)
- IAM actions: `logs:PutIntegration`, `iam:PassRole`

Request (`PutIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationName` | string | yes | length 1..50; pattern `^[\.\-_/#A-Za-z0-9]+$` | A name for the integration. |
| `resourceConfig` | [ResourceConfig](shapes-2.md#resourceconfig) | yes |  | A structure that contains configuration information for the integration that you are creating. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | yes |  | The type of integration. Currently, the only supported type is `OPENSEARCH`. |

Response (`PutIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `integrationName` | string | length 1..50; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the integration that you just created. |
| `integrationStatus` | [IntegrationStatus](shapes-1.md#integrationstatus) |  | The status of the integration that you just created.<br>After you create an integration, it takes a few minutes to complete. During this time, you'll see the status as `PROVISIONING`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutLogEvents`

- Uploads a batch of log events to the specified log stream.<br>Important:<br>The sequence token is now ignored in `PutLogEvents` actions. `PutLogEvents` actions are always accepted and never return `InvalidSequenceTokenException` or `DataAlreadyAcceptedException` even if the sequence token is not valid. You can use parallel `PutLogEvents` actions on the same log stream.<br>The batch of events must satisfy the following constraints:<br>- The maximum batch size is 1,048,576 bytes. This size is calculated as the sum of all event messages in UTF-8, plus 26 bytes for each log event.<br>- Events more than 2 hours in the future are rejected while processing remaining valid events.<br>- Events older than 14 days or preceding the log group's retention period are rejected while processing remaining valid events.<br>- The log events in the batch must be in chronological order by their timestamp. The timestamp is the time that the event occurred, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. (In Amazon Web Services Tools for PowerShell and the Amazon Web Services SDK for .NET, the timestamp is specified in .NET format: `yyyy-mm-ddThh:mm:ss`. For example, `2017-09-15T13:45:30`.)<br>- A batch of log events in a single request must be in a chronological order. Otherwise, the operation fails.<br>- Each log event can be no larger than 1 MB.<br>- The maximum number of log events in a batch is 10,000.<br>- For valid events (within 14 days in the past to 2 hours in future), the time span in a single batch cannot exceed 24 hours. Otherwise, the operation fails.<br>Important:<br>The quota of five requests per second per log stream has been removed. Instead, `PutLogEvents` actions are throttled based on a per-second per-account quota. You can request an increase to the per-second throttling quota by using the Service Quotas service.<br>If a call to `PutLogEvents` returns "UnrecognizedClientException" the most likely cause is a non-valid Amazon Web Services access key ID or secret key.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutLogEvents`
- CLI: `aws logs put-log-events`
- boto3: `put_log_events` (client `logs`)
- IAM actions: `logs:PutLogEvents`

Request (`PutLogEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `logStreamName` | string | yes | length 1..512; pattern `^[^:*]*$` | The name of the log stream. |
| `logEvents` | list<[InputLogEvent](shapes-1.md#inputlogevent)> | yes | length 1..10000 | The log events. |
| `sequenceToken` | string | no | length 1.. | The sequence token obtained from the response of the previous `PutLogEvents` call.<br>Important:<br>The `sequenceToken` parameter is now ignored in `PutLogEvents` actions. `PutLogEvents` actions are now accepted and never return `InvalidSequenceTokenException` or `DataAlreadyAcceptedException` even if the sequence token is not valid. |
| `entity` | [Entity](shapes-1.md#entity) | no |  | The entity associated with the log events. |

Response (`PutLogEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextSequenceToken` | string | length 1.. | The next sequence token.<br>Important:<br>This field has been deprecated.<br>The sequence token is now ignored in `PutLogEvents` actions. `PutLogEvents` actions are always accepted even if the sequence token is not valid. You can use parallel `PutLogEvents` actions on the same log stream and you do not need to wait for the response of a previous `PutLogEvents` action to obtain the `nextSequenceToken` value. |
| `rejectedLogEventsInfo` | [RejectedLogEventsInfo](shapes-1.md#rejectedlogeventsinfo) |  | The rejected events. |
| `rejectedEntityInfo` | [RejectedEntityInfo](shapes-1.md#rejectedentityinfo) |  | Information about why the entity is rejected when calling `PutLogEvents`. Only returned when the entity is rejected.<br>Note:<br>When the entity is rejected, the events may still be accepted. |

Errors: [`DataAlreadyAcceptedException`](shapes-1.md#dataalreadyacceptedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSequenceTokenException`](shapes-1.md#invalidsequencetokenexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`UnrecognizedClientException`](shapes-2.md#unrecognizedclientexception)

### `PutLogGroupDeletionProtection`

- Enables or disables deletion protection for the specified log group. When enabled on a log group, deletion protection blocks all deletion operations until it is explicitly disabled.<br>For information about the parameters that are common to all actions, see [Common Parameters](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/CommonParameters.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutLogGroupDeletionProtection`
- CLI: `aws logs put-log-group-deletion-protection`
- boto3: `put_log_group_deletion_protection` (client `logs`)
- IAM actions: `logs:PutLogGroupDeletionProtection`

Request (`PutLogGroupDeletionProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group.<br>Type: String<br>Length Constraints: Minimum length of 1. Maximum length of 512.<br>Pattern: `[\.\-_/#A-Za-z0-9]+`<br>Required: Yes |
| `deletionProtectionEnabled` | boolean | yes |  | Whether to enable deletion protection.<br>Type: Boolean<br>Required: Yes |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutMetricFilter`

- Creates or updates a metric filter and associates it with the specified log group. With metric filters, you can configure rules to extract metric data from log events ingested through [PutLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutLogEvents.html).<br>The maximum number of metric filters that can be associated with a log group is 100.<br>Using regular expressions in filter patterns is supported. For these filters, there is a quota of two regular expression patterns within a single filter pattern. There is also a quota of five regular expression patterns per log group. For more information about using regular expressions in filter patterns, see [Filter pattern syntax for metric filters, subscription filters, filter log events, and Live Tail](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html).<br>When you create a metric filter, you can also optionally assign a unit and dimensions to the metric that is created.<br>Important:<br>Metrics extracted from log events are charged as custom metrics. To prevent unexpected high charges, do not specify high-cardinality fields such as `IPAddress` or `requestID` as dimensions. Each different value found for a dimension is treated as a separate metric and accrues charges as a separate custom metric.<br>CloudWatch Logs might disable a metric filter if it generates 1,000 different name/value pairs for your specified dimensions within one hour.<br>You can also set up a billing alarm to alert you if your charges are higher than expected. For more information, see [Creating a Billing Alarm to Monitor Your Estimated Amazon Web Services Charges](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/monitor_estimated_charges_with_cloudwatch.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutMetricFilter`
- CLI: `aws logs put-metric-filter`
- boto3: `put_metric_filter` (client `logs`)
- IAM actions: `logs:PutMetricFilter`

Request (`PutMetricFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `filterName` | string | yes | length 1..512; pattern `^[^:*]*$` | A name for the metric filter. |
| `filterPattern` | string | yes | length 0..1024 | A filter pattern for extracting metric data out of ingested log events. |
| `metricTransformations` | list<[MetricTransformation](shapes-2.md#metrictransformation)> | yes | length 1..1 | A collection of information that defines how metric data gets emitted. |
| `applyOnTransformedLogs` | boolean | no | model default `false` | This parameter is valid only for log groups that have an active log transformer. For more information about log transformers, see [PutTransformer](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutTransformer.html).<br>If the log group uses either a log-group level or account-level transformer, and you specify `true`, the metric filter will be applied on the transformed version of the log events instead of the original ingested log events. |
| `fieldSelectionCriteria` | string | no | length 0..2000 | A filter expression that specifies which log events should be processed by this metric filter based on system fields such as source account and source region. Uses selection criteria syntax with operators like `=`, `!=`, `AND`, `OR`, `IN`, `NOT IN`. Example: `@aws.region = "us-east-1"` or `@aws.account IN ["123456789012", "987654321098"]`. Maximum length: 2000 characters. |
| `emitSystemFieldDimensions` | list<string> | no |  | A list of system fields to emit as additional dimensions in the generated metrics. Valid values are `@aws.account` and `@aws.region`. These dimensions help identify the source of centralized log data and count toward the total dimension limit for metric filters. |

Response: none

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutQueryDefinition`

- Creates or updates a query definition for CloudWatch Logs Insights. For more information, see [Analyzing Log Data with CloudWatch Logs Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html).<br>To update a query definition, specify its `queryDefinitionId` in your request. The values of `name`, `queryString`, and `logGroupNames` are changed to the values that you specify in your update operation. No current values are retained from the current query definition. For example, imagine updating a current query definition that includes log groups. If you don't specify the `logGroupNames` parameter in your update operation, the query definition changes to contain no log groups.<br>You must have the `logs:PutQueryDefinition` permission to be able to perform this operation.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutQueryDefinition`
- CLI: `aws logs put-query-definition`
- boto3: `put_query_definition` (client `logs`)
- IAM actions: `logs:PutQueryDefinition`

Request (`PutQueryDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | no |  | Specify the query language to use for this query. The options are Logs Insights QL, OpenSearch PPL, and OpenSearch SQL. For more information about the query languages that CloudWatch Logs supports, see [Supported query languages](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData_Languages.html). |
| `name` | string | yes | length 1..255 | A name for the query definition. If you are saving numerous query definitions, we recommend that you name them. This way, you can find the ones you want by using the first part of the name as a filter in the `queryDefinitionNamePrefix` parameter of [DescribeQueryDefinitions](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeQueryDefinitions.html). |
| `queryDefinitionId` | string | no | length 1..256 | If you are updating a query definition, use this parameter to specify the ID of the query definition that you want to update. You can use [DescribeQueryDefinitions](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeQueryDefinitions.html) to retrieve the IDs of your saved query definitions.<br>If you are creating a query definition, do not specify this parameter. CloudWatch generates a unique ID for the new query definition and include it in the response to this operation. |
| `logGroupNames` | list<string> | no |  | Use this parameter to include specific log groups as part of your query definition. If your query uses the OpenSearch Service query language, you specify the log group names inside the `querystring` instead of here.<br>If you are updating an existing query definition for the Logs Insights QL or OpenSearch Service PPL and you omit this parameter, then the updated definition will contain no log groups. |
| `queryString` | string | yes | length 1..10000 | The query string to use for this definition. For more information, see [CloudWatch Logs Insights Query Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html). |
| `clientToken` | string | no | length 36..128; pattern `^\S{36,128}$` | Used as an idempotency token, to avoid returning an exception if the service receives the same request twice because of a network error. |
| `parameters` | list<[QueryParameter](shapes-1.md#queryparameter)> | no | length 0..20 | Use this parameter to include specific query parameters as part of your query definition. Query parameters are supported only for Logs Insights QL queries. Query parameters allow you to use placeholder variables in your query string that are substituted with values at execution time. Use the `{{parameterName}}` syntax in your query string to reference a parameter. |

Response (`PutQueryDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queryDefinitionId` | string | length 1..256 | The ID of the query definition. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutResourcePolicy`

- Creates or updates a resource policy allowing other Amazon Web Services services to put log events to this account, such as Amazon Route 53. This API has the following restrictions:<br>- Supported actions - Policy only supports `logs:PutLogEvents` and `logs:CreateLogStream` actions<br>- Supported principals - Policy only applies when operations are invoked by Amazon Web Services service principals (not IAM users, roles, or cross-account principals)<br>- Policy limits - An account can have a maximum of 10 policies without resourceARN and one per LogGroup resourceARN<br>Important:<br>Resource policies with actions invoked by non-Amazon Web Services service principals (such as IAM users, roles, or other Amazon Web Services accounts) will not be enforced. For access control involving these principals, use the IAM policies.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutResourcePolicy`
- CLI: `aws logs put-resource-policy`
- boto3: `put_resource_policy` (client `logs`)
- IAM actions: `logs:PutResourcePolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `logs:PutLogEvents`, `logs:CreateLogStream`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no |  | Name of the new policy. This parameter is required. |
| `policyDocument` | string | no | length 1..51200 | Details of the new policy, including the identity of the principal that is enabled to put logs to this account. This is formatted as a JSON string. This parameter is required.<br>The following example creates a resource policy enabling the Route 53 service to put DNS query logs in to the specified log group. Replace `"logArn"` with the ARN of your CloudWatch Logs resource, such as a log group or log stream.<br>CloudWatch Logs also supports [aws:SourceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcearn) and [aws:SourceAccount](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourceaccount) condition context keys.<br>In the example resource policy, you would replace the value of `SourceArn` with the resource making the call from Route 53 to CloudWatch Logs. You would also replace the value of `SourceAccount` with the Amazon Web Services account ID making that call.<br>`{ "Version": "2012-10-17", "Statement": [ { "Sid": "Route53LogsToCloudWatchLogs", "Effect": "Allow", "Principal": { "Service": [ "route53.amazonaws.com" ] }, "Action": "logs:PutLogEvents", "Resource": "logArn", "Condition": { "ArnLike": { "aws:SourceArn": "myRoute53ResourceArn" }, "StringEquals": { "aws:SourceAccount": "myAwsAccountId" } } } ] }` |
| `resourceArn` | string | no |  | The ARN of the CloudWatch Logs resource to which the resource policy needs to be added or attached. Currently only supports LogGroup ARN. |
| `expectedRevisionId` | string | no | length 1.. | The expected revision ID of the resource policy. Required when `resourceArn` is provided to prevent concurrent modifications. Use `null` when creating a resource policy for the first time. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourcePolicy` | [ResourcePolicy](shapes-2.md#resourcepolicy) |  | The new policy. |
| `revisionId` | string | length 1.. | The revision ID of the created or updated resource policy. Only returned for resource-scoped policies. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutRetentionPolicy`

- Sets the retention of the specified log group. With a retention policy, you can configure the number of days for which to retain log events in the specified log group.<br>Account-level retention policies created with [PutAccountPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutAccountPolicy.html) override the retention that you set with `PutRetentionPolicy`. If an account-level retention policy applies to the log group, this operation succeeds and CloudWatch Logs saves the retention period that you specify, but the retention period from the account-level policy continues to determine when log events in the log group expire. `DescribeLogGroups` returns the retention period from the policy in `retentionInDays` and the name of the policy in `retentionPolicyName`. The retention period that you set with this operation takes effect if the account-level policy no longer applies to the log group.<br>Note:<br>CloudWatch Logs doesn't immediately delete log events when they reach their retention setting. It typically takes up to 72 hours after that before log events are deleted, but in rare situations might take longer.<br>To illustrate, imagine that you change a log group to have a longer retention setting when it contains log events that are past the expiration date, but haven't been deleted. Those log events will take up to 72 hours to be deleted after the new retention date is reached. To make sure that log data is deleted permanently, keep a log group at its lower retention setting until 72 hours after the previous retention period ends. Alternatively, wait to change the retention setting until you confirm that the earlier log events are deleted.<br>When log events reach their retention setting they are marked for deletion. After they are marked for deletion, they do not add to your archival storage costs anymore, even if they are not actually deleted until later. These log events marked for deletion are also not included when you use an API to retrieve the `storedBytes` value to see how many bytes a log group is storing.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutRetentionPolicy`
- CLI: `aws logs put-retention-policy`
- boto3: `put_retention_policy` (client `logs`)
- IAM actions: `logs:PutRetentionPolicy`

Request (`PutRetentionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `retentionInDays` | integer | yes |  |  |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutStorageTierPolicy`

- Sets the storage tier policy for the account. When you set the storage tier to `INTELLIGENT_TIERING`, the service automatically moves log data to the most cost-effective storage tier based on access frequency.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutStorageTierPolicy`
- CLI: `aws logs put-storage-tier-policy`
- boto3: `put_storage_tier_policy` (client `logs`)
- IAM actions: `logs:PutStorageTierPolicy`

Request (`PutStorageTierPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageTier` | [StorageTier](shapes-2.md#storagetier) | yes |  | The storage tier to set for the account. Use `INTELLIGENT_TIERING` to automatically optimize storage costs by moving log data to the appropriate tier based on access frequency. |

Response (`PutStorageTierPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `storageTier` | [StorageTier](shapes-2.md#storagetier) |  | The storage tier for the account. |
| `lastUpdatedTime` | long | range 0.. | The time when the storage tier policy was last updated, expressed as the number of milliseconds after `January 1, 1970 00:00:00 UTC`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `PutSubscriptionFilter`

- Creates or updates a subscription filter and associates it with the specified log group. With subscription filters, you can subscribe to a real-time stream of log events ingested through [PutLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutLogEvents.html) and have them delivered to a specific destination. CloudWatch Logs Base64 encodes log events and compresses them with the GZIP format before it sends them to an Amazon Web Services destination. For an OpenTelemetry Protocol (OTLP) endpoint, CloudWatch Logs sends OTLP protobuf payloads compressed with the GZIP format.<br>The following destinations are supported for subscription filters:<br>- An Amazon Kinesis data stream belonging to the same account as the subscription filter, for same-account delivery.<br>- A logical destination created with [PutDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDestination.html) that belongs to a different account, for cross-account delivery. We currently support Kinesis Data Streams and Firehose as logical destinations.<br>- An Amazon Kinesis Data Firehose delivery stream that belongs to the same account as the subscription filter, for same-account delivery.<br>- An Lambda function that belongs to the same account as the subscription filter, for same-account delivery.<br>- An HTTPS endpoint that accepts OpenTelemetry Protocol (OTLP) data, such as a third-party observability platform. Specify it with `otlpDestination` instead of `destinationArn`.<br>Each log group can have up to five subscription filters associated with it. If you are updating an existing filter, you must specify the correct name in `filterName`.<br>Using regular expressions in filter patterns is supported. For these filters, there is a quota of two regular expression patterns within a single filter pattern. There is also a quota of five regular expression patterns per log group. For more information about using regular expressions in filter patterns, see [Filter pattern syntax for metric filters, subscription filters, filter log events, and Live Tail](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html).<br>To perform a `PutSubscriptionFilter` operation for any destination except a Lambda function or an OTLP endpoint, you must also have the `iam:PassRole` permission. For an OTLP endpoint, you don't need `iam:PassRole`. Instead, you must also have permission to read the secret referenced in `otlpDestination`: `secretsmanager:GetSecretValue` on the secret and `kms:Decrypt` on its key. If you can't read the secret, the request fails with `AccessDeniedException`.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutSubscriptionFilter`
- CLI: `aws logs put-subscription-filter`
- boto3: `put_subscription_filter` (client `logs`)
- IAM actions: `logs:PutSubscriptionFilter`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `secretsmanager:GetSecretValue`, `kms:Decrypt`

Request (`PutSubscriptionFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `filterName` | string | yes | length 1..512; pattern `^[^:*]*$` | A name for the subscription filter. If you are updating an existing filter, you must specify the correct name in `filterName`. To find the name of the filter currently associated with a log group, use [DescribeSubscriptionFilters](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeSubscriptionFilters.html). |
| `filterPattern` | string | yes | length 0..1024 | A filter pattern for subscribing to a filtered stream of log events. |
| `destinationArn` | string | no | length 1.. | The ARN of the destination to deliver matching log events to. You must specify exactly one of `destinationArn` and `otlpDestination`. The supported destinations for `destinationArn` are:<br>- An Amazon Kinesis stream belonging to the same account as the subscription filter, for same-account delivery.<br>- A logical destination (specified using an ARN) belonging to a different account, for cross-account delivery.<br>If you're setting up a cross-account subscription, the destination must have an IAM policy associated with it. The IAM policy must allow the sender to send logs to the destination. For more information, see [PutDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDestinationPolicy.html).<br>- A Kinesis Data Firehose delivery stream belonging to the same account as the subscription filter, for same-account delivery.<br>- A Lambda function belonging to the same account as the subscription filter, for same-account delivery. |
| `roleArn` | string | no | length 1.. | The ARN of an IAM role that grants CloudWatch Logs permissions to deliver ingested log events to the destination stream. You don't need to provide the ARN when you are working with a logical destination for cross-account delivery. Don't specify `roleArn` with `otlpDestination`. |
| `distribution` | [Distribution](shapes-1.md#distribution) | no |  | The method used to distribute log data to the destination. By default, log data is grouped by log stream, but the grouping can be set to random for a more even distribution. This property is only applicable when the destination is an Amazon Kinesis data stream. It is ignored with `otlpDestination`. |
| `applyOnTransformedLogs` | boolean | no | model default `false` | This parameter is valid only for log groups that have an active log transformer. For more information about log transformers, see [PutTransformer](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutTransformer.html).<br>If the log group uses either a log-group level or account-level transformer, and you specify `true`, the subscription filter will be applied on the transformed version of the log events instead of the original ingested log events. |
| `fieldSelectionCriteria` | string | no | length 0..2000 | A filter expression that specifies which log events should be processed by this subscription filter based on system fields such as source account and source region. Uses selection criteria syntax with operators like `=`, `!=`, `AND`, `OR`, `IN`, `NOT IN`. Example: `@aws.region NOT IN ["cn-north-1"]` or `@aws.account = "123456789012" AND @aws.region = "us-east-1"`. Maximum length: 2000 characters.<br>With `otlpDestination`, you can also select on `@data_format`. For example, `@data_format = "AWS-OTEL-TRACE-V1"` delivers only spans, and `@data_format != "AWS-OTEL-TRACE-V1"` delivers only log events. You can't use `@data_format` with `destinationArn`. |
| `emitSystemFields` | list<string> | no |  | A list of system fields to include in the log events sent to the subscription destination. Valid values are `@aws.account`, `@aws.region`, and `@source.log`. These fields provide source information for centralized log data in the forwarded payload. Don't specify `emitSystemFields` with `otlpDestination`. |
| `otlpDestination` | [OtlpDestinationConfiguration](shapes-2.md#otlpdestinationconfiguration) | no |  | The configuration for delivering matching log events to an HTTPS endpoint that accepts OpenTelemetry Protocol (OTLP) data, such as a third-party observability platform. You must specify exactly one of `destinationArn` and `otlpDestination`.<br>When you specify `otlpDestination`, don't specify `roleArn` or `emitSystemFields`. The request fails if you do. `distribution` doesn't apply.<br>Each time you create or update the subscription filter, CloudWatch Logs validates the configuration. It checks that both you and CloudWatch Logs can read the secret referenced in `authentication`. It then sends a small test record to the URL of each signal that the filter delivers. Each URL must respond with a 2xx status. The request succeeds only if all of these checks succeed. The test record might appear in your observability platform. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `PutSyslogConfiguration`

- Creates or updates a syslog configuration for a log group. This enables ingestion of syslog data through the specified VPC endpoint into the log group.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutSyslogConfiguration`
- CLI: `aws logs put-syslog-configuration`
- boto3: `put_syslog_configuration` (client `logs`)
- IAM actions: `logs:PutSyslogConfiguration`

Request (`PutSyslogConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group to associate with the syslog configuration. |
| `vpcEndpointId` | string | no | pattern `^vpce-[0-9a-f]{1,64}$` | The ID of the VPC endpoint to use for syslog ingestion. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `PutTransformer`

- Creates or updates a log transformer for a single log group. You use log transformers to transform log events into a different format, making them easier for you to process and analyze. You can also transform logs from different sources into standardized formats that contains relevant, source-specific information.<br>After you have created a transformer, CloudWatch Logs performs the transformations at the time of log ingestion. You can then refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights or creating metric filters or subscription filers.<br>You can also use a transformer to copy metadata from metadata keys into the log events themselves. This metadata can include log group name, log stream name, account ID and Region.<br>A transformer for a log group is a series of processors, where each processor applies one type of transformation to the log events ingested into this log group. The processors work one after another, in the order that you list them, like a pipeline. For more information about the available processors to use in a transformer, see [Processors that you can use](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html).<br>Having log events in standardized format enables visibility across your applications for your log analysis, reporting, and alarming needs. CloudWatch Logs provides transformation for common log types with out-of-the-box transformation templates for major Amazon Web Services log sources such as VPC flow logs, Lambda, and Amazon RDS. You can use pre-built transformation templates or create custom transformation policies.<br>You can create transformers only for the log groups in the Standard log class.<br>You can also set up a transformer at the account level. For more information, see [PutAccountPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutAccountPolicy.html). If there is both a log-group level transformer created with `PutTransformer` and an account-level transformer that could apply to the same log group, the log group uses only the log-group level transformer. It ignores the account-level transformer.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.PutTransformer`
- CLI: `aws logs put-transformer`
- boto3: `put_transformer` (client `logs`)
- IAM actions: `logs:PutTransformer`

Request (`PutTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the name or ARN of the log group to create the transformer for. |
| `transformerConfig` | list<[Processor](shapes-2.md#processor)> | yes | length 1..20 | This structure contains the configuration of this log transformer. A log transformer is an array of processors, where each processor applies one type of transformation to the log events that are ingested. |

Response: none

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `StartLiveTail`

- Starts a Live Tail streaming session for one or more log groups. A Live Tail session returns a stream of log events that have been recently ingested in the log groups. For more information, see [Use Live Tail to view logs in near real time](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs_LiveTail.html).<br>The response to this operation is a response stream, over which the server sends live log events and the client receives them.<br>The following objects are sent over the stream:<br>- A single [LiveTailSessionStart](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_LiveTailSessionStart.html) object is sent at the start of the session.<br>- Every second, a [LiveTailSessionUpdate](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_LiveTailSessionUpdate.html) object is sent. Each of these objects contains an array of the actual log events.<br>If no new log events were ingested in the past second, the `LiveTailSessionUpdate` object will contain an empty array.<br>The array of log events contained in a `LiveTailSessionUpdate` can include as many as 500 log events. If the number of log events matching the request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each `LiveTailSessionUpdate` object.<br>If your client consumes the log events slower than the server produces them, CloudWatch Logs buffers up to 10 `LiveTailSessionUpdate` events or 5000 log events, after which it starts dropping the oldest events.<br>- A [SessionStreamingException](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartLiveTailResponseStream.html#CWL-Type-StartLiveTailResponseStream-SessionStreamingException) object is returned if an unknown error occurs on the server side.<br>- A [SessionTimeoutException](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartLiveTailResponseStream.html#CWL-Type-StartLiveTailResponseStream-SessionTimeoutException) object is returned when the session times out, after it has been kept open for three hours.<br>Note:<br>The `StartLiveTail` API routes requests using SDK host prefix injection. SDK versions released before April 1, 2026 route to `streaming-logs.Region.amazonaws.com`, which does not support VPC endpoints. SDK versions released on or after April 1, 2026 route to `stream-logs.Region.amazonaws.com`, which supports VPC endpoints. To set up a VPC endpoint for this API, see [Creating a VPC endpoint for CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/cloudwatch-logs-and-interface-VPC.html#create-VPC-endpoint-for-CloudWatchLogs).<br>Important:<br>You can end a session before it times out by closing the session stream or by closing the client that is receiving the stream. The session also ends if the established connection between the client and the server breaks.<br>For examples of using an SDK to start a Live Tail session, see [Start a Live Tail session using an Amazon Web Services SDK](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/example_cloudwatch-logs_StartLiveTail_section.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.StartLiveTail`
- CLI: `aws logs start-live-tail`
- boto3: `start_live_tail` (client `logs`)
- IAM actions: `logs:StartLiveTail`

Request (`StartLiveTailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifiers` | list<string> | yes | length 1..10 | An array where each item in the array is a log group to include in the Live Tail session.<br>Specify each log group by its ARN.<br>If you specify an ARN, the ARN can't end with an asterisk (\*).<br>Note:<br>You can include up to 10 log groups. |
| `logStreamNames` | list<string> | no | length 1..100 | If you specify this parameter, then only log events in the log streams that you specify here are included in the Live Tail session.<br>If you specify this field, you can't also specify the `logStreamNamePrefixes` field.<br>Note:<br>You can specify this parameter only if you specify only one log group in `logGroupIdentifiers`. |
| `logStreamNamePrefixes` | list<string> | no | length 1..100 | If you specify this parameter, then only log events in the log streams that have names that start with the prefixes that you specify here are included in the Live Tail session.<br>If you specify this field, you can't also specify the `logStreamNames` field.<br>Note:<br>You can specify this parameter only if you specify only one log group in `logGroupIdentifiers`. |
| `logEventFilterPattern` | string | no | length 0..1024 | An optional pattern to use to filter the results to include only log events that match the pattern. For example, a filter pattern of `error 404` causes only log events that include both `error` and `404` to be included in the Live Tail stream.<br>Regular expression filter patterns are supported.<br>For more information about filter pattern syntax, see [Filter and Pattern Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html). |

Response (`StartLiveTailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `responseStream` | [StartLiveTailResponseStream](shapes-2.md#startlivetailresponsestream) |  | An object that includes the stream returned by your request. It can include both log events and exceptions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `StartQuery`

- Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log groups or data sources and time range to query and the query string to use. You can query up to 10 data sources in a single query.<br>For more information, see [CloudWatch Logs Insights Query Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html).<br>After you run a query using `StartQuery`, the query results are stored by CloudWatch Logs. You can use [GetQueryResults](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetQueryResults.html) to retrieve the results of a query, using the `queryId` that `StartQuery` returns.<br>Interactive queries started with `StartQuery` share concurrency limits with automated scheduled query executions. Both types of queries count toward the same regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent slots for interactive queries.<br>Note:<br>To specify the log groups to query, a `StartQuery` operation must include one of the following:<br>- Either exactly one of the following parameters: `logGroupName`, `logGroupNames`, or `logGroupIdentifiers`<br>- Or the `queryString` must include a `SOURCE` command to select log groups for the query. The `SOURCE` command can select log groups based on log group name prefix, account ID, and log class, or select data sources using dataSource syntax in LogsQL, PPL, and SQL. In LogsQL, the `SOURCE` command also supports filtering by log group tags.<br>For more information about the `SOURCE` command, see [SOURCE](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax-Source.html).<br>If you have associated a KMS key with the query results in this account, then [StartQuery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartQuery.html) uses that key to encrypt the results when it stores them. If no key is associated with query results, the query results are encrypted with the default CloudWatch Logs encryption method.<br>Queries time out after 60 minutes of runtime. If your queries are timing out, reduce the time range being searched or partition your query into a number of queries.<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account to start a query in a linked source account. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html). For a cross-account `StartQuery` operation, the query definition must be defined in the monitoring account.<br>You can have up to 100 concurrent CloudWatch Logs insights queries, including queries that have been added to dashboards.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.StartQuery`
- CLI: `aws logs start-query`
- boto3: `start_query` (client `logs`)
- IAM actions: `logs:DescribeLogGroups`, `logs:DescribeQueryDefinitions`, `logs:FilterLogEvents`, `logs:StartQuery`, `logs:Unmask`, `iam:PassRole`

Request (`StartQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | no |  | Specify the query language to use for this query. The options are Logs Insights QL, OpenSearch PPL, and OpenSearch SQL. For more information about the query languages that CloudWatch Logs supports, see [Supported query languages](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData_Languages.html). |
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The log group on which to perform the query.<br>Note:<br>A `StartQuery` operation must include exactly one of the following parameters: `logGroupName`, `logGroupNames`, or `logGroupIdentifiers`. The exception is queries using the OpenSearch Service SQL query language, where you specify the log group names inside the `querystring` instead of here. |
| `logGroupNames` | list<string> | no |  | The list of log groups to be queried. You can include up to 50 log groups.<br>Note:<br>A `StartQuery` operation must include exactly one of the following parameters: `logGroupName`, `logGroupNames`, or `logGroupIdentifiers`. The exception is queries using the OpenSearch Service SQL query language, where you specify the log group names inside the `querystring` instead of here. |
| `logGroupIdentifiers` | list<string> | no |  | The list of log groups to query. You can include up to 50 log groups.<br>You can specify them by the log group name or ARN. If a log group that you're querying is in a source account and you're using a monitoring account, you must specify the ARN of the log group here. The query definition must also be defined in the monitoring account.<br>If you specify an ARN, use the format arn:aws:logs:region:account-id:log-group:log_group_name Don't include an \* at the end.<br>A `StartQuery` operation must include exactly one of the following parameters: `logGroupName`, `logGroupNames`, or `logGroupIdentifiers`. The exception is queries using the OpenSearch Service SQL query language, where you specify the log group names inside the `querystring` instead of here. |
| `startTime` | long | yes | range 0.. | The beginning of the time range to query. The range is inclusive, so the specified start time is included in the query. Specified as epoch time, the number of seconds since `January 1, 1970, 00:00:00 UTC`. |
| `endTime` | long | yes | range 0.. | The end of the time range to query. The range is inclusive, so the specified end time is included in the query. Specified as epoch time, the number of seconds since `January 1, 1970, 00:00:00 UTC`. |
| `queryString` | string | yes | length 0..10000 | The query string to use. For more information, see [CloudWatch Logs Insights Query Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html). |
| `limit` | integer | no | range 1..100000 | The maximum number of log events to return from the query. The maximum limit is 100,000. The maximum events returned in a single GetQueryResults API call is 10,000 log events per request. You can retrieve up to 100,000 log event results from a query by paginating with the `nextToken`. 100,000 limit is only supported for Logs Insights QL and is currently not supported for PPL and SQL query languages. |

Response (`StartQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queryId` | string | length 1..256 | The unique ID of the query. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedQueryException`](shapes-1.md#malformedqueryexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `StopQuery`

- Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation returns an error indicating that the specified query is not running.<br>This operation can be used to cancel both interactive queries and individual scheduled query executions. When used with scheduled queries, `StopQuery` cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.StopQuery`
- CLI: `aws logs stop-query`
- boto3: `stop_query` (client `logs`)
- IAM actions: `logs:FilterLogEvents`, `logs:StopQuery`

Request (`StopQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | yes | length 1..256 | The ID number of the query to stop. To find this ID number, use `DescribeQueries`. |

Response (`StopQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `success` | boolean | model default `false` | This is true if the query was stopped by the `StopQuery` operation. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `TagLogGroup`

- Deprecated: Please use the generic tagging API TagResource
- Important:<br>The TagLogGroup operation is on the path to deprecation. We recommend that you use [TagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_TagResource.html) instead.<br>Adds or updates the specified tags for the specified log group.<br>To list the tags for a log group, use [ListTagsForResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListTagsForResource.html). To remove tags, use [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UntagResource.html).<br>For more information about tags, see [Tag Log Groups in Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html#log-group-tagging) in the Amazon CloudWatch Logs User Guide.<br>CloudWatch Logs doesn't support IAM policies that prevent users from assigning specified tags to log groups using the `aws:Resource/key-name` or `aws:TagKeys` condition keys. For more information about using tags to control access, see [Controlling access to Amazon Web Services resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.TagLogGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `tag_log_group` (client `logs`)
- IAM actions: `logs:TagLogGroup`

Request (`TagLogGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `tags` | map<string, string> | yes | length 1..50 | The key-value pairs to use for the tags. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified CloudWatch Logs resource. Currently, the only CloudWatch Logs resources that can be tagged are log groups and destinations.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with a resource that already has tags. If you specify a new tag key for the alarm, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the alarm, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a CloudWatch Logs resource.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.TagResource`
- CLI: `aws logs tag-resource`
- boto3: `tag_resource` (client `logs`)
- IAM actions: `logs:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^[\w+=/:,.@-]*$` | The ARN of the resource that you're adding tags to.<br>The ARN format of a log group is `arn:aws:logs:Region:account-id:log-group:log-group-name`<br>The ARN format of a destination is `arn:aws:logs:Region:account-id:destination:destination-name`<br>For more information about ARN format, see [CloudWatch Logs resources and operations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/iam-access-control-overview-cwl.html). |
| `tags` | map<string, string> | yes | length 1..50 | The list of key-value pairs to associate with the resource. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `TestMetricFilter`

- Tests the filter pattern of a metric filter against a sample of log event messages. You can use this operation to validate the correctness of a metric filter pattern.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.TestMetricFilter`
- CLI: `aws logs test-metric-filter`
- boto3: `test_metric_filter` (client `logs`)
- IAM actions: `logs:TestMetricFilter`

Request (`TestMetricFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterPattern` | string | yes | length 0..1024 |  |
| `logEventMessages` | list<string> | yes | length 1..50 | The log event messages to test. |

Response (`TestMetricFilterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `matches` | list<[MetricFilterMatchRecord](shapes-1.md#metricfiltermatchrecord)> |  | The matched events. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `TestTransformer`

- Use this operation to test a log transformer. You enter the transformer configuration and a set of log events to test with. The operation responds with an array that includes the original log events and the transformed versions.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.TestTransformer`
- CLI: `aws logs test-transformer`
- boto3: `test_transformer` (client `logs`)
- IAM actions: `logs:TestTransformer`

Request (`TestTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transformerConfig` | list<[Processor](shapes-2.md#processor)> | yes | length 1..20 | This structure contains the configuration of this log transformer that you want to test. A log transformer is an array of processors, where each processor applies one type of transformation to the log events that are ingested. |
| `logEventMessages` | list<string> | yes | length 1..50 | An array of the raw log events that you want to use to test this transformer. |

Response (`TestTransformerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `transformedLogs` | list<[TransformedLogRecord](shapes-2.md#transformedlogrecord)> |  | An array where each member of the array includes both the original version and the transformed version of one of the log events that you input. |

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `UntagLogGroup`

- Deprecated: Please use the generic tagging API UntagResource
- Important:<br>The UntagLogGroup operation is on the path to deprecation. We recommend that you use [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UntagResource.html) instead.<br>Removes the specified tags from the specified log group.<br>To list the tags for a log group, use [ListTagsForResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListTagsForResource.html). To add tags, use [TagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_TagResource.html).<br>When using IAM policies to control tag management for CloudWatch Logs log groups, the condition keys `aws:Resource/key-name` and `aws:TagKeys` cannot be used to restrict which tags users can assign.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.UntagLogGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `untag_log_group` (client `logs`)
- IAM actions: `logs:UntagLogGroup`

Request (`UntagLogGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `tags` | list<string> | yes | length 1.. | The tag keys. The corresponding tags are removed from the log group. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `UntagResource`

- Removes one or more tags from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.UntagResource`
- CLI: `aws logs untag-resource`
- boto3: `untag_resource` (client `logs`)
- IAM actions: `logs:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^[\w+=/:,.@-]*$` | The ARN of the CloudWatch Logs resource that you're removing tags from.<br>The ARN format of a log group is `arn:aws:logs:Region:account-id:log-group:log-group-name`<br>The ARN format of a destination is `arn:aws:logs:Region:account-id:destination:destination-name`<br>For more information about ARN format, see [CloudWatch Logs resources and operations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/iam-access-control-overview-cwl.html). |
| `tagKeys` | list<string> | yes | length 0..50 | The list of tag keys to remove from the resource. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `UpdateAnomaly`

- Use this operation to suppress anomaly detection for a specified anomaly or pattern. If you suppress an anomaly, CloudWatch Logs won't report new occurrences of that anomaly and won't update that anomaly with new data. If you suppress a pattern, CloudWatch Logs won't report any anomalies related to that pattern.<br>You must specify either `anomalyId` or `patternId`, but you can't specify both parameters in the same operation.<br>If you have previously used this operation to suppress detection of a pattern or anomaly, you can use it again to cause CloudWatch Logs to end the suppression. To do this, use this operation and specify the anomaly or pattern to stop suppressing, and omit the `suppressionType` and `suppressionPeriod` parameters.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.UpdateAnomaly`
- CLI: `aws logs update-anomaly`
- boto3: `update_anomaly` (client `logs`)
- IAM actions: `logs:UpdateAnomaly`

Request (`UpdateAnomalyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anomalyId` | string | no | length 36..36 | If you are suppressing or unsuppressing an anomaly, specify its unique ID here. You can find anomaly IDs by using the [ListAnomalies](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListAnomalies.html) operation. |
| `patternId` | string | no | length 32..32 | If you are suppressing or unsuppressing an pattern, specify its unique ID here. You can find pattern IDs by using the [ListAnomalies](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListAnomalies.html) operation. |
| `anomalyDetectorArn` | string | yes | length 1..; pattern `^[\w#+=/:,.@-]*$` | The ARN of the anomaly detector that this operation is to act on. |
| `suppressionType` | [SuppressionType](shapes-2.md#suppressiontype) | no |  | Use this to specify whether the suppression to be temporary or infinite. If you specify `LIMITED`, you must also specify a `suppressionPeriod`. If you specify `INFINITE`, any value for `suppressionPeriod` is ignored. |
| `suppressionPeriod` | [SuppressionPeriod](shapes-2.md#suppressionperiod) | no |  | If you are temporarily suppressing an anomaly or pattern, use this structure to specify how long the suppression is to last. |
| `baseline` | boolean | no |  | Set this to `true` to prevent CloudWatch Logs from displaying this behavior as an anomaly in the future. The behavior is then treated as baseline behavior. However, if similar but more severe occurrences of this behavior occur in the future, those will still be reported as anomalies.<br>The default is `false` |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `UpdateDeliveryConfiguration`

- Use this operation to update the configuration of a [delivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_Delivery.html) to change either the S3 path pattern or the format of the delivered logs. You can't use this operation to change the source or destination of the delivery.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.UpdateDeliveryConfiguration`
- CLI: `aws logs update-delivery-configuration`
- boto3: `update_delivery_configuration` (client `logs`)
- IAM actions: `logs:UpdateDeliveryConfiguration`

Request (`UpdateDeliveryConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[0-9A-Za-z]+$` | The ID of the delivery to be updated by this request. |
| `recordFields` | list<string> | no | length 0..128 | The list of record fields to be delivered to the destination, in order. If the delivery's log source has mandatory fields, they must be included in this list. |
| `fieldDelimiter` | string | no | length 0..5 | The field delimiter to use between record fields when the final output format of a delivery is in `Plain`, `W3C`, or `Raw` format. |
| `s3DeliveryConfiguration` | [S3DeliveryConfiguration](shapes-2.md#s3deliveryconfiguration) | no |  | This structure contains parameters that are valid only when the delivery's delivery destination is an S3 bucket. |

Response (`UpdateDeliveryConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateLogAnomalyDetector`

- Updates an existing log anomaly detector.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.UpdateLogAnomalyDetector`
- CLI: `aws logs update-log-anomaly-detector`
- boto3: `update_log_anomaly_detector` (client `logs`)
- IAM actions: `logs:UpdateLogAnomalyDetector`

Request (`UpdateLogAnomalyDetectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectorArn` | string | yes | length 1..; pattern `^[\w#+=/:,.@-]*$` | The ARN of the anomaly detector that you want to update. |
| `evaluationFrequency` | [EvaluationFrequency](shapes-1.md#evaluationfrequency) | no |  | Specifies how often the anomaly detector runs and look for anomalies. Set this value according to the frequency that the log group receives new logs. For example, if the log group receives new log events every 10 minutes, then setting `evaluationFrequency` to `FIFTEEN_MIN` might be appropriate. |
| `filterPattern` | string | no | length 0..1024 |  |
| `anomalyVisibilityTime` | long | no | range 7..90 | The number of days to use as the life cycle of anomalies. After this time, anomalies are automatically baselined and the anomaly detector model will treat new occurrences of similar event as normal. Therefore, if you do not correct the cause of an anomaly during this time, it will be considered normal going forward and will not be detected. |
| `enabled` | boolean | yes |  | Use this parameter to pause or restart the anomaly detector. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `UpdateLookupTable`

- Updates an existing lookup table by replacing all of its content with new CSV data or CloudWatch Logs query results. After the update completes, queries that use this table use the new data.<br>This is a full replacement operation. All existing content is replaced. You must specify either `tableBody` or `queryId`, but not both.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.UpdateLookupTable`
- CLI: `aws logs update-lookup-table`
- boto3: `update_lookup_table` (client `logs`)
- IAM actions: `logs:GetQueryResults`, `logs:UpdateLookupTable`

Request (`UpdateLookupTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lookupTableArn` | string | yes |  | The ARN of the lookup table to update. |
| `description` | string | no | length 0..1024 | An updated description of the lookup table. |
| `tableBody` | string | no | length 1..10485760 | The new CSV content to replace the existing data. The first row must be a header row with column names. The content must use UTF-8 encoding and not exceed 10 MB.<br>You must specify either `tableBody` or `queryId`, but not both. |
| `queryId` | string | no | length 1..256 | The ID of a completed or cancelled CloudWatch Logs query whose results replace the lookup table content. A cancelled query replaces the content with the partial results that were available when the query was stopped.<br>You must specify either `tableBody` or `queryId`, but not both. |
| `kmsKeyId` | string | no | length 0..256 | The ARN of the KMS key to use to encrypt the lookup table data. You can use this parameter to add, update, or remove the KMS key. To remove the KMS key and use an Amazon Web Services-owned key instead, specify an empty string. |

Response (`UpdateLookupTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lookupTableArn` | string |  | The ARN of the lookup table that was updated. |
| `lastUpdatedTime` | long | range 0.. | The time when the lookup table was last updated, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateScheduledQuery`

- Updates an existing scheduled query with new configuration. This operation uses PUT semantics, allowing modification of query parameters, schedule, and destinations.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.UpdateScheduledQuery`
- CLI: `aws logs update-scheduled-query`
- boto3: `update_scheduled_query` (client `logs`)
- IAM actions: `logs:UpdateScheduledQuery`, `iam:PassRole`

Request (`UpdateScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..300 | The ARN or name of the scheduled query to update. |
| `description` | string | no | length 0..1024 | An updated description for the scheduled query. |
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | yes |  | The updated query language for the scheduled query. |
| `queryString` | string | yes | length 0..10000 | The updated query string to execute. |
| `logGroupIdentifiers` | list<string> | no | length 1..50 | The updated array of log group names or ARNs to query. |
| `scheduleExpression` | string | yes | length 0..256 | The updated cron expression that defines when the scheduled query runs. |
| `timezone` | string | no | length 1.. | The updated timezone for evaluating the schedule expression. |
| `startTimeOffset` | long | no |  | The updated time offset in seconds that defines the lookback period for the query. |
| `endTimeOffset` | long | no |  | The updated time offset in seconds that defines the end of the lookback period for the query. |
| `destinationConfiguration` | [DestinationConfiguration](shapes-2.md#destinationconfiguration) | no |  | The updated configuration for where to deliver query results. |
| `scheduleStartTime` | long | no | range 0.. | The updated start time for the scheduled query in Unix epoch format. |
| `scheduleEndTime` | long | no | range 0.. | The updated end time for the scheduled query in Unix epoch format. |
| `executionRoleArn` | string | yes | length 1.. | The updated ARN of the IAM role that grants permissions to execute the query and deliver results. |
| `state` | [ScheduledQueryState](shapes-2.md#scheduledquerystate) | no |  | The updated state of the scheduled query. |

Response (`UpdateScheduledQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledQueryArn` | string |  | The ARN of the updated scheduled query. |
| `name` | string | length 1..300 | The name of the updated scheduled query. |
| `description` | string | length 0..1024 | The description of the updated scheduled query. |
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) |  | The query language of the updated scheduled query. |
| `queryString` | string | length 0..10000 | The query string of the updated scheduled query. |
| `logGroupIdentifiers` | list<string> | length 1..50 | The log groups queried by the updated scheduled query. |
| `scheduleExpression` | string | length 0..256 | The cron expression of the updated scheduled query. |
| `timezone` | string | length 1.. | The timezone of the updated scheduled query. |
| `startTimeOffset` | long |  | The time offset of the updated scheduled query. |
| `endTimeOffset` | long |  | The end time offset in seconds of the updated scheduled query. |
| `destinationConfiguration` | [DestinationConfiguration](shapes-2.md#destinationconfiguration) |  | The destination configuration of the updated scheduled query. |
| `state` | [ScheduledQueryState](shapes-2.md#scheduledquerystate) |  | The state of the updated scheduled query. |
| `scheduleType` | [ScheduleType](shapes-2.md#scheduletype) |  | The schedule type of the updated scheduled query. |
| `lastTriggeredTime` | long | range 0.. | The timestamp when the updated scheduled query was last executed. |
| `lastExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) |  | The status of the most recent execution of the updated scheduled query. |
| `scheduleStartTime` | long | range 0.. | The start time of the updated scheduled query. |
| `scheduleEndTime` | long | range 0.. | The end time of the updated scheduled query. |
| `executionRoleArn` | string | length 1.. | The execution role ARN of the updated scheduled query. |
| `creationTime` | long | range 0.. | The timestamp when the scheduled query was originally created. |
| `lastUpdatedTime` | long | range 0.. | The timestamp when the scheduled query was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `ListTagsLogGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Please use the generic tagging API ListTagsForResource").
- Deprecated: the operation `TagLogGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Please use the generic tagging API TagResource").
- Deprecated: the operation `UntagLogGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Please use the generic tagging API UntagResource").
- Deprecated: output members of the operation `PutLogEvents`: the model description of `nextSequenceToken` says "This field has been deprecated.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `StartLiveTail`: `logs:StartLiveTail` (linked to https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartLiveTail.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/logs/2014-03-28/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/logs/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
