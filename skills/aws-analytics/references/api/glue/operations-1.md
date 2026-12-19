---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue operations (glue) (part 1/6)

## Signature / Usage

Operations of `glue` (sdkId `Glue`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateGlossaryTerms`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSGlue.AssociateGlossaryTerms
```

## Options / Props

### `AssociateGlossaryTerms`

- Associates one or more glossary terms with an asset in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.AssociateGlossaryTerms`
- CLI: `aws glue associate-glossary-terms`
- boto3: `associate_glossary_terms` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AssociateGlossaryTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetIdentifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset to associate glossary terms with. |
| `IterableFormName` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form. When specified along with `itemIdentifier`, the glossary terms are associated with an item within the iterable form rather than the asset itself. |
| `ItemIdentifier` | string | no | length 1..1087 | The identifier of the item within the iterable form. Required when `iterableFormName` is specified. |
| `GlossaryTermIdentifiers` | list<string> | yes | length 1..10 | The list of glossary term identifiers to associate with the asset. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`AssociateGlossaryTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssetId` | string | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `IterableFormName` | string | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form, if the association targets an item. |
| `ItemId` | string |  | The identifier of the item within the iterable form, if applicable. |
| `GlossaryTerms` | list<string> |  | The glossary terms now associated with the asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `BatchCreatePartition`

- Creates one or more partitions in a batch operation.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchCreatePartition`
- CLI: `aws glue batch-create-partition`
- boto3: `batch_create_partition` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`BatchCreatePartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog in which the partition is to be created. Currently, this should be the Amazon Web Services account ID. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the metadata database in which the partition is to be created. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the metadata table in which the partition is to be created. |
| `PartitionInputList` | list<[PartitionInput](shapes-5.md#partitioninput)> | yes | length 0..100 | A list of `PartitionInput` structures that define the partitions to be created. |

Response (`BatchCreatePartitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[PartitionError](shapes-4.md#partitionerror)> |  | The errors encountered when trying to create the requested partitions. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `BatchDeleteConnection`

- Deletes a list of connection definitions from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchDeleteConnection`
- CLI: `aws glue batch-delete-connection`
- boto3: `batch_delete_connection` (client `glue`)
- IAM actions: `glue:BatchDeleteConnection`, `glue:DeleteConnection`

Request (`BatchDeleteConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the connections reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `ConnectionNameList` | list<string> | yes | length 0..25 | A list of names of the connections to delete. |

Response (`BatchDeleteConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Succeeded` | list<string> |  | A list of names of the connection definitions that were successfully deleted. |
| `Errors` | map<string, [ErrorDetail](shapes-2.md#errordetail)> |  | A map of the names of connections that were not successfully deleted to error details. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchDeletePartition`

- Deletes one or more partitions in a batch operation.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchDeletePartition`
- CLI: `aws glue batch-delete-partition`
- boto3: `batch_delete_partition` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`BatchDeletePartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partition to be deleted resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which the table in question resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table that contains the partitions to be deleted. |
| `PartitionsToDelete` | list<[PartitionValueList](shapes-4.md#partitionvaluelist)> | yes | length 0..25 | A list of `PartitionInput` structures that define the partitions to be deleted. |

Response (`BatchDeletePartitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[PartitionError](shapes-4.md#partitionerror)> |  | The errors encountered when trying to delete the requested partitions. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchDeleteTable`

- Deletes multiple tables at once.<br>Note:<br>After completing this operation, you no longer have access to the table versions and partitions that belong to the deleted table. Glue deletes these "orphaned" resources asynchronously in a timely manner, at the discretion of the service.<br>To ensure the immediate deletion of all related resources, before calling `BatchDeleteTable`, use `DeleteTableVersion` or `BatchDeleteTableVersion`, and `DeletePartition` or `BatchDeletePartition`, to delete any resources that belong to the table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchDeleteTable`
- CLI: `aws glue batch-delete-table`
- boto3: `batch_delete_table` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`BatchDeleteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database in which the tables to delete reside. For Hive compatibility, this name is entirely lowercase. |
| `TablesToDelete` | list<string> | yes | length 0..100 | A list of the table to delete. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to delete the table contents. |

Response (`BatchDeleteTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[TableError](shapes-5.md#tableerror)> |  | A list of errors encountered in attempting to delete the specified tables. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-4.md#resourcenotreadyexception)

### `BatchDeleteTableVersion`

- Deletes a specified batch of versions of a table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchDeleteTableVersion`
- CLI: `aws glue batch-delete-table-version`
- boto3: `batch_delete_table_version` (client `glue`)
- IAM actions: `glue:BatchDeleteTableVersion`, `glue:DeleteTableVersion`

Request (`BatchDeleteTableVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the tables reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database in the catalog in which the table resides. For Hive compatibility, this name is entirely lowercase. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. For Hive compatibility, this name is entirely lowercase. |
| `VersionIds` | list<string> | yes | length 0..100 | A list of the IDs of versions to be deleted. A `VersionId` is a string representation of an integer. Each version is incremented by 1. |

Response (`BatchDeleteTableVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[TableVersionError](shapes-6.md#tableversionerror)> |  | A list of errors encountered while trying to delete the specified table versions. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetBlueprints`

- Retrieves information about a list of blueprints.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetBlueprints`
- CLI: `aws glue batch-get-blueprints`
- boto3: `batch_get_blueprints` (client `glue`)
- IAM actions: `glue:BatchGetBlueprints`, `glue:GetBlueprint`

Request (`BatchGetBlueprintsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | yes | length 1..25 | A list of blueprint names. |
| `IncludeBlueprint` | boolean | no |  | Specifies whether or not to include the blueprint in the response. |
| `IncludeParameterSpec` | boolean | no |  | Specifies whether or not to include the parameters, as a JSON string, for the blueprint in the response. |

Response (`BatchGetBlueprintsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Blueprints` | list<[Blueprint](shapes-3.md#blueprint)> |  | Returns a list of blueprint as a `Blueprints` object. |
| `MissingBlueprints` | list<string> |  | Returns a list of `BlueprintNames` that were not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetCrawlers`

- Returns a list of resource metadata for a given list of crawler names. After calling the `ListCrawlers` operation, you can call this operation to access the data to which you have been granted permissions. This operation supports all IAM permissions, including permission conditions that uses tags.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetCrawlers`
- CLI: `aws glue batch-get-crawlers`
- boto3: `batch_get_crawlers` (client `glue`)
- IAM actions: `glue:BatchGetCrawlers`

Request (`BatchGetCrawlersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerNames` | list<string> | yes | length 0..100 | A list of crawler names, which might be the names returned from the `ListCrawlers` operation. |

Response (`BatchGetCrawlersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Crawlers` | list<[Crawler](shapes-6.md#crawler)> |  | A list of crawler definitions. |
| `CrawlersNotFound` | list<string> | length 0..100 | A list of names of crawlers that were not found. |

Errors: [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetCustomEntityTypes`

- Retrieves the details for the custom patterns specified by a list of names.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetCustomEntityTypes`
- CLI: `aws glue batch-get-custom-entity-types`
- boto3: `batch_get_custom_entity_types` (client `glue`)
- IAM actions: `glue:BatchGetCustomEntityTypes`, `glue:GetCustomEntityType`

Request (`BatchGetCustomEntityTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | yes | length 1..50 | A list of names of the custom patterns that you want to retrieve. |

Response (`BatchGetCustomEntityTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomEntityTypes` | list<[CustomEntityType](shapes-1.md#customentitytype)> |  | A list of `CustomEntityType` objects representing the custom patterns that have been created. |
| `CustomEntityTypesNotFound` | list<string> | length 1..50 | A list of the names of custom patterns that were not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetDataQualityResult`

- Retrieves a list of data quality results for the specified result IDs.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetDataQualityResult`
- CLI: `aws glue batch-get-data-quality-result`
- boto3: `batch_get_data_quality_result` (client `glue`)
- IAM actions: `glue:GetDataQualityResult`

Request (`BatchGetDataQualityResultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultIds` | list<string> | yes | length 1..100 | A list of unique result IDs for the data quality results. |

Response (`BatchGetDataQualityResultResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[DataQualityResult](shapes-3.md#dataqualityresult)> |  | A list of `DataQualityResult` objects representing the data quality results. |
| `ResultsNotFound` | list<string> | length 1..100 | A list of result IDs for which results were not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetDataQualityResultV2`

- Retrieves a list of data quality results for the specified result IDs. You can specify up to 100 result IDs in a single request.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetDataQualityResultV2`
- CLI: `aws glue batch-get-data-quality-result-v2`
- boto3: `batch_get_data_quality_result_v2` (client `glue`)
- IAM actions: `glue:GetDataQualityResult`

Request (`BatchGetDataQualityResultV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultIds` | list<string> | yes | length 1..100 | A list of unique result IDs for the data quality results. |

Response (`BatchGetDataQualityResultV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[DataQualityResultV2Item](shapes-3.md#dataqualityresultv2item)> | length 0..100 | A list of `DataQualityResultV2Item` objects representing the data quality results. |
| `ResultsNotFound` | list<string> | length 1..100 | A list of result IDs for which results were not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetDataQualityRulesetEvaluationRun`

- Retrieves the details of multiple evaluation runs in a single request.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetDataQualityRulesetEvaluationRun`
- CLI: `aws glue batch-get-data-quality-ruleset-evaluation-run`
- boto3: `batch_get_data_quality_ruleset_evaluation_run` (client `glue`)
- IAM actions: `glue:GetDataQualityRulesetEvaluationRun`

Request (`BatchGetDataQualityRulesetEvaluationRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunIds` | list<string> | yes | length 1..100 | A list of unique run identifiers for the evaluation runs to retrieve. |

Response (`BatchGetDataQualityRulesetEvaluationRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Runs` | list<[DataQualityRulesetEvaluationRun](shapes-6.md#dataqualityrulesetevaluationrun)> |  | A list of evaluation run details for the requested run IDs. |
| `RunsNotFound` | list<string> | length 1..100 | A list of run IDs that were not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetDevEndpoints`

- Returns a list of resource metadata for a given list of development endpoint names. After calling the `ListDevEndpoints` operation, you can call this operation to access the data to which you have been granted permissions. This operation supports all IAM permissions, including permission conditions that uses tags.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetDevEndpoints`
- CLI: `aws glue batch-get-dev-endpoints`
- boto3: `batch_get_dev_endpoints` (client `glue`)
- IAM actions: `glue:BatchGetDevEndpoints`, `glue:GetDevEndpoint`

Request (`BatchGetDevEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DevEndpointNames` | list<string> | yes | length 1..25 | The list of `DevEndpoint` names, which might be the names returned from the `ListDevEndpoint` operation. |

Response (`BatchGetDevEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DevEndpoints` | list<[DevEndpoint](shapes-6.md#devendpoint)> |  | A list of `DevEndpoint` definitions. |
| `DevEndpointsNotFound` | list<string> | length 1..25 | A list of `DevEndpoints` not found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetIterableForms`

- Retrieves multiple items from an iterable form on an asset in Glue Data Catalog in a single request.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetIterableForms`
- CLI: `aws glue batch-get-iterable-forms`
- boto3: `batch_get_iterable_forms` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`BatchGetIterableFormsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetIdentifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `IterableFormName` | string | yes | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form to retrieve items from. |
| `ItemIdentifiers` | list<string> | yes | length 1..100 | The list of item identifiers to retrieve. Each identifier can be an item ID or item name. |

Response (`BatchGetIterableFormsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[IterableFormItem](shapes-3.md#iterableformitem)> |  | The list of retrieved iterable form items. |
| `Errors` | list<[ItemError](shapes-3.md#itemerror)> |  | The list of errors for items that could not be retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `BatchGetJobs`

- Returns a list of resource metadata for a given list of job names. After calling the `ListJobs` operation, you can call this operation to access the data to which you have been granted permissions. This operation supports all IAM permissions, including permission conditions that uses tags.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetJobs`
- CLI: `aws glue batch-get-jobs`
- boto3: `batch_get_jobs` (client `glue`)
- IAM actions: `glue:BatchGetJobs`, `glue:GetJob`

Request (`BatchGetJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobNames` | list<string> | yes |  | A list of job names, which might be the names returned from the `ListJobs` operation. |

Response (`BatchGetJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Jobs` | list<[Job](shapes-7.md#job)> |  | A list of job definitions. |
| `JobsNotFound` | list<string> |  | A list of names of jobs not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetPartition`

- Retrieves partitions in a batch request.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetPartition`
- CLI: `aws glue batch-get-partition`
- boto3: `batch_get_partition` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`BatchGetPartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partitions' table. |
| `PartitionsToGet` | list<[PartitionValueList](shapes-4.md#partitionvaluelist)> | yes | length 0..1000 | A list of partition values identifying the partitions to retrieve. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  |  |
| `QuerySessionContext` | [QuerySessionContext](shapes-4.md#querysessioncontext) | no |  |  |

Response (`BatchGetPartitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Partitions` | list<[Partition](shapes-5.md#partition)> |  | A list of the requested partitions. |
| `UnprocessedKeys` | list<[PartitionValueList](shapes-4.md#partitionvaluelist)> | length 0..1000 | A list of the partition values in the request for which partitions were not returned. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`InvalidStateException`](shapes-3.md#invalidstateexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetTableOptimizer`

- Returns the configuration for the specified table optimizers.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetTableOptimizer`
- CLI: `aws glue batch-get-table-optimizer`
- boto3: `batch_get_table_optimizer` (client `glue`)
- IAM actions: `glue:BatchGetTableOptimizer`

Request (`BatchGetTableOptimizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entries` | list<[BatchGetTableOptimizerEntry](shapes-5.md#batchgettableoptimizerentry)> | yes |  | A list of `BatchGetTableOptimizerEntry` objects specifying the table optimizers to retrieve. |

Response (`BatchGetTableOptimizerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableOptimizers` | list<[BatchTableOptimizer](shapes-6.md#batchtableoptimizer)> |  | A list of `BatchTableOptimizer` objects. |
| `Failures` | list<[BatchGetTableOptimizerError](shapes-5.md#batchgettableoptimizererror)> |  | A list of errors from the operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `BatchGetTriggers`

- Returns a list of resource metadata for a given list of trigger names. After calling the `ListTriggers` operation, you can call this operation to access the data to which you have been granted permissions. This operation supports all IAM permissions, including permission conditions that uses tags.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetTriggers`
- CLI: `aws glue batch-get-triggers`
- boto3: `batch_get_triggers` (client `glue`)
- IAM actions: `glue:BatchGetTriggers`, `glue:GetTrigger`

Request (`BatchGetTriggersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TriggerNames` | list<string> | yes |  | A list of trigger names, which may be the names returned from the `ListTriggers` operation. |

Response (`BatchGetTriggersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Triggers` | list<[Trigger](shapes-6.md#trigger)> |  | A list of trigger definitions. |
| `TriggersNotFound` | list<string> |  | A list of names of triggers not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchGetWorkflows`

- Returns a list of resource metadata for a given list of workflow names. After calling the `ListWorkflows` operation, you can call this operation to access the data to which you have been granted permissions. This operation supports all IAM permissions, including permission conditions that uses tags.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchGetWorkflows`
- CLI: `aws glue batch-get-workflows`
- boto3: `batch_get_workflows` (client `glue`)
- IAM actions: `glue:BatchGetWorkflows`, `glue:GetWorkflow`

Request (`BatchGetWorkflowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | yes | length 1..25 | A list of workflow names, which may be the names returned from the `ListWorkflows` operation. |
| `IncludeGraph` | boolean | no |  | Specifies whether to include a graph when returning the workflow resource metadata. |

Response (`BatchGetWorkflowsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workflows` | list<[Workflow](shapes-7.md#workflow)> | length 1..25 | A list of workflow resource metadata. |
| `MissingWorkflows` | list<string> | length 1..25 | A list of names of workflows not found. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchPutDataQualityStatisticAnnotation`

- Annotate datapoints over time for a specific data quality statistic. The API requires both profileID and statisticID as part of the InclusionAnnotation input. The API only works for a single statisticId across multiple profiles.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchPutDataQualityStatisticAnnotation`
- CLI: `aws glue batch-put-data-quality-statistic-annotation`
- boto3: `batch_put_data_quality_statistic_annotation` (client `glue`)
- IAM actions: `glue:PutDataQualityStatisticAnnotation`

Request (`BatchPutDataQualityStatisticAnnotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InclusionAnnotations` | list<[DatapointInclusionAnnotation](shapes-3.md#datapointinclusionannotation)> | yes |  | A list of `DatapointInclusionAnnotation`'s. The InclusionAnnotations must contain a profileId and statisticId. If there are multiple InclusionAnnotations, the list must refer to a single statisticId across multiple profileIds. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Client Token. |

Response (`BatchPutDataQualityStatisticAnnotationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedInclusionAnnotations` | list<[AnnotationError](shapes-1.md#annotationerror)> |  | A list of `AnnotationError`'s. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `BatchStopJobRun`

- Stops one or more job runs for a specified job definition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchStopJobRun`
- CLI: `aws glue batch-stop-job-run`
- boto3: `batch_stop_job_run` (client `glue`)
- IAM actions: `glue:BatchStopJobRun`

Request (`BatchStopJobRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition for which to stop job runs. |
| `JobRunIds` | list<string> | yes | length 1..25 | A list of the `JobRunIds` that should be stopped for that job definition. |

Response (`BatchStopJobRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulSubmissions` | list<[BatchStopJobRunSuccessfulSubmission](shapes-1.md#batchstopjobrunsuccessfulsubmission)> |  | A list of the JobRuns that were successfully submitted for stopping. |
| `Errors` | list<[BatchStopJobRunError](shapes-2.md#batchstopjobrunerror)> |  | A list of the errors that were encountered in trying to stop `JobRuns`, including the `JobRunId` for which each error was encountered and details about the error. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `BatchUpdatePartition`

- Updates one or more partitions in a batch operation.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.BatchUpdatePartition`
- CLI: `aws glue batch-update-partition`
- boto3: `batch_update_partition` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`BatchUpdatePartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog in which the partition is to be updated. Currently, this should be the Amazon Web Services account ID. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the metadata database in which the partition is to be updated. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the metadata table in which the partition is to be updated. |
| `Entries` | list<[BatchUpdatePartitionRequestEntry](shapes-5.md#batchupdatepartitionrequestentry)> | yes | length 1..100 | A list of up to 100 `BatchUpdatePartitionRequestEntry` objects to update. |

Response (`BatchUpdatePartitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[BatchUpdatePartitionFailureEntry](shapes-2.md#batchupdatepartitionfailureentry)> |  | The errors encountered when trying to update the requested partitions. A list of `BatchUpdatePartitionFailureEntry` objects. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CancelDataQualityRuleRecommendationRun`

- Cancels the specified recommendation run that was being used to generate rules.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CancelDataQualityRuleRecommendationRun`
- CLI: `aws glue cancel-data-quality-rule-recommendation-run`
- boto3: `cancel_data_quality_rule_recommendation_run` (client `glue`)
- IAM actions: `glue:CancelDataQualityRuleRecommendationRun`

Request (`CancelDataQualityRuleRecommendationRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |

Response (`CancelDataQualityRuleRecommendationRunResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CancelDataQualityRulesetEvaluationRun`

- Cancels a run where a ruleset is being evaluated against a data source.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CancelDataQualityRulesetEvaluationRun`
- CLI: `aws glue cancel-data-quality-ruleset-evaluation-run`
- boto3: `cancel_data_quality_ruleset_evaluation_run` (client `glue`)
- IAM actions: `glue:CancelDataQualityRulesetEvaluationRun`

Request (`CancelDataQualityRulesetEvaluationRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique run identifier associated with this run. |

Response (`CancelDataQualityRulesetEvaluationRunResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CancelMLTaskRun`

- Cancels (stops) a task run. Machine learning task runs are asynchronous tasks that Glue runs on your behalf as part of various machine learning workflows. You can cancel a machine learning task run at any time by calling `CancelMLTaskRun` with a task run's parent transform's `TransformID` and the task run's `TaskRunId`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CancelMLTaskRun`
- CLI: `aws glue cancel-ml-task-run`
- boto3: `cancel_ml_task_run` (client `glue`)
- IAM actions: `glue:CancelMLTaskRun`

Request (`CancelMLTaskRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |
| `TaskRunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier for the task run. |

Response (`CancelMLTaskRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the machine learning transform. |
| `TaskRunId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for the task run. |
| `Status` | [TaskStatusType](shapes-6.md#taskstatustype) |  | The status for this run. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CancelStatement`

- Cancels the statement.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CancelStatement`
- CLI: `aws glue cancel-statement`
- boto3: `cancel_statement` (client `glue`)
- IAM actions: `glue:CancelStatement`

Request (`CancelStatementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Session ID of the statement to be cancelled. |
| `Id` | integer | yes | model default `0` | The ID of the statement to be cancelled. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request to cancel the statement. |

Response (`CancelStatementResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalSessionStateException`](shapes-3.md#illegalsessionstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CheckSchemaVersionValidity`

- Validates the supplied schema. This call has no side effects, it simply validates using the supplied schema using `DataFormat` as the format. Since it does not take a schema set name, no compatibility checks are performed.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CheckSchemaVersionValidity`
- CLI: `aws glue check-schema-version-validity`
- boto3: `check_schema_version_validity` (client `glue`)
- IAM actions: `glue:CheckSchemaVersionValidity`

Request (`CheckSchemaVersionValidityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) | yes |  | The data format of the schema definition. Currently `AVRO`, `JSON` and `PROTOBUF` are supported. |
| `SchemaDefinition` | string | yes | length 1..170000; pattern `\S` | The definition of the schema that has to be validated. |

Response (`CheckSchemaVersionValidityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Valid` | boolean | model default `false` | Return true, if the schema is valid and false otherwise. |
| `Error` | string | length 1..5000 | A validation failure error message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `CreateBlueprint`

- Registers a blueprint with Glue.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateBlueprint`
- CLI: `aws glue create-blueprint`
- boto3: `create_blueprint` (client `glue`)
- IAM actions: `glue:CreateBlueprint`, `glue:TagResource`

Request (`CreateBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the blueprint. |
| `Description` | string | no | length 1..512 | A description of the blueprint. |
| `BlueprintLocation` | string | yes | length 1..8192; pattern `^s3://([^/]+)/([^/]+/)*([^/]+)$` | Specifies a path in Amazon S3 where the blueprint is published. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to be applied to this blueprint. |

Response (`CreateBlueprintResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Returns the name of the blueprint that was registered. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateCatalog`

- Creates a new catalog in the Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateCatalog`
- CLI: `aws glue create-catalog`
- boto3: `create_catalog` (client `glue`)
- IAM actions: `glue:CreateCatalog`, `glue:PassConnection`, `glue:TagResource`, `iam:PassRole`

Request (`CreateCatalogRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^(?!(.*[.\/\\]\|aws:)).*$` | The name of the catalog to create. |
| `CatalogInput` | [CatalogInput](shapes-6.md#cataloginput) | yes |  | A `CatalogInput` object that defines the metadata for the catalog. |
| `Tags` | map<string, string> | no | length 0..50 | A map array of key-value pairs, not more than 50 pairs. Each key is a UTF-8 string, not less than 1 or more than 128 bytes long. Each value is a UTF-8 string, not more than 256 bytes long. The tags you assign to the catalog. |

Response (`CreateCatalogResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederatedResourceAlreadyExistsException`](shapes-2.md#federatedresourcealreadyexistsexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateClassifier`

- Creates a classifier in the user's account. This can be a `GrokClassifier`, an `XMLClassifier`, a `JsonClassifier`, or a `CsvClassifier`, depending on which field of the request is present.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateClassifier`
- CLI: `aws glue create-classifier`
- boto3: `create_classifier` (client `glue`)
- IAM actions: `glue:CreateClassifier`

Request (`CreateClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrokClassifier` | [CreateGrokClassifierRequest](shapes-1.md#creategrokclassifierrequest) | no |  | A `GrokClassifier` object specifying the classifier to create. |
| `XMLClassifier` | [CreateXMLClassifierRequest](shapes-1.md#createxmlclassifierrequest) | no |  | An `XMLClassifier` object specifying the classifier to create. |
| `JsonClassifier` | [CreateJsonClassifierRequest](shapes-1.md#createjsonclassifierrequest) | no |  | A `JsonClassifier` object specifying the classifier to create. |
| `CsvClassifier` | [CreateCsvClassifierRequest](shapes-1.md#createcsvclassifierrequest) | no |  | A `CsvClassifier` object specifying the classifier to create. |

Response (`CreateClassifierResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CreateColumnStatisticsTaskSettings`

- Creates settings for a column statistics task.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateColumnStatisticsTaskSettings`
- CLI: `aws glue create-column-statistics-task-settings`
- boto3: `create_column_statistics_task_settings` (client `glue`)
- IAM actions: `glue:CreateColumnStatisticsTaskSettings`, `iam:PassRole`

Request (`CreateColumnStatisticsTaskSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database where the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table for which to generate column statistics. |
| `Role` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The role used for running the column statistics. |
| `Schedule` | string | no |  | A schedule for running the column statistics, specified in CRON syntax. |
| `ColumnNameList` | list<string> | no |  | A list of column names for which to run statistics. |
| `SampleSize` | double | no | range 0..100; model default `0` | The percentage of data to sample. |
| `CatalogID` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the database resides. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the security configuration that is used to encrypt CloudWatch logs. |
| `Tags` | map<string, string> | no | length 0..50 | A map of tags. |

Response (`CreateColumnStatisticsTaskSettingsResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ColumnStatisticsTaskRunningException`](shapes-1.md#columnstatisticstaskrunningexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateConnection`

- Creates a connection definition in the Data Catalog.<br>Connections used for creating federated resources require the IAM `glue:PassConnection` permission.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateConnection`
- CLI: `aws glue create-connection`
- boto3: `create_connection` (client `glue`)
- IAM actions: `glue:CreateConnection`, `glue:DescribeConnectionType`, `glue:TagResource`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `glue:PassConnection`

Request (`CreateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which to create the connection. If none is provided, the Amazon Web Services account ID is used by default. |
| `ConnectionInput` | [ConnectionInput](shapes-4.md#connectioninput) | yes |  | A `ConnectionInput` object defining the connection to create. |
| `Tags` | map<string, string> | no | length 0..50 | The tags you assign to the connection. |

Response (`CreateConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreateConnectionStatus` | [ConnectionStatus](shapes-1.md#connectionstatus) |  | The status of the connection creation request. The request can take some time for certain authentication types, for example when creating an OAuth connection with token exchange over VPC. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateCrawler`

- Creates a new crawler with specified targets, role, configuration, and optional schedule. At least one crawl target must be specified, in the `s3Targets` field, the `jdbcTargets` field, or the `DynamoDBTargets` field.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateCrawler`
- CLI: `aws glue create-crawler`
- boto3: `create_crawler` (client `glue`)
- IAM actions: `glue:CreateCrawler`, `glue:TagResource`, `iam:PassRole`

Request (`CreateCrawlerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the new crawler. |
| `Role` | string | yes |  | The IAM role or Amazon Resource Name (ARN) of an IAM role used by the new crawler to access customer resources. |
| `DatabaseName` | string | no |  | The Glue database where results are written, such as: `arn:aws:daylight:us-east-1::database/sometable/*`. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the new crawler. |
| `Targets` | [CrawlerTargets](shapes-5.md#crawlertargets) | yes |  | A list of collection of targets to crawl. |
| `Schedule` | string | no |  | A `cron` expression used to specify the schedule (see [Time-Based Schedules for Jobs and Crawlers](https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html). For example, to run something every day at 12:15 UTC, you would specify: `cron(15 12 * * ? *)`. |
| `Classifiers` | list<string> | no |  | A list of custom classifiers that the user has registered. By default, all built-in classifiers are included in a crawl, but these custom classifiers always override the default classifiers for a given classification. |
| `TablePrefix` | string | no | length 0..128 | The table prefix used for catalog tables that are created. |
| `SchemaChangePolicy` | [SchemaChangePolicy](shapes-6.md#schemachangepolicy) | no |  | The policy for the crawler's update and deletion behavior. |
| `RecrawlPolicy` | [RecrawlPolicy](shapes-4.md#recrawlpolicy) | no |  | A policy that specifies whether to crawl the entire dataset again, or to crawl only folders that were added since the last crawler run. |
| `LineageConfiguration` | [LineageConfiguration](shapes-3.md#lineageconfiguration) | no |  | Specifies data lineage configuration settings for the crawler. |
| `LakeFormationConfiguration` | [LakeFormationConfiguration](shapes-3.md#lakeformationconfiguration) | no |  | Specifies Lake Formation configuration settings for the crawler. |
| `Configuration` | string | no |  | Crawler configuration information. This versioned JSON string allows users to specify aspects of a crawler's behavior. For more information, see [Setting crawler configuration options](https://docs.aws.amazon.com/glue/latest/dg/crawler-configuration.html). |
| `CrawlerSecurityConfiguration` | string | no | length 0..128 | The name of the `SecurityConfiguration` structure to be used by this crawler. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to use with this crawler request. You may use tags to limit access to the crawler. For more information about tags in Glue, see [Amazon Web Services Tags in Glue](https://docs.aws.amazon.com/glue/latest/dg/monitor-tags.html) in the developer guide. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which to store the crawler's output. If none is supplied, the Amazon Web Services account ID is used by default. |

Response (`CreateCrawlerResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateCustomEntityType`

- Creates a custom pattern that is used to detect sensitive data across the columns and rows of your structured data.<br>Each custom pattern you create specifies a regular expression and an optional list of context words. If no context words are passed only a regular expression is checked.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateCustomEntityType`
- CLI: `aws glue create-custom-entity-type`
- boto3: `create_custom_entity_type` (client `glue`)
- IAM actions: `glue:CreateCustomEntityType`, `glue:TagResource`

Request (`CreateCustomEntityTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A name for the custom pattern that allows it to be retrieved or deleted later. This name must be unique per Amazon Web Services account. |
| `RegexString` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A regular expression string that is used for detecting sensitive data in a custom pattern. |
| `ContextWords` | list<string> | no | length 1..20 | A list of context words. If none of these context words are found within the vicinity of the regular expression the data will not be detected as sensitive data.<br>If no context words are passed only a regular expression is checked. |
| `Tags` | map<string, string> | no | length 0..50 | A list of tags applied to the custom entity type. |

Response (`CreateCustomEntityTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the custom pattern you created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateDataQualityEvaluationConfig`

- Creates a data quality evaluation configuration, which evaluates the data quality of a collection of tables in the Glue Data Catalog once, on a schedule, or when table metadata changes. A configuration applies to a catalog, a database, or a single table, and evaluates every table in scope, including tables added later, without per-table setup.<br>When configurations at more than one level apply to the same table, the most specific configuration applies. Each table is evaluated at most once an hour, whichever triggers you choose.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateDataQualityEvaluationConfig`
- CLI: `aws glue create-data-quality-evaluation-config`
- boto3: `create_data_quality_evaluation_config` (client `glue`)
- IAM actions: `glue:CreateDataQualityEvaluationConfig`, `glue:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateDataQualityEvaluationConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A name for the data quality evaluation configuration. The name must be unique within your account. |
| `Level` | [DataQualityEvaluationConfigLevel](shapes-1.md#dataqualityevaluationconfiglevel) | yes |  | The Glue Data Catalog hierarchical level that the configuration applies to. Valid values are `CATALOG`, `DATABASE`, and `TABLE`. |
| `DataSource` | [DataQualityEvaluationConfigDataSource](shapes-1.md#dataqualityevaluationconfigdatasource) | yes |  | The catalog, database, or table that the configuration applies to, as specified by `Level`. |
| `RulesetName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a Data Quality Definition Language (DQDL) ruleset, containing analyzers, rules, or both, to evaluate tables with. You create the ruleset using the `CreateDataQualityRuleset` API. Specify either `RulesetName` or `ManagedRulesetName`, not both. |
| `ManagedRulesetName` | [DataQualityEvaluationConfigManagedRuleset](shapes-2.md#dataqualityevaluationconfigmanagedruleset) | no |  | A built-in ruleset that profiles each table, used when `RulesetName` is not set. The default is `SIMPLE`. Choose from the following built-in rulesets:<br>SIMPLE<br>Row count and column count, completeness, minimum, and maximum for every column, mean, sum, and standard deviation for numeric columns, and column length for string columns.<br>ADVANCED<br>Every statistic in `SIMPLE`, plus distribution, uniqueness, and distinct values count. |
| `Triggers` | list<[DataQualityEvaluationConfigTrigger](shapes-2.md#dataqualityevaluationconfigtrigger)> | no | length 1..3 | When the configuration evaluates tables. You can choose one or more triggers, and each table is evaluated at most once an hour. The default is `ONCE`. Choose from the following triggers:<br>ONCE<br>Evaluates each table one time, including when tables are added to a database or catalog.<br>SCHEDULE<br>Evaluates each table on the cron or rate expression in `ScheduleExpression`, between the optional `StartAt` and `EndAt` times.<br>METADATA_CHANGE<br>Evaluates a table whenever its Glue Data Catalog metadata changes, such as a schema change or an Apache Iceberg commit. |
| `ScheduleExpression` | string | no | length 1..256 | A cron or rate expression, in UTC, for the `SCHEDULE` trigger, for example `cron(0 6 * * ? *)`. The schedule can run at most once an hour. |
| `StartAt` | timestamp | no |  | The time from which the schedule runs, inclusive. |
| `EndAt` | timestamp | no |  | The time at which the schedule stops running, exclusive. |
| `Role` | string | yes |  | The IAM role that evaluations assume. You can specify the role name or the role Amazon Resource Name (ARN).<br>The role must allow the `glue.amazonaws.com` service principal to assume it, and needs permissions to read the catalog (`glue:GetCatalog`, `glue:GetDatabase`, `glue:GetTable`, `glue:SearchTables`, and `glue:GetPartitions`), read and create rulesets (`glue:GetDataQualityRuleset` and `glue:CreateDataQualityRuleset`), start evaluations (`glue:StartDataQualityRulesetEvaluationRun`, `glue:PublishDataQuality`, and `iam:PassRole` on the role itself), read the tables' data in Amazon S3, and write logs to Amazon CloudWatch Logs. If a catalog-level or database-level configuration applies to an Amazon S3 Tables catalog, the role also needs `s3tables:ListTableBuckets` and `s3tables:ListTables`. If you use Lake Formation, the role needs the `DESCRIBE` permission on the tables. |
| `NumberOfWorkers` | integer | no |  | The number of `G.1X` workers to be used in the run. The default is 5. |
| `Timeout` | integer | no | range 1.. | The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `AdditionalRunOptions` | [DataQualityEvaluationConfigAdditionalRunOptions](shapes-4.md#dataqualityevaluationconfigadditionalrunoptions) | no |  | Additional run options you can specify for an evaluation run. |
| `AdditionalDataSources` | map<string, [DataSource](shapes-2.md#datasource)> | no |  | A map of reference strings to additional data sources you can specify for an evaluation run. |
| `Tags` | map<string, string> | no | length 0..50 | A list of tags applied to the data quality evaluation configuration. |
| `ClientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | A unique, case-sensitive identifier that you provide to ensure the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |

Response (`CreateDataQualityEvaluationConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data quality evaluation configuration. |
| `EvaluationRunMode` | [DataQualityEvaluationRunMode](shapes-2.md#dataqualityevaluationrunmode) |  | The evaluation run mode of the configuration's results, which is `EVALUATION_CONFIG`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateDataQualityRuleset`

- Creates a data quality ruleset with DQDL rules applied to a specified Glue table.<br>You create the ruleset using the Data Quality Definition Language (DQDL). For more information, see the Glue developer guide.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateDataQualityRuleset`
- CLI: `aws glue create-data-quality-ruleset`
- boto3: `create_data_quality_ruleset` (client `glue`)
- IAM actions: `glue:CreateDataQualityRuleset`, `glue:TagResource`
- Idempotent

Request (`CreateDataQualityRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique name for the data quality ruleset. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the data quality ruleset. |
| `Ruleset` | string | yes | length 1..65536 | A Data Quality Definition Language (DQDL) ruleset. For more information, see the Glue developer guide. |
| `Tags` | map<string, string> | no | length 0..50 | A list of tags applied to the data quality ruleset. |
| `TargetTable` | [DataQualityTargetTable](shapes-2.md#dataqualitytargettable) | no |  | A target table associated with the data quality ruleset. |
| `DataQualitySecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration created with the data quality encryption option. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Used for idempotency and is recommended to be set to a random ID (such as a UUID) to avoid creating or starting multiple instances of the same resource. |

Response (`CreateDataQualityRulesetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique name for the data quality ruleset. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateDatabase`

- Creates a new database in a Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateDatabase`
- CLI: `aws glue create-database`
- boto3: `create_database` (client `glue`)
- IAM actions: `glue:CreateDatabase`, `glue:PassConnection`, `glue:TagResource`

Request (`CreateDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which to create the database. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseInput` | [DatabaseInput](shapes-4.md#databaseinput) | yes |  | The metadata for the database. |
| `Tags` | map<string, string> | no | length 0..50 | The tags you assign to the database. |

Response (`CreateDatabaseResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FederatedResourceAlreadyExistsException`](shapes-2.md#federatedresourcealreadyexistsexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateDevEndpoint`

- Creates a new development endpoint.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateDevEndpoint`
- CLI: `aws glue create-dev-endpoint`
- boto3: `create_dev_endpoint` (client `glue`)
- IAM actions: `glue:CreateDevEndpoint`, `glue:TagResource`, `iam:PassRole`

Request (`CreateDevEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes |  | The name to be assigned to the new `DevEndpoint`. |
| `RoleArn` | string | yes | pattern `^arn:aws:iam::\d{12}:role/` | The IAM role for the `DevEndpoint`. |
| `SecurityGroupIds` | list<string> | no |  | Security group IDs for the security groups to be used by the new `DevEndpoint`. |
| `SubnetId` | string | no |  | The subnet ID for the new `DevEndpoint` to use. |
| `PublicKey` | string | no |  | The public key to be used by this `DevEndpoint` for authentication. This attribute is provided for backward compatibility because the recommended attribute to use is public keys. |
| `PublicKeys` | list<string> | no | length 0..5 | A list of public keys to be used by the development endpoints for authentication. The use of this attribute is preferred over a single public key because the public keys allow you to have a different private key per client.<br>Note:<br>If you previously created an endpoint with a public key, you must remove that key to be able to set a list of public keys. Call the `UpdateDevEndpoint` API with the public key content in the `deletePublicKeys` attribute, and the list of new keys in the `addPublicKeys` attribute. |
| `NumberOfNodes` | integer | no | model default `0` | The number of Glue Data Processing Units (DPUs) to allocate to this `DevEndpoint`. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated to the development endpoint. Accepts a value of Standard, G.1X, or G.2X.<br>- For the `Standard` worker type, each worker provides 4 vCPU, 16 GB of memory and a 50GB disk, and 2 executors per worker.<br>- For the `G.1X` worker type, each worker maps to 1 DPU (4 vCPU, 16 GB of memory, 64 GB disk), and provides 1 executor per worker. We recommend this worker type for memory-intensive jobs.<br>- For the `G.2X` worker type, each worker maps to 2 DPU (8 vCPU, 32 GB of memory, 128 GB disk), and provides 1 executor per worker. We recommend this worker type for memory-intensive jobs.<br>Known issue: when a development endpoint is created with the `G.2X` `WorkerType` configuration, the Spark drivers for the development endpoint will run on 4 vCPU, 16 GB of memory, and a 64 GB disk. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | Glue version determines the versions of Apache Spark and Python that Glue supports. The Python version indicates the version supported for running your ETL scripts on development endpoints.<br>For more information about the available Glue versions and corresponding Spark and Python versions, see [Glue version](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>Development endpoints that are created without specifying a Glue version default to Glue 0.9.<br>You can specify a version of Python support for development endpoints by using the `Arguments` parameter in the `CreateDevEndpoint` or `UpdateDevEndpoint` APIs. If no arguments are provided, the version defaults to Python 2. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated to the development endpoint.<br>The maximum number of workers you can define are 299 for `G.1X`, and 149 for `G.2X`. |
| `ExtraPythonLibsS3Path` | string | no |  | The paths to one or more Python libraries in an Amazon S3 bucket that should be loaded in your `DevEndpoint`. Multiple values must be complete paths separated by a comma.<br>Note:<br>You can only use pure Python libraries with a `DevEndpoint`. Libraries that rely on C extensions, such as the [pandas](http://pandas.pydata.org/) Python data analysis library, are not yet supported. |
| `ExtraJarsS3Path` | string | no |  | The path to one or more Java `.jar` files in an S3 bucket that should be loaded in your `DevEndpoint`. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this `DevEndpoint`. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to use with this DevEndpoint. You may use tags to limit access to the DevEndpoint. For more information about tags in Glue, see [Amazon Web Services Tags in Glue](https://docs.aws.amazon.com/glue/latest/dg/monitor-tags.html) in the developer guide. |
| `Arguments` | map<string, string> | no | length 0..100 | A map of arguments used to configure the `DevEndpoint`. |

Response (`CreateDevEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointName` | string |  | The name assigned to the new `DevEndpoint`. |
| `Status` | string |  | The current status of the new `DevEndpoint`. |
| `SecurityGroupIds` | list<string> |  | The security groups assigned to the new `DevEndpoint`. |
| `SubnetId` | string |  | The subnet ID assigned to the new `DevEndpoint`. |
| `RoleArn` | string | pattern `^arn:aws:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the role assigned to the new `DevEndpoint`. |
| `YarnEndpointAddress` | string |  | The address of the YARN endpoint used by this `DevEndpoint`. |
| `ZeppelinRemoteSparkInterpreterPort` | integer | model default `0` | The Apache Zeppelin port for the remote Apache Spark interpreter. |
| `NumberOfNodes` | integer | model default `0` | The number of Glue Data Processing Units (DPUs) allocated to this DevEndpoint. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) |  | The type of predefined worker that is allocated to the development endpoint. May be a value of Standard, G.1X, or G.2X. |
| `GlueVersion` | string | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | Glue version determines the versions of Apache Spark and Python that Glue supports. The Python version indicates the version supported for running your ETL scripts on development endpoints.<br>For more information about the available Glue versions and corresponding Spark and Python versions, see [Glue version](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide. |
| `NumberOfWorkers` | integer |  | The number of workers of a defined `workerType` that are allocated to the development endpoint. |
| `AvailabilityZone` | string |  | The Amazon Web Services Availability Zone where this `DevEndpoint` is located. |
| `VpcId` | string |  | The ID of the virtual private cloud (VPC) used by this `DevEndpoint`. |
| `ExtraPythonLibsS3Path` | string |  | The paths to one or more Python libraries in an S3 bucket that will be loaded in your `DevEndpoint`. |
| `ExtraJarsS3Path` | string |  | Path to one or more Java `.jar` files in an S3 bucket that will be loaded in your `DevEndpoint`. |
| `FailureReason` | string |  | The reason for a current failure in this `DevEndpoint`. |
| `SecurityConfiguration` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure being used with this `DevEndpoint`. |
| `CreatedTimestamp` | timestamp |  | The point in time at which this `DevEndpoint` was created. |
| `Arguments` | map<string, string> | length 0..100 | The map of arguments used to configure this `DevEndpoint`.<br>Valid arguments are:<br>- `"--enable-glue-datacatalog": ""`<br>You can specify a version of Python support for development endpoints by using the `Arguments` parameter in the `CreateDevEndpoint` or `UpdateDevEndpoint` APIs. If no arguments are provided, the version defaults to Python 2. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`ValidationException`](shapes-6.md#validationexception)

### `CreateGlossary`

- Creates a business glossary in Glue Data Catalog. A glossary is a container for glossary terms that define business concepts.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateGlossary`
- CLI: `aws glue create-glossary`
- boto3: `create_glossary` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateGlossaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256 | The name of the glossary. |
| `Description` | string | no | length 1..2048 | The description of the glossary. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateGlossaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary. |
| `Name` | string | length 1..256 | The name of the glossary. |
| `Description` | string | length 1..2048 | The description of the glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `CreateGlossaryTerm`

- Creates a glossary term within a business glossary in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateGlossaryTerm`
- CLI: `aws glue create-glossary-term`
- boto3: `create_glossary_term` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateGlossaryTermRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlossaryIdentifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary in which to create the term. |
| `Name` | string | yes | length 1..256 | The name of the glossary term. |
| `ShortDescription` | string | no | length 1..1024 | A short description of the glossary term. |
| `LongDescription` | string | no | length 1..4096 | A long description of the glossary term. |
| `ClientToken` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateGlossaryTermResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary term. |
| `GlossaryId` | string | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary containing this term. |
| `Name` | string | length 1..256 | The name of the glossary term. |
| `ShortDescription` | string | length 1..1024 | The short description of the glossary term. |
| `LongDescription` | string | length 1..4096 | The long description of the glossary term. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `CreateGlueIdentityCenterConfiguration`

- Creates a new Glue Identity Center configuration to enable integration between Glue and Amazon Web Services IAM Identity Center for authentication and authorization.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateGlueIdentityCenterConfiguration`
- CLI: `aws glue create-glue-identity-center-configuration`
- boto3: `create_glue_identity_center_configuration` (client `glue`)
- IAM actions: `glue:CreateGlueIdentityCenterConfiguration`

Request (`CreateGlueIdentityCenterConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224 | The Amazon Resource Name (ARN) of the Identity Center instance to be associated with the Glue configuration. |
| `Scopes` | list<string> | no | length 1..50 | A list of Identity Center scopes that define the permissions and access levels for the Glue configuration. |
| `UserBackgroundSessionsEnabled` | boolean | no |  | Specifies whether users can run background sessions when using Identity Center authentication with Glue services. |

Response (`CreateGlueIdentityCenterConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationArn` | string | length 10..1224 | The Amazon Resource Name (ARN) of the Identity Center application that was created for the Glue configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CreateIntegration`

- Creates a Zero-ETL integration in the caller's account between two resources with Amazon Resource Names (ARNs): the `SourceArn` and `TargetArn`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateIntegration`
- CLI: `aws glue create-integration`
- boto3: `create_integration` (client `glue`)
- IAM actions: `glue:CreateIntegration`, `glue:TagResource`

Request (`CreateIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationName` | string | yes | length 1..128 | A unique name for an integration in Glue. |
| `SourceArn` | string | yes | length 1..512 | The ARN of the source resource for the integration. |
| `TargetArn` | string | yes | length 1..512 | The ARN of the target resource for the integration. |
| `Description` | string | no | length 0..1000; pattern `^[\S\s]*$` | A description of the integration. |
| `DataFilter` | string | no | length 1..2048 | Selects source tables for the integration using Maxwell filter syntax. |
| `KmsKeyId` | string | no | length 1..2048 | The ARN of a KMS key used for encrypting the channel. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | An optional set of non-secret key–value pairs that contains additional contextual information for encryption. This can only be provided if `KMSKeyId` is provided. |
| `Tags` | list<[Tag](shapes-6.md#tag)> | no |  | Metadata assigned to the resource consisting of a list of key-value pairs. |
| `IntegrationConfig` | [IntegrationConfig](shapes-3.md#integrationconfig) | no |  | The configuration settings. |

Response (`CreateIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceArn` | string | length 1..512 | The ARN of the source resource for the integration. |
| `TargetArn` | string | length 1..512 | The ARN of the target resource for the integration. |
| `IntegrationName` | string | length 1..128 | A unique name for an integration in Glue. |
| `Description` | string | length 0..1000; pattern `^[\S\s]*$` | A description of the integration. |
| `IntegrationArn` | string | length 1..128 | The Amazon Resource Name (ARN) for the created integration. |
| `KmsKeyId` | string | length 1..2048 | The ARN of a KMS key used for encrypting the channel. |
| `AdditionalEncryptionContext` | map<string, string> |  | An optional set of non-secret key–value pairs that contains additional contextual information for encryption. |
| `Tags` | list<[Tag](shapes-6.md#tag)> |  | Metadata assigned to the resource consisting of a list of key-value pairs. |
| `Status` | [IntegrationStatus](shapes-3.md#integrationstatus) |  | The status of the integration being created.<br>The possible statuses are:<br>- CREATING: The integration is being created.<br>- ACTIVE: The integration creation succeeds.<br>- MODIFYING: The integration is being modified.<br>- FAILED: The integration creation fails.<br>- DELETING: The integration is deleted.<br>- SYNCING: The integration is synchronizing.<br>- NEEDS_ATTENTION: The integration needs attention, such as synchronization. |
| `CreateTime` | timestamp |  | The time when the integration was created, in UTC. |
| `Errors` | list<[IntegrationError](shapes-3.md#integrationerror)> |  | A list of errors associated with the integration creation. |
| `DataFilter` | string | length 1..2048 | Selects source tables for the integration using Maxwell filter syntax. |
| `IntegrationConfig` | [IntegrationConfig](shapes-3.md#integrationconfig) |  | The configuration settings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IntegrationConflictOperationFault`](shapes-3.md#integrationconflictoperationfault), [`IntegrationQuotaExceededFault`](shapes-3.md#integrationquotaexceededfault), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`KMSKeyNotAccessibleFault`](shapes-3.md#kmskeynotaccessiblefault), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`ValidationException`](shapes-6.md#validationexception)

### `CreateIntegrationResourceProperty`

- This API can be used for setting up the `ResourceProperty` of the Glue connection (for the source) or Glue database ARN (for the target). These properties can include the role to access the connection or database. To set both source and target properties the same API needs to be invoked with the Glue connection ARN as `ResourceArn` with `SourceProcessingProperties` and the Glue database ARN as `ResourceArn` with `TargetProcessingProperties` respectively.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateIntegrationResourceProperty`
- CLI: `aws glue create-integration-resource-property`
- boto3: `create_integration_resource_property` (client `glue`)
- IAM actions: `glue:CreateIntegrationResourceProperty`, `glue:TagResource`, `iam:PassRole`

Request (`CreateIntegrationResourcePropertyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `SourceProcessingProperties` | [SourceProcessingProperties](shapes-5.md#sourceprocessingproperties) | no |  | The resource properties associated with the integration source. |
| `TargetProcessingProperties` | [TargetProcessingProperties](shapes-6.md#targetprocessingproperties) | no |  | The resource properties associated with the integration target. |
| `Tags` | list<[Tag](shapes-6.md#tag)> | no |  | Metadata assigned to the resource consisting of a list of key-value pairs. |

Response (`CreateIntegrationResourcePropertyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 1..512 | The connection ARN of the source, or the database ARN of the target. |
| `ResourcePropertyArn` | string | length 1..512 | The resource ARN created through this create API. The format is something like arn:aws:glue:\<region>:\<account_id>:integrationresourceproperty/\* |
| `SourceProcessingProperties` | [SourceProcessingProperties](shapes-5.md#sourceprocessingproperties) |  | The resource properties associated with the integration source. |
| `TargetProcessingProperties` | [TargetProcessingProperties](shapes-6.md#targetprocessingproperties) |  | The resource properties associated with the integration target. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `CreateIntegrationTableProperties`

- This API is used to provide optional override properties for the the tables that need to be replicated. These properties can include properties for filtering and partitioning for the source and target tables. To set both source and target properties the same API need to be invoked with the Glue connection ARN as `ResourceArn` with `SourceTableConfig`, and the Glue database ARN as `ResourceArn` with `TargetTableConfig` respectively.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateIntegrationTableProperties`
- CLI: `aws glue create-integration-table-properties`
- boto3: `create_integration_table_properties` (client `glue`)
- IAM actions: `glue:CreateIntegrationTableProperties`

Request (`CreateIntegrationTablePropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the target table for which to create integration table properties. Currently, this API only supports creating integration table properties for target tables, and the provided ARN should be the ARN of the target table in the Glue Data Catalog. Support for creating integration table properties for source connections (using the connection ARN) is not yet implemented and will be added in a future release. |
| `TableName` | string | yes | length 1..128 | The name of the table to be replicated. |
| `SourceTableConfig` | [SourceTableConfig](shapes-5.md#sourcetableconfig) | no |  | A structure for the source table configuration. See the `SourceTableConfig` structure to see list of supported source properties. |
| `TargetTableConfig` | [TargetTableConfig](shapes-6.md#targettableconfig) | no |  | A structure for the target table configuration. |

Response (`CreateIntegrationTablePropertiesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `CreateJob`

- Creates a new job definition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateJob`
- CLI: `aws glue create-job`
- boto3: `create_job` (client `glue`)
- IAM actions: `glue:CreateJob`, `glue:GetUsageProfile`, `glue:TagResource`, `iam:PassRole`

Request (`CreateJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name you assign to this job definition. It must be unique in your account. |
| `JobMode` | [JobMode](shapes-3.md#jobmode) | no |  | A mode that describes how a job was created. Valid values are:<br>- `SCRIPT` - The job was created using the Glue Studio script editor.<br>- `VISUAL` - The job was created using the Glue Studio visual editor.<br>- `NOTEBOOK` - The job was created using an interactive sessions notebook.<br>When the `JobMode` field is missing or null, `SCRIPT` is assigned as the default value. |
| `JobRunQueuingEnabled` | boolean | no |  | Specifies whether job run queuing is enabled for the job runs for this job.<br>A value of true means job run queuing is enabled for the job runs. If false or not populated, the job runs will not be considered for queueing.<br>If this field does not match the value set in the job run, then the value from the job run field will be used. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Description of the job being defined. |
| `LogUri` | string | no |  | This field is reserved for future use. |
| `Role` | string | yes |  | The name or Amazon Resource Name (ARN) of the IAM role associated with this job. |
| `ExecutionProperty` | [ExecutionProperty](shapes-2.md#executionproperty) | no |  | An `ExecutionProperty` specifying the maximum number of concurrent runs allowed for this job. |
| `Command` | [JobCommand](shapes-3.md#jobcommand) | yes |  | The `JobCommand` that runs this job. |
| `DefaultArguments` | map<string, string> | no |  | The default arguments for every run of this job, specified as name-value pairs.<br>You can specify arguments here that your own job-execution script consumes, as well as arguments that Glue itself consumes.<br>Job arguments may be logged. Do not pass plaintext secrets as arguments. Retrieve secrets from a Glue Connection, Secrets Manager or other secret management mechanism if you intend to keep them within the Job.<br>For information about how to specify and consume your own Job arguments, see the [Calling Glue APIs in Python](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-python-calling.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Spark jobs, see the [Special Parameters Used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Ray jobs, see [Using job parameters in Ray jobs](https://docs.aws.amazon.com/glue/latest/dg/author-job-ray-job-parameters.html) in the developer guide. |
| `NonOverridableArguments` | map<string, string> | no |  | Arguments for this job that are not overridden when providing job arguments in a job run, specified as name-value pairs. |
| `Connections` | [ConnectionsList](shapes-1.md#connectionslist) | no |  | The connections used for this job. |
| `MaxRetries` | integer | no | model default `0` | The maximum number of times to retry this job if it fails. |
| `AllocatedCapacity` | integer | no | model default `0`; deprecated: This property is deprecated, use MaxCapacity instead. | This parameter is deprecated. Use `MaxCapacity` instead.<br>The number of Glue data processing units (DPUs) to allocate to this Job. You can allocate a minimum of 2 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/). |
| `Timeout` | integer | no | range 1.. | The job timeout in minutes. This is the maximum time that a job run can consume resources before it is terminated and enters `TIMEOUT` status.<br>Jobs must have timeout values less than 7 days or 10080 minutes. Otherwise, the jobs will throw an exception.<br>When the value is left blank, the timeout is defaulted to 2,880 minutes for Glue version 4.0 and earlier, or 480 minutes for Glue version 5.0 and later.<br>Any existing Glue jobs that had a timeout value greater than 7 days will be defaulted to 7 days. For instance if you have specified a timeout of 20 days for a batch job, it will be stopped on the 7th day.<br>For streaming jobs, if you have set up a maintenance window, it will be restarted during the maintenance window after 7 days. |
| `MaxCapacity` | double | no |  | For Glue version 1.0 or earlier jobs, using the standard worker type, the number of Glue data processing units (DPUs) that can be allocated when this job runs. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>For Glue version 2.0+ jobs, you cannot specify a `Maximum capacity`. Instead, you should specify a `Worker type` and the `Number of workers`.<br>Do not set `MaxCapacity` if using `WorkerType` and `NumberOfWorkers`.<br>The value that can be allocated for `MaxCapacity` depends on whether you are running a Python shell job, an Apache Spark ETL job, or an Apache Spark streaming ETL job:<br>- When you specify a Python shell job (`JobCommand.Name`="pythonshell"), you can allocate either 0.0625 or 1 DPU. The default is 0.0625 DPU.<br>- When you specify an Apache Spark ETL job (`JobCommand.Name`="glueetl") or Apache Spark streaming ETL job (`JobCommand.Name`="gluestreaming"), you can allocate from 2 to 100 DPUs. The default is 10 DPUs. This job type cannot have a fractional DPU allocation. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this job. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to use with this job. You may use tags to limit access to the job. For more information about tags in Glue, see [Amazon Web Services Tags in Glue](https://docs.aws.amazon.com/glue/latest/dg/monitor-tags.html) in the developer guide. |
| `NotificationProperty` | [NotificationProperty](shapes-4.md#notificationproperty) | no |  | Specifies configuration properties of a job notification. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | In Spark jobs, `GlueVersion` determines the versions of Apache Spark and Python that Glue available in a job. The Python version indicates the version supported for jobs of type Spark.<br>Ray jobs should set `GlueVersion` to `4.0` or greater. However, the versions of Ray, Python and additional libraries available in your Ray job are determined by the `Runtime` parameter of the Job command.<br>For more information about the available Glue versions and corresponding Spark and Python versions, see [Glue version](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>Jobs that are created without specifying a Glue version default to Glue 6.0.<br>Set `GlueVersion` to `auto` to turn on automatic version upgrades for the job. For more information, see [Automatic version upgrades for Glue jobs](https://docs.aws.amazon.com/glue/latest/dg/auto-version-upgrades.html) in the developer guide. For the job requirements, see [Before you start](https://docs.aws.amazon.com/glue/latest/dg/auto-version-upgrades.html#auto-version-upgrades-before-you-start). |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when a job runs. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a job runs. Accepts a value of G.025X, G.1X, G.2X, G.4X, G.8X, G.12X, G.16X, R.1X, R.2X, R.4X, or R.8X for Spark jobs. Accepts the value Z.2X for Ray jobs.<br>- For the `G.025X` worker type, each worker maps to 0.25 DPU (2 vCPUs, 4 GB of memory) with 84GB disk, and provides 1 executor per worker. We recommend this worker type for low volume streaming jobs. This worker type is only available for Glue version 3.0 or later streaming jobs.<br>- For the `G.1X` worker type, each worker maps to 1 DPU (4 vCPUs, 16 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.2X` worker type, each worker maps to 2 DPU (8 vCPUs, 32 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.4X` worker type, each worker maps to 4 DPU (16 vCPUs, 64 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.8X` worker type, each worker maps to 8 DPU (32 vCPUs, 128 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.12X` worker type, each worker maps to 12 DPU (48 vCPUs, 192 GB of memory) with 768GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.16X` worker type, each worker maps to 16 DPU (64 vCPUs, 256 GB of memory) with 1024GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.1X` worker type, each worker maps to 1 M-DPU (4 vCPUs, 32 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.2X` worker type, each worker maps to 2 M-DPU (8 vCPUs, 64 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.4X` worker type, each worker maps to 4 M-DPU (16 vCPUs, 128 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.8X` worker type, each worker maps to 8 M-DPU (32 vCPUs, 256 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `Z.2X` worker type, each worker maps to 2 M-DPU (8vCPUs, 64 GB of memory) with 128 GB disk, and provides up to 8 Ray workers based on the autoscaler. |
| `CodeGenConfigurationNodes` | map<string, [CodeGenConfigurationNode](shapes-6.md#codegenconfigurationnode)> | no | sensitive | The representation of a directed acyclic graph on which both the Glue Studio visual component and Glue Studio code generation is based. |
| `ExecutionClass` | [ExecutionClass](shapes-2.md#executionclass) | no | length 0..16 | Indicates whether the job is run with a standard or flexible execution class. The standard execution-class is ideal for time-sensitive workloads that require fast job startup and dedicated resources.<br>The flexible execution class is appropriate for time-insensitive jobs whose start and completion times may vary.<br>Only jobs with Glue version 3.0 and above and command type `glueetl` will be allowed to set `ExecutionClass` to `FLEX`. The flexible execution class is available for Spark jobs. |
| `SourceControlDetails` | [SourceControlDetails](shapes-5.md#sourcecontroldetails) | no |  | The details for a source control configuration for a job, allowing synchronization of job artifacts to or from a remote repository. |
| `MaintenanceWindow` | string | no | pattern `^(Sun\|Mon\|Tue\|Wed\|Thu\|Fri\|Sat):([01]?[0-9]\|2[0-3])$` | This field specifies a day of the week and hour for a maintenance window for streaming jobs. Glue periodically performs maintenance activities. During these maintenance windows, Glue will need to restart your streaming jobs.<br>Glue will restart the job within 3 hours of the specified maintenance window. For instance, if you set up the maintenance window for Monday at 10:00AM GMT, your jobs will be restarted between 10:00AM GMT to 1:00PM GMT. |

Response (`CreateJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique name that was provided for this job definition. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateMLTransform`

- Creates an Glue machine learning transform. This operation creates the transform and all the necessary parameters to train it.<br>Call this operation as the first step in the process of using a machine learning transform (such as the `FindMatches` transform) for deduplicating data. You can provide an optional `Description`, in addition to the parameters that you want to use for your algorithm.<br>You must also specify certain parameters for the tasks that Glue runs on your behalf as part of learning from your data and creating a high-quality machine learning transform. These parameters include `Role`, and optionally, `AllocatedCapacity`, `Timeout`, and `MaxRetries`. For more information, see [Jobs](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-jobs-job.html).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateMLTransform`
- CLI: `aws glue create-ml-transform`
- boto3: `create_ml_transform` (client `glue`)
- IAM actions: `glue:CreateMLTransform`, `glue:TagResource`, `iam:PassRole`

Request (`CreateMLTransformRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique name that you give the transform when you create it. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the machine learning transform that is being defined. The default is an empty string. |
| `InputRecordTables` | list<[GlueTable](shapes-2.md#gluetable)> | yes | length 0..10 | A list of Glue table definitions used by the transform. |
| `Parameters` | [TransformParameters](shapes-6.md#transformparameters) | yes |  | The algorithmic parameters that are specific to the transform type used. Conditionally dependent on the transform type. |
| `Role` | string | yes |  | The name or Amazon Resource Name (ARN) of the IAM role with the required permissions. The required permissions include both Glue service role permissions to Glue resources, and Amazon S3 permissions required by the transform.<br>- This role needs Glue service role permissions to allow access to resources in Glue. See [Attach a Policy to IAM Users That Access Glue](https://docs.aws.amazon.com/glue/latest/dg/attach-policy-iam-user.html).<br>- This role needs permission to your Amazon Simple Storage Service (Amazon S3) sources, targets, temporary directory, scripts, and any libraries used by the task run for this transform. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | This value determines which version of Glue this machine learning transform is compatible with. Glue 1.0 is recommended for most customers. If the value is not set, the Glue compatibility defaults to Glue 0.9. For more information, see [Glue Versions](https://docs.aws.amazon.com/glue/latest/dg/release-notes.html#release-notes-versions) in the developer guide. |
| `MaxCapacity` | double | no |  | The number of Glue data processing units (DPUs) that are allocated to task runs for this transform. You can allocate from 2 to 100 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>`MaxCapacity` is a mutually exclusive option with `NumberOfWorkers` and `WorkerType`.<br>- If either `NumberOfWorkers` or `WorkerType` is set, then `MaxCapacity` cannot be set.<br>- If `MaxCapacity` is set then neither `NumberOfWorkers` or `WorkerType` can be set.<br>- If `WorkerType` is set, then `NumberOfWorkers` is required (and vice versa).<br>- `MaxCapacity` and `NumberOfWorkers` must both be at least 1.<br>When the `WorkerType` field is set to a value other than `Standard`, the `MaxCapacity` field is set automatically and becomes read-only.<br>When the `WorkerType` field is set to a value other than `Standard`, the `MaxCapacity` field is set automatically and becomes read-only. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when this task runs. Accepts a value of Standard, G.1X, or G.2X.<br>- For the `Standard` worker type, each worker provides 4 vCPU, 16 GB of memory and a 50GB disk, and 2 executors per worker.<br>- For the `G.1X` worker type, each worker provides 4 vCPU, 16 GB of memory and a 64GB disk, and 1 executor per worker.<br>- For the `G.2X` worker type, each worker provides 8 vCPU, 32 GB of memory and a 128GB disk, and 1 executor per worker.<br>`MaxCapacity` is a mutually exclusive option with `NumberOfWorkers` and `WorkerType`.<br>- If either `NumberOfWorkers` or `WorkerType` is set, then `MaxCapacity` cannot be set.<br>- If `MaxCapacity` is set then neither `NumberOfWorkers` or `WorkerType` can be set.<br>- If `WorkerType` is set, then `NumberOfWorkers` is required (and vice versa).<br>- `MaxCapacity` and `NumberOfWorkers` must both be at least 1. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when this task runs.<br>If `WorkerType` is set, then `NumberOfWorkers` is required (and vice versa). |
| `Timeout` | integer | no | range 1.. | The timeout of the task run for this transform in minutes. This is the maximum time that a task run for this transform can consume resources before it is terminated and enters `TIMEOUT` status. The default is 2,880 minutes (48 hours). |
| `MaxRetries` | integer | no |  | The maximum number of times to retry a task for this transform after a task run fails. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to use with this machine learning transform. You may use tags to limit access to the machine learning transform. For more information about tags in Glue, see [Amazon Web Services Tags in Glue](https://docs.aws.amazon.com/glue/latest/dg/monitor-tags.html) in the developer guide. |
| `TransformEncryption` | [TransformEncryption](shapes-6.md#transformencryption) | no |  | The encryption-at-rest settings of the transform that apply to accessing user data. Machine learning transforms can access user data encrypted in Amazon S3 using KMS. |

Response (`CreateMLTransformResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier that is generated for the transform. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreatePartition`

- Creates a new partition.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreatePartition`
- CLI: `aws glue create-partition`
- boto3: `create_partition` (client `glue`)
- IAM actions: `glue:CreatePartition`

Request (`CreatePartitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Amazon Web Services account ID of the catalog in which the partition is to be created. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the metadata database in which the partition is to be created. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the metadata table in which the partition is to be created. |
| `PartitionInput` | [PartitionInput](shapes-5.md#partitioninput) | yes |  | A `PartitionInput` structure defining the partition to be created. |

Response (`CreatePartitionResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreatePartitionIndex`

- Creates a specified partition index in an existing table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreatePartitionIndex`
- CLI: `aws glue create-partition-index`
- boto3: `create_partition_index` (client `glue`)
- IAM actions: `glue:UpdateTable`

Request (`CreatePartitionIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID where the table resides. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies the name of a database in which you want to create a partition index. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Specifies the name of a table in which you want to create a partition index. |
| `PartitionIndex` | [PartitionIndex](shapes-4.md#partitionindex) | yes |  | Specifies a `PartitionIndex` structure to create a partition index in an existing table. |

Response (`CreatePartitionIndexResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateRegistry`

- Creates a new registry which may be used to hold a collection of schemas.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateRegistry`
- CLI: `aws glue create-registry`
- boto3: `create_registry` (client `glue`)
- IAM actions: `glue:CreateRegistry`, `glue:TagResource`

Request (`CreateRegistryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | Name of the registry to be created of max length of 255, and may only contain letters, numbers, hyphen, underscore, dollar sign, or hash mark. No whitespace. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the registry. If description is not provided, there will not be any default value for this. |
| `Tags` | map<string, string> | no | length 0..50 | Amazon Web Services tags that contain a key value pair and may be searched by console, command line, or API. |

Response (`CreateRegistryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistryArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the newly created registry. |
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the registry. |
| `Tags` | map<string, string> | length 0..50 | The tags for the registry. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateSchema`

- Creates a new schema set and registers the schema definition. Returns an error if the schema set already exists without actually registering the version.<br>When the schema set is created, a version checkpoint will be set to the first version. Compatibility mode "DISABLED" restricts any additional schema versions from being added after the first schema version. For all other compatibility modes, validation of compatibility settings will be applied only from the second version onwards when the `RegisterSchemaVersion` API is used.<br>When this API is called without a `RegistryId`, this will create an entry for a "default-registry" in the registry database tables, if it is not already present.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateSchema`
- CLI: `aws glue create-schema`
- boto3: `create_schema` (client `glue`)
- IAM actions: `glue:CreateSchema`, `glue:TagResource`

Request (`CreateSchemaInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryId` | [RegistryId](shapes-4.md#registryid) | no |  | This is a wrapper shape to contain the registry identity fields. If this is not provided, the default registry will be used. The ARN format for the same will be: `arn:aws:glue:us-east-2:<customer id>:registry/default-registry:random-5-letter-id`. |
| `SchemaName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | Name of the schema to be created of max length of 255, and may only contain letters, numbers, hyphen, underscore, dollar sign, or hash mark. No whitespace. |
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) | yes |  | The data format of the schema definition. Currently `AVRO`, `JSON` and `PROTOBUF` are supported. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) | no |  | The compatibility mode of the schema. The possible values are:<br>- NONE: No compatibility mode applies. You can use this choice in development scenarios or if you do not know the compatibility mode that you want to apply to schemas. Any new version added will be accepted without undergoing a compatibility check.<br>- DISABLED: This compatibility choice prevents versioning for a particular schema. You can use this choice to prevent future versioning of a schema.<br>- BACKWARD: This compatibility choice is recommended as it allows data receivers to read both the current and one previous schema version. This means that for instance, a new schema version cannot drop data fields or change the type of these fields, so they can't be read by readers using the previous version.<br>- BACKWARD_ALL: This compatibility choice allows data receivers to read both the current and all previous schema versions. You can use this choice when you need to delete fields or add optional fields, and check compatibility against all previous schema versions.<br>- FORWARD: This compatibility choice allows data receivers to read both the current and one next schema version, but not necessarily later versions. You can use this choice when you need to add fields or delete optional fields, but only check compatibility against the last schema version.<br>- FORWARD_ALL: This compatibility choice allows data receivers to read written by producers of any new registered schema. You can use this choice when you need to add fields or delete optional fields, and check compatibility against all previous schema versions.<br>- FULL: This compatibility choice allows data receivers to read data written by producers using the previous or next version of the schema, but not necessarily earlier or later versions. You can use this choice when you need to add or remove optional fields, but only check compatibility against the last schema version.<br>- FULL_ALL: This compatibility choice allows data receivers to read data written by producers using all previous schema versions. You can use this choice when you need to add or remove optional fields, and check compatibility against all previous schema versions. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An optional description of the schema. If description is not provided, there will not be any automatic default value for this. |
| `Tags` | map<string, string> | no | length 0..50 | Amazon Web Services tags that contain a key value pair and may be searched by console, command line, or API. If specified, follows the Amazon Web Services tags-on-create pattern. |
| `SchemaDefinition` | string | no | length 1..170000; pattern `\S` | The schema definition using the `DataFormat` setting for `SchemaName`. |

Response (`CreateSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry. |
| `RegistryArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the registry. |
| `SchemaName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema. |
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the schema if specified when created. |
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) |  | The data format of the schema definition. Currently `AVRO`, `JSON` and `PROTOBUF` are supported. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) |  | The schema compatibility mode. |
| `SchemaCheckpoint` | long | range 1..100000 | The version number of the checkpoint (the last time the compatibility mode was changed). |
| `LatestSchemaVersion` | long | range 1..100000 | The latest version of the schema associated with the returned schema definition. |
| `NextSchemaVersion` | long | range 1..100000 | The next version of the schema associated with the returned schema definition. |
| `SchemaStatus` | [SchemaStatus](shapes-5.md#schemastatus) |  | The status of the schema. |
| `Tags` | map<string, string> | length 0..50 | The tags for the schema. |
| `SchemaVersionId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the first schema version. |
| `SchemaVersionStatus` | [SchemaVersionStatus](shapes-5.md#schemaversionstatus) |  | The status of the first schema version created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateScript`

- Transforms a directed acyclic graph (DAG) into code.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateScript`
- CLI: `aws glue create-script`
- boto3: `create_script` (client `glue`)
- IAM actions: `glue:CreateScript`

Request (`CreateScriptRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DagNodes` | list<[CodeGenNode](shapes-1.md#codegennode)> | no |  | A list of the nodes in the DAG. |
| `DagEdges` | list<[CodeGenEdge](shapes-1.md#codegenedge)> | no |  | A list of the edges in the DAG. |
| `Language` | [Language](shapes-3.md#language) | no |  | The programming language of the resulting code from the DAG. |

Response (`CreateScriptResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PythonScript` | string |  | The Python script generated from the DAG. |
| `ScalaCode` | string |  | The Scala code generated from the DAG. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `CreateSecurityConfiguration`

- Creates a new security configuration. A security configuration is a set of security properties that can be used by Glue. You can use a security configuration to encrypt data at rest. For information about using security configurations in Glue, see [Encrypting Data Written by Crawlers, Jobs, and Development Endpoints](https://docs.aws.amazon.com/glue/latest/dg/encryption-security-configuration.html).
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateSecurityConfiguration`
- CLI: `aws glue create-security-configuration`
- boto3: `create_security_configuration` (client `glue`)
- IAM actions: `glue:CreateSecurityConfiguration`

Request (`CreateSecurityConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name for the new security configuration. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-4.md#encryptionconfiguration) | yes |  | The encryption configuration for the new security configuration. |

Response (`CreateSecurityConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name assigned to the new security configuration. |
| `CreatedTimestamp` | timestamp |  | The time at which the new security configuration was created. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

### `CreateSession`

- Creates a new session.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateSession`
- CLI: `aws glue create-session`
- boto3: `create_session` (client `glue`)
- IAM actions: `glue:CreateSession`, `glue:GetUsageProfile`, `glue:TagResource`, `iam:PassRole`

Request (`CreateSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the session request. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description of the session. |
| `Role` | string | yes | length 20..2048; pattern `^arn:aws[^:]*:iam::[0-9]*:role/.+$` | The IAM Role ARN |
| `Command` | [SessionCommand](shapes-5.md#sessioncommand) | yes |  | The `SessionCommand` that runs the job. |
| `Timeout` | integer | no | range 1.. | The number of minutes before session times out. Default for Spark ETL jobs is 48 hours (2880 minutes). Consult the documentation for other job types. |
| `IdleTimeout` | integer | no | range 1.. | The number of minutes when idle before session times out. Default for Spark ETL jobs is value of Timeout. Consult the documentation for other job types. |
| `DefaultArguments` | map<string, string> | no | length 0..75 | A map array of key-value pairs. Max is 75 pairs. |
| `Connections` | [ConnectionsList](shapes-1.md#connectionslist) | no |  | The number of connections to use for the session. |
| `MaxCapacity` | double | no |  | The number of Glue data processing units (DPUs) that can be allocated when the job runs. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB memory. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `WorkerType` to use for the session. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a job runs. Accepts a value of G.1X, G.2X, G.4X, G.8X, G.12X, G.16X, R.1X, R.2X, R.4X, or R.8X for Spark jobs. Accepts the value Z.2X for Ray notebooks.<br>- For the `G.1X` worker type, each worker maps to 1 DPU (4 vCPUs, 16 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.2X` worker type, each worker maps to 2 DPU (8 vCPUs, 32 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.4X` worker type, each worker maps to 4 DPU (16 vCPUs, 64 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.8X` worker type, each worker maps to 8 DPU (32 vCPUs, 128 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.12X` worker type, each worker maps to 12 DPU (48 vCPUs, 192 GB of memory) with 768GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.16X` worker type, each worker maps to 16 DPU (64 vCPUs, 256 GB of memory) with 1024GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.1X` worker type, each worker maps to 1 M-DPU (4 vCPUs, 32 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.2X` worker type, each worker maps to 2 M-DPU (8 vCPUs, 64 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.4X` worker type, each worker maps to 4 M-DPU (16 vCPUs, 128 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.8X` worker type, each worker maps to 8 M-DPU (32 vCPUs, 256 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `Z.2X` worker type, each worker maps to 2 M-DPU (8vCPUs, 64 GB of memory) with 128 GB disk, and provides up to 8 Ray workers based on the autoscaler. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the SecurityConfiguration structure to be used with the session |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | The Glue version determines the versions of Apache Spark and Python that Glue supports. The GlueVersion must be greater than 2.0. |
| `Tags` | map<string, string> | no | length 0..50 | The map of key value pairs (tags) belonging to the session. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request. |
| `SessionType` | [SessionType](shapes-5.md#sessiontype) | no |  | The type of session to create. |

Response (`CreateSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Session` | [Session](shapes-7.md#session) |  | Returns the session object in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`IdempotentParameterMismatchException`](shapes-3.md#idempotentparametermismatchexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception), [`ValidationException`](shapes-6.md#validationexception)

### `CreateTable`

- Creates a new table definition in the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.CreateTable`
- CLI: `aws glue create-table`
- boto3: `create_table` (client `glue`)
- IAM actions: `glue:CreateTable`, `glue:PassConnection`, `iam:PassRole`

Request (`CreateTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which to create the `Table`. If none is supplied, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog database in which to create the new table. For Hive compatibility, this name is entirely lowercase. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier for the table within the specified database that will be created in the Glue Data Catalog. |
| `TableInput` | [TableInput](shapes-6.md#tableinput) | no |  | The `TableInput` object that defines the metadata table to create in the catalog. |
| `PartitionIndexes` | list<[PartitionIndex](shapes-4.md#partitionindex)> | no |  | A list of partition indexes, `PartitionIndex` structures, to create in the table. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The ID of the transaction. |
| `OpenTableFormatInput` | [OpenTableFormatInput](shapes-4.md#opentableformatinput) | no |  | Specifies an `OpenTableFormatInput` structure when creating an open format table. |

Response (`CreateTableResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-4.md#resourcenotreadyexception), [`ResourceNumberLimitExceededException`](shapes-4.md#resourcenumberlimitexceededexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateJob`: `AllocatedCapacity` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use MaxCapacity instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/glue/2017-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 39 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/glue/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
