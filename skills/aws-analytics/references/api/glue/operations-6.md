---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue operations (glue) (part 6/6)

## Signature / Usage

Operations of `glue` (sdkId `Glue`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StopTrigger`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSGlue.StopTrigger
```

## Options / Props

### `StopTrigger`

- Stops a specified trigger.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopTrigger`
- CLI: `aws glue stop-trigger`
- boto3: `stop_trigger` (client `glue`)
- IAM actions: `glue:StopTrigger`

Request (`StopTriggerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger to stop. |

Response (`StopTriggerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger that was stopped. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `StopWorkflowRun`

- Stops the execution of the specified workflow run.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.StopWorkflowRun`
- CLI: `aws glue stop-workflow-run`
- boto3: `stop_workflow_run` (client `glue`)
- IAM actions: `glue:StopWorkflowRun`

Request (`StopWorkflowRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow to stop. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the workflow run to stop. |

Response (`StopWorkflowRunResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalWorkflowStateException`](shapes-3.md#illegalworkflowstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `TagResource`

- Adds tags to a resource. A tag is a label you can assign to an Amazon Web Services resource. In Glue, you can tag only certain resources. For information about what resources you can tag, see [Amazon Web Services Tags in Glue](https://docs.aws.amazon.com/glue/latest/dg/monitor-tags.html).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.TagResource`
- CLI: `aws glue tag-resource`
- boto3: `tag_resource` (client `glue`)
- IAM actions: `glue:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The ARN of the Glue resource to which to add the tags. For more information about Glue resource ARNs, see the [Glue ARN string pattern](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-common.html#aws-glue-api-regex-aws-glue-arn-id). |
| `TagsToAdd` | map<string, string> | yes | length 0..50 | Tags to add to this resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `TestConnection`

- Tests a connection to a service to validate the service credentials that you provide.<br>You can either provide an existing connection name or a `TestConnectionInput` for testing a non-existing connection input. Providing both at the same time will cause an error.<br>If the action is successful, the service sends back an HTTP 200 response.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.TestConnection`
- CLI: `aws glue test-connection`
- boto3: `test_connection` (client `glue`)
- IAM actions: `glue:TestConnection`, `iam:PassRole`

Request (`TestConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Optional. The name of the connection to test. If only name is provided, the operation will get the connection and use that for testing. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID where the connection resides. |
| `TestConnectionInput` | [TestConnectionInput](shapes-6.md#testconnectioninput) | no |  | A structure that is used to specify testing a connection to a service. |

Response (`TestConnectionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UntagResource`
- CLI: `aws glue untag-resource`
- boto3: `untag_resource` (client `glue`)
- IAM actions: `glue:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the resource from which to remove the tags. |
| `TagsToRemove` | list<string> | yes | length 0..50 | Tags to remove from this resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateAsset`

- Updates the name and description of an existing asset in Glue Data Catalog. Only the fields that you provide are updated.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateAsset`
- CLI: `aws glue update-asset`
- boto3: `update_asset` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateAssetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset to update. |
| `Name` | string | no | length 1..256 | The new name of the asset. |
| `Description` | string | no | length 0..2048 | The new description of the asset. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateAssetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `Name` | string | length 1..256 | The name of the asset. |
| `Description` | string | length 0..2048 | The description of the asset. |
| `UpdatedAt` | timestamp |  | The timestamp at which the asset was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `UpdateBlueprint`

- Updates a registered blueprint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateBlueprint`
- CLI: `aws glue update-blueprint`
- boto3: `update_blueprint` (client `glue`)
- IAM actions: `glue:UpdateBlueprint`

Request (`UpdateBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the blueprint. |
| `Description` | string | no | length 1..512 | A description of the blueprint. |
| `BlueprintLocation` | string | yes | length 1..8192; pattern `^s3://([^/]+)/([^/]+/)*([^/]+)$` | Specifies a path in Amazon S3 where the blueprint is published. |

Response (`UpdateBlueprintResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Returns the name of the blueprint that was updated. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalBlueprintStateException`](shapes-3.md#illegalblueprintstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateCatalog`

- Updates an existing catalog's properties in the Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateCatalog`
- CLI: `aws glue update-catalog`
- boto3: `update_catalog` (client `glue`)
- IAM actions: `glue:UpdateCatalog`, `iam:PassRole`

Request (`UpdateCatalogRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog. |
| `CatalogInput` | [CatalogInput](shapes-6.md#cataloginput) | yes |  | A `CatalogInput` object specifying the new properties of an existing catalog. |

Response (`UpdateCatalogResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateClassifier`

- Modifies an existing classifier (a `GrokClassifier`, an `XMLClassifier`, a `JsonClassifier`, or a `CsvClassifier`, depending on which field is present).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateClassifier`
- CLI: `aws glue update-classifier`
- boto3: `update_classifier` (client `glue`)
- IAM actions: `glue:UpdateClassifier`

Request (`UpdateClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrokClassifier` | [UpdateGrokClassifierRequest](shapes-6.md#updategrokclassifierrequest) | no |  | A `GrokClassifier` object with updated fields. |
| `XMLClassifier` | [UpdateXMLClassifierRequest](shapes-6.md#updatexmlclassifierrequest) | no |  | An `XMLClassifier` object with updated fields. |
| `JsonClassifier` | [UpdateJsonClassifierRequest](shapes-6.md#updatejsonclassifierrequest) | no |  | A `JsonClassifier` object with updated fields. |
| `CsvClassifier` | [UpdateCsvClassifierRequest](shapes-6.md#updatecsvclassifierrequest) | no |  | A `CsvClassifier` object with updated fields. |

Response (`UpdateClassifierResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`VersionMismatchException`](shapes-6.md#versionmismatchexception)

### `UpdateColumnStatisticsForPartition`

- Creates or updates partition statistics of columns.<br>The Identity and Access Management (IAM) permission required for this operation is `UpdatePartition`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateColumnStatisticsForPartition`
- CLI: `aws glue update-column-statistics-for-partition`
- boto3: `update_column_statistics_for_partition` (client `glue`)
- IAM actions: `glue:UpdatePartition`

Request (`UpdateColumnStatisticsForPartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `PartitionValues` | list<string> | yes |  | A list of partition values identifying the partition. |
| `ColumnStatisticsList` | list<[ColumnStatistics](shapes-5.md#columnstatistics)> | yes | length 0..25 | A list of the column statistics. |

Response (`UpdateColumnStatisticsForPartitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[ColumnStatisticsError](shapes-5.md#columnstatisticserror)> |  | Error occurred during updating column statistics data. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateColumnStatisticsForTable`

- Creates or updates table statistics of columns.<br>The Identity and Access Management (IAM) permission required for this operation is `UpdateTable`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateColumnStatisticsForTable`
- CLI: `aws glue update-column-statistics-for-table`
- boto3: `update_column_statistics_for_table` (client `glue`)
- IAM actions: `glue:UpdateTable`

Request (`UpdateColumnStatisticsForTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `ColumnStatisticsList` | list<[ColumnStatistics](shapes-5.md#columnstatistics)> | yes | length 0..25 | A list of the column statistics. |

Response (`UpdateColumnStatisticsForTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[ColumnStatisticsError](shapes-5.md#columnstatisticserror)> |  | List of ColumnStatisticsErrors. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateColumnStatisticsTaskSettings`

- Updates settings for a column statistics task.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateColumnStatisticsTaskSettings`
- CLI: `aws glue update-column-statistics-task-settings`
- boto3: `update_column_statistics_task_settings` (client `glue`)
- IAM actions: `glue:UpdateColumnStatisticsTaskSettings`, `iam:PassRole`

Request (`UpdateColumnStatisticsTaskSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table for which to generate column statistics. |
| `Role` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The role used for running the column statistics. |
| `Schedule` | string | no |  | A schedule for running the column statistics, specified in CRON syntax. |
| `ColumnNameList` | list<string> | no |  | A list of column names for which to run statistics. |
| `SampleSize` | double | no | range 0..100; model default `0` | The percentage of data to sample. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the database resides. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the security configuration that is used to encrypt CloudWatch logs. |

Response (`UpdateColumnStatisticsTaskSettingsResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`VersionMismatchException`](shapes-6.md#versionmismatchexception)

### `UpdateConnection`

- Updates a connection definition in the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateConnection`
- CLI: `aws glue update-connection`
- boto3: `update_connection` (client `glue`)
- IAM actions: `glue:DescribeConnectionType`, `glue:UpdateConnection`, `iam:PassRole`

Request (`UpdateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the connection resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection definition to update. |
| `ConnectionInput` | [ConnectionInput](shapes-4.md#connectioninput) | yes |  | A `ConnectionInput` object that redefines the connection in question. |

Response (`UpdateConnectionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateCrawler`

- Updates a crawler. If a crawler is running, you must stop it using `StopCrawler` before updating it.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateCrawler`
- CLI: `aws glue update-crawler`
- boto3: `update_crawler` (client `glue`)
- IAM actions: `glue:UpdateCrawler`, `iam:PassRole`

Request (`UpdateCrawlerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the new crawler. |
| `Role` | string | no |  | The IAM role or Amazon Resource Name (ARN) of an IAM role that is used by the new crawler to access customer resources. |
| `DatabaseName` | string | no |  | The Glue database where results are stored, such as: `arn:aws:daylight:us-east-1::database/sometable/*`. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the new crawler. |
| `Targets` | [CrawlerTargets](shapes-5.md#crawlertargets) | no |  | A list of targets to crawl. |
| `Schedule` | string | no |  | A `cron` expression used to specify the schedule (see [Time-Based Schedules for Jobs and Crawlers](https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html). For example, to run something every day at 12:15 UTC, you would specify: `cron(15 12 * * ? *)`. |
| `Classifiers` | list<string> | no |  | A list of custom classifiers that the user has registered. By default, all built-in classifiers are included in a crawl, but these custom classifiers always override the default classifiers for a given classification. |
| `TablePrefix` | string | no | length 0..128 | The table prefix used for catalog tables that are created. |
| `SchemaChangePolicy` | [SchemaChangePolicy](shapes-6.md#schemachangepolicy) | no |  | The policy for the crawler's update and deletion behavior. |
| `RecrawlPolicy` | [RecrawlPolicy](shapes-4.md#recrawlpolicy) | no |  | A policy that specifies whether to crawl the entire dataset again, or to crawl only folders that were added since the last crawler run. |
| `LineageConfiguration` | [LineageConfiguration](shapes-3.md#lineageconfiguration) | no |  | Specifies data lineage configuration settings for the crawler. |
| `LakeFormationConfiguration` | [LakeFormationConfiguration](shapes-3.md#lakeformationconfiguration) | no |  | Specifies Lake Formation configuration settings for the crawler. |
| `Configuration` | string | no |  | Crawler configuration information. This versioned JSON string allows users to specify aspects of a crawler's behavior. For more information, see [Setting crawler configuration options](https://docs.aws.amazon.com/glue/latest/dg/crawler-configuration.html). |
| `CrawlerSecurityConfiguration` | string | no | length 0..128 | The name of the `SecurityConfiguration` structure to be used by this crawler. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which to store the crawler's output. If you omit this value, the existing value on the crawler is preserved. |

Response (`UpdateCrawlerResponse`):

(no members)

Errors: [`CrawlerRunningException`](shapes-1.md#crawlerrunningexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`VersionMismatchException`](shapes-6.md#versionmismatchexception)

### `UpdateCrawlerSchedule`

- Updates the schedule of a crawler using a `cron` expression.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateCrawlerSchedule`
- CLI: `aws glue update-crawler-schedule`
- boto3: `update_crawler_schedule` (client `glue`)
- IAM actions: `glue:UpdateCrawlerSchedule`

Request (`UpdateCrawlerScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler whose schedule to update. |
| `Schedule` | string | no |  | The updated `cron` expression used to specify the schedule (see [Time-Based Schedules for Jobs and Crawlers](https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html). For example, to run something every day at 12:15 UTC, you would specify: `cron(15 12 * * ? *)`. |

Response (`UpdateCrawlerScheduleResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`SchedulerTransitioningException`](shapes-5.md#schedulertransitioningexception), [`VersionMismatchException`](shapes-6.md#versionmismatchexception)

### `UpdateDataQualityEvaluationConfig`

- Updates a data quality evaluation configuration. Fields that you don't specify keep their current values.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateDataQualityEvaluationConfig`
- CLI: `aws glue update-data-quality-evaluation-config`
- boto3: `update_data_quality_evaluation_config` (client `glue`)
- IAM actions: `glue:UpdateDataQualityEvaluationConfig`, `iam:PassRole`

Request (`UpdateDataQualityEvaluationConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration to update. |
| `DataSource` | [DataQualityEvaluationConfigDataSource](shapes-1.md#dataqualityevaluationconfigdatasource) | no |  | The database or table that the configuration applies to. Replaces the current data source. |
| `RulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a Data Quality Definition Language (DQDL) ruleset, containing analyzers, rules, or both, to evaluate tables with. You create the ruleset using the `CreateDataQualityRuleset` API. Specify either `RulesetName` or `ManagedRulesetName`, not both. |
| `ManagedRulesetName` | [DataQualityEvaluationConfigManagedRuleset](shapes-2.md#dataqualityevaluationconfigmanagedruleset) | no |  | A built-in ruleset, `SIMPLE` or `ADVANCED`, that profiles each table. |
| `Triggers` | list<[DataQualityEvaluationConfigTrigger](shapes-2.md#dataqualityevaluationconfigtrigger)> | no | length 1..3 | When the configuration evaluates tables. Replaces the current triggers. Choose from the following triggers:<br>ONCE<br>Evaluates each table one time, including when tables are added to a database or catalog.<br>SCHEDULE<br>Evaluates each table on the cron or rate expression in `ScheduleExpression`, between the optional `StartAt` and `EndAt` times.<br>METADATA_CHANGE<br>Evaluates a table whenever its Glue Data Catalog metadata changes, such as a schema change or an Apache Iceberg commit. |
| `ScheduleExpression` | string | no | length 1..256 | A cron or rate expression, in UTC, for the `SCHEDULE` trigger, for example `cron(0 6 * * ? *)`. The schedule can run at most once an hour. |
| `StartAt` | timestamp | no |  | The time from which the schedule runs, inclusive. |
| `EndAt` | timestamp | no |  | The time at which the schedule stops running, exclusive. |
| `PauseRuns` | boolean | no |  | Specifies whether to pause the configuration. While paused, the configuration evaluates nothing, including tables added to the catalog or database. |
| `Role` | string | no |  | The IAM role that evaluations assume. You can specify the role name or the role Amazon Resource Name (ARN). The role needs the trust policy and permissions described for `CreateDataQualityEvaluationConfig`. |
| `NumberOfWorkers` | integer | no |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | no | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `AdditionalRunOptions` | [DataQualityEvaluationConfigAdditionalRunOptions](shapes-4.md#dataqualityevaluationconfigadditionalrunoptions) | no |  | Additional run options you can specify for an evaluation run. |
| `AdditionalDataSources` | map<string, [DataSource](shapes-2.md#datasource)> | no |  | A map of reference strings to additional data sources you can specify for an evaluation run. |

Response (`UpdateDataQualityEvaluationConfigResponse`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateDataQualityRuleset`

- Updates the specified data quality ruleset.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateDataQualityRuleset`
- CLI: `aws glue update-data-quality-ruleset`
- boto3: `update_data_quality_ruleset` (client `glue`)
- IAM actions: `glue:UpdateDataQualityRuleset`

Request (`UpdateDataQualityRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality ruleset. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the ruleset. |
| `Ruleset` | string | no | length 1..65536 | A Data Quality Definition Language (DQDL) ruleset. For more information, see the Glue developer guide. |

Response (`UpdateDataQualityRulesetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality ruleset. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the ruleset. |
| `Ruleset` | string | length 1..65536 | A Data Quality Definition Language (DQDL) ruleset. For more information, see the Glue developer guide. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `UpdateDatabase`

- Updates an existing database definition in a Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateDatabase`
- CLI: `aws glue update-database`
- boto3: `update_database` (client `glue`)
- IAM actions: `glue:UpdateDatabase`

Request (`UpdateDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the metadata database resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database to update in the catalog. For Hive compatibility, this is folded to lowercase. |
| `DatabaseInput` | [DatabaseInput](shapes-4.md#databaseinput) | yes |  | A `DatabaseInput` object specifying the new definition of the metadata database in the catalog. |

Response (`UpdateDatabaseResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateDevEndpoint`

- Updates a specified development endpoint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateDevEndpoint`
- CLI: `aws glue update-dev-endpoint`
- boto3: `update_dev_endpoint` (client `glue`)
- IAM actions: `glue:UpdateDevEndpoint`

Request (`UpdateDevEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes |  | The name of the `DevEndpoint` to be updated. |
| `PublicKey` | string | no |  | The public key for the `DevEndpoint` to use. |
| `AddPublicKeys` | list<string> | no | length 0..5 | The list of public keys for the `DevEndpoint` to use. |
| `DeletePublicKeys` | list<string> | no | length 0..5 | The list of public keys to be deleted from the `DevEndpoint`. |
| `CustomLibraries` | [DevEndpointCustomLibraries](shapes-2.md#devendpointcustomlibraries) | no |  | Custom Python or Java libraries to be loaded in the `DevEndpoint`. |
| `UpdateEtlLibraries` | boolean | no | model default `false` | `True` if the list of custom libraries to be loaded in the development endpoint needs to be updated, or `False` if otherwise. |
| `DeleteArguments` | list<string> | no |  | The list of argument keys to be deleted from the map of arguments used to configure the `DevEndpoint`. |
| `AddArguments` | map<string, string> | no | length 0..100 | The map of arguments to add the map of arguments used to configure the `DevEndpoint`.<br>Valid arguments are:<br>- `"--enable-glue-datacatalog": ""`<br>You can specify a version of Python support for development endpoints by using the `Arguments` parameter in the `CreateDevEndpoint` or `UpdateDevEndpoint` APIs. If no arguments are provided, the version defaults to Python 2. |

Response (`UpdateDevEndpointResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `UpdateGlossary`

- Updates a business glossary in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateGlossary`
- CLI: `aws glue update-glossary`
- boto3: `update_glossary` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateGlossaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary to update. |
| `Name` | string | no | length 1..256 | The updated name of the glossary. |
| `Description` | string | no | length 0..2048 | The new description. Omit it to keep the current description; set it to an empty string to clear it. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateGlossaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary. |
| `Name` | string | length 1..256 | The name of the glossary. |
| `Description` | string | length 1..2048 | The description of the glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `UpdateGlossaryTerm`

- Updates a glossary term in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateGlossaryTerm`
- CLI: `aws glue update-glossary-term`
- boto3: `update_glossary_term` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateGlossaryTermRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary term to update. |
| `Name` | string | no | length 1..256 | The updated name of the glossary term. |
| `ShortDescription` | string | no | length 0..1024 | The new short description. Omit it to keep the current one; set it to an empty string to clear it. |
| `LongDescription` | string | no | length 0..4096 | The new long description. Omit it to keep the current one; set it to an empty string to clear it. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateGlossaryTermResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary term. |
| `GlossaryId` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary containing this term. |
| `Name` | string | length 1..256 | The name of the glossary term. |
| `ShortDescription` | string | length 1..1024 | The short description of the glossary term. |
| `LongDescription` | string | length 1..4096 | The long description of the glossary term. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `UpdateGlueIdentityCenterConfiguration`

- Updates the existing Glue Identity Center configuration, allowing modification of scopes and permissions for the integration.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateGlueIdentityCenterConfiguration`
- CLI: `aws glue update-glue-identity-center-configuration`
- boto3: `update_glue_identity_center_configuration` (client `glue`)
- IAM actions: `glue:UpdateGlueIdentityCenterConfiguration`

Request (`UpdateGlueIdentityCenterConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scopes` | list<string> | no | length 1..50 | A list of Identity Center scopes that define the updated permissions and access levels for the Glue configuration. |
| `UserBackgroundSessionsEnabled` | boolean | no |  | Specifies whether users can run background sessions when using Identity Center authentication with Glue services. |

Response (`UpdateGlueIdentityCenterConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateIntegrationResourceProperty`

- This API can be used for updating the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN (for the target). These properties can include the role to access the connection or database. Since the same resource can be used across multiple integrations, updating resource properties will impact all the integrations using it.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateIntegrationResourceProperty`
- CLI: `aws glue update-integration-resource-property`
- boto3: `update_integration_resource_property` (client `glue`)
- IAM actions: `glue:UpdateIntegrationResourceProperty`, `iam:PassRole`

Request (`UpdateIntegrationResourcePropertyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `SourceProcessingProperties` | [SourceProcessingProperties](shapes-5.md#sourceprocessingproperties) | no |  | The resource properties associated with the integration source. |
| `TargetProcessingProperties` | [TargetProcessingProperties](shapes-6.md#targetprocessingproperties) | no |  | The resource properties associated with the integration target. |

Response (`UpdateIntegrationResourcePropertyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `ResourcePropertyArn` | string | length 1..512 | The resource ARN created through this create API. The format is something like arn:aws:glue:\<region>:\<account_id>:integrationresourceproperty/\* |
| `SourceProcessingProperties` | [SourceProcessingProperties](shapes-5.md#sourceprocessingproperties) |  | The resource properties associated with the integration source. |
| `TargetProcessingProperties` | [TargetProcessingProperties](shapes-6.md#targetprocessingproperties) |  | The resource properties associated with the integration target. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `UpdateIntegrationTableProperties`

- This API is used to provide optional override properties for the tables that need to be replicated. These properties can include properties for filtering and partitioning for the source and target tables. To set both source and target properties the same API need to be invoked with the Glue connection ARN as `ResourceArn` with `SourceTableConfig`, and the Glue database ARN as `ResourceArn` with `TargetTableConfig` respectively.<br>The override will be reflected across all the integrations using same `ResourceArn` and source table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateIntegrationTableProperties`
- CLI: `aws glue update-integration-table-properties`
- boto3: `update_integration_table_properties` (client `glue`)
- IAM actions: `glue:UpdateIntegrationTableProperties`

Request (`UpdateIntegrationTablePropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `TableName` | string | yes | length 1..128 | The name of the table to be replicated. |
| `SourceTableConfig` | [SourceTableConfig](shapes-5.md#sourcetableconfig) | no |  | A structure for the source table configuration. |
| `TargetTableConfig` | [TargetTableConfig](shapes-6.md#targettableconfig) | no |  | A structure for the target table configuration. |

Response (`UpdateIntegrationTablePropertiesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `UpdateJob`

- Updates an existing job definition. The previous job definition is completely overwritten by this information.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateJob`
- CLI: `aws glue update-job`
- boto3: `update_job` (client `glue`)
- IAM actions: `glue:GetUsageProfile`, `glue:UpdateJob`, `iam:PassRole`

Request (`UpdateJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition to update. |
| `JobUpdate` | [JobUpdate](shapes-7.md#jobupdate) | yes |  | Specifies the values with which to update the job definition. Unspecified configuration is removed or reset to default values. |

Response (`UpdateJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Returns the name of the updated job definition. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateJobFromSourceControl`

- Synchronizes a job from the source control repository. This operation takes the job artifacts that are located in the remote repository and updates the Glue internal stores with these artifacts.<br>This API supports optional parameters which take in the repository information.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateJobFromSourceControl`
- CLI: `aws glue update-job-from-source-control`
- boto3: `update_job_from_source_control` (client `glue`)
- IAM actions: `glue:UpdateJobFromSourceControl`

Request (`UpdateJobFromSourceControlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue job to be synchronized to or from the remote repository. |
| `Provider` | [SourceControlProvider](shapes-5.md#sourcecontrolprovider) | no |  | The provider for the remote repository. Possible values: GITHUB, AWS_CODE_COMMIT, GITLAB, BITBUCKET. |
| `RepositoryName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the remote repository that contains the job artifacts. For BitBucket providers, `RepositoryName` should include `WorkspaceName`. Use the format `<WorkspaceName>/<RepositoryName>`. |
| `RepositoryOwner` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The owner of the remote repository that contains the job artifacts. |
| `BranchName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An optional branch in the remote repository. |
| `Folder` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An optional folder in the remote repository. |
| `CommitId` | string | no | length 1..40; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A commit ID for a commit in the remote repository. |
| `AuthStrategy` | [SourceControlAuthStrategy](shapes-5.md#sourcecontrolauthstrategy) | no |  | The type of authentication, which can be an authentication token stored in Amazon Web Services Secrets Manager, or a personal access token. |
| `AuthToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The value of the authorization token. |

Response (`UpdateJobFromSourceControlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `UpdateMLTransform`

- Updates an existing machine learning transform. Call this operation to tune the algorithm parameters to achieve better results.<br>After calling this operation, you can call the `StartMLEvaluationTaskRun` operation to assess how well your new parameters achieved your goals (such as improving the quality of your machine learning transform, or making it more cost-effective).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateMLTransform`
- CLI: `aws glue update-ml-transform`
- boto3: `update_ml_transform` (client `glue`)
- IAM actions: `glue:UpdateMLTransform`, `iam:PassRole`

Request (`UpdateMLTransformRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier that was generated when the transform was created. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique name that you gave the transform when you created it. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the transform. The default is an empty string. |
| `Parameters` | [TransformParameters](shapes-6.md#transformparameters) | no |  | The configuration parameters that are specific to the transform type (algorithm) used. Conditionally dependent on the transform type. |
| `Role` | string | no |  | The name or Amazon Resource Name (ARN) of the IAM role with the required permissions. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | This value determines which version of Glue this machine learning transform is compatible with. Glue 1.0 is recommended for most customers. If the value is not set, the Glue compatibility defaults to Glue 0.9. For more information, see [Glue Versions](https://docs.aws.amazon.com/glue/latest/dg/release-notes.html#release-notes-versions) in the developer guide. |
| `MaxCapacity` | double | no |  | The number of Glue data processing units (DPUs) that are allocated to task runs for this transform. You can allocate from 2 to 100 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>When the `WorkerType` field is set to a value other than `Standard`, the `MaxCapacity` field is set automatically and becomes read-only. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when this task runs. Accepts a value of Standard, G.1X, or G.2X.<br>- For the `Standard` worker type, each worker provides 4 vCPU, 16 GB of memory and a 50GB disk, and 2 executors per worker.<br>- For the `G.1X` worker type, each worker provides 4 vCPU, 16 GB of memory and a 64GB disk, and 1 executor per worker.<br>- For the `G.2X` worker type, each worker provides 8 vCPU, 32 GB of memory and a 128GB disk, and 1 executor per worker. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when this task runs. |
| `Timeout` | integer | no | range 1.. | The timeout for a task run for this transform in minutes. This is the maximum time that a task run for this transform can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `MaxRetries` | integer | no |  | The maximum number of times to retry a task for this transform after a task run fails. |

Response (`UpdateMLTransformResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for the transform that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdatePartition`

- Updates a partition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdatePartition`
- CLI: `aws glue update-partition`
- boto3: `update_partition` (client `glue`)
- IAM actions: `glue:UpdatePartition`

Request (`UpdatePartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partition to be updated resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which the table in question resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table in which the partition to be updated is located. |
| `PartitionValueList` | list<string> | yes | length 0..100 | List of partition key values that define the partition to update. |
| `PartitionInput` | [PartitionInput](shapes-5.md#partitioninput) | yes |  | The new partition object to update the partition to.<br>The `Values` property can't be changed. If you want to change the partition key values for a partition, delete and recreate the partition. |

Response (`UpdatePartitionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateRegistry`

- Updates an existing registry which is used to hold a collection of schemas. The updated properties relate to the registry, and do not modify any of the schemas within the registry.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateRegistry`
- CLI: `aws glue update-registry`
- boto3: `update_registry` (client `glue`)
- IAM actions: `glue:UpdateRegistry`

Request (`UpdateRegistryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryId` | [RegistryId](shapes-4.md#registryid) | yes |  | This is a wrapper structure that may contain the registry name and Amazon Resource Name (ARN). |
| `Description` | string | yes | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the registry. If description is not provided, this field will not be updated. |

Response (`UpdateRegistryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the updated registry. |
| `RegistryArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource name (ARN) of the updated registry. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `UpdateSchema`

- Updates the description, compatibility setting, or version checkpoint for a schema set.<br>For updating the compatibility setting, the call will not validate compatibility for the entire set of schema versions with the new compatibility setting. If the value for `Compatibility` is provided, the `VersionNumber` (a checkpoint) is also required. The API will validate the checkpoint version number for consistency.<br>If the value for the `VersionNumber` (checkpoint) is provided, `Compatibility` is optional and this can be used to set/reset a checkpoint for the schema.<br>This update will happen only if the schema is in the AVAILABLE state.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateSchema`
- CLI: `aws glue update-schema`
- boto3: `update_schema` (client `glue`)
- IAM actions: `glue:UpdateSchema`

Request (`UpdateSchemaInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure to contain schema identity fields. The structure contains:<br>- SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. One of `SchemaArn` or `SchemaName` has to be provided.<br>- SchemaId$SchemaName: The name of the schema. One of `SchemaArn` or `SchemaName` has to be provided. |
| `SchemaVersionNumber` | [SchemaVersionNumber](shapes-5.md#schemaversionnumber) | no |  | Version number required for check pointing. One of `VersionNumber` or `Compatibility` has to be provided. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | no |  | The new compatibility setting for the schema. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The new description for the schema. |

Response (`UpdateSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. |
| `SchemaName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema. |
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry that contains the schema. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `UpdateSourceControlFromJob`

- Synchronizes a job to the source control repository. This operation takes the job artifacts from the Glue internal stores and makes a commit to the remote repository that is configured on the job.<br>This API supports optional parameters which take in the repository information.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateSourceControlFromJob`
- CLI: `aws glue update-source-control-from-job`
- boto3: `update_source_control_from_job` (client `glue`)
- IAM actions: `glue:UpdateSourceControlFromJob`

Request (`UpdateSourceControlFromJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue job to be synchronized to or from the remote repository. |
| `Provider` | [SourceControlProvider](shapes-5.md#sourcecontrolprovider) | no |  | The provider for the remote repository. Possible values: GITHUB, AWS_CODE_COMMIT, GITLAB, BITBUCKET. |
| `RepositoryName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the remote repository that contains the job artifacts. For BitBucket providers, `RepositoryName` should include `WorkspaceName`. Use the format `<WorkspaceName>/<RepositoryName>`. |
| `RepositoryOwner` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The owner of the remote repository that contains the job artifacts. |
| `BranchName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An optional branch in the remote repository. |
| `Folder` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An optional folder in the remote repository. |
| `CommitId` | string | no | length 1..40; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A commit ID for a commit in the remote repository. |
| `AuthStrategy` | [SourceControlAuthStrategy](shapes-5.md#sourcecontrolauthstrategy) | no |  | The type of authentication, which can be an authentication token stored in Amazon Web Services Secrets Manager, or a personal access token. |
| `AuthToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The value of the authorization token. |

Response (`UpdateSourceControlFromJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `UpdateSystemTable`

- Updates the status of a single Glue system table for the account in the current Region. Provisioning happens asynchronously; use `GetSystemTable` to retrieve the resulting state of the table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateSystemTable`
- CLI: `aws glue update-system-table`
- boto3: `update_system_table` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateSystemTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SystemTableType` | string | yes | length 1..1024 | The type of the system table to update. Valid values are `GLUE_JOB_RUNS` and `GLUE_SESSIONS`. |
| `Action` | string | yes | length 1..1024 | The action to perform on the system table. Valid values are `ENABLE` and `DISABLE`. |
| `EncryptionConfiguration` | [SystemTableEncryptionConfiguration](shapes-5.md#systemtableencryptionconfiguration) | no |  | The encryption configuration to apply to the system table. This field is valid only when `Action` is `ENABLE`. If you don't specify it, the table is encrypted using `SSE_S3`. |
| `AdditionalConfiguration` | map<string, string> | no | length 0..100 | A map of additional configuration properties to apply to the system table. |

Response (`UpdateSystemTableResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `UpdateTable`

- Updates a metadata table in the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateTable`
- CLI: `aws glue update-table`
- boto3: `update_table` (client `glue`)
- IAM actions: `glue:PassConnection`, `glue:UpdateTable`, `iam:PassRole`

Request (`UpdateTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which the table resides. For Hive compatibility, this name is entirely lowercase. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for the table within the specified database that will be created in the Glue Data Catalog. |
| `TableInput` | [TableInput](shapes-6.md#tableinput) | no |  | An updated `TableInput` object to define the metadata table in the catalog. |
| `SkipArchive` | boolean | no |  | By default, `UpdateTable` always creates an archived version of the table before updating it. However, if `skipArchive` is set to true, `UpdateTable` does not create the archived version. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to update the table contents. |
| `VersionId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The version ID at which to update the table contents. |
| `ViewUpdateAction` | [ViewUpdateAction](shapes-6.md#viewupdateaction) | no |  | The operation to be performed when updating the view. |
| `Force` | boolean | no | model default `false` | A flag that can be set to true to ignore matching storage descriptor and subobject matching requirements. |
| `UpdateOpenTableFormatInput` | [UpdateOpenTableFormatInput](shapes-6.md#updateopentableformatinput) | no |  | Input parameters for updating open table format tables in GlueData Catalog, serving as a wrapper for format-specific update operations such as Apache Iceberg. |

Response (`UpdateTableResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-4.md#resourcenotreadyexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `UpdateTableOptimizer`

- Updates the configuration for an existing table optimizer.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateTableOptimizer`
- CLI: `aws glue update-table-optimizer`
- boto3: `update_table_optimizer` (client `glue`)
- IAM actions: `glue:PassConnection`, `glue:UpdateTableOptimizer`, `iam:PassRole`

Request (`UpdateTableOptimizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `Type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | yes |  | The type of table optimizer. |
| `TableOptimizerConfiguration` | [TableOptimizerConfiguration](shapes-5.md#tableoptimizerconfiguration) | yes |  | A `TableOptimizerConfiguration` object representing the configuration of a table optimizer. |

Response (`UpdateTableOptimizerResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception), [`ValidationException`](shapes-6.md#validationexception)

### `UpdateTrigger`

- Updates a trigger definition.<br>Job arguments may be logged. Do not pass plaintext secrets as arguments. Retrieve secrets from a Glue Connection, Amazon Web Services Secrets Manager or other secret management mechanism if you intend to keep them within the Job.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateTrigger`
- CLI: `aws glue update-trigger`
- boto3: `update_trigger` (client `glue`)
- IAM actions: `glue:UpdateTrigger`

Request (`UpdateTriggerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger to update. |
| `TriggerUpdate` | [TriggerUpdate](shapes-6.md#triggerupdate) | yes |  | The new values with which to update the trigger. |

Response (`UpdateTriggerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Trigger` | [Trigger](shapes-6.md#trigger) |  | The resulting trigger definition. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateUsageProfile`

- Update an Glue usage profile.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateUsageProfile`
- CLI: `aws glue update-usage-profile`
- boto3: `update_usage_profile` (client `glue`)
- IAM actions: `glue:UpdateUsageProfile`

Request (`UpdateUsageProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the usage profile. |
| `Configuration` | [ProfileConfiguration](shapes-4.md#profileconfiguration) | yes |  | A `ProfileConfiguration` object specifying the job and session values for the profile. |

Response (`UpdateUsageProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile that was updated. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateUserDefinedFunction`

- Updates an existing function definition in the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateUserDefinedFunction`
- CLI: `aws glue update-user-defined-function`
- boto3: `update_user_defined_function` (client `glue`)
- IAM actions: `glue:UpdateUserDefinedFunction`

Request (`UpdateUserDefinedFunctionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the function to be updated is located. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the function to be updated is located. |
| `FunctionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the function. |
| `FunctionInput` | [UserDefinedFunctionInput](shapes-6.md#userdefinedfunctioninput) | yes |  | A `FunctionInput` object that redefines the function in the Data Catalog. |

Response (`UpdateUserDefinedFunctionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `UpdateWorkflow`

- Updates an existing workflow.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.UpdateWorkflow`
- CLI: `aws glue update-workflow`
- boto3: `update_workflow` (client `glue`)
- IAM actions: `glue:UpdateWorkflow`

Request (`UpdateWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow to be updated. |
| `Description` | string | no | length 0..120000 | The description of the workflow. |
| `DefaultRunProperties` | map<string, string> | no |  | A collection of properties to be used as part of each execution of the workflow.<br>Run properties may be logged. Do not pass plaintext secrets as properties. Retrieve secrets from a Glue Connection, Amazon Web Services Secrets Manager or other secret management mechanism if you intend to use them within the workflow run. |
| `MaxConcurrentRuns` | integer | no |  | You can use this parameter to prevent unwanted multiple updates to data, to control costs, or in some cases, to prevent exceeding the maximum number of concurrent runs of any of the component jobs. If you leave this parameter blank, there is no limit to the number of concurrent workflow runs. |

Response (`UpdateWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow which was specified in input. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/glue/2017-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 39 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/glue/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
