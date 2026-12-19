---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue operations (glue) (part 3/6)

## Signature / Usage

Operations of `glue` (sdkId `Glue`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetColumnStatisticsForTable`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSGlue.GetColumnStatisticsForTable
```

## Options / Props

### `GetColumnStatisticsForTable`

- Retrieves table statistics of columns.<br>The Identity and Access Management (IAM) permission required for this operation is `GetTable`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetColumnStatisticsForTable`
- CLI: `aws glue get-column-statistics-for-table`
- boto3: `get_column_statistics_for_table` (client `glue`)
- IAM actions: `glue:GetTable`

Request (`GetColumnStatisticsForTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `ColumnNames` | list<string> | yes | length 0..100 | A list of the column names. |

Response (`GetColumnStatisticsForTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ColumnStatisticsList` | list<[ColumnStatistics](shapes-5.md#columnstatistics)> |  | List of ColumnStatistics. |
| `Errors` | list<[ColumnError](shapes-2.md#columnerror)> |  | List of ColumnStatistics that failed to be retrieved. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetColumnStatisticsTaskRun`

- Get the associated metadata/information for a task run, given a task run ID.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetColumnStatisticsTaskRun`
- CLI: `aws glue get-column-statistics-task-run`
- boto3: `get_column_statistics_task_run` (client `glue`)
- IAM actions: `glue:GetColumnStatisticsTaskRun`

Request (`GetColumnStatisticsTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnStatisticsTaskRunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the particular column statistics task run. |

Response (`GetColumnStatisticsTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ColumnStatisticsTaskRun` | [ColumnStatisticsTaskRun](shapes-1.md#columnstatisticstaskrun) |  | A `ColumnStatisticsTaskRun` object representing the details of the column stats run. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetColumnStatisticsTaskRuns`

- Retrieves information about all runs associated with the specified table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetColumnStatisticsTaskRuns`
- CLI: `aws glue get-column-statistics-task-runs`
- boto3: `get_column_statistics_task_runs` (client `glue`)
- IAM actions: `glue:GetColumnStatisticsTaskRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetColumnStatisticsTaskRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default. |

Response (`GetColumnStatisticsTaskRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ColumnStatisticsTaskRuns` | list<[ColumnStatisticsTaskRun](shapes-1.md#columnstatisticstaskrun)> |  | A list of column statistics task runs. |
| `NextToken` | string |  | A continuation token, if not all task runs have yet been returned. |

Errors: [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetColumnStatisticsTaskSettings`

- Gets settings for a column statistics task.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetColumnStatisticsTaskSettings`
- CLI: `aws glue get-column-statistics-task-settings`
- boto3: `get_column_statistics_task_settings` (client `glue`)
- IAM actions: `glue:GetColumnStatisticsTaskSettings`

Request (`GetColumnStatisticsTaskSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table for which to retrieve column statistics. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default. |

Response (`GetColumnStatisticsTaskSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ColumnStatisticsTaskSettings` | [ColumnStatisticsTaskSettings](shapes-5.md#columnstatisticstasksettings) |  | A `ColumnStatisticsTaskSettings` object representing the settings for the column statistics task. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetConnection`

- Retrieves a connection definition from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetConnection`
- CLI: `aws glue get-connection`
- boto3: `get_connection` (client `glue`)
- IAM actions: `glue:GetConnection`

Request (`GetConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the connection resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection definition to retrieve. |
| `HidePassword` | boolean | no | model default `false` | Allows you to retrieve the connection metadata without returning the password. For instance, the Glue console uses this flag to retrieve the connection, and does not display the password. Set this parameter when the caller might not have permission to use the KMS key to decrypt the password, but it does have permission to access the rest of the connection properties. |
| `ApplyOverrideForComputeEnvironment` | [ComputeEnvironment](shapes-1.md#computeenvironment) | no |  | For connections that may be used in multiple services, specifies returning properties for the specified compute environment. |

Response (`GetConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connection` | [Connection](shapes-4.md#connection) |  | The requested connection definition. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetConnections`

- Retrieves a list of connection definitions from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetConnections`
- CLI: `aws glue get-connections`
- boto3: `get_connections` (client `glue`)
- IAM actions: `glue:GetConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the connections reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `Filter` | [GetConnectionsFilter](shapes-2.md#getconnectionsfilter) | no |  | A filter that controls which connections are returned. |
| `HidePassword` | boolean | no | model default `false` | Allows you to retrieve the connection metadata without returning the password. For instance, the Glue console uses this flag to retrieve the connection, and does not display the password. Set this parameter when the caller might not have permission to use the KMS key to decrypt the password, but it does have permission to access the rest of the connection properties. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of connections to return in one response. |

Response (`GetConnectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionList` | list<[Connection](shapes-4.md#connection)> |  | A list of requested connection definitions. |
| `NextToken` | string |  | A continuation token, if the list of connections returned does not include the last of the filtered connections. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetCrawler`

- Retrieves metadata for a specified crawler.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCrawler`
- CLI: `aws glue get-crawler`
- boto3: `get_crawler` (client `glue`)
- IAM actions: `glue:GetCrawler`

Request (`GetCrawlerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler to retrieve metadata for. |

Response (`GetCrawlerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Crawler` | [Crawler](shapes-6.md#crawler) |  | The metadata for the specified crawler. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetCrawlerMetrics`

- Retrieves metrics about specified crawlers.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCrawlerMetrics`
- CLI: `aws glue get-crawler-metrics`
- boto3: `get_crawler_metrics` (client `glue`)
- IAM actions: `glue:GetCrawlerMetrics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetCrawlerMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerNameList` | list<string> | no | length 0..100 | A list of the names of crawlers about which to retrieve metrics. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of a list to return. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`GetCrawlerMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CrawlerMetricsList` | list<[CrawlerMetrics](shapes-1.md#crawlermetrics)> |  | A list of metrics for the specified crawler. |
| `NextToken` | string |  | A continuation token, if the returned list does not contain the last metric available. |

Errors: [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetCrawlers`

- Retrieves metadata for all crawlers defined in the customer account.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCrawlers`
- CLI: `aws glue get-crawlers`
- boto3: `get_crawlers` (client `glue`)
- IAM actions: `glue:GetCrawlers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetCrawlersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The number of crawlers to return on each call. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |

Response (`GetCrawlersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Crawlers` | list<[Crawler](shapes-6.md#crawler)> |  | A list of crawler metadata. |
| `NextToken` | string |  | A continuation token, if the returned list has not reached the end of those defined in this customer account. |

Errors: [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetCustomEntityType`

- Retrieves the details of a custom pattern by specifying its name.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCustomEntityType`
- CLI: `aws glue get-custom-entity-type`
- boto3: `get_custom_entity_type` (client `glue`)
- IAM actions: `glue:GetCustomEntityType`

Request (`GetCustomEntityTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the custom pattern that you want to retrieve. |

Response (`GetCustomEntityTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the custom pattern that you retrieved. |
| `RegexString` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A regular expression string that is used for detecting sensitive data in a custom pattern. |
| `ContextWords` | list<string> | length 1..20 | A list of context words if specified when you created the custom pattern. If none of these context words are found within the vicinity of the regular expression the data will not be detected as sensitive data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDashboardUrl`

- Retrieves the URL for the Spark monitoring dashboard for a Glue resource.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDashboardUrl`
- CLI: `aws glue get-dashboard-url`
- boto3: `get_dashboard_url` (client `glue`)
- IAM actions: `glue:GetDashboardUrl`
- Read-only

Request (`GetDashboardUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the resource for which to retrieve the dashboard URL. |
| `ResourceType` | [GlueResourceType](shapes-2.md#glueresourcetype) | yes |  | The type of the resource. Valid values are `SESSION` and `JOB`. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request. |

Response (`GetDashboardUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Url` | string | length 0..40000; sensitive | The URL for the Spark monitoring dashboard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception)

### `GetDataCatalogEncryptionSettings`

- Retrieves the security configuration for a specified catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataCatalogEncryptionSettings`
- CLI: `aws glue get-data-catalog-encryption-settings`
- boto3: `get_data_catalog_encryption_settings` (client `glue`)
- IAM actions: `glue:GetDataCatalogEncryptionSettings`

Request (`GetDataCatalogEncryptionSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog to retrieve the security configuration for. If none is provided, the Amazon Web Services account ID is used by default. |

Response (`GetDataCatalogEncryptionSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataCatalogEncryptionSettings` | [DataCatalogEncryptionSettings](shapes-2.md#datacatalogencryptionsettings) |  | The requested security configuration. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataCatalogExportConfiguration`

- Retrieves the current export configuration for the Glue Data Catalog. The export configuration controls whether catalog metadata is exported to S3 Tables.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataCatalogExportConfiguration`
- CLI: `aws glue get-data-catalog-export-configuration`
- boto3: `get_data_catalog_export_configuration` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetDataCatalogExportConfigurationInput`):

(no members)

Response (`GetDataCatalogExportConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreatedAt` | timestamp |  | The timestamp at which the export configuration was created. |
| `UpdatedAt` | timestamp |  | The timestamp at which the export configuration was last updated. |
| `S3TablesConfiguration` | [S3TablesConfigurationResult](shapes-5.md#s3tablesconfigurationresult) |  | The S3 Tables configuration for the export, including the table bucket that holds the exported catalog metadata and its encryption configuration. |
| `Assets` | [AssetsExportResult](shapes-5.md#assetsexportresult) |  | The export setting and current export state for asset metadata. |
| `Lineage` | [LineageExportResult](shapes-5.md#lineageexportresult) |  | The export setting and current export state for lineage events. |
| `DataQuality` | [DataQualityExportResult](shapes-5.md#dataqualityexportresult) |  | The export setting and current export state for data quality results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetDataQualityEvaluationConfig`

- Retrieves a data quality evaluation configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityEvaluationConfig`
- CLI: `aws glue get-data-quality-evaluation-config`
- boto3: `get_data_quality_evaluation_config` (client `glue`)
- IAM actions: `glue:GetDataQualityEvaluationConfig`

Request (`GetDataQualityEvaluationConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration. |

Response (`GetDataQualityEvaluationConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) |  | The evaluation run mode of the configuration's results, which is `EVALUATION_CONFIG`. |
| `CreatedOn` | timestamp |  | The time when the configuration was created. |
| `LastModifiedOn` | timestamp |  | The time when the configuration was last modified. |
| `Level` | [DataQualityEvaluationConfigLevel](shapes-1.md#dataqualityevaluationconfiglevel) |  | The Glue Data Catalog hierarchical level that the configuration applies to. |
| `DataSource` | [DataQualityEvaluationConfigDataSource](shapes-1.md#dataqualityevaluationconfigdatasource) |  | The catalog, database, or table that the configuration applies to. |
| `RulesetName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality ruleset that tables are evaluated with. |
| `ManagedRulesetName` | [DataQualityEvaluationConfigManagedRuleset](shapes-2.md#dataqualityevaluationconfigmanagedruleset) |  | The built-in ruleset that tables are evaluated with. |
| `Triggers` | list<[DataQualityEvaluationConfigTrigger](shapes-2.md#dataqualityevaluationconfigtrigger)> | length 1..3 | When the configuration evaluates tables:<br>ONCE<br>Each table is evaluated one time, including when tables are added to a database or catalog.<br>SCHEDULE<br>Each table is evaluated on the cron or rate expression in `ScheduleExpression`.<br>METADATA_CHANGE<br>A table is evaluated whenever its Glue Data Catalog metadata changes. |
| `ScheduleExpression` | string | length 1..256 | The cron or rate expression, in UTC, for the `SCHEDULE` trigger. |
| `StartAt` | timestamp |  | The time from which the schedule runs, inclusive. |
| `EndAt` | timestamp |  | The time at which the schedule stops running, exclusive. |
| `PauseRuns` | boolean |  | Specifies whether evaluations are paused. |
| `Role` | string |  | The Amazon Resource Name (ARN) of the IAM role that evaluation runs assume. |
| `NumberOfWorkers` | integer |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `AdditionalRunOptions` | [DataQualityEvaluationConfigAdditionalRunOptions](shapes-4.md#dataqualityevaluationconfigadditionalrunoptions) |  | Additional run options you can specify for an evaluation run. |
| `AdditionalDataSources` | map<string, [DataSource](shapes-2.md#datasource)> |  | A map of reference strings to additional data sources you can specify for an evaluation run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataQualityModel`

- Retrieve the training status of the model along with more information (CompletedOn, StartedOn, FailureReason).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityModel`
- CLI: `aws glue get-data-quality-model`
- boto3: `get_data_quality_model` (client `glue`)
- IAM actions: `glue:GetDataQualityModel`

Request (`GetDataQualityModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `ProfileId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID. |

Response (`GetDataQualityModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [DataQualityModelStatus](shapes-2.md#dataqualitymodelstatus) |  | The training status of the data quality model. |
| `StartedOn` | timestamp |  | The timestamp when the data quality model training started. |
| `CompletedOn` | timestamp |  | The timestamp when the data quality model training completed. |
| `FailureReason` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The training failure reason. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataQualityModelResult`

- Retrieve a statistic's predictions for a given Profile ID.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityModelResult`
- CLI: `aws glue get-data-quality-model-result`
- boto3: `get_data_quality_model_result` (client `glue`)
- IAM actions: `glue:GetDataQualityModelResult`

Request (`GetDataQualityModelResultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatisticId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `ProfileId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID. |

Response (`GetDataQualityModelResultResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CompletedOn` | timestamp |  | The timestamp when the data quality model training completed. |
| `Model` | list<[StatisticModelResult](shapes-5.md#statisticmodelresult)> |  | A list of `StatisticModelResult` |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataQualityResult`

- Retrieves the result of a data quality rule evaluation.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityResult`
- CLI: `aws glue get-data-quality-result`
- boto3: `get_data_quality_result` (client `glue`)
- IAM actions: `glue:GetDataQualityResult`

Request (`GetDataQualityResultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique result ID for the data quality result. |

Response (`GetDataQualityResultResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique result ID for the data quality result. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) |  | How the evaluation run that produced the result started: `ON_DEMAND` for a run started by `StartDataQualityRulesetEvaluationRun`, or `EVALUATION_CONFIG` for a run started by a data quality evaluation configuration. Not returned for results that no evaluation run produced, such as results from any ETL job. |
| `DataQualityEvaluationConfig` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration that started the evaluation run, returned when `EvaluationRunMode` is `EVALUATION_CONFIG`. |
| `ProfileId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID for the data quality result. |
| `Score` | double | range 0.0..1.0 | An aggregate data quality score. Represents the ratio of rules that passed to the total number of rules. |
| `DataSource` | [DataSource](shapes-2.md#datasource) |  | The table associated with the data quality result, if any. |
| `RulesetName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset associated with the data quality result. |
| `EvaluationContext` | string |  | In the context of a job in Glue Studio, each node in the canvas is typically assigned some sort of name and data quality nodes will have names. In the case of multiple nodes, the `evaluationContext` can differentiate the nodes. |
| `StartedOn` | timestamp |  | The date and time when the run for this data quality result started. |
| `CompletedOn` | timestamp |  | The date and time when the run for this data quality result was completed. |
| `JobName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job name associated with the data quality result, if any. |
| `JobRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job run ID associated with the data quality result, if any. |
| `RulesetEvaluationRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run ID associated with the ruleset evaluation. |
| `RuleResults` | list<[DataQualityRuleResult](shapes-2.md#dataqualityruleresult)> | length 0..2000 | A list of `DataQualityRuleResult` objects representing the results for each rule. |
| `AnalyzerResults` | list<[DataQualityAnalyzerResult](shapes-2.md#dataqualityanalyzerresult)> | length 0..2000 | A list of `DataQualityAnalyzerResult` objects representing the results for each analyzer. |
| `Observations` | list<[DataQualityObservation](shapes-3.md#dataqualityobservation)> | length 0..50 | A list of `DataQualityObservation` objects representing the anomaly detection observations generated after evaluating the rules and analyzers. |
| `AggregatedMetrics` | [DataQualityAggregatedMetrics](shapes-1.md#dataqualityaggregatedmetrics) |  | A summary of `DataQualityAggregatedMetrics` objects showing the total counts of processed rows and rules, including their pass/fail statistics based on row-level results. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataQualityResultV2`

- Retrieves the result of a data quality rule evaluation published from any supported data platform.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityResultV2`
- CLI: `aws glue get-data-quality-result-v2`
- boto3: `get_data_quality_result_v2` (client `glue`)
- IAM actions: `glue:GetDataQualityResult`

Request (`GetDataQualityResultV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique result ID for the data quality result. |

Response (`GetDataQualityResultV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique result ID for the data quality result. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) |  | How the evaluation run that produced the result started: `ON_DEMAND` for a run started by `StartDataQualityRulesetEvaluationRun`, or `EVALUATION_CONFIG` for a run started by a data quality evaluation configuration. Not returned for results that no evaluation run produced, such as results from any ETL job. |
| `DataQualityEvaluationConfig` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration that started the evaluation run, returned when `EvaluationRunMode` is `EVALUATION_CONFIG`. |
| `DataSource` | [DataSource](shapes-2.md#datasource) |  | The table associated with the data quality result, if any. |
| `ProfileId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID for the data quality result. |
| `Dimensions` | map<string, string> | length 1..10 | A map of platform-specific identifiers, such as cluster, application, workgroup, or project IDs, that identify where the data quality evaluation ran. |
| `Tags` | map<string, string> | length 1..5 | A map of tags associated with the data quality result. |
| `ExecutionStartedOn` | timestamp |  | The date and time when this data quality run started. |
| `ExecutionCompletedOn` | timestamp |  | The date and time when this data quality run completed. |
| `ResultPublishedOn` | timestamp |  | The date and time when this data quality result was published. |
| `Score` | double | range 0.0..1.0 | An aggregate data quality score. Represents the ratio of rules that passed to the total number of rules. |
| `RuleResults` | list<[DataQualityRuleResult](shapes-2.md#dataqualityruleresult)> | length 0..2000 | A list of `DataQualityRuleResult` objects representing the results for each rule. |
| `AnalyzerResults` | list<[DataQualityAnalyzerResult](shapes-2.md#dataqualityanalyzerresult)> | length 0..2000 | A list of `DataQualityAnalyzerResult` objects representing the results for each analyzer. |
| `Observations` | list<[DataQualityObservation](shapes-3.md#dataqualityobservation)> | length 0..50 | A list of `DataQualityObservation` objects representing the anomaly detection observations generated after evaluating the rules and analyzers. |
| `EvaluationContext` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The evaluation context for the data quality result. This value identifies a specific data quality result, or a series of related results, within a run. |
| `Descriptors` | map<string, string> | length 0..10 | A map of user-provided descriptors that add contextual metadata and configuration to the data quality result, such as database name, table name, team, or environment. |
| `AggregatedMetrics` | [DataQualityAggregatedMetrics](shapes-1.md#dataqualityaggregatedmetrics) |  | A summary of `DataQualityAggregatedMetrics` objects showing the total counts of processed rows and rules, including their pass/fail statistics based on row-level results. |
| `RulesetName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset associated with the data quality result. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataQualityRuleRecommendationRun`

- Gets the specified recommendation run that was used to generate rules.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityRuleRecommendationRun`
- CLI: `aws glue get-data-quality-rule-recommendation-run`
- boto3: `get_data_quality_rule_recommendation_run` (client `glue`)
- IAM actions: `glue:GetDataQualityRuleRecommendationRun`

Request (`GetDataQualityRuleRecommendationRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |

Response (`GetDataQualityRuleRecommendationRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |
| `DataSource` | [DataSource](shapes-2.md#datasource) |  | The data source (an Glue table) associated with this run. |
| `Role` | string |  | The IAM role that Glue assumes to access resources for the run. |
| `NumberOfWorkers` | integer |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) |  | The status for this run. |
| `ErrorString` | string |  | The error strings that are associated with the run. |
| `StartedOn` | timestamp |  | The date and time when this run started. |
| `LastModifiedOn` | timestamp |  | A timestamp. The last point in time when this data quality rule recommendation run was modified. |
| `CompletedOn` | timestamp |  | The date and time when this run was completed. |
| `ExecutionTime` | integer | model default `0` | The amount of time (in seconds) that the run consumed resources. |
| `RecommendedRuleset` | string | length 1..65536 | When a start rule recommendation run completes, it creates a recommended ruleset (a set of rules). This member has those rules in Data Quality Definition Language (DQDL) format. |
| `CreatedRulesetName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset that was created by the run. |
| `DataQualitySecurityConfiguration` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration created with the data quality encryption option. |
| `AdditionalRunOptions` | [DataQualityRuleRecommendationRunAdditionalRunOptions](shapes-2.md#dataqualityrulerecommendationrunadditionalrunoptions) |  | Additional run options you can specify for a recommendation run. |
| `RecommendationMode` | [RecommendationMode](shapes-4.md#recommendationmode) |  | The mode that Glue Data Quality uses to recommend rules.<br>The default is `BASIC`. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataQualityRuleset`

- Returns an existing ruleset by identifier or name.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityRuleset`
- CLI: `aws glue get-data-quality-ruleset`
- boto3: `get_data_quality_ruleset` (client `glue`)
- IAM actions: `glue:GetDataQualityRuleset`

Request (`GetDataQualityRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset. |

Response (`GetDataQualityRulesetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the ruleset. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the ruleset. |
| `Ruleset` | string | length 1..65536 | A Data Quality Definition Language (DQDL) ruleset. For more information, see the Glue developer guide. |
| `TargetTable` | [DataQualityTargetTable](shapes-2.md#dataqualitytargettable) |  | The name and database name of the target table. |
| `CreatedOn` | timestamp |  | A timestamp. The time and date that this data quality ruleset was created. |
| `LastModifiedOn` | timestamp |  | A timestamp. The last point in time when this data quality ruleset was modified. |
| `RecommendationRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | When a ruleset was created from a recommendation run, this run ID is generated to link the two together. |
| `DataQualitySecurityConfiguration` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration created with the data quality encryption option. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataQualityRulesetEvaluationRun`

- Retrieves a specific run where a ruleset is evaluated against a data source.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataQualityRulesetEvaluationRun`
- CLI: `aws glue get-data-quality-ruleset-evaluation-run`
- boto3: `get_data_quality_ruleset_evaluation_run` (client `glue`)
- IAM actions: `glue:GetDataQualityRulesetEvaluationRun`

Request (`GetDataQualityRulesetEvaluationRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |

Response (`GetDataQualityRulesetEvaluationRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |
| `DataSource` | [DataSource](shapes-2.md#datasource) |  | The data source (an Glue table) associated with this evaluation run. |
| `Role` | string |  | An IAM role supplied to encrypt the results of the run. |
| `NumberOfWorkers` | integer |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `AdditionalRunOptions` | [DataQualityEvaluationRunAdditionalRunOptions](shapes-4.md#dataqualityevaluationrunadditionalrunoptions) |  | Additional run options you can specify for an evaluation run. |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) |  | The status for this run. |
| `ErrorString` | string |  | The error strings that are associated with the run. |
| `StartedOn` | timestamp |  | The date and time when this run started. |
| `LastModifiedOn` | timestamp |  | A timestamp. The last point in time when this data quality rule recommendation run was modified. |
| `CompletedOn` | timestamp |  | The date and time when this run was completed. |
| `ExecutionTime` | integer | model default `0` | The amount of time (in seconds) that the run consumed resources. |
| `RulesetNames` | list<string> | length 1..10 | A list of ruleset names for the run. Currently, this parameter takes only one Ruleset name. |
| `ResultIds` | list<string> | length 1..10 | A list of result IDs for the data quality results for the run. |
| `AdditionalDataSources` | map<string, [DataSource](shapes-2.md#datasource)> |  | A map of reference strings to additional data sources you can specify for an evaluation run. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDatabase`

- Retrieves the definition of a specified database.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDatabase`
- CLI: `aws glue get-database`
- boto3: `get_database` (client `glue`)
- IAM actions: `glue:GetDatabase`

Request (`GetDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the database resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database to retrieve. For Hive compatibility, this should be all lowercase. |

Response (`GetDatabaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Database` | [Database](shapes-4.md#database) |  | The definition of the specified database in the Data Catalog. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDatabases`

- Retrieves all databases defined in a given Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDatabases`
- CLI: `aws glue get-databases`
- boto3: `get_databases` (client `glue`)
- IAM actions: `glue:GetDatabases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetDatabasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog from which to retrieve `Databases`. If none is provided, the Amazon Web Services account ID is used by default. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of databases to return in one response. |
| `ResourceShareType` | [ResourceShareType](shapes-4.md#resourcesharetype) | no |  | Allows you to specify that you want to list the databases shared with your account. The allowable values are `FEDERATED`, `FOREIGN` or `ALL`.<br>- If set to `FEDERATED`, will list the federated databases (referencing an external entity) shared with your account.<br>- If set to `FOREIGN`, will list the databases shared with your account.<br>- If set to `ALL`, will list the databases shared with your account, as well as the databases in yor local account. |
| `AttributesToGet` | list<[DatabaseAttributes](shapes-2.md#databaseattributes)> | no |  | Specifies the database fields returned by the `GetDatabases` call. This parameter doesn’t accept an empty list. The request must include the `NAME`. |

Response (`GetDatabasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatabaseList` | list<[Database](shapes-4.md#database)> |  | A list of `Database` objects from the specified catalog. |
| `NextToken` | string |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDataflowGraph`

- Transforms a Python script into a directed acyclic graph (DAG).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDataflowGraph`
- CLI: `aws glue get-dataflow-graph`
- boto3: `get_dataflow_graph` (client `glue`)
- IAM actions: `glue:GetDataflowGraph`

Request (`GetDataflowGraphRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PythonScript` | string | no |  | The Python script to transform. |

Response (`GetDataflowGraphResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DagNodes` | list<[CodeGenNode](shapes-1.md#codegennode)> |  | A list of the nodes in the resulting DAG. |
| `DagEdges` | list<[CodeGenEdge](shapes-1.md#codegenedge)> |  | A list of the edges in the resulting DAG. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDevEndpoint`

- Retrieves information about a specified development endpoint.<br>Note:<br>When you create a development endpoint in a virtual private cloud (VPC), Glue returns only a private IP address, and the public IP address field is not populated. When you create a non-VPC development endpoint, Glue returns only a public IP address.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDevEndpoint`
- CLI: `aws glue get-dev-endpoint`
- boto3: `get_dev_endpoint` (client `glue`)
- IAM actions: `glue:GetDevEndpoint`

Request (`GetDevEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes |  | Name of the `DevEndpoint` to retrieve information for. |

Response (`GetDevEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DevEndpoint` | [DevEndpoint](shapes-6.md#devendpoint) |  | A `DevEndpoint` definition. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetDevEndpoints`

- Retrieves all the development endpoints in this Amazon Web Services account.<br>Note:<br>When you create a development endpoint in a virtual private cloud (VPC), Glue returns only a private IP address and the public IP address field is not populated. When you create a non-VPC development endpoint, Glue returns only a public IP address.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetDevEndpoints`
- CLI: `aws glue get-dev-endpoints`
- boto3: `get_dev_endpoints` (client `glue`)
- IAM actions: `glue:GetDevEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetDevEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum size of information to return. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`GetDevEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DevEndpoints` | list<[DevEndpoint](shapes-6.md#devendpoint)> |  | A list of `DevEndpoint` definitions. |
| `NextToken` | string |  | A continuation token, if not all `DevEndpoint` definitions have yet been returned. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetEntityRecords`

- This API is used to query preview data from a given connection type or from a native Amazon S3 based Glue Data Catalog.<br>Returns records as an array of JSON blobs. Each record is formatted using Jackson JsonNode based on the field type defined by the `DescribeEntity` API.<br>Spark connectors generate schemas according to the same data type mapping as in the `DescribeEntity` API. Spark connectors convert data to the appropriate data types matching the schema when returning rows.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetEntityRecords`
- CLI: `aws glue get-entity-records`
- boto3: `get_entity_records` (client `glue`)
- IAM actions: `glue:GetEntityRecords`

Request (`GetEntityRecordsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection that contains the connection type credentials. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID of the catalog that contains the connection. This can be null, By default, the Amazon Web Services Account ID is the catalog ID. |
| `EntityName` | string | yes |  | Name of the entity that we want to query the preview data from the given connection type. |
| `NextToken` | string | no | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, included if this is a continuation call. |
| `DataStoreApiVersion` | string | no | length 1..256; pattern `^[a-zA-Z0-9.-]*$` | The API version of the SaaS connector. |
| `ConnectionOptions` | map<string, string> | no | length 0..100 | Connector options that are required to query the data. |
| `FilterPredicate` | string | no | length 1..100000 | A filter predicate that you can apply in the query request. |
| `Limit` | long | yes | range 1..1000 | Limits the number of records fetched with the request. |
| `OrderBy` | string | no |  | A parameter that orders the response preview data. |
| `SelectedFields` | list<string> | no | length 1..1000 | List of fields that we want to fetch as part of preview data. |

Response (`GetEntityRecordsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Records` | list<document> | sensitive | A list of the requested objects. |
| `NextToken` | string | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `GetFormType`

- Retrieves a form type in Glue Data Catalog by its identifier.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetFormType`
- CLI: `aws glue get-form-type`
- boto3: `get_form_type` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetFormTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type to retrieve. |

Response (`GetFormTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type. |
| `Name` | string | length 1..128; pattern `^[A-Z]\w*$` | The name of the form type. |
| `Schema` | string | length 1..100000 | The Smithy IDL schema of the form type. |
| `UpdatedAt` | timestamp |  | The timestamp at which the form type was last updated. This value is not returned for built-in form types. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetGlossary`

- Retrieves a business glossary in Glue Data Catalog by its identifier.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetGlossary`
- CLI: `aws glue get-glossary`
- boto3: `get_glossary` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetGlossaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary to retrieve. |

Response (`GetGlossaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary. |
| `Name` | string | length 1..256 | The name of the glossary. |
| `Description` | string | length 1..2048 | The description of the glossary. |
| `CreatedAt` | timestamp |  | The timestamp at which the glossary was created. |
| `UpdatedAt` | timestamp |  | The timestamp at which the glossary was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetGlossaryTerm`

- Retrieves a glossary term in Glue Data Catalog by its identifier.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetGlossaryTerm`
- CLI: `aws glue get-glossary-term`
- boto3: `get_glossary_term` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetGlossaryTermRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary term to retrieve. |

Response (`GetGlossaryTermResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary term. |
| `GlossaryId` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary containing this term. |
| `Name` | string | length 1..256 | The name of the glossary term. |
| `ShortDescription` | string | length 1..1024 | The short description of the glossary term. |
| `LongDescription` | string | length 1..4096 | The long description of the glossary term. |
| `CreatedAt` | timestamp |  | The timestamp at which the glossary term was created. |
| `UpdatedAt` | timestamp |  | The timestamp at which the glossary term was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetGlueIdentityCenterConfiguration`

- Retrieves the current Glue Identity Center configuration details, including the associated Identity Center instance and application information.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetGlueIdentityCenterConfiguration`
- CLI: `aws glue get-glue-identity-center-configuration`
- boto3: `get_glue_identity_center_configuration` (client `glue`)
- IAM actions: `glue:GetGlueIdentityCenterConfiguration`

Request (`GetGlueIdentityCenterConfigurationRequest`):

(no members)

Response (`GetGlueIdentityCenterConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationArn` | string | length 10..1224 | The Amazon Resource Name (ARN) of the Identity Center application associated with the Glue configuration. |
| `InstanceArn` | string | length 10..1224 | The Amazon Resource Name (ARN) of the Identity Center instance associated with the Glue configuration. |
| `Scopes` | list<string> |  | A list of Identity Center scopes that define the permissions and access levels for the Glue configuration. |
| `UserBackgroundSessionsEnabled` | boolean |  | Indicates whether users can run background sessions when using Identity Center authentication with Glue services. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetIntegrationResourceProperty`

- This API is used for fetching the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN (for the target)
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetIntegrationResourceProperty`
- CLI: `aws glue get-integration-resource-property`
- boto3: `get_integration_resource_property` (client `glue`)
- IAM actions: `glue:GetIntegrationResourceProperty`

Request (`GetIntegrationResourcePropertyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |

Response (`GetIntegrationResourcePropertyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `ResourcePropertyArn` | string | length 1..512 | The resource ARN created through this create API. The format is something like arn:aws:glue:\<region>:\<account_id>:integrationresourceproperty/\* |
| `SourceProcessingProperties` | [SourceProcessingProperties](shapes-5.md#sourceprocessingproperties) |  | The resource properties associated with the integration source. |
| `TargetProcessingProperties` | [TargetProcessingProperties](shapes-6.md#targetprocessingproperties) |  | The resource properties associated with the integration target. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `GetIntegrationTableProperties`

- This API is used to retrieve optional override properties for the tables that need to be replicated. These properties can include properties for filtering and partition for source and target tables.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetIntegrationTableProperties`
- CLI: `aws glue get-integration-table-properties`
- boto3: `get_integration_table_properties` (client `glue`)
- IAM actions: `glue:GetIntegrationTableProperties`

Request (`GetIntegrationTablePropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the target table for which to retrieve integration table properties. Currently, this API only supports retrieving properties for target tables, and the provided ARN should be the ARN of the target table in the Glue Data Catalog. Support for retrieving integration table properties for source connections (using the connection ARN) is not yet implemented and will be added in a future release. |
| `TableName` | string | yes | length 1..128 | The name of the table to be replicated. |

Response (`GetIntegrationTablePropertiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 1..512 | The Amazon Resource Name (ARN) of the target table for which to retrieve integration table properties. Currently, this API only supports retrieving properties for target tables, and the provided ARN should be the ARN of the target table in the Glue Data Catalog. Support for retrieving integration table properties for source connections (using the connection ARN) is not yet implemented and will be added in a future release. |
| `TableName` | string | length 1..128 | The name of the table to be replicated. |
| `SourceTableConfig` | [SourceTableConfig](shapes-5.md#sourcetableconfig) |  | A structure for the source table configuration. |
| `TargetTableConfig` | [TargetTableConfig](shapes-6.md#targettableconfig) |  | A structure for the target table configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `GetJob`

- Retrieves an existing job definition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetJob`
- CLI: `aws glue get-job`
- boto3: `get_job` (client `glue`)
- IAM actions: `glue:GetJob`, `iam:PassRole`

Request (`GetJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition to retrieve. |

Response (`GetJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Job` | [Job](shapes-7.md#job) |  | The requested job definition. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetJobBookmark`

- Returns information on a job bookmark entry.<br>For more information about enabling and using job bookmarks, see:<br>- [Tracking processed data using job bookmarks](https://docs.aws.amazon.com/glue/latest/dg/monitor-continuations.html)<br>- [Job parameters used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html)<br>- [Job structure](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-jobs-job.html#aws-glue-api-jobs-job-Job)
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetJobBookmark`
- CLI: `aws glue get-job-bookmark`
- boto3: `get_job_bookmark` (client `glue`)
- IAM actions: `glue:GetJobBookmark`

Request (`GetJobBookmarkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes |  | The name of the job in question. |
| `RunId` | string | no |  | The unique run identifier associated with this job run. |

Response (`GetJobBookmarkResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobBookmarkEntry` | [JobBookmarkEntry](shapes-3.md#jobbookmarkentry) |  | A structure that defines a point that a job can resume processing. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `GetJobRun`

- Retrieves the metadata for a given job run. Job run history is accessible for 365 days for your workflow and job run.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetJobRun`
- CLI: `aws glue get-job-run`
- boto3: `get_job_run` (client `glue`)
- IAM actions: `glue:GetJobRun`

Request (`GetJobRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the job definition being run. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the job run. |
| `PredecessorsIncluded` | boolean | no | model default `false` | True if a list of predecessor runs should be returned. |

Response (`GetJobRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobRun` | [JobRun](shapes-7.md#jobrun) |  | The requested job-run metadata. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetJobRuns`

- Retrieves metadata for all runs of a given job definition.<br>`GetJobRuns` returns the job runs in chronological order, with the newest jobs returned first.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetJobRuns`
- CLI: `aws glue get-job-runs`
- boto3: `get_job_runs` (client `glue`)
- IAM actions: `glue:GetJobRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobRuns`, pageSize `MaxResults`

Request (`GetJobRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition for which to retrieve all job runs. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `MaxResults` | integer | no | range 1..200 | The maximum size of the response. |

Response (`GetJobRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobRuns` | list<[JobRun](shapes-7.md#jobrun)> |  | A list of job-run metadata objects. |
| `NextToken` | string |  | A continuation token, if not all requested job runs have been returned. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetJobUpgradeAnalysis`

- Retrieves the current status and results of an upgrade analysis.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetJobUpgradeAnalysis`
- CLI: `aws glue get-job-upgrade-analysis`
- boto3: `get_job_upgrade_analysis` (client `glue`)
- IAM actions: `glue:GetJobUpgradeAnalysis`
- Read-only

Request (`GetJobUpgradeAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisId` | string | yes | length 39..39; pattern `^ja-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the upgrade analysis to retrieve. |
| `jobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job associated with the analysis. |

Response (`GetJobUpgradeAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job associated with this analysis. |
| `analysisId` | string | length 39..39; pattern `^ja-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the upgrade analysis. |
| `status` | [Status](shapes-5.md#status) |  | The current status of the analysis. |
| `sourceVersion` | string |  | The Glue version the job was running before the upgrade, for example `4.0`. |
| `targetVersion` | string |  | The Glue version the job will be upgraded to, for example `6.0`. |
| `analysisType` | [AnalysisType](shapes-1.md#analysistype) |  | The type of upgrade analysis. For auto-upgrade jobs, this value is `AUTO_UPGRADE`. |
| `autoUpgradeEvaluationSummary` | string |  | A presigned URL for downloading the auto upgrade evaluation summary for the analysis. Available once the analysis reaches a terminal status (`SUCCEEDED` or `FAILED`). The URL expires after 1 hour. Calling `GetJobUpgradeAnalysis` again returns a new URL. |
| `errorMessage` | string |  | The reason the analysis did not complete. |
| `autoUpgradeEligibilitySummary` | string |  | A presigned URL for downloading the auto upgrade eligibility summary, which lists the compatibility results for the job. Available once the analysis reaches `WAITING_FOR_CONSENT` and in all subsequent states. The URL expires after 1 hour. Calling `GetJobUpgradeAnalysis` again returns a new URL. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception)

### `GetJobs`

- Retrieves all current job definitions.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetJobs`
- CLI: `aws glue get-jobs`
- boto3: `get_jobs` (client `glue`)
- IAM actions: `glue:GetJobs`, `iam:PassRole`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Jobs`, pageSize `MaxResults`

Request (`GetJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of the response. |

Response (`GetJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Jobs` | list<[Job](shapes-7.md#job)> |  | A list of job definitions. |
| `NextToken` | string |  | A continuation token, if not all job definitions have yet been returned. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetLineageNode`

- Retrieves a lineage node from the Glue Data Catalog, with the nodes immediately upstream and downstream of it. A node represents one dataset or one run in the lineage graph.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetLineageNode`
- CLI: `aws glue get-lineage-node`
- boto3: `get_lineage_node` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetLineageNodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2150 | The identifier of the lineage node that you want to get. Both a lineage node identifier and the `SourceIdentifier` of the lineage node are supported. |

Response (`GetLineageNodeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36 | The ID of the lineage node. |
| `TypeName` | string | length 1..256 | The name of the type of the specified lineage node. |
| `SourceIdentifier` | string | length 0..2150 | The source identifier of the lineage node, such as the ARN of a Data Catalog table. |
| `EventTimestamp` | timestamp |  | The timestamp of the event described in the lineage node. |
| `Name` | string | length 0..256 | The name of the lineage node. |
| `Description` | string | length 1..2048 | The description of the lineage node. |
| `UpstreamNodes` | list<[LineageNodeReference](shapes-3.md#lineagenodereference)> | length 0..250 | The upstream nodes of the specified lineage node. |
| `DownstreamNodes` | list<[LineageNodeReference](shapes-3.md#lineagenodereference)> | length 0..250 | The downstream nodes of the specified lineage node. |
| `FormsOutput` | list<[LineageForm](shapes-3.md#lineageform)> |  | The metadata of the specified lineage node, as a list of forms. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetMLTaskRun`

- Gets details for a specific task run on a machine learning transform. Machine learning task runs are asynchronous tasks that Glue runs on your behalf as part of various machine learning workflows. You can check the stats of any task run by calling `GetMLTaskRun` with the `TaskRunID` and its parent transform's `TransformID`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetMLTaskRun`
- CLI: `aws glue get-ml-task-run`
- boto3: `get_ml_task_run` (client `glue`)
- IAM actions: `glue:GetMLTaskRun`

Request (`GetMLTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |
| `TaskRunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the task run. |

Response (`GetMLTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the task run. |
| `TaskRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) |  | The status for this task run. |
| `LogGroupName` | string |  | The names of the log groups that are associated with the task run. |
| `Properties` | [TaskRunProperties](shapes-6.md#taskrunproperties) |  | The list of properties that are associated with the task run. |
| `ErrorString` | string |  | The error strings that are associated with the task run. |
| `StartedOn` | timestamp |  | The date and time when this task run started. |
| `LastModifiedOn` | timestamp |  | The date and time when this task run was last modified. |
| `CompletedOn` | timestamp |  | The date and time when this task run was completed. |
| `ExecutionTime` | integer | model default `0` | The amount of time (in seconds) that the task run consumed resources. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetMLTaskRuns`

- Gets a list of runs for a machine learning transform. Machine learning task runs are asynchronous tasks that Glue runs on your behalf as part of various machine learning workflows. You can get a sortable, filterable list of machine learning task runs by calling `GetMLTaskRuns` with their parent transform's `TransformID` and other optional parameters as documented in this section.<br>This operation returns a list of historic runs and must be paginated.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetMLTaskRuns`
- CLI: `aws glue get-ml-task-runs`
- boto3: `get_ml_task_runs` (client `glue`)
- IAM actions: `glue:GetMLTaskRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetMLTaskRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |
| `NextToken` | string | no |  | A token for pagination of the results. The default is empty. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |
| `Filter` | [TaskRunFilterCriteria](shapes-6.md#taskrunfiltercriteria) | no |  | The filter criteria, in the `TaskRunFilterCriteria` structure, for the task run. |
| `Sort` | [TaskRunSortCriteria](shapes-6.md#taskrunsortcriteria) | no |  | The sorting criteria, in the `TaskRunSortCriteria` structure, for the task run. |

Response (`GetMLTaskRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskRuns` | list<[TaskRun](shapes-6.md#taskrun)> |  | A list of task runs that are associated with the transform. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetMLTransform`

- Gets an Glue machine learning transform artifact and all its corresponding metadata. Machine learning transforms are a special type of transform that use machine learning to learn the details of the transformation to be performed by learning from examples provided by humans. These transformations are then saved by Glue. You can retrieve their metadata by calling `GetMLTransform`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetMLTransform`
- CLI: `aws glue get-ml-transform`
- boto3: `get_ml_transform` (client `glue`)
- IAM actions: `glue:GetMLTransform`

Request (`GetMLTransformRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the transform, generated at the time that the transform was created. |

Response (`GetMLTransformResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the transform, generated at the time that the transform was created. |
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique name given to the transform when it was created. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the transform. |
| `Status` | [TransformStatusType](shapes-6.md#transformstatustype) |  | The last known status of the transform (to indicate whether it can be used or not). One of "NOT_READY", "READY", or "DELETING". |
| `CreatedOn` | timestamp |  | The date and time when the transform was created. |
| `LastModifiedOn` | timestamp |  | The date and time when the transform was last modified. |
| `InputRecordTables` | list<[GlueTable](shapes-2.md#gluetable)> | length 0..10 | A list of Glue table definitions used by the transform. |
| `Parameters` | [TransformParameters](shapes-6.md#transformparameters) |  | The configuration parameters that are specific to the algorithm used. |
| `EvaluationMetrics` | [EvaluationMetrics](shapes-6.md#evaluationmetrics) |  | The latest evaluation metrics. |
| `LabelCount` | integer | model default `0` | The number of labels available for this transform. |
| `Schema` | list<[SchemaColumn](shapes-5.md#schemacolumn)> | length 0..100 | The `Map<Column, Type>` object that represents the schema that this transform accepts. Has an upper bound of 100 columns. |
| `Role` | string |  | The name or Amazon Resource Name (ARN) of the IAM role with the required permissions. |
| `GlueVersion` | string | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | This value determines which version of Glue this machine learning transform is compatible with. Glue 1.0 is recommended for most customers. If the value is not set, the Glue compatibility defaults to Glue 0.9. For more information, see [Glue Versions](https://docs.aws.amazon.com/glue/latest/dg/release-notes.html#release-notes-versions) in the developer guide. |
| `MaxCapacity` | double |  | The number of Glue data processing units (DPUs) that are allocated to task runs for this transform. You can allocate from 2 to 100 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>When the `WorkerType` field is set to a value other than `Standard`, the `MaxCapacity` field is set automatically and becomes read-only. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) |  | The type of predefined worker that is allocated when this task runs. Accepts a value of Standard, G.1X, or G.2X.<br>- For the `Standard` worker type, each worker provides 4 vCPU, 16 GB of memory and a 50GB disk, and 2 executors per worker.<br>- For the `G.1X` worker type, each worker provides 4 vCPU, 16 GB of memory and a 64GB disk, and 1 executor per worker.<br>- For the `G.2X` worker type, each worker provides 8 vCPU, 32 GB of memory and a 128GB disk, and 1 executor per worker. |
| `NumberOfWorkers` | integer |  | The number of workers of a defined `workerType` that are allocated when this task runs. |
| `Timeout` | integer | range 1.. | The timeout for a task run for this transform in minutes. This is the maximum time that a task run for this transform can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `MaxRetries` | integer |  | The maximum number of times to retry a task for this transform after a task run fails. |
| `TransformEncryption` | [TransformEncryption](shapes-6.md#transformencryption) |  | The encryption-at-rest settings of the transform that apply to accessing user data. Machine learning transforms can access user data encrypted in Amazon S3 using KMS. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetMLTransforms`

- Gets a sortable, filterable list of existing Glue machine learning transforms. Machine learning transforms are a special type of transform that use machine learning to learn the details of the transformation to be performed by learning from examples provided by humans. These transformations are then saved by Glue, and you can retrieve their metadata by calling `GetMLTransforms`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetMLTransforms`
- CLI: `aws glue get-ml-transforms`
- boto3: `get_ml_transforms` (client `glue`)
- IAM actions: `glue:GetMLTransforms`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetMLTransformsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A paginated token to offset the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |
| `Filter` | [TransformFilterCriteria](shapes-6.md#transformfiltercriteria) | no |  | The filter transformation criteria. |
| `Sort` | [TransformSortCriteria](shapes-6.md#transformsortcriteria) | no |  | The sorting criteria. |

Response (`GetMLTransformsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Transforms` | list<[MLTransform](shapes-7.md#mltransform)> |  | A list of machine learning transforms. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetMapping`

- Creates mappings.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetMapping`
- CLI: `aws glue get-mapping`
- boto3: `get_mapping` (client `glue`)
- IAM actions: `glue:GetMapping`

Request (`GetMappingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [CatalogEntry](shapes-1.md#catalogentry) | yes |  | Specifies the source table. |
| `Sinks` | list<[CatalogEntry](shapes-1.md#catalogentry)> | no |  | A list of target tables. |
| `Location` | [Location](shapes-3.md#location) | no |  | Parameters for the mapping. |

Response (`GetMappingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Mapping` | list<[MappingEntry](shapes-3.md#mappingentry)> |  | A list of mappings to the specified targets. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetMaterializedViewRefreshTaskRun`

- Get the associated metadata/information for a task run, given a task run ID.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetMaterializedViewRefreshTaskRun`
- CLI: `aws glue get-materialized-view-refresh-task-run`
- boto3: `get_materialized_view_refresh_task_run` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetMaterializedViewRefreshTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the account ID is used by default. |
| `MaterializedViewRefreshTaskRunId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier for the particular materialized view refresh task run. |

Response (`GetMaterializedViewRefreshTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MaterializedViewRefreshTaskRun` | [MaterializedViewRefreshTaskRun](shapes-3.md#materializedviewrefreshtaskrun) |  | A MaterializedViewRefreshTaskRun object representing the details of the task run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetPartition`

- Retrieves information about a specified partition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetPartition`
- CLI: `aws glue get-partition`
- boto3: `get_partition` (client `glue`)
- IAM actions: `glue:GetPartition`

Request (`GetPartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partition in question resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partition resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partition's table. |
| `PartitionValues` | list<string> | yes |  | The values that define the partition. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  |  |

Response (`GetPartitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Partition` | [Partition](shapes-5.md#partition) |  | The requested information, in the form of a `Partition` object. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetPartitionIndexes`

- Retrieves the partition indexes associated with a table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetPartitionIndexes`
- CLI: `aws glue get-partition-indexes`
- boto3: `get_partition_indexes` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PartitionIndexDescriptorList`

Request (`GetPartitionIndexesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID where the table resides. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies the name of a database from which you want to retrieve partition indexes. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies the name of a table for which you want to retrieve the partition indexes. |
| `NextToken` | string | no |  | A continuation token, included if this is a continuation call. |

Response (`GetPartitionIndexesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PartitionIndexDescriptorList` | list<[PartitionIndexDescriptor](shapes-4.md#partitionindexdescriptor)> |  | A list of index descriptors. |
| `NextToken` | string |  | A continuation token, present if the current list segment is not the last. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetPartitions`

- Retrieves information about the partitions in a table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetPartitions`
- CLI: `aws glue get-partitions`
- boto3: `get_partitions` (client `glue`)
- IAM actions: `glue:GetPartitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetPartitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `Expression` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An expression that filters the partitions to be returned.<br>The expression uses SQL syntax similar to the SQL `WHERE` filter clause. The SQL statement parser [JSQLParser](http://jsqlparser.sourceforge.net/home.php) parses the expression.<br>Operators: The following are the operators that you can use in the `Expression` API call:<br>=<br>Checks whether the values of the two operands are equal; if yes, then the condition becomes true.<br>Example: Assume 'variable a' holds 10 and 'variable b' holds 20.<br>(a = b) is not true.<br>\< ><br>Checks whether the values of two operands are equal; if the values are not equal, then the condition becomes true.<br>Example: (a \< > b) is true.<br>><br>Checks whether the value of the left operand is greater than the value of the right operand; if yes, then the condition becomes true.<br>Example: (a > b) is not true.<br>\<<br>Checks whether the value of the left operand is less than the value of the right operand; if yes, then the condition becomes true.<br>Example: (a \< b) is true.<br>>=<br>Checks whether the value of the left operand is greater than or equal to the value of the right operand; if yes, then the condition becomes true.<br>Example: (a >= b) is not true.<br>\<=<br>Checks whether the value of the left operand is less than or equal to the value of the right operand; if yes, then the condition becomes true.<br>Example: (a \<= b) is true.<br>AND, OR, IN, BETWEEN, LIKE, NOT, IS NULL<br>Logical operators.<br>Supported Partition Key Types: The following are the supported partition keys.<br>- `string`<br>- `date`<br>- `timestamp`<br>- `int`<br>- `bigint`<br>- `long`<br>- `tinyint`<br>- `smallint`<br>- `decimal`<br>If an type is encountered that is not valid, an exception is thrown.<br>The following list shows the valid operators on each type. When you define a crawler, the `partitionKey` type is created as a `STRING`, to be compatible with the catalog partitions.<br>Sample API Call: |
| `NextToken` | string | no |  | A continuation token, if this is not the first call to retrieve these partitions. |
| `Segment` | [Segment](shapes-5.md#segment) | no |  | The segment of the table's partitions to scan in this request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of partitions to return in a single response. |
| `ExcludeColumnSchema` | boolean | no |  | When true, specifies not returning the partition column schema. Useful when you are interested only in other partition attributes such as partition values or location. This approach avoids the problem of a large response by not returning duplicate data. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to read the partition contents. |
| `QueryAsOfTime` | timestamp | no |  | The time as of when to read the partition contents. If not set, the most recent transaction commit time will be used. Cannot be specified along with `TransactionId`. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  |  |

Response (`GetPartitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Partitions` | list<[Partition](shapes-5.md#partition)> |  | A list of requested partitions. |
| `NextToken` | string |  | A continuation token, if the returned list of partitions does not include the last one. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`InvalidStateException`](shapes-3.md#invalidstateexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-4.md#resourcenotreadyexception)

### `GetPlan`

- Gets code to perform a specified mapping.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetPlan`
- CLI: `aws glue get-plan`
- boto3: `get_plan` (client `glue`)
- IAM actions: `glue:GetPlan`

Request (`GetPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mapping` | list<[MappingEntry](shapes-3.md#mappingentry)> | yes |  | The list of mappings from a source table to target tables. |
| `Source` | [CatalogEntry](shapes-1.md#catalogentry) | yes |  | The source table. |
| `Sinks` | list<[CatalogEntry](shapes-1.md#catalogentry)> | no |  | The target tables. |
| `Location` | [Location](shapes-3.md#location) | no |  | The parameters for the mapping. |
| `Language` | [Language](shapes-3.md#language) | no |  | The programming language of the code to perform the mapping. |
| `AdditionalPlanOptionsMap` | map<string, string> | no |  | A map to hold additional optional key-value parameters.<br>Currently, these key-value pairs are supported:<br>- `inferSchema` — Specifies whether to set `inferSchema` to true or false for the default script generated by an Glue job. For example, to set `inferSchema` to true, pass the following key value pair:<br>`--additional-plan-options-map '{"inferSchema":"true"}'` |

Response (`GetPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PythonScript` | string |  | A Python script to perform the mapping. |
| `ScalaCode` | string |  | The Scala code to perform the mapping. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetRegistry`

- Describes the specified registry in detail.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetRegistry`
- CLI: `aws glue get-registry`
- boto3: `get_registry` (client `glue`)
- IAM actions: `glue:GetRegistry`

Request (`GetRegistryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryId` | [RegistryId](shapes-4.md#registryid) | yes |  | This is a wrapper structure that may contain the registry name and Amazon Resource Name (ARN). |

Response (`GetRegistryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry. |
| `RegistryArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the registry. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the registry. |
| `Status` | [RegistryStatus](shapes-4.md#registrystatus) |  | The status of the registry. |
| `CreatedTime` | string |  | The date and time the registry was created. |
| `UpdatedTime` | string |  | The date and time the registry was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `GetResourcePolicies`

- Retrieves the resource policies set on individual resources by Resource Access Manager during cross-account permission grants. Also retrieves the Data Catalog resource policy.<br>If you enabled metadata encryption in Data Catalog settings, and you do not have permission on the KMS key, the operation can't return the Data Catalog resource policy.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetResourcePolicies`
- CLI: `aws glue get-resource-policies`
- boto3: `get_resource_policies` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GetResourcePoliciesResponseList`, pageSize `MaxResults`

Request (`GetResourcePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of a list to return. |

Response (`GetResourcePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GetResourcePoliciesResponseList` | list<[GluePolicy](shapes-2.md#gluepolicy)> |  | A list of the individual resource policies and the account-level resource policy. |
| `NextToken` | string |  | A continuation token, if the returned list does not contain the last resource policy available. |

Errors: [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetResourcePolicy`

- Retrieves a specified resource policy.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetResourcePolicy`
- CLI: `aws glue get-resource-policy`
- boto3: `get_resource_policy` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The ARN of the Glue resource for which to retrieve the resource policy. If not supplied, the Data Catalog resource policy is returned. Use `GetResourcePolicies` to view all existing resource policies. For more information see [Specifying Glue Resource ARNs](https://docs.aws.amazon.com/glue/latest/dg/glue-specifying-resource-arns.html). |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyInJson` | string | length 2.. | Contains the requested policy document, in JSON format. |
| `PolicyHash` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Contains the hash value associated with this policy. |
| `CreateTime` | timestamp |  | The date and time at which the policy was created. |
| `UpdateTime` | timestamp |  | The date and time at which the policy was last updated. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/glue/2017-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 39 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/glue/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
