---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue operations (glue) (part 2/6)

## Signature / Usage

Operations of `glue` (sdkId `Glue`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateTableOptimizer`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSGlue.CreateTableOptimizer
```

## Options / Props

### `CreateTableOptimizer`

- Creates a new table optimizer for a specific function.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateTableOptimizer`
- CLI: `aws glue create-table-optimizer`
- boto3: `create_table_optimizer` (client `glue`)
- IAM actions: `glue:CreateTableOptimizer`, `glue:PassConnection`, `iam:PassRole`

Request (`CreateTableOptimizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `Type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | yes |  | The type of table optimizer. |
| `TableOptimizerConfiguration` | [TableOptimizerConfiguration](shapes-5.md#tableoptimizerconfiguration) | yes |  | A `TableOptimizerConfiguration` object representing the configuration of a table optimizer. |

Response (`CreateTableOptimizerResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception), [`ValidationException`](shapes-6.md#validationexception)

### `CreateTrigger`

- Creates a new trigger.<br>Job arguments may be logged. Do not pass plaintext secrets as arguments. Retrieve secrets from a Glue Connection, Amazon Web Services Secrets Manager or other secret management mechanism if you intend to keep them within the Job.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateTrigger`
- CLI: `aws glue create-trigger`
- boto3: `create_trigger` (client `glue`)
- IAM actions: `glue:CreateTrigger`, `glue:TagResource`

Request (`CreateTriggerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger. |
| `WorkflowName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow associated with the trigger. |
| `Type` | [TriggerType](shapes-6.md#triggertype) | yes |  | The type of the new trigger. |
| `Schedule` | string | no |  | A `cron` expression used to specify the schedule (see [Time-Based Schedules for Jobs and Crawlers](https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html). For example, to run something every day at 12:15 UTC, you would specify: `cron(15 12 * * ? *)`.<br>This field is required when the trigger type is SCHEDULED. |
| `Predicate` | [Predicate](shapes-4.md#predicate) | no |  | A predicate to specify when the new trigger should fire.<br>This field is required when the trigger type is `CONDITIONAL`. |
| `Actions` | list<[Action](shapes-4.md#action)> | yes |  | The actions initiated by this trigger when it fires. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the new trigger. |
| `StartOnCreation` | boolean | no | model default `false` | Set to `true` to start `SCHEDULED` and `CONDITIONAL` triggers when created. True is not supported for `ON_DEMAND` triggers. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to use with this trigger. You may use tags to limit access to the trigger. For more information about tags in Glue, see [Amazon Web Services Tags in Glue](https://docs.aws.amazon.com/glue/latest/dg/monitor-tags.html) in the developer guide. |
| `EventBatchingCondition` | [EventBatchingCondition](shapes-2.md#eventbatchingcondition) | no |  | Batch condition that must be met (specified number of events received or batch time window expired) before EventBridge event trigger fires. |

Response (`CreateTriggerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateUsageProfile`

- Creates an Glue usage profile.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateUsageProfile`
- CLI: `aws glue create-usage-profile`
- boto3: `create_usage_profile` (client `glue`)
- IAM actions: `glue:CreateUsageProfile`, `glue:TagResource`

Request (`CreateUsageProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the usage profile. |
| `Configuration` | [ProfileConfiguration](shapes-4.md#profileconfiguration) | yes |  | A `ProfileConfiguration` object specifying the job and session values for the profile. |
| `Tags` | map<string, string> | no | length 0..50 | A list of tags applied to the usage profile. |

Response (`CreateUsageProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile that was created. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateUserDefinedFunction`

- Creates a new function definition in the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateUserDefinedFunction`
- CLI: `aws glue create-user-defined-function`
- boto3: `create_user_defined_function` (client `glue`)
- IAM actions: `glue:CreateUserDefinedFunction`

Request (`CreateUserDefinedFunctionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which to create the function. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which to create the function. |
| `FunctionInput` | [UserDefinedFunctionInput](shapes-6.md#userdefinedfunctioninput) | yes |  | A `FunctionInput` object that defines the function to create in the Data Catalog. |

Response (`CreateUserDefinedFunctionResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateWorkflow`

- Creates a new workflow.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateWorkflow`
- CLI: `aws glue create-workflow`
- boto3: `create_workflow` (client `glue`)
- IAM actions: `glue:CreateWorkflow`, `glue:TagResource`

Request (`CreateWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name to be assigned to the workflow. It should be unique within your account. |
| `Description` | string | no | length 0..120000 | A description of the workflow. |
| `DefaultRunProperties` | map<string, string> | no |  | A collection of properties to be used as part of each execution of the workflow.<br>Run properties may be logged. Do not pass plaintext secrets as properties. Retrieve secrets from a Glue Connection, Amazon Web Services Secrets Manager or other secret management mechanism if you intend to use them within the workflow run. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to be used with this workflow. |
| `MaxConcurrentRuns` | integer | no |  | You can use this parameter to prevent unwanted multiple updates to data, to control costs, or in some cases, to prevent exceeding the maximum number of concurrent runs of any of the component jobs. If you leave this parameter blank, there is no limit to the number of concurrent workflow runs. |

Response (`CreateWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow which was provided as part of the request. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `DeleteAsset`

- Deletes an asset from Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteAsset`
- CLI: `aws glue delete-asset`
- boto3: `delete_asset` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteAssetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset to delete. |

Response (`DeleteAssetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `DeleteAttachment`

- Deletes a form attachment from an asset in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteAttachment`
- CLI: `aws glue delete-attachment`
- boto3: `delete_attachment` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetIdentifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset from which to delete the attachment. |
| `IterableFormName` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form. When specified along with `itemIdentifier`, the attachment is deleted from an item within the iterable form rather than from the asset itself. |
| `ItemIdentifier` | string | no | length 1..1087 | The identifier of the item within the iterable form. Required when `iterableFormName` is specified. |
| `AttachmentName` | string | yes | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the attachment to delete. |

Response (`DeleteAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssetId` | string | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `IterableFormName` | string | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form, if the deletion targets an item. |
| `ItemId` | string |  | The identifier of the item within the iterable form, if applicable. |
| `AttachmentName` | string | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the attachment that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `DeleteBlueprint`

- Deletes an existing blueprint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteBlueprint`
- CLI: `aws glue delete-blueprint`
- boto3: `delete_blueprint` (client `glue`)
- IAM actions: `glue:DeleteBlueprint`

Request (`DeleteBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the blueprint to delete. |

Response (`DeleteBlueprintResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Returns the name of the blueprint that was deleted. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteCatalog`

- Removes the specified catalog from the Glue Data Catalog.<br>After completing this operation, you no longer have access to the databases, tables (and all table versions and partitions that might belong to the tables) and the user-defined functions in the deleted catalog. Glue deletes these "orphaned" resources asynchronously in a timely manner, at the discretion of the service.<br>To ensure the immediate deletion of all related resources before calling the `DeleteCatalog` operation, use `DeleteTableVersion` (or `BatchDeleteTableVersion`), `DeletePartition` (or `BatchDeletePartition`), `DeleteTable` (or `BatchDeleteTable`), `DeleteUserDefinedFunction` and `DeleteDatabase` to delete any resources that belong to the catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteCatalog`
- CLI: `aws glue delete-catalog`
- boto3: `delete_catalog` (client `glue`)
- IAM actions: `glue:DeleteCatalog`

Request (`DeleteCatalogRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog. |

Response (`DeleteCatalogResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteClassifier`

- Removes a classifier from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteClassifier`
- CLI: `aws glue delete-classifier`
- boto3: `delete_classifier` (client `glue`)
- IAM actions: `glue:DeleteClassifier`

Request (`DeleteClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the classifier to remove. |

Response (`DeleteClassifierResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteColumnStatisticsForPartition`

- Delete the partition column statistics of a column.<br>The Identity and Access Management (IAM) permission required for this operation is `DeletePartition`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteColumnStatisticsForPartition`
- CLI: `aws glue delete-column-statistics-for-partition`
- boto3: `delete_column_statistics_for_partition` (client `glue`)
- IAM actions: `glue:UpdatePartition`

Request (`DeleteColumnStatisticsForPartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `PartitionValues` | list<string> | yes |  | A list of partition values identifying the partition. |
| `ColumnName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the column. |

Response (`DeleteColumnStatisticsForPartitionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteColumnStatisticsForTable`

- Retrieves table statistics of columns.<br>The Identity and Access Management (IAM) permission required for this operation is `DeleteTable`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteColumnStatisticsForTable`
- CLI: `aws glue delete-column-statistics-for-table`
- boto3: `delete_column_statistics_for_table` (client `glue`)
- IAM actions: `glue:UpdateTable`

Request (`DeleteColumnStatisticsForTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `ColumnName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the column. |

Response (`DeleteColumnStatisticsForTableResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteColumnStatisticsTaskSettings`

- Deletes settings for a column statistics task.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteColumnStatisticsTaskSettings`
- CLI: `aws glue delete-column-statistics-task-settings`
- boto3: `delete_column_statistics_task_settings` (client `glue`)
- IAM actions: `glue:DeleteColumnStatisticsTaskSettings`

Request (`DeleteColumnStatisticsTaskSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table for which to delete column statistics. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default. |

Response (`DeleteColumnStatisticsTaskSettingsResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteConnection`

- Deletes a connection from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteConnection`
- CLI: `aws glue delete-connection`
- boto3: `delete_connection` (client `glue`)
- IAM actions: `glue:DeleteConnection`

Request (`DeleteConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the connection resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `ConnectionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection to delete. |

Response (`DeleteConnectionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteConnectionType`

- Deletes a custom connection type in Glue.<br>The connection type must exist and be registered before it can be deleted. This operation supports cleanup of connection type resources and helps maintain proper lifecycle management of custom connection types.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteConnectionType`
- CLI: `aws glue delete-connection-type`
- boto3: `delete_connection_type` (client `glue`)
- IAM actions: `glue:DeleteConnectionType`

Request (`DeleteConnectionTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionType` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection type to delete. Must reference an existing registered connection type. |

Response (`DeleteConnectionTypeResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `DeleteCrawler`

- Removes a specified crawler from the Glue Data Catalog, unless the crawler state is `RUNNING`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteCrawler`
- CLI: `aws glue delete-crawler`
- boto3: `delete_crawler` (client `glue`)
- IAM actions: `glue:DeleteCrawler`

Request (`DeleteCrawlerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler to remove. |

Response (`DeleteCrawlerResponse`):

(no members)

Errors: [`CrawlerRunningException`](shapes-1.md#crawlerrunningexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`SchedulerTransitioningException`](shapes-5.md#schedulertransitioningexception)

### `DeleteCustomEntityType`

- Deletes a custom pattern by specifying its name.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteCustomEntityType`
- CLI: `aws glue delete-custom-entity-type`
- boto3: `delete_custom_entity_type` (client `glue`)
- IAM actions: `glue:DeleteCustomEntityType`

Request (`DeleteCustomEntityTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the custom pattern that you want to delete. |

Response (`DeleteCustomEntityTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the custom pattern you deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteDataQualityEvaluationConfig`

- Deletes a data quality evaluation configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteDataQualityEvaluationConfig`
- CLI: `aws glue delete-data-quality-evaluation-config`
- boto3: `delete_data_quality_evaluation_config` (client `glue`)
- IAM actions: `glue:DeleteDataQualityEvaluationConfig`

Request (`DeleteDataQualityEvaluationConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration to delete. |

Response (`DeleteDataQualityEvaluationConfigResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteDataQualityRuleset`

- Deletes a data quality ruleset.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteDataQualityRuleset`
- CLI: `aws glue delete-data-quality-ruleset`
- boto3: `delete_data_quality_ruleset` (client `glue`)
- IAM actions: `glue:DeleteDataQualityRuleset`

Request (`DeleteDataQualityRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A name for the data quality ruleset. |

Response (`DeleteDataQualityRulesetResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteDatabase`

- Removes a specified database from a Data Catalog.<br>Note:<br>After completing this operation, you no longer have access to the tables (and all table versions and partitions that might belong to the tables) and the user-defined functions in the deleted database. Glue deletes these "orphaned" resources asynchronously in a timely manner, at the discretion of the service.<br>To ensure the immediate deletion of all related resources, before calling `DeleteDatabase`, use `DeleteTableVersion` or `BatchDeleteTableVersion`, `DeletePartition` or `BatchDeletePartition`, `DeleteUserDefinedFunction`, and `DeleteTable` or `BatchDeleteTable`, to delete any resources that belong to the database.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteDatabase`
- CLI: `aws glue delete-database`
- boto3: `delete_database` (client `glue`)
- IAM actions: `glue:DeleteDatabase`

Request (`DeleteDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the database resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database to delete. For Hive compatibility, this must be all lowercase. |

Response (`DeleteDatabaseResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteDevEndpoint`

- Deletes a specified development endpoint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteDevEndpoint`
- CLI: `aws glue delete-dev-endpoint`
- boto3: `delete_dev_endpoint` (client `glue`)
- IAM actions: `glue:DeleteDevEndpoint`

Request (`DeleteDevEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes |  | The name of the `DevEndpoint`. |

Response (`DeleteDevEndpointResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteFormType`

- Deletes a form type from Glue Data Catalog. A form type cannot be deleted if it is still referenced by an asset type.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteFormType`
- CLI: `aws glue delete-form-type`
- boto3: `delete_form_type` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteFormTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..256; pattern `^(?![\.:])([\w.]+(::))?[A-Z]\w*$` | The identifier of the form type to delete. |

Response (`DeleteFormTypeResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `DeleteGlossary`

- Deletes a business glossary from Glue Data Catalog. A glossary cannot be deleted if it still contains glossary terms.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteGlossary`
- CLI: `aws glue delete-glossary`
- boto3: `delete_glossary` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteGlossaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary to delete. |

Response (`DeleteGlossaryResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `DeleteGlossaryTerm`

- Deletes a glossary term from Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteGlossaryTerm`
- CLI: `aws glue delete-glossary-term`
- boto3: `delete_glossary_term` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteGlossaryTermRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary term to delete. |

Response (`DeleteGlossaryTermResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `DeleteGlueIdentityCenterConfiguration`

- Deletes the existing Glue Identity Center configuration, removing the integration between Glue and Amazon Web Services IAM Identity Center.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteGlueIdentityCenterConfiguration`
- CLI: `aws glue delete-glue-identity-center-configuration`
- boto3: `delete_glue_identity_center_configuration` (client `glue`)
- IAM actions: `glue:DeleteGlueIdentityCenterConfiguration`

Request (`DeleteGlueIdentityCenterConfigurationRequest`):

(no members)

Response (`DeleteGlueIdentityCenterConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteIntegration`

- Deletes the specified Zero-ETL integration.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteIntegration`
- CLI: `aws glue delete-integration`
- boto3: `delete_integration` (client `glue`)
- IAM actions: `glue:DeleteIntegration`

Request (`DeleteIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationIdentifier` | string | yes | length 1..128 | The Amazon Resource Name (ARN) for the integration. |

Response (`DeleteIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceArn` | string | length 1..512 | The ARN of the source for the integration. |
| `TargetArn` | string | length 1..512 | The ARN of the target for the integration. |
| `IntegrationName` | string | length 1..128 | A unique name for an integration in Glue. |
| `Description` | string | length 0..1000; pattern `^[\S\s]*$` | A description of the integration. |
| `IntegrationArn` | string | length 1..128 | The Amazon Resource Name (ARN) for the integration. |
| `KmsKeyId` | string | length 1..2048 | The ARN of a KMS key used for encrypting the channel. |
| `AdditionalEncryptionContext` | map<string, string> |  | An optional set of non-secret key–value pairs that contains additional contextual information for encryption. |
| `Tags` | list<[Tag](shapes-6.md#tag)> |  | Metadata assigned to the resource consisting of a list of key-value pairs. |
| `Status` | [IntegrationStatus](shapes-3.md#integrationstatus) |  | The status of the integration being deleted.<br>The possible statuses are:<br>- CREATING: The integration is being created.<br>- ACTIVE: The integration creation succeeds.<br>- MODIFYING: The integration is being modified.<br>- FAILED: The integration creation fails.<br>- DELETING: The integration is deleted.<br>- SYNCING: The integration is synchronizing.<br>- NEEDS_ATTENTION: The integration needs attention, such as synchronization. |
| `CreateTime` | timestamp |  | The time when the integration was created, in UTC. |
| `Errors` | list<[IntegrationError](shapes-3.md#integrationerror)> |  | A list of errors associated with the integration. |
| `DataFilter` | string | length 1..2048 | Selects source tables for the integration using Maxwell filter syntax. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IntegrationConflictOperationFault`](shapes-3.md#integrationconflictoperationfault), [`IntegrationNotFoundFault`](shapes-3.md#integrationnotfoundfault), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`InvalidIntegrationStateFault`](shapes-3.md#invalidintegrationstatefault), [`InvalidStateException`](shapes-3.md#invalidstateexception), [`ValidationException`](shapes-6.md#validationexception)

### `DeleteIntegrationResourceProperty`

- This API is used for deleting the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN (for the target).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteIntegrationResourceProperty`
- CLI: `aws glue delete-integration-resource-property`
- boto3: `delete_integration_resource_property` (client `glue`)
- IAM actions: `glue:DeleteIntegrationResourceProperty`

Request (`DeleteIntegrationResourcePropertyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |

Response (`DeleteIntegrationResourcePropertyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `DeleteIntegrationTableProperties`

- Deletes the table properties that have been created for the tables that need to be replicated.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteIntegrationTableProperties`
- CLI: `aws glue delete-integration-table-properties`
- boto3: `delete_integration_table_properties` (client `glue`)
- IAM actions: `glue:DeleteIntegrationTableProperties`

Request (`DeleteIntegrationTablePropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `TableName` | string | yes | length 1..128 | The name of the table to be replicated. |

Response (`DeleteIntegrationTablePropertiesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `DeleteJob`

- Deletes a specified job definition. If the job definition is not found, no exception is thrown.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteJob`
- CLI: `aws glue delete-job`
- boto3: `delete_job` (client `glue`)
- IAM actions: `glue:DeleteJob`

Request (`DeleteJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition to delete. |

Response (`DeleteJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition that was deleted. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteMLTransform`

- Deletes an Glue machine learning transform. Machine learning transforms are a special type of transform that use machine learning to learn the details of the transformation to be performed by learning from examples provided by humans. These transformations are then saved by Glue. If you no longer need a transform, you can delete it by calling `DeleteMLTransforms`. However, any Glue jobs that still reference the deleted transform will no longer succeed.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteMLTransform`
- CLI: `aws glue delete-ml-transform`
- boto3: `delete_ml_transform` (client `glue`)
- IAM actions: `glue:DeleteMLTransform`

Request (`DeleteMLTransformRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the transform to delete. |

Response (`DeleteMLTransformResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the transform that was deleted. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeletePartition`

- Deletes a specified partition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeletePartition`
- CLI: `aws glue delete-partition`
- boto3: `delete_partition` (client `glue`)
- IAM actions: `glue:DeletePartition`

Request (`DeletePartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partition to be deleted resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which the table in question resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table that contains the partition to be deleted. |
| `PartitionValues` | list<string> | yes |  | The values that define the partition. |

Response (`DeletePartitionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeletePartitionIndex`

- Deletes a specified partition index from an existing table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeletePartitionIndex`
- CLI: `aws glue delete-partition-index`
- boto3: `delete_partition_index` (client `glue`)
- IAM actions: `glue:UpdateTable`

Request (`DeletePartitionIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID where the table resides. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies the name of a database from which you want to delete a partition index. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies the name of a table from which you want to delete a partition index. |
| `IndexName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partition index to be deleted. |

Response (`DeletePartitionIndexResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteRegistry`

- Delete the entire registry including schema and all of its versions. To get the status of the delete operation, you can call the `GetRegistry` API after the asynchronous call. Deleting a registry will deactivate all online operations for the registry such as the `UpdateRegistry`, `CreateSchema`, `UpdateSchema`, and `RegisterSchemaVersion` APIs.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteRegistry`
- CLI: `aws glue delete-registry`
- boto3: `delete_registry` (client `glue`)
- IAM actions: `glue:DeleteRegistry`

Request (`DeleteRegistryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryId` | [RegistryId](shapes-4.md#registryid) | yes |  | This is a wrapper structure that may contain the registry name and Amazon Resource Name (ARN). |

Response (`DeleteRegistryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry being deleted. |
| `RegistryArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the registry being deleted. |
| `Status` | [RegistryStatus](shapes-4.md#registrystatus) |  | The status of the registry. A successful operation will return the `Deleting` status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `DeleteResourcePolicy`

- Deletes a specified policy.<br>To restrict who can delete the Data Catalog resource policy, use a `Deny` statement for `glue:DeleteResourcePolicy` in an identity-based policy or a service control policy (SCP), not in the Data Catalog resource policy. This prevents a resource policy from blocking its own removal.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteResourcePolicy`
- CLI: `aws glue delete-resource-policy`
- boto3: `delete_resource_policy` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `glue:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyHashCondition` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The hash value returned when this policy was set. |
| `ResourceArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The ARN of the Glue resource for the resource policy to be deleted. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`ConditionCheckFailureException`](shapes-1.md#conditioncheckfailureexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteSchema`

- Deletes the entire schema set, including the schema set and all of its versions. To get the status of the delete operation, you can call `GetSchema` API after the asynchronous call. Deleting a registry will deactivate all online operations for the schema, such as the `GetSchemaByDefinition`, and `RegisterSchemaVersion` APIs.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteSchema`
- CLI: `aws glue delete-schema`
- boto3: `delete_schema` (client `glue`)
- IAM actions: `glue:DeleteSchema`

Request (`DeleteSchemaInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure that may contain the schema name and Amazon Resource Name (ARN). |

Response (`DeleteSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema being deleted. |
| `SchemaName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema being deleted. |
| `Status` | [SchemaStatus](shapes-5.md#schemastatus) |  | The status of the schema. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `DeleteSchemaVersions`

- Remove versions from the specified schema. A version number or range may be supplied. If the compatibility mode forbids deleting of a version that is necessary, such as BACKWARDS_FULL, an error is returned. Calling the `GetSchemaVersions` API after this call will list the status of the deleted versions.<br>When the range of version numbers contain check pointed version, the API will return a 409 conflict and will not proceed with the deletion. You have to remove the checkpoint first using the `DeleteSchemaCheckpoint` API before using this API.<br>You cannot use the `DeleteSchemaVersions` API to delete the first schema version in the schema set. The first schema version can only be deleted by the `DeleteSchema` API. This operation will also delete the attached `SchemaVersionMetadata` under the schema versions. Hard deletes will be enforced on the database.<br>If the compatibility mode forbids deleting of a version that is necessary, such as BACKWARDS_FULL, an error is returned.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteSchemaVersions`
- CLI: `aws glue delete-schema-versions`
- boto3: `delete_schema_versions` (client `glue`)
- IAM actions: `glue:DeleteSchemaVersions`

Request (`DeleteSchemaVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure that may contain the schema name and Amazon Resource Name (ARN). |
| `Versions` | string | yes | length 1..100000; pattern `^[1-9][0-9]*\|[1-9][0-9]*-[1-9][0-9]*$` | A version range may be supplied which may be of the format:<br>- a single version number, 5<br>- a range, 5-8 : deletes versions 5, 6, 7, 8 |

Response (`DeleteSchemaVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaVersionErrors` | list<[SchemaVersionErrorItem](shapes-5.md#schemaversionerroritem)> |  | A list of `SchemaVersionErrorItem` objects, each containing an error and schema version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `DeleteSecurityConfiguration`

- Deletes a specified security configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteSecurityConfiguration`
- CLI: `aws glue delete-security-configuration`
- boto3: `delete_security_configuration` (client `glue`)
- IAM actions: `glue:DeleteSecurityConfiguration`

Request (`DeleteSecurityConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration to delete. |

Response (`DeleteSecurityConfigurationResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteSession`

- Deletes the session.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteSession`
- CLI: `aws glue delete-session`
- boto3: `delete_session` (client `glue`)
- IAM actions: `glue:DeleteSession`

Request (`DeleteSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the session to be deleted. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the origin of the delete session request. |

Response (`DeleteSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Returns the ID of the deleted session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IllegalSessionStateException`](shapes-3.md#illegalsessionstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteTable`

- Removes a table definition from the Data Catalog.<br>Note:<br>After completing this operation, you no longer have access to the table versions and partitions that belong to the deleted table. Glue deletes these "orphaned" resources asynchronously in a timely manner, at the discretion of the service.<br>To ensure the immediate deletion of all related resources, before calling `DeleteTable`, use `DeleteTableVersion` or `BatchDeleteTableVersion`, and `DeletePartition` or `BatchDeletePartition`, to delete any resources that belong to the table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteTable`
- CLI: `aws glue delete-table`
- boto3: `delete_table` (client `glue`)
- IAM actions: `glue:DeleteTable`

Request (`DeleteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which the table resides. For Hive compatibility, this name is entirely lowercase. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table to be deleted. For Hive compatibility, this name is entirely lowercase. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to delete the table contents. |

Response (`DeleteTableResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-4.md#resourcenotreadyexception)

### `DeleteTableOptimizer`

- Deletes an optimizer and all associated metadata for a table. The optimization will no longer be performed on the table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteTableOptimizer`
- CLI: `aws glue delete-table-optimizer`
- boto3: `delete_table_optimizer` (client `glue`)
- IAM actions: `glue:DeleteTableOptimizer`

Request (`DeleteTableOptimizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `Type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | yes |  | The type of table optimizer. |

Response (`DeleteTableOptimizerResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `DeleteTableVersion`

- Deletes a specified version of a table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteTableVersion`
- CLI: `aws glue delete-table-version`
- boto3: `delete_table_version` (client `glue`)
- IAM actions: `glue:DeleteTableVersion`

Request (`DeleteTableVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the tables reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database in the catalog in which the table resides. For Hive compatibility, this name is entirely lowercase. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. For Hive compatibility, this name is entirely lowercase. |
| `VersionId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the table version to be deleted. A `VersionID` is a string representation of an integer. Each version is incremented by 1. |

Response (`DeleteTableVersionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteTrigger`

- Deletes a specified trigger. If the trigger is not found, no exception is thrown.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteTrigger`
- CLI: `aws glue delete-trigger`
- boto3: `delete_trigger` (client `glue`)
- IAM actions: `glue:DeleteTrigger`

Request (`DeleteTriggerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger to delete. |

Response (`DeleteTriggerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger that was deleted. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteUsageProfile`

- Deletes the Glue specified usage profile.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteUsageProfile`
- CLI: `aws glue delete-usage-profile`
- boto3: `delete_usage_profile` (client `glue`)
- IAM actions: `glue:DeleteUsageProfile`

Request (`DeleteUsageProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile to delete. |

Response (`DeleteUsageProfileResponse`):

(no members)

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteUserDefinedFunction`

- Deletes an existing function definition from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteUserDefinedFunction`
- CLI: `aws glue delete-user-defined-function`
- boto3: `delete_user_defined_function` (client `glue`)
- IAM actions: `glue:DeleteUserDefinedFunction`

Request (`DeleteUserDefinedFunctionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the function to be deleted is located. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the function is located. |
| `FunctionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the function definition to be deleted. |

Response (`DeleteUserDefinedFunctionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DeleteWorkflow`

- Deletes a workflow.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DeleteWorkflow`
- CLI: `aws glue delete-workflow`
- boto3: `delete_workflow` (client `glue`)
- IAM actions: `glue:DeleteWorkflow`

Request (`DeleteWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow to be deleted. |

Response (`DeleteWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow specified in input. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `DescribeConnectionType`

- The `DescribeConnectionType` API provides full details of the supported options for a given connection type in Glue. The response includes authentication configuration details that show supported authentication types and properties, and RestConfiguration for custom REST-based connection types registered via `RegisterConnectionType`.<br>See also: `ListConnectionTypes`, `RegisterConnectionType`, `DeleteConnectionType`
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DescribeConnectionType`
- CLI: `aws glue describe-connection-type`
- boto3: `describe_connection_type` (client `glue`)
- IAM actions: `glue:DescribeConnectionType`

Request (`DescribeConnectionTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionType` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection type to be described. |

Response (`DescribeConnectionTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionType` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection type. |
| `Description` | string | length 0..1024 | A description of the connection type. |
| `Capabilities` | [Capabilities](shapes-1.md#capabilities) |  | The supported authentication types, data interface types (compute environments), and data operations of the connector. |
| `ConnectionProperties` | map<string, [Property](shapes-4.md#property)> |  | Connection properties which are common across compute environments. |
| `ConnectionOptions` | map<string, [Property](shapes-4.md#property)> |  | Returns properties that can be set when creating a connection in the `ConnectionInput.ConnectionProperties`. `ConnectionOptions` defines parameters that can be set in a Spark ETL script in the connection options map passed to a dataframe. |
| `AuthenticationConfiguration` | [AuthConfiguration](shapes-4.md#authconfiguration) |  | The type of authentication used for the connection. |
| `ComputeEnvironmentConfigurations` | map<string, [ComputeEnvironmentConfiguration](shapes-4.md#computeenvironmentconfiguration)> |  | The compute environments that are supported by the connection. |
| `PhysicalConnectionRequirements` | map<string, [Property](shapes-4.md#property)> |  | Physical requirements for a connection, such as VPC, Subnet and Security Group specifications. |
| `AthenaConnectionProperties` | map<string, [Property](shapes-4.md#property)> |  | Connection properties specific to the Athena compute environment. |
| `PythonConnectionProperties` | map<string, [Property](shapes-4.md#property)> |  | Connection properties specific to the Python compute environment. |
| `SparkConnectionProperties` | map<string, [Property](shapes-4.md#property)> |  | Connection properties specific to the Spark compute environment. |
| `RestConfiguration` | [RestConfiguration](shapes-5.md#restconfiguration) |  | HTTP request and response configuration, validation endpoint, and entity configurations for REST based data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ValidationException`](shapes-6.md#validationexception)

### `DescribeEntity`

- Provides details regarding the entity used with the connection type, with a description of the data model for each field in the selected entity.<br>The response includes all the fields which make up the entity.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DescribeEntity`
- CLI: `aws glue describe-entity`
- boto3: `describe_entity` (client `glue`)
- IAM actions: `glue:DescribeEntity`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Fields`

Request (`DescribeEntityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection that contains the connection type credentials. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID of the catalog that contains the connection. This can be null, By default, the Amazon Web Services Account ID is the catalog ID. |
| `EntityName` | string | yes |  | The name of the entity that you want to describe from the connection type. |
| `NextToken` | string | no | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, included if this is a continuation call. |
| `DataStoreApiVersion` | string | no | length 1..256; pattern `^[a-zA-Z0-9.-]*$` | The version of the API used for the data store. |

Response (`DescribeEntityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Fields` | list<[Field](shapes-2.md#field)> |  | Describes the fields for that connector entity. This is the list of `Field` objects. `Field` is very similar to column in a database. The `Field` object has information about different properties associated with fields in the connector. |
| `NextToken` | string | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `DescribeInboundIntegrations`

- Returns a list of inbound integrations for the specified integration.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DescribeInboundIntegrations`
- CLI: `aws glue describe-inbound-integrations`
- boto3: `describe_inbound_integrations` (client `glue`)
- IAM actions: `glue:DescribeInboundIntegrations`

Request (`DescribeInboundIntegrationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | no | length 1..128 | The Amazon Resource Name (ARN) of the integration. |
| `Marker` | string | no | length 1..128 | A token to specify where to start paginating. This is the marker from a previously truncated response. |
| `MaxRecords` | integer | no |  | The total number of items to return in the output. |
| `TargetArn` | string | no | length 1..512 | The Amazon Resource Name (ARN) of the target resource in the integration. |

Response (`DescribeInboundIntegrationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InboundIntegrations` | list<[InboundIntegration](shapes-3.md#inboundintegration)> |  | A list of inbound integrations. |
| `Marker` | string | length 1..128 | A value that indicates the starting point for the next set of response records in a subsequent request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IntegrationNotFoundFault`](shapes-3.md#integrationnotfoundfault), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`TargetResourceNotFound`](shapes-6.md#targetresourcenotfound), [`ValidationException`](shapes-6.md#validationexception)

### `DescribeIntegrations`

- The API is used to retrieve a list of integrations.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DescribeIntegrations`
- CLI: `aws glue describe-integrations`
- boto3: `describe_integrations` (client `glue`)
- IAM actions: `glue:DescribeIntegrations`

Request (`DescribeIntegrationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationIdentifier` | string | no | length 1..128 | The Amazon Resource Name (ARN) for the integration. |
| `Marker` | string | no | length 1..128 | A value that indicates the starting point for the next set of response records in a subsequent request. |
| `MaxRecords` | integer | no |  | The total number of items to return in the output. |
| `Filters` | list<[IntegrationFilter](shapes-3.md#integrationfilter)> | no |  | A list of key and values, to filter down the results. Supported keys are "Status", "IntegrationName", and "SourceArn". IntegrationName is limited to only one value. |

Response (`DescribeIntegrationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Integrations` | list<[Integration](shapes-6.md#integration)> |  | A list of zero-ETL integrations. |
| `Marker` | string | length 1..128 | A value that indicates the starting point for the next set of response records in a subsequent request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IntegrationNotFoundFault`](shapes-3.md#integrationnotfoundfault), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ValidationException`](shapes-6.md#validationexception)

### `DisassociateGlossaryTerms`

- Removes the association of one or more glossary terms from an asset in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.DisassociateGlossaryTerms`
- CLI: `aws glue disassociate-glossary-terms`
- boto3: `disassociate_glossary_terms` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisassociateGlossaryTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetIdentifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset to disassociate glossary terms from. |
| `IterableFormName` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form. When specified along with `itemIdentifier`, the glossary terms are disassociated from an item within the iterable form rather than the asset itself. |
| `ItemIdentifier` | string | no | length 1..1087 | The identifier of the item within the iterable form. Required when `iterableFormName` is specified. |
| `GlossaryTermIdentifiers` | list<string> | yes | length 1..10 | The list of glossary term identifiers to disassociate from the asset. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`DisassociateGlossaryTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssetId` | string | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `IterableFormName` | string | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form, if the disassociation targets an item. |
| `ItemId` | string |  | The identifier of the item within the iterable form, if applicable. |
| `GlossaryTerms` | list<string> |  | The remaining glossary terms associated with the asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetAsset`

- Retrieves the metadata for an asset in Glue Data Catalog, including its forms, additional attachments, and associated glossary terms.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetAsset`
- CLI: `aws glue get-asset`
- boto3: `get_asset` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetAssetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset to retrieve. |

Response (`GetAssetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `Name` | string | length 1..256 | The name of the asset. |
| `Description` | string | length 0..2048 | The description of the asset. |
| `CreatedAt` | timestamp |  | The timestamp at which the asset was created. |
| `UpdatedAt` | timestamp |  | The timestamp at which the asset was last updated. |
| `AssetTypeId` | string | length 1..256 | The identifier of the asset type for this asset. |
| `GlossaryTerms` | list<string> |  | The identifiers of the glossary terms associated with the asset. |
| `Forms` | map<string, [AssetFormEntry](shapes-1.md#assetformentry)> |  | The forms on the asset, keyed by form name. |
| `Attachments` | map<string, [AssetFormEntry](shapes-1.md#assetformentry)> |  | Additional attachments on the asset for more context, keyed by attachment name. |
| `IterableForms` | map<string, [IterableFormEntry](shapes-3.md#iterableformentry)> |  | The iterable forms available on the asset, keyed by form name (for example, `columns`). Use the form name with `ListIterableForms` or `BatchGetIterableForms` to retrieve the form's items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetAssetType`

- Retrieves an asset type in Glue Data Catalog by its identifier.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetAssetType`
- CLI: `aws glue get-asset-type`
- boto3: `get_asset_type` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetAssetTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..256 | The identifier of the asset type to retrieve. |

Response (`GetAssetTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..256 | The identifier of the asset type. |
| `Name` | string | length 1..128; pattern `^(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$` | The name of the asset type. |
| `Forms` | map<string, [AssetTypeFormOutput](shapes-1.md#assettypeformoutput)> |  | The forms that make up the asset type, keyed by form name. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetBlueprint`

- Retrieves the details of a blueprint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetBlueprint`
- CLI: `aws glue get-blueprint`
- boto3: `get_blueprint` (client `glue`)
- IAM actions: `glue:GetBlueprint`

Request (`GetBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the blueprint. |
| `IncludeBlueprint` | boolean | no |  | Specifies whether or not to include the blueprint in the response. |
| `IncludeParameterSpec` | boolean | no |  | Specifies whether or not to include the parameter specification. |

Response (`GetBlueprintResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Blueprint` | [Blueprint](shapes-3.md#blueprint) |  | Returns a `Blueprint` object. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetBlueprintRun`

- Retrieves the details of a blueprint run.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetBlueprintRun`
- CLI: `aws glue get-blueprint-run`
- boto3: `get_blueprint_run` (client `glue`)
- IAM actions: `glue:GetBlueprintRun`

Request (`GetBlueprintRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintName` | string | yes | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the blueprint. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The run ID for the blueprint run you want to retrieve. |

Response (`GetBlueprintRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueprintRun` | [BlueprintRun](shapes-1.md#blueprintrun) |  | Returns a `BlueprintRun` object. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetBlueprintRuns`

- Retrieves the details of blueprint runs for a specified blueprint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetBlueprintRuns`
- CLI: `aws glue get-blueprint-runs`
- boto3: `get_blueprint_runs` (client `glue`)
- IAM actions: `glue:GetBlueprintRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetBlueprintRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the blueprint. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of a list to return. |

Response (`GetBlueprintRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueprintRuns` | list<[BlueprintRun](shapes-1.md#blueprintrun)> |  | Returns a list of `BlueprintRun` objects. |
| `NextToken` | string |  | A continuation token, if not all blueprint runs have been returned. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetCatalog`

- The name of the Catalog to retrieve. This should be all lowercase.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCatalog`
- CLI: `aws glue get-catalog`
- boto3: `get_catalog` (client `glue`)
- IAM actions: `glue:GetCatalog`

Request (`GetCatalogRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the parent catalog in which the catalog resides. If none is provided, the Amazon Web Services Account Number is used by default. |

Response (`GetCatalogResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Catalog` | [Catalog](shapes-6.md#catalog) |  | A `Catalog` object. The definition of the specified catalog in the Glue Data Catalog. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetCatalogDiscovery`

- Retrieves the catalog discovery mode for the Glue Data Catalog in your account, and any problems with the last change to it.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCatalogDiscovery`
- CLI: `aws glue get-catalog-discovery`
- boto3: `get_catalog_discovery` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetCatalogDiscoveryInput`):

(no members)

Response (`GetCatalogDiscoveryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Mode` | [CatalogDiscoveryMode](shapes-1.md#catalogdiscoverymode) |  | Whether business context and search is turned on for the Data Catalog. Valid values are `OPTED_IN` and `OPTED_OUT`. |
| `Errors` | list<[CatalogDiscoveryError](shapes-1.md#catalogdiscoveryerror)> | length 0..25 | The problems with the last change to the catalog discovery mode. This includes the work that Glue runs in the background after the change. The list is empty when nothing failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetCatalogImportStatus`

- Retrieves the status of a migration operation.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCatalogImportStatus`
- CLI: `aws glue get-catalog-import-status`
- boto3: `get_catalog_import_status` (client `glue`)
- IAM actions: `glue:GetCatalogImportStatus`

Request (`GetCatalogImportStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog to migrate. Currently, this should be the Amazon Web Services account ID. |

Response (`GetCatalogImportStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportStatus` | [CatalogImportStatus](shapes-1.md#catalogimportstatus) |  | The status of the specified catalog migration. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetCatalogs`

- Retrieves all catalogs defined in a catalog in the Glue Data Catalog. For a Redshift-federated catalog use case, this operation returns the list of catalogs mapped to Redshift databases in the Redshift namespace catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetCatalogs`
- CLI: `aws glue get-catalogs`
- boto3: `get_catalogs` (client `glue`)
- IAM actions: `glue:GetCatalogs`, `athena:GetCatalogs`

Request (`GetCatalogsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentCatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the parent catalog in which the catalog resides. If none is provided, the Amazon Web Services Account Number is used by default. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of catalogs to return in one response. |
| `Recursive` | boolean | no | model default `false` | Whether to list all catalogs across the catalog hierarchy, starting from the `ParentCatalogId`. Defaults to `false` . When `true`, all catalog objects in the `ParentCatalogID` hierarchy are enumerated in the response. |
| `IncludeRoot` | boolean | no |  | Whether to list the default catalog in the account and region in the response. Defaults to `false`. When `true` and `ParentCatalogId = NULL \| Amazon Web Services Account ID`, all catalogs and the default catalog are enumerated in the response.<br>When the `ParentCatalogId` is not equal to null, and this attribute is passed as `false` or `true`, an `InvalidInputException` is thrown. |
| `HasDatabases` | boolean | no |  | When `true`, the response only includes catalogs that can contain databases. Some catalogs are organizational containers that hold only other catalogs, not databases. When this parameter is set to `true`, those container-only catalogs are excluded, and only catalogs capable of containing databases are returned. Defaults to `false`. |

Response (`GetCatalogsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CatalogList` | list<[Catalog](shapes-6.md#catalog)> |  | An array of `Catalog` objects. A list of `Catalog` objects from the specified parent catalog. |
| `NextToken` | string |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetClassifier`

- Retrieve a classifier by name.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetClassifier`
- CLI: `aws glue get-classifier`
- boto3: `get_classifier` (client `glue`)
- IAM actions: `glue:GetClassifier`

Request (`GetClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the classifier to retrieve. |

Response (`GetClassifierResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Classifier` | [Classifier](shapes-7.md#classifier) |  | The requested classifier. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetClassifiers`

- Lists all classifier objects in the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetClassifiers`
- CLI: `aws glue get-classifiers`
- boto3: `get_classifiers` (client `glue`)
- IAM actions: `glue:GetClassifiers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetClassifiersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The size of the list to return (optional). |
| `NextToken` | string | no |  | An optional continuation token. |

Response (`GetClassifiersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Classifiers` | list<[Classifier](shapes-7.md#classifier)> |  | The requested list of classifier objects. |
| `NextToken` | string |  | A continuation token. |

Errors: [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetColumnStatisticsForPartition`

- Retrieves partition statistics of columns.<br>The Identity and Access Management (IAM) permission required for this operation is `GetPartition`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetColumnStatisticsForPartition`
- CLI: `aws glue get-column-statistics-for-partition`
- boto3: `get_column_statistics_for_partition` (client `glue`)
- IAM actions: `glue:GetPartition`

Request (`GetColumnStatisticsForPartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `PartitionValues` | list<string> | yes |  | A list of partition values identifying the partition. |
| `ColumnNames` | list<string> | yes | length 0..100 | A list of the column names. |

Response (`GetColumnStatisticsForPartitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ColumnStatisticsList` | list<[ColumnStatistics](shapes-5.md#columnstatistics)> |  | List of ColumnStatistics that failed to be retrieved. |
| `Errors` | list<[ColumnError](shapes-2.md#columnerror)> |  | Error occurred during retrieving column statistics data. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/glue/2017-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 39 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/glue/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
