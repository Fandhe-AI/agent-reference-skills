---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-query/service/2018-11-01/timestream-query-2018-11-01.json
---

# Amazon Timestream Query data types (timestream-query)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `timestream-query`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-query/service/2018-11-01/timestream-query-2018-11-01.json#L639-L649 (shape `DimensionValueType`, lines 639-649 of the model file, verbatim):

```json
    "com.amazonaws.timestreamquery#DimensionValueType": {
      "type": "enum",
      "members": {
        "VARCHAR": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "VARCHAR"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have the necessary permissions to access the account settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccountSettingsNotificationConfiguration

- Kind: structure
- Configuration settings for notifications related to account settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnsConfiguration` | [SnsConfiguration](shapes-1.md#snsconfiguration) | no |  |  |
| `RoleArn` | string | yes | length 1..2048 | An Amazon Resource Name (ARN) that grants Timestream permission to publish notifications. This field is only visible if SNS Topic is provided when updating the account settings. |

### ColumnInfo

- Kind: structure
- Contains the metadata for query results such as the column names, data types, and other attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the result set column. The name of the result set is available for columns of all data types except for arrays. |
| `Type` | [Type](shapes-1.md#type) | yes |  | The data type of the result set column. The data type can be a scalar or complex. Scalar data types are integers, strings, doubles, Booleans, and others. Complex data types are types such as arrays, rows, and others. |

### ComputeMode

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `PROVISIONED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Unable to poll results for a cancelled query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Datum

- Kind: structure
- Datum represents a single data point in a query result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalarValue` | string | no |  | Indicates if the data point is a scalar value such as integer, string, double, or Boolean. |
| `TimeSeriesValue` | list<[TimeSeriesDataPoint](shapes-1.md#timeseriesdatapoint)> | no |  | Indicates if the data point is a timeseries data type. |
| `ArrayValue` | list<[Datum](shapes-1.md#datum)> | no |  | Indicates if the data point is an array. |
| `RowValue` | [Row](shapes-1.md#row) | no |  | Indicates if the data point is a row. |
| `NullValue` | boolean | no |  | Indicates if the data point is null. |

### DimensionMapping

- Kind: structure
- This type is used to map column(s) from the query result to a dimension in the destination table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Column name from query result. |
| `DimensionValueType` | [DimensionValueType](shapes-1.md#dimensionvaluetype) | yes |  | Type for the dimension. |

### DimensionValueType

- Kind: enum

| Value | Description |
|---|---|
| `VARCHAR` |  |

### Endpoint

- Kind: structure
- Represents an available endpoint against which to make API calls against, as well as the TTL for that endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | yes |  | An endpoint address. |
| `CachePeriodInMinutes` | long | yes | model default `0` | The TTL for the endpoint, in minutes. |

### ErrorReportConfiguration

- Kind: structure
- Configuration required for error reporting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Configuration` | [S3Configuration](shapes-1.md#s3configuration) | yes |  | The S3 configuration for the error reports. |

### ErrorReportLocation

- Kind: structure
- This contains the location of the error report for a single scheduled query call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ReportLocation` | [S3ReportLocation](shapes-1.md#s3reportlocation) | no |  | The S3 location where error reports are written. |

### ExecutionStats

- Kind: structure
- Statistics for a single scheduled query run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionTimeInMillis` | long | no | model default `0` | Total time, measured in milliseconds, that was needed for the scheduled query run to complete. |
| `DataWrites` | long | no | model default `0` | Data writes metered for records ingested in a single scheduled query run. |
| `BytesMetered` | long | no | model default `0` | Bytes metered for a single scheduled query run. |
| `CumulativeBytesScanned` | long | no | model default `0` | Bytes scanned for a single scheduled query run. |
| `RecordsIngested` | long | no | model default `0` | The number of records ingested for a single scheduled query run. |
| `QueryResultRows` | long | no | model default `0` | Number of rows present in the output from running a query before ingestion to destination data source. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidEndpointException

- Kind: structure (error, client, HTTP 421)
- The requested endpoint is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LastUpdate

- Kind: structure
- Configuration object that contains the most recent account settings update, visible only if settings have been updated previously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetQueryTCU` | integer | no |  | The number of TimeStream Compute Units (TCUs) requested in the last account settings update. |
| `Status` | [LastUpdateStatus](shapes-1.md#lastupdatestatus) | no |  | The status of the last update. Can be either `PENDING`, `FAILED`, or `SUCCEEDED`. |
| `StatusMessage` | string | no |  | Error message describing the last account settings update status, visible only if an error occurred. |

### LastUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `FAILED` |  |
| `SUCCEEDED` |  |

### MeasureValueType

- Kind: enum

| Value | Description |
|---|---|
| `BIGINT` |  |
| `BOOLEAN` |  |
| `DOUBLE` |  |
| `VARCHAR` |  |
| `MULTI` |  |

### MixedMeasureMapping

- Kind: structure
- MixedMeasureMappings are mappings that can be used to ingest data into a mixture of narrow and multi measures in the derived table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MeasureName` | string | no |  | Refers to the value of measure_name in a result row. This field is required if MeasureNameColumn is provided. |
| `SourceColumn` | string | no |  | This field refers to the source column from which measure-value is to be read for result materialization. |
| `TargetMeasureName` | string | no |  | Target measure name to be used. If not provided, the target measure name by default would be measure-name if provided, or sourceColumn otherwise. |
| `MeasureValueType` | [MeasureValueType](shapes-1.md#measurevaluetype) | yes |  | Type of the value that is to be read from sourceColumn. If the mapping is for MULTI, use MeasureValueType.MULTI. |
| `MultiMeasureAttributeMappings` | list<[MultiMeasureAttributeMapping](shapes-1.md#multimeasureattributemapping)> | no | length 1.. | Required when measureValueType is MULTI. Attribute mappings for MULTI value measures. |

### MultiMeasureAttributeMapping

- Kind: structure
- Attribute mapping for MULTI value measures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceColumn` | string | yes |  | Source column from where the attribute value is to be read. |
| `TargetMultiMeasureAttributeName` | string | no |  | Custom name to be used for attribute name in derived table. If not provided, source column name would be used. |
| `MeasureValueType` | [ScalarMeasureValueType](shapes-1.md#scalarmeasurevaluetype) | yes |  | Type of the attribute to be read from the source column. |

### MultiMeasureMappings

- Kind: structure
- Only one of MixedMeasureMappings or MultiMeasureMappings is to be provided. MultiMeasureMappings can be used to ingest data as multi measures in the derived table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetMultiMeasureName` | string | no |  | The name of the target multi-measure name in the derived table. This input is required when measureNameColumn is not provided. If MeasureNameColumn is provided, then value from that column will be used as multi-measure name. |
| `MultiMeasureAttributeMappings` | list<[MultiMeasureAttributeMapping](shapes-1.md#multimeasureattributemapping)> | yes | length 1.. | Required. Attribute mappings to be used for mapping query results to ingest data for multi-measure attributes. |

### NotificationConfiguration

- Kind: structure
- Notification configuration for a scheduled query. A notification is sent by Timestream when a scheduled query is created, its state is updated or when it is deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnsConfiguration` | [SnsConfiguration](shapes-1.md#snsconfiguration) | yes |  | Details about the Amazon Simple Notification Service (SNS) configuration. This field is visible only when SNS Topic is provided when updating the account settings. |

### ParameterMapping

- Kind: structure
- Mapping for named parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Parameter name. |
| `Type` | [Type](shapes-1.md#type) | yes |  |  |

### ProvisionedCapacityRequest

- Kind: structure
- A request to update the provisioned capacity settings for querying data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetQueryTCU` | integer | yes |  | The target compute capacity for querying data, specified in Timestream Compute Units (TCUs). |
| `NotificationConfiguration` | [AccountSettingsNotificationConfiguration](shapes-1.md#accountsettingsnotificationconfiguration) | no |  | Configuration settings for notifications related to the provisioned capacity update. |

### ProvisionedCapacityResponse

- Kind: structure
- The response to a request to update the provisioned capacity settings for querying data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveQueryTCU` | integer | no |  | The number of Timestream Compute Units (TCUs) provisioned in the account. This field is only visible when the compute mode is `PROVISIONED`. |
| `NotificationConfiguration` | [AccountSettingsNotificationConfiguration](shapes-1.md#accountsettingsnotificationconfiguration) | no |  | An object that contains settings for notifications that are sent whenever the provisioned capacity settings are modified. This field is only visible when the compute mode is `PROVISIONED`. |
| `LastUpdate` | [LastUpdate](shapes-1.md#lastupdate) | no |  | Information about the last update to the provisioned capacity settings. |

### QueryComputeRequest

- Kind: structure
- A request to retrieve or update the compute capacity settings for querying data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeMode` | [ComputeMode](shapes-1.md#computemode) | no |  | The mode in which Timestream Compute Units (TCUs) are allocated and utilized within an account. Note that in the Asia Pacific (Mumbai) region, the API operation only recognizes the value `PROVISIONED`. |
| `ProvisionedCapacity` | [ProvisionedCapacityRequest](shapes-1.md#provisionedcapacityrequest) | no |  | Configuration object that contains settings for provisioned Timestream Compute Units (TCUs) in your account. |

### QueryComputeResponse

- Kind: structure
- The response to a request to retrieve or update the compute capacity settings for querying data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeMode` | [ComputeMode](shapes-1.md#computemode) | no |  | The mode in which Timestream Compute Units (TCUs) are allocated and utilized within an account. Note that in the Asia Pacific (Mumbai) region, the API operation only recognizes the value `PROVISIONED`. |
| `ProvisionedCapacity` | [ProvisionedCapacityResponse](shapes-1.md#provisionedcapacityresponse) | no |  | Configuration object that contains settings for provisioned Timestream Compute Units (TCUs) in your account. |

### QueryExecutionException

- Kind: structure (error, client, HTTP 400)
- Timestream was unable to run the query successfully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### QueryInsights

- Kind: structure
- `QueryInsights` is a performance tuning feature that helps you optimize your queries, reducing costs and improving performance. With `QueryInsights`, you can assess the pruning efficiency of your queries and identify areas for improvement to enhance query performance. With `QueryInsights`, you can also analyze the effectiveness of your queries in terms of temporal and spatial pruning, and identify opportunities to improve performance. Specifically, you can evaluate how well your queries use time-based and partition key-based indexing strategies to optimize data retrieval. To optimize query performance, it's essential that you fine-tune both the temporal and spatial parameters that govern query execution.<br>The key metrics provided by `QueryInsights` are `QuerySpatialCoverage` and `QueryTemporalRange`. `QuerySpatialCoverage` indicates how much of the spatial axis the query scans, with lower values being more efficient. `QueryTemporalRange` shows the time range scanned, with narrower ranges being more performant.<br>Benefits of QueryInsights<br>The following are the key benefits of using `QueryInsights`:<br>- Identifying inefficient queries – `QueryInsights` provides information on the time-based and attribute-based pruning of the tables accessed by the query. This information helps you identify the tables that are sub-optimally accessed.<br>- Optimizing your data model and partitioning – You can use the `QueryInsights` information to access and fine-tune your data model and partitioning strategy.<br>- Tuning queries – `QueryInsights` highlights opportunities to use indexes more effectively.<br>Note:<br>The maximum number of `Query` API requests you're allowed to make with `QueryInsights` enabled is 1 query per second (QPS). If you exceed this query rate, it might result in throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [QueryInsightsMode](shapes-1.md#queryinsightsmode) | yes |  | Provides the following modes to enable `QueryInsights`:<br>- `ENABLED_WITH_RATE_CONTROL` – Enables `QueryInsights` for the queries being processed. This mode also includes a rate control mechanism, which limits the `QueryInsights` feature to 1 query per second (QPS).<br>- `DISABLED` – Disables `QueryInsights`. |

### QueryInsightsMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED_WITH_RATE_CONTROL` |  |
| `DISABLED` |  |

### QueryInsightsResponse

- Kind: structure
- Provides various insights and metrics related to the query that you executed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuerySpatialCoverage` | [QuerySpatialCoverage](shapes-1.md#queryspatialcoverage) | no |  | Provides insights into the spatial coverage of the query, including the table with sub-optimal (max) spatial pruning. This information can help you identify areas for improvement in your partitioning strategy to enhance spatial pruning. |
| `QueryTemporalRange` | [QueryTemporalRange](shapes-1.md#querytemporalrange) | no |  | Provides insights into the temporal range of the query, including the table with the largest (max) time range. Following are some of the potential options for optimizing time-based pruning:<br>- Add missing time-predicates.<br>- Remove functions around the time predicates.<br>- Add time predicates to all the sub-queries. |
| `QueryTableCount` | long | no |  | Indicates the number of tables in the query. |
| `OutputRows` | long | no |  | Indicates the total number of rows returned as part of the query result set. You can use this data to validate if the number of rows in the result set have changed as part of the query tuning exercise. |
| `OutputBytes` | long | no |  | Indicates the size of query result set in bytes. You can use this data to validate if the result set has changed as part of the query tuning exercise. |
| `UnloadPartitionCount` | long | no |  | Indicates the partitions created by the `Unload` operation. |
| `UnloadWrittenRows` | long | no |  | Indicates the rows written by the `Unload` query. |
| `UnloadWrittenBytes` | long | no |  | Indicates the size, in bytes, written by the `Unload` operation. |

### QueryPricingModel

- Kind: enum

| Value | Description |
|---|---|
| `BYTES_SCANNED` |  |
| `COMPUTE_UNITS` |  |

### QuerySpatialCoverage

- Kind: structure
- Provides insights into the spatial coverage of the query, including the table with sub-optimal (max) spatial pruning. This information can help you identify areas for improvement in your partitioning strategy to enhance spatial pruning<br>For example, you can do the following with the `QuerySpatialCoverage` information:<br>- Add measure_name or use [customer-defined partition key](https://docs.aws.amazon.com/timestream/latest/developerguide/customer-defined-partition-keys.html) (CDPK) predicates.<br>- If you've already done the preceding action, remove functions around them or clauses, such as `LIKE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | [QuerySpatialCoverageMax](shapes-1.md#queryspatialcoveragemax) | no |  | Provides insights into the spatial coverage of the executed query and the table with the most inefficient spatial pruning.<br>- `Value` – The maximum ratio of spatial coverage.<br>- `TableArn` – The Amazon Resource Name (ARN) of the table with sub-optimal spatial pruning.<br>- `PartitionKey` – The partition key used for partitioning, which can be a default `measure_name` or a CDPK. |

### QuerySpatialCoverageMax

- Kind: structure
- Provides insights into the table with the most sub-optimal spatial range scanned by your query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | no | model default `0` | The maximum ratio of spatial coverage. |
| `TableArn` | string | no | length 1..2048 | The Amazon Resource Name (ARN) of the table with the most sub-optimal spatial pruning. |
| `PartitionKey` | list<string> | no |  | The partition key used for partitioning, which can be a default `measure_name` or a [customer defined partition key](https://docs.aws.amazon.com/timestream/latest/developerguide/customer-defined-partition-keys.html). |

### QueryStatus

- Kind: structure
- Information about the status of the query, including progress and bytes scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProgressPercentage` | double | no | model default `0` | The progress of the query, expressed as a percentage. |
| `CumulativeBytesScanned` | long | no | model default `0` | The amount of data scanned by the query in bytes. This is a cumulative sum and represents the total amount of bytes scanned since the query was started. |
| `CumulativeBytesMetered` | long | no | model default `0` | The amount of data scanned by the query in bytes that you will be charged for. This is a cumulative sum and represents the total amount of data that you will be charged for since the query was started. The charge is applied only once and is either applied when the query completes running or when the query is cancelled. |

### QueryTemporalRange

- Kind: structure
- Provides insights into the temporal range of the query, including the table with the largest (max) time range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | [QueryTemporalRangeMax](shapes-1.md#querytemporalrangemax) | no |  | Encapsulates the following properties that provide insights into the most sub-optimal performing table on the temporal axis:<br>- `Value` – The maximum duration in nanoseconds between the start and end of the query.<br>- `TableArn` – The Amazon Resource Name (ARN) of the table which is queried with the largest time range. |

### QueryTemporalRangeMax

- Kind: structure
- Provides insights into the table with the most sub-optimal temporal pruning scanned by your query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | no | model default `0` | The maximum duration in nanoseconds between the start and end of the query. |
| `TableArn` | string | no | length 1..2048 | The Amazon Resource Name (ARN) of the table which is queried with the largest time range. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ScheduledQueryArn` | string | no | length 1..2048 | The ARN of the scheduled query. |

### Row

- Kind: structure
- Represents a single row in the query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | list<[Datum](shapes-1.md#datum)> | yes |  | List of data points in a single row of the result set. |

### S3Configuration

- Kind: structure
- Details on S3 location for error reports that result from running a query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | Name of the S3 bucket under which error reports will be created. |
| `ObjectKeyPrefix` | string | no | length 1..896; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` | Prefix for the error report key. Timestream by default adds the following prefix to the error report path. |
| `EncryptionOption` | [S3EncryptionOption](shapes-1.md#s3encryptionoption) | no |  | Encryption at rest options for the error reports. If no encryption option is specified, Timestream will choose SSE_S3 as default. |

### S3EncryptionOption

- Kind: enum

| Value | Description |
|---|---|
| `SSE_S3` |  |
| `SSE_KMS` |  |

### S3ReportLocation

- Kind: structure
- S3 report location for the scheduled query run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | S3 bucket name. |
| `ObjectKey` | string | no |  | S3 key. |

### ScalarMeasureValueType

- Kind: enum

| Value | Description |
|---|---|
| `BIGINT` |  |
| `BOOLEAN` |  |
| `DOUBLE` |  |
| `VARCHAR` |  |
| `TIMESTAMP` |  |

### ScalarType

- Kind: enum

| Value | Description |
|---|---|
| `VARCHAR` |  |
| `BOOLEAN` |  |
| `BIGINT` |  |
| `DOUBLE` |  |
| `TIMESTAMP` |  |
| `DATE` |  |
| `TIME` |  |
| `INTERVAL_DAY_TO_SECOND` |  |
| `INTERVAL_YEAR_TO_MONTH` |  |
| `UNKNOWN` |  |
| `INTEGER` |  |

### ScheduleConfiguration

- Kind: structure
- Configuration of the schedule of the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleExpression` | string | yes | length 1..256 | An expression that denotes when to trigger the scheduled query run. This can be a cron expression or a rate expression. |

### ScheduledQuery

- Kind: structure
- Scheduled Query

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..2048 | The Amazon Resource Name. |
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` | The name of the scheduled query. |
| `CreationTime` | timestamp | no |  | The creation time of the scheduled query. |
| `State` | [ScheduledQueryState](shapes-1.md#scheduledquerystate) | yes |  | State of scheduled query. |
| `PreviousInvocationTime` | timestamp | no |  | The last time the scheduled query was run. |
| `NextInvocationTime` | timestamp | no |  | The next time the scheduled query is to be run. |
| `ErrorReportConfiguration` | [ErrorReportConfiguration](shapes-1.md#errorreportconfiguration) | no |  | Configuration for scheduled query error reporting. |
| `TargetDestination` | [TargetDestination](shapes-1.md#targetdestination) | no |  | Target data source where final scheduled query result will be written. |
| `LastRunStatus` | [ScheduledQueryRunStatus](shapes-1.md#scheduledqueryrunstatus) | no |  | Status of the last scheduled query run. |

### ScheduledQueryDescription

- Kind: structure
- Structure that describes scheduled query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..2048 | Scheduled query ARN. |
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` | Name of the scheduled query. |
| `QueryString` | string | yes | length 1..262144; sensitive | The query to be run. |
| `CreationTime` | timestamp | no |  | Creation time of the scheduled query. |
| `State` | [ScheduledQueryState](shapes-1.md#scheduledquerystate) | yes |  | State of the scheduled query. |
| `PreviousInvocationTime` | timestamp | no |  | Last time the query was run. |
| `NextInvocationTime` | timestamp | no |  | The next time the scheduled query is scheduled to run. |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | yes |  | Schedule configuration. |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | yes |  | Notification configuration. |
| `TargetConfiguration` | [TargetConfiguration](shapes-1.md#targetconfiguration) | no |  | Scheduled query target store configuration. |
| `ScheduledQueryExecutionRoleArn` | string | no | length 1..2048 | IAM role that Timestream uses to run the schedule query. |
| `KmsKeyId` | string | no | length 1..2048 | A customer provided KMS key used to encrypt the scheduled query resource. |
| `ErrorReportConfiguration` | [ErrorReportConfiguration](shapes-1.md#errorreportconfiguration) | no |  | Error-reporting configuration for the scheduled query. |
| `LastRunSummary` | [ScheduledQueryRunSummary](shapes-1.md#scheduledqueryrunsummary) | no |  | Runtime summary for the last scheduled query run. |
| `RecentlyFailedRuns` | list<[ScheduledQueryRunSummary](shapes-1.md#scheduledqueryrunsummary)> | no |  | Runtime summary for the last five failed scheduled query runs. |

### ScheduledQueryInsights

- Kind: structure
- Encapsulates settings for enabling `QueryInsights` on an `ExecuteScheduledQueryRequest`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ScheduledQueryInsightsMode](shapes-1.md#scheduledqueryinsightsmode) | yes |  | Provides the following modes to enable `ScheduledQueryInsights`:<br>- `ENABLED_WITH_RATE_CONTROL` – Enables `ScheduledQueryInsights` for the queries being processed. This mode also includes a rate control mechanism, which limits the `QueryInsights` feature to 1 query per second (QPS).<br>- `DISABLED` – Disables `ScheduledQueryInsights`. |

### ScheduledQueryInsightsMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED_WITH_RATE_CONTROL` |  |
| `DISABLED` |  |

### ScheduledQueryInsightsResponse

- Kind: structure
- Provides various insights and metrics related to the `ExecuteScheduledQueryRequest` that was executed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuerySpatialCoverage` | [QuerySpatialCoverage](shapes-1.md#queryspatialcoverage) | no |  | Provides insights into the spatial coverage of the query, including the table with sub-optimal (max) spatial pruning. This information can help you identify areas for improvement in your partitioning strategy to enhance spatial pruning. |
| `QueryTemporalRange` | [QueryTemporalRange](shapes-1.md#querytemporalrange) | no |  | Provides insights into the temporal range of the query, including the table with the largest (max) time range. Following are some of the potential options for optimizing time-based pruning:<br>- Add missing time-predicates.<br>- Remove functions around the time predicates.<br>- Add time predicates to all the sub-queries. |
| `QueryTableCount` | long | no |  | Indicates the number of tables in the query. |
| `OutputRows` | long | no |  | Indicates the total number of rows returned as part of the query result set. You can use this data to validate if the number of rows in the result set have changed as part of the query tuning exercise. |
| `OutputBytes` | long | no |  | Indicates the size of query result set in bytes. You can use this data to validate if the result set has changed as part of the query tuning exercise. |

### ScheduledQueryRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `AUTO_TRIGGER_SUCCESS` |  |
| `AUTO_TRIGGER_FAILURE` |  |
| `MANUAL_TRIGGER_SUCCESS` |  |
| `MANUAL_TRIGGER_FAILURE` |  |

### ScheduledQueryRunSummary

- Kind: structure
- Run summary for the scheduled query

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationTime` | timestamp | no |  | InvocationTime for this run. This is the time at which the query is scheduled to run. Parameter `@scheduled_runtime` can be used in the query to get the value. |
| `TriggerTime` | timestamp | no |  | The actual time when the query was run. |
| `RunStatus` | [ScheduledQueryRunStatus](shapes-1.md#scheduledqueryrunstatus) | no |  | The status of a scheduled query run. |
| `ExecutionStats` | [ExecutionStats](shapes-1.md#executionstats) | no |  | Runtime statistics for a scheduled run. |
| `QueryInsightsResponse` | [ScheduledQueryInsightsResponse](shapes-1.md#scheduledqueryinsightsresponse) | no |  | Provides various insights and metrics related to the run summary of the scheduled query. |
| `ErrorReportLocation` | [ErrorReportLocation](shapes-1.md#errorreportlocation) | no |  | S3 location for error report. |
| `FailureReason` | string | no |  | Error message for the scheduled query in case of failure. You might have to look at the error report to get more detailed error reasons. |

### ScheduledQueryState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SelectColumn

- Kind: structure
- Details of the column that is returned by the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Name of the column. |
| `Type` | [Type](shapes-1.md#type) | no |  |  |
| `DatabaseName` | string | no |  | Database that has this column. |
| `TableName` | string | no |  | Table within the database that has this column. |
| `Aliased` | boolean | no |  | True, if the column name was aliased by the query. False otherwise. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded the service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SnsConfiguration

- Kind: structure
- Details on SNS that are required to send the notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes | length 1..2048 | SNS topic ARN that the scheduled query status notifications will be sent to. |

### Tag

- Kind: structure
- A tag is a label that you assign to a Timestream database and/or table. Each tag consists of a key and an optional value, both of which you define. Tags enable you to categorize databases and/or tables, for example, by purpose, owner, or environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the tag. Tag keys are case sensitive. |
| `Value` | string | yes | length 0..256 | The value of the tag. Tag values are case sensitive and can be null. |

### TargetConfiguration

- Kind: structure
- Configuration used for writing the output of a query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimestreamConfiguration` | [TimestreamConfiguration](shapes-1.md#timestreamconfiguration) | yes |  | Configuration needed to write data into the Timestream database and table. |

### TargetDestination

- Kind: structure
- Destination details to write data for a target data source. Current supported data source is Timestream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimestreamDestination` | [TimestreamDestination](shapes-1.md#timestreamdestination) | no |  | Query result destination details for Timestream data source. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled due to excessive requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TimeSeriesDataPoint

- Kind: structure
- The timeseries data type represents the values of a measure over time. A time series is an array of rows of timestamps and measure values, with rows sorted in ascending order of time. A TimeSeriesDataPoint is a single data point in the time series. It represents a tuple of (time, measure value) in a time series.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Time` | string | yes |  | The timestamp when the measure value was collected. |
| `Value` | [Datum](shapes-1.md#datum) | yes |  | The measure value for the data point. |

### TimestreamConfiguration

- Kind: structure
- Configuration to write data into Timestream database and table. This configuration allows the user to map the query result select columns into the destination table columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | Name of Timestream database to which the query result will be written. |
| `TableName` | string | yes |  | Name of Timestream table that the query result will be written to. The table should be within the same database that is provided in Timestream configuration. |
| `TimeColumn` | string | yes |  | Column from query result that should be used as the time column in destination table. Column type for this should be TIMESTAMP. |
| `DimensionMappings` | list<[DimensionMapping](shapes-1.md#dimensionmapping)> | yes |  | This is to allow mapping column(s) from the query result to the dimension in the destination table. |
| `MultiMeasureMappings` | [MultiMeasureMappings](shapes-1.md#multimeasuremappings) | no |  | Multi-measure mappings. |
| `MixedMeasureMappings` | list<[MixedMeasureMapping](shapes-1.md#mixedmeasuremapping)> | no | length 1.. | Specifies how to map measures to multi-measure records. |
| `MeasureNameColumn` | string | no |  | Name of the measure column. |

### TimestreamDestination

- Kind: structure
- Destination for scheduled query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no |  | Timestream database name. |
| `TableName` | string | no |  | Timestream table name. |

### Type

- Kind: structure
- Contains the data type of a column in a query result set. The data type can be scalar or complex. The supported scalar data types are integers, Boolean, string, double, timestamp, date, time, and intervals. The supported complex data types are arrays, rows, and timeseries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalarType` | [ScalarType](shapes-1.md#scalartype) | no |  | Indicates if the column is of type string, integer, Boolean, double, timestamp, date, time. For more information, see [Supported data types](https://docs.aws.amazon.com/timestream/latest/developerguide/supported-data-types.html). |
| `ArrayColumnInfo` | [ColumnInfo](shapes-1.md#columninfo) | no |  | Indicates if the column is an array. |
| `TimeSeriesMeasureValueColumnInfo` | [ColumnInfo](shapes-1.md#columninfo) | no |  | Indicates if the column is a timeseries data type. |
| `RowColumnInfo` | list<[ColumnInfo](shapes-1.md#columninfo)> | no |  | Indicates if the column is a row. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Invalid or malformed request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-query/service/2018-11-01/timestream-query-2018-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
