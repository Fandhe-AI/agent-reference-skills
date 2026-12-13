---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pi/service/2018-02-27/pi-2018-02-27.json
---

# AWS Performance Insights operations (pi)

## Signature / Usage

Operations of `pi` (sdkId `PI`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreatePerformanceAnalysisReport`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: PerformanceInsightsv20180227.CreatePerformanceAnalysisReport
```

## Options / Props

### `CreatePerformanceAnalysisReport`

- Creates a new performance analysis report for a specific time period for the DB instance.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.CreatePerformanceAnalysisReport`
- CLI: `aws pi create-performance-analysis-report`
- boto3: `create_performance_analysis_report` (client `pi`)
- IAM actions: `pi:CreatePerformanceAnalysisReport`, `pi:TagResource`

Request (`CreatePerformanceAnalysisReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights will return metrics. Valid value is `RDS`. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable, Amazon Web Services Region-unique identifier for a data source. Performance Insights gathers metrics from this data source.<br>To use an Amazon RDS instance as a data source, you specify its `DbiResourceId` value. For example, specify `db-ADECBTYHKTSAUMUZQYPDS2GW4A`. |
| `StartTime` | timestamp | yes |  | The start time defined for the analysis report. |
| `EndTime` | timestamp | no |  | The end time defined for the analysis report. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The metadata assigned to the analysis report consisting of a key-value pair. |

Response (`CreatePerformanceAnalysisReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisReportId` | string | length 1..100; pattern `^report-[0-9a-f]{17}$` | A unique identifier for the created analysis report. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `DeletePerformanceAnalysisReport`

- Deletes a performance analysis report.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.DeletePerformanceAnalysisReport`
- CLI: `aws pi delete-performance-analysis-report`
- boto3: `delete_performance_analysis_report` (client `pi`)
- IAM actions: `pi:DeletePerformanceAnalysisReport`

Request (`DeletePerformanceAnalysisReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights will return metrics. Valid value is `RDS`. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. In the console, the identifier is shown as ResourceID. When you call `DescribeDBInstances`, the identifier is returned as `DbiResourceId`.<br>To use a DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |
| `AnalysisReportId` | string | yes | length 1..100; pattern `^report-[0-9a-f]{17}$` | The unique identifier of the analysis report for deletion. |

Response (`DeletePerformanceAnalysisReportResponse`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `DescribeDimensionKeys`

- For a specific time period, retrieve the top `N` dimension keys for a metric.<br>Note:<br>Each response element returns a maximum of 500 bytes. For larger elements, such as SQL statements, only the first 500 bytes are returned.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.DescribeDimensionKeys`
- CLI: `aws pi describe-dimension-keys`
- boto3: `describe_dimension_keys` (client `pi`)
- IAM actions: `pi:DescribeDimensionKeys`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeDimensionKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights will return metrics. Valid values are as follows:<br>- `RDS`<br>- `DOCDB` |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable, Amazon Web Services Region-unique identifier for a data source. Performance Insights gathers metrics from this data source.<br>To use an Amazon RDS instance as a data source, you specify its `DbiResourceId` value. For example, specify `db-FAIHNTYBKTGAUSUZQYPDS2GW4A`. |
| `StartTime` | timestamp | yes |  | The date and time specifying the beginning of the requested time series data. You must specify a `StartTime` within the past 7 days. The value specified is inclusive, which means that data points equal to or greater than `StartTime` are returned.<br>The value for `StartTime` must be earlier than the value for `EndTime`. |
| `EndTime` | timestamp | yes |  | The date and time specifying the end of the requested time series data. The value specified is exclusive, which means that data points less than (but not equal to) `EndTime` are returned.<br>The value for `EndTime` must be later than the value for `StartTime`. |
| `Metric` | string | yes | length 0..256; pattern `\S` | The name of a Performance Insights metric to be measured.<br>Valid values for `Metric` are:<br>- `db.load.avg` - A scaled representation of the number of active sessions for the database engine.<br>- `db.sampledload.avg` - The raw number of active sessions for the database engine.<br>If the number of active sessions is less than an internal Performance Insights threshold, `db.load.avg` and `db.sampledload.avg` are the same value. If the number of active sessions is greater than the internal threshold, Performance Insights samples the active sessions, with `db.load.avg` showing the scaled values, `db.sampledload.avg` showing the raw values, and `db.sampledload.avg` less than `db.load.avg`. For most use cases, you can query `db.load.avg` only. |
| `PeriodInSeconds` | integer | no |  | The granularity, in seconds, of the data points returned from Performance Insights. A period can be as short as one second, or as long as one day (86400 seconds). Valid values are:<br>- `1` (one second)<br>- `60` (one minute)<br>- `300` (five minutes)<br>- `3600` (one hour)<br>- `86400` (twenty-four hours)<br>If you don't specify `PeriodInSeconds`, then Performance Insights chooses a value for you, with a goal of returning roughly 100-200 data points in the response. |
| `GroupBy` | [DimensionGroup](shapes-1.md#dimensiongroup) | yes |  | A specification for how to aggregate the data points from a query result. You must specify a valid dimension group. Performance Insights returns all dimensions within this group, unless you provide the names of specific dimensions within this group. You can also request that Performance Insights return a limited number of values for a dimension. |
| `AdditionalMetrics` | list<string> | no | length 1..30 | Additional metrics for the top `N` dimension keys. If the specified dimension group in the `GroupBy` parameter is `db.sql_tokenized`, you can specify per-SQL metrics to get the values for the top `N` SQL digests. The response syntax is as follows: `"AdditionalMetrics" : { "string" : "string" }`.<br>The only supported statistic function is `.avg`. |
| `PartitionBy` | [DimensionGroup](shapes-1.md#dimensiongroup) | no |  | For each dimension specified in `GroupBy`, specify a secondary dimension to further subdivide the partition keys in the response. |
| `Filter` | map<string, string> | no |  | One or more filters to apply in the request. Restrictions:<br>- Any number of filters by the same dimension, as specified in the `GroupBy` or `Partition` parameters.<br>- A single filter for any other dimension in this dimension group.<br>Note:<br>The `db.sql.db_id` filter isn't available for RDS for SQL Server DB instances. |
| `MaxResults` | integer | no | range 0..25 | The maximum number of items to return in the response. If more items exist than the specified `MaxRecords` value, a pagination token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxRecords`. |

Response (`DescribeDimensionKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlignedStartTime` | timestamp |  | The start time for the returned dimension keys, after alignment to a granular boundary (as specified by `PeriodInSeconds`). `AlignedStartTime` will be less than or equal to the value of the user-specified `StartTime`. |
| `AlignedEndTime` | timestamp |  | The end time for the returned dimension keys, after alignment to a granular boundary (as specified by `PeriodInSeconds`). `AlignedEndTime` will be greater than or equal to the value of the user-specified `Endtime`. |
| `PartitionKeys` | list<[ResponsePartitionKey](shapes-1.md#responsepartitionkey)> |  | If `PartitionBy` was present in the request, `PartitionKeys` contains the breakdown of dimension keys by the specified partitions. |
| `Keys` | list<[DimensionKeyDescription](shapes-1.md#dimensionkeydescription)> |  | The dimension keys that were requested. |
| `NextToken` | string | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | A pagination token that indicates the response didn’t return all available records because `MaxRecords` was specified in the previous request. To get the remaining records, specify `NextToken` in a separate request with this value. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `GetDimensionKeyDetails`

- Get the attributes of the specified dimension group for a DB instance or data source. For example, if you specify a SQL ID, `GetDimensionKeyDetails` retrieves the full text of the dimension `db.sql.statement` associated with this ID. This operation is useful because `GetResourceMetrics` and `DescribeDimensionKeys` don't support retrieval of large SQL statement text, lock snapshots, and execution plans.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.GetDimensionKeyDetails`
- CLI: `aws pi get-dimension-key-details`
- boto3: `get_dimension_key_details` (client `pi`)
- IAM actions: `pi:GetDimensionKeyDetails`

Request (`GetDimensionKeyDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns data. The only valid value is `RDS`. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | The ID for a data source from which to gather dimension data. This ID must be immutable and unique within an Amazon Web Services Region. When a DB instance is the data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |
| `Group` | string | yes | length 0..256; pattern `\S` | The name of the dimension group. Performance Insights searches the specified group for the dimension group ID. The following group name values are valid:<br>- `db.execution_plan` (Amazon RDS and Aurora only)<br>- `db.lock_snapshot` (Aurora only)<br>- `db.query` (Amazon DocumentDB only)<br>- `db.sql` (Amazon RDS and Aurora only) |
| `GroupIdentifier` | string | yes | length 0..256; pattern `\S` | The ID of the dimension group from which to retrieve dimension details. For dimension group `db.sql`, the group ID is `db.sql.id`. The following group ID values are valid:<br>- `db.execution_plan.id` for dimension group `db.execution_plan` (Aurora and RDS only)<br>- `db.sql.id` for dimension group `db.sql` (Aurora and RDS only)<br>- `db.query.id` for dimension group `db.query` (DocumentDB only)<br>- For the dimension group `db.lock_snapshot`, the `GroupIdentifier` is the epoch timestamp when Performance Insights captured the snapshot, in seconds. You can retrieve this value with the `GetResourceMetrics` operation for a 1 second period. |
| `RequestedDimensions` | list<string> | no | length 1..10 | A list of dimensions to retrieve the detail data for within the given dimension group. If you don't specify this parameter, Performance Insights returns all dimension data within the specified dimension group. Specify dimension names for the following dimension groups:<br>- `db.execution_plan` - Specify the dimension name `db.execution_plan.raw_plan` or the short dimension name `raw_plan` (Amazon RDS and Aurora only)<br>- `db.lock_snapshot` - Specify the dimension name `db.lock_snapshot.lock_trees` or the short dimension name `lock_trees`. (Aurora only)<br>- `db.sql` - Specify either the full dimension name `db.sql.statement` or the short dimension name `statement` (Aurora and RDS only).<br>- `db.query` - Specify either the full dimension name `db.query.statement` or the short dimension name `statement` (DocumentDB only). |

Response (`GetDimensionKeyDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Dimensions` | list<[DimensionKeyDetail](shapes-1.md#dimensionkeydetail)> |  | The details for the requested dimensions. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `GetPerformanceAnalysisReport`

- Retrieves the report including the report ID, status, time details, and the insights with recommendations. The report status can be `RUNNING`, `SUCCEEDED`, or `FAILED`. The insights include the `description` and `recommendation` fields.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.GetPerformanceAnalysisReport`
- CLI: `aws pi get-performance-analysis-report`
- boto3: `get_performance_analysis_report` (client `pi`)
- IAM actions: `pi:GetPerformanceAnalysisReport`

Request (`GetPerformanceAnalysisReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights will return metrics. Valid value is `RDS`. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. In the console, the identifier is shown as ResourceID. When you call `DescribeDBInstances`, the identifier is returned as `DbiResourceId`.<br>To use a DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |
| `AnalysisReportId` | string | yes | length 1..100; pattern `^report-[0-9a-f]{17}$` | A unique identifier of the created analysis report. For example, `report-12345678901234567` |
| `TextFormat` | [TextFormat](shapes-1.md#textformat) | no |  | Indicates the text format in the report. The options are `PLAIN_TEXT` or `MARKDOWN`. The default value is `plain text`. |
| `AcceptLanguage` | [AcceptLanguage](shapes-1.md#acceptlanguage) | no |  | The text language in the report. The default language is `EN_US` (English). |

Response (`GetPerformanceAnalysisReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisReport` | [AnalysisReport](shapes-1.md#analysisreport) |  | The summary of the performance analysis report created for a time period. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `GetResourceMetadata`

- Retrieve the metadata for different features. For example, the metadata might indicate that a feature is turned on or off on a specific DB instance.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.GetResourceMetadata`
- CLI: `aws pi get-resource-metadata`
- boto3: `get_resource_metadata` (client `pi`)
- IAM actions: `pi:GetResourceMetadata`

Request (`GetResourceMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns metrics. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. To use a DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |

Response (`GetResourceMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Identifier` | string | length 0..256; pattern `\S` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. To use a DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |
| `Features` | map<string, [FeatureMetadata](shapes-1.md#featuremetadata)> |  | The metadata for different features. For example, the metadata might indicate that a feature is turned on or off on a specific DB instance. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `GetResourceMetrics`

- Retrieve Performance Insights metrics for a set of data sources over a time period. You can provide specific dimension groups and dimensions, and provide filtering criteria for each group. You must specify an aggregate function for each metric.<br>Note:<br>Each response element returns a maximum of 500 bytes. For larger elements, such as SQL statements, only the first 500 bytes are returned.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.GetResourceMetrics`
- CLI: `aws pi get-resource-metrics`
- boto3: `get_resource_metrics` (client `pi`)
- IAM actions: `pi:GetResourceMetrics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetResourceMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns metrics. Valid values are as follows:<br>- `RDS`<br>- `DOCDB` |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. In the console, the identifier is shown as ResourceID. When you call `DescribeDBInstances`, the identifier is returned as `DbiResourceId`.<br>To use a DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |
| `MetricQueries` | list<[MetricQuery](shapes-1.md#metricquery)> | yes | length 1..15 | An array of one or more queries to perform. Each query must specify a Performance Insights metric and specify an aggregate function, and you can provide filtering criteria. You must append the aggregate function to the metric. For example, to find the average for the metric `db.load` you must use `db.load.avg`. Valid values for aggregate functions include `.avg`, `.min`, `.max`, and `.sum`. |
| `StartTime` | timestamp | yes |  | The date and time specifying the beginning of the requested time series query range. You can't specify a `StartTime` that is earlier than 7 days ago. By default, Performance Insights has 7 days of retention, but you can extend this range up to 2 years. The value specified is inclusive. Thus, the command returns data points equal to or greater than `StartTime`.<br>The value for `StartTime` must be earlier than the value for `EndTime`. |
| `EndTime` | timestamp | yes |  | The date and time specifying the end of the requested time series query range. The value specified is exclusive. Thus, the command returns data points less than (but not equal to) `EndTime`.<br>The value for `EndTime` must be later than the value for `StartTime`. |
| `PeriodInSeconds` | integer | no |  | The granularity, in seconds, of the data points returned from Performance Insights. A period can be as short as one second, or as long as one day (86400 seconds). Valid values are:<br>- `1` (one second)<br>- `60` (one minute)<br>- `300` (five minutes)<br>- `3600` (one hour)<br>- `86400` (twenty-four hours)<br>If you don't specify `PeriodInSeconds`, then Performance Insights will choose a value for you, with a goal of returning roughly 100-200 data points in the response. |
| `MaxResults` | integer | no | range 0..25 | The maximum number of items to return in the response. |
| `NextToken` | string | no | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxRecords`. |
| `PeriodAlignment` | [PeriodAlignment](shapes-1.md#periodalignment) | no |  | The returned timestamp which is the start or end time of the time periods. The default value is `END_TIME`. |

Response (`GetResourceMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlignedStartTime` | timestamp |  | The start time for the returned metrics, after alignment to a granular boundary (as specified by `PeriodInSeconds`). `AlignedStartTime` will be less than or equal to the value of the user-specified `StartTime`. |
| `AlignedEndTime` | timestamp |  | The end time for the returned metrics, after alignment to a granular boundary (as specified by `PeriodInSeconds`). `AlignedEndTime` will be greater than or equal to the value of the user-specified `Endtime`. |
| `Identifier` | string | length 0..256; pattern `\S` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. In the console, the identifier is shown as ResourceID. When you call `DescribeDBInstances`, the identifier is returned as `DbiResourceId`. |
| `MetricList` | list<[MetricKeyDataPoints](shapes-1.md#metrickeydatapoints)> |  | An array of metric results, where each array element contains all of the data points for a particular dimension. |
| `NextToken` | string | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxRecords`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `ListAvailableResourceDimensions`

- Retrieve the dimensions that can be queried for each specified metric type on a specified DB instance.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.ListAvailableResourceDimensions`
- CLI: `aws pi list-available-resource-dimensions`
- boto3: `list_available_resource_dimensions` (client `pi`)
- IAM actions: `pi:DescribeDimensionKeys`, `pi:GetDimensionKeyDetails`, `pi:GetResourceMetrics`, `pi:ListAvailableResourceDimensions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAvailableResourceDimensionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns metrics. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique within an Amazon Web Services Region. Performance Insights gathers metrics from this data source. To use an Amazon RDS DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VWZ`. |
| `Metrics` | list<string> | yes | length 1..5 | The types of metrics for which to retrieve dimensions. Valid values include `db.load`. |
| `MaxResults` | integer | no | range 0..25 | The maximum number of items to return in the response. If more items exist than the specified `MaxRecords` value, a pagination token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxRecords`. |
| `AuthorizedActions` | list<[FineGrainedAction](shapes-1.md#finegrainedaction)> | no | length 0..3 | The actions to discover the dimensions you are authorized to access. If you specify multiple actions, then the response will contain the dimensions common for all the actions.<br>When you don't specify this request parameter or provide an empty list, the response contains all the available dimensions for the target database engine whether or not you are authorized to access them. |

Response (`ListAvailableResourceDimensionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricDimensions` | list<[MetricDimensionGroups](shapes-1.md#metricdimensiongroups)> |  | The dimension information returned for requested metric types. |
| `NextToken` | string | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxRecords`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `ListAvailableResourceMetrics`

- Retrieve metrics of the specified types that can be queried for a specified DB instance.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.ListAvailableResourceMetrics`
- CLI: `aws pi list-available-resource-metrics`
- boto3: `list_available_resource_metrics` (client `pi`)
- IAM actions: `pi:ListAvailableResourceMetrics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAvailableResourceMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns metrics. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique within an Amazon Web Services Region. Performance Insights gathers metrics from this data source. To use an Amazon RDS DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VWZ`. |
| `MetricTypes` | list<string> | yes |  | The types of metrics to return in the response. Valid values in the array include the following:<br>- `os` (OS counter metrics) - All engines<br>- `db` (DB load metrics) - All engines except for Amazon DocumentDB<br>- `db.sql.stats` (per-SQL metrics) - All engines except for Amazon DocumentDB<br>- `db.sql_tokenized.stats` (per-SQL digest metrics) - All engines except for Amazon DocumentDB |
| `NextToken` | string | no | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxRecords`. |
| `MaxResults` | integer | no | range 0..25 | The maximum number of items to return. If the `MaxRecords` value is less than the number of existing items, the response includes a pagination token. |

Response (`ListAvailableResourceMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metrics` | list<[ResponseResourceMetric](shapes-1.md#responseresourcemetric)> |  | An array of metrics available to query. Each array element contains the full name, description, and unit of the metric. |
| `NextToken` | string | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | A pagination token that indicates the response didn’t return all available records because `MaxRecords` was specified in the previous request. To get the remaining records, specify `NextToken` in a separate request with this value. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `ListPerformanceAnalysisReportRecommendations`

- Retrieves recommendations for a performance analysis report.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.ListPerformanceAnalysisReportRecommendations`
- CLI: `aws pi list-performance-analysis-report-recommendations`
- boto3: `list_performance_analysis_report_recommendations` (client `pi`)
- IAM actions: `pi:ListPerformanceAnalysisReportRecommendations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Recommendations`, pageSize `MaxResults`

Request (`ListPerformanceAnalysisReportRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns metrics. Valid value is `RDS`. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. In the console, the identifier is shown as ResourceID. When you call `DescribeDBInstances`, the identifier is returned as `DbiResourceId`.<br>To use a DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |
| `AnalysisReportId` | string | yes | length 1..100; pattern `^report-[0-9a-f]{17}$` | A unique identifier of the created analysis report. For example, `report-12345678901234567` |
| `RecommendationIds` | list<string> | no |  | A list of recommendation identifiers to filter the results. |
| `MaxResults` | integer | no | range 0..25 | The maximum number of items to return in the response. If more items exist than the specified `MaxResults` value, a pagination token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxResults`. |

Response (`ListPerformanceAnalysisReportRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Recommendations` | list<[Recommendation](shapes-1.md#recommendation)> |  | The list of recommendations for the analysis report. |
| `NextToken` | string | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxResults`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `ListPerformanceAnalysisReports`

- Lists all the analysis reports created for the DB instance. The reports are sorted based on the start time of each report.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.ListPerformanceAnalysisReports`
- CLI: `aws pi list-performance-analysis-reports`
- boto3: `list_performance_analysis_reports` (client `pi`)
- IAM actions: `pi:ListPerformanceAnalysisReports`, `pi:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPerformanceAnalysisReportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns metrics. Valid value is `RDS`. |
| `Identifier` | string | yes | length 0..256; pattern `^[a-zA-Z0-9-]+$` | An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. In the console, the identifier is shown as ResourceID. When you call `DescribeDBInstances`, the identifier is returned as `DbiResourceId`.<br>To use a DB instance as a data source, specify its `DbiResourceId` value. For example, specify `db-ABCDEFGHIJKLMNOPQRSTU1VW2X`. |
| `NextToken` | string | no | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxResults`. |
| `MaxResults` | integer | no | range 0..25 | The maximum number of items to return in the response. If more items exist than the specified `MaxResults` value, a pagination token is included in the response so that the remaining results can be retrieved. |
| `ListTags` | boolean | no |  | Specifies whether or not to include the list of tags in the response. |

Response (`ListPerformanceAnalysisReportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisReports` | list<[AnalysisReportSummary](shapes-1.md#analysisreportsummary)> |  | List of reports including the report identifier, start and end time, creation time, and status. |
| `NextToken` | string | length 1..8192; pattern `^[a-zA-Z0-9_=-]+$` | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxResults`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `ListTagsForResource`

- Retrieves all the metadata tags associated with Amazon RDS Performance Insights resource.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.ListTagsForResource`
- CLI: `aws pi list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `pi`)
- IAM actions: `pi:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | List the tags for the Amazon Web Services service for which Performance Insights returns metrics. Valid value is `RDS`. |
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:.*:pi:.*$` | Lists all the tags for the Amazon RDS Performance Insights resource. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an RDS Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing). |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The metadata assigned to an Amazon RDS resource consisting of a key-value pair. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `TagResource`

- Adds metadata tags to the Amazon RDS Performance Insights resource.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.TagResource`
- CLI: `aws pi tag-resource`
- boto3: `tag_resource` (client `pi`)
- IAM actions: `pi:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The Amazon Web Services service for which Performance Insights returns metrics. Valid value is `RDS`. |
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:.*:pi:.*$` | The Amazon RDS Performance Insights resource that the tags are added to. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an RDS Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The metadata assigned to an Amazon RDS resource consisting of a key-value pair. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

### `UntagResource`

- Deletes the metadata tags from the Amazon RDS Performance Insights resource.
- HTTP: `POST /` with `X-Amz-Target: PerformanceInsightsv20180227.UntagResource`
- CLI: `aws pi untag-resource`
- boto3: `untag_resource` (client `pi`)
- IAM actions: `pi:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | List the tags for the Amazon Web Services service for which Performance Insights returns metrics. Valid value is `RDS`. |
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:.*:pi:.*$` | The Amazon RDS Performance Insights resource that the tags are added to. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see [Constructing an RDS Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing). |
| `TagKeys` | list<string> | yes | length 0..200 | The metadata assigned to an Amazon RDS Performance Insights resource consisting of a key-value pair. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pi/service/2018-02-27/pi-2018-02-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pi.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pi/2018-02-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pi/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
