---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json
---

# AWSKendraFrontendService operations (kendra) (part 1/2)

## Signature / Usage

Operations of `kendra` (sdkId `kendra`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateEntitiesToExperience`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSKendraFrontendService.AssociateEntitiesToExperience
```

## Options / Props

### `AssociateEntitiesToExperience`

- Grants users or groups in your IAM Identity Center identity source access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.AssociateEntitiesToExperience`
- CLI: `aws kendra associate-entities-to-experience`
- boto3: `associate_entities_to_experience` (client `kendra`)
- IAM actions: `kendra:AssociateEntitiesToExperience`

Request (`AssociateEntitiesToExperienceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `EntityList` | list<[EntityConfiguration](shapes-1.md#entityconfiguration)> | yes | length 1..20 | Lists users or groups in your IAM Identity Center identity source. |

Response (`AssociateEntitiesToExperienceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntityList` | list<[FailedEntity](shapes-1.md#failedentity)> | length 1..20 | Lists the users or groups in your IAM Identity Center identity source that failed to properly configure with your Amazon Kendra experience. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceAlreadyExistException`](shapes-2.md#resourcealreadyexistexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociatePersonasToEntities`

- Defines the specific permissions of users or groups in your IAM Identity Center identity source with access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.AssociatePersonasToEntities`
- CLI: `aws kendra associate-personas-to-entities`
- boto3: `associate_personas_to_entities` (client `kendra`)
- IAM actions: `kendra:AssociatePersonasToEntities`

Request (`AssociatePersonasToEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `Personas` | list<[EntityPersonaConfiguration](shapes-1.md#entitypersonaconfiguration)> | yes | length 1..25 | The personas that define the specific permissions of users or groups in your IAM Identity Center identity source. The available personas or access roles are `Owner` and `Viewer`. For more information on these personas, see [Providing access to your search page](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html#access-search-experience). |

Response (`AssociatePersonasToEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntityList` | list<[FailedEntity](shapes-1.md#failedentity)> | length 1..25 | Lists the users or groups in your IAM Identity Center identity source that failed to properly configure with your Amazon Kendra experience. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceAlreadyExistException`](shapes-2.md#resourcealreadyexistexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchDeleteDocument`

- Removes one or more documents from an index. The documents must have been added with the `BatchPutDocument` API.<br>The documents are deleted asynchronously. You can see the progress of the deletion by using Amazon Web Services CloudWatch. Any error messages related to the processing of the batch are sent to your Amazon Web Services CloudWatch log. You can also use the `BatchGetDocumentStatus` API to monitor the progress of deleting your documents.<br>Deleting documents from an index using `BatchDeleteDocument` could take up to an hour or more, depending on the number of documents you want to delete.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.BatchDeleteDocument`
- CLI: `aws kendra batch-delete-document`
- boto3: `batch_delete_document` (client `kendra`)
- IAM actions: `kendra:BatchDeleteDocument`

Request (`BatchDeleteDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index that contains the documents to delete. |
| `DocumentIdList` | list<string> | yes | length 1..10 | One or more identifiers for documents to delete from the index. |
| `DataSourceSyncJobMetricTarget` | [DataSourceSyncJobMetricTarget](shapes-1.md#datasourcesyncjobmetrictarget) | no |  |  |

Response (`BatchDeleteDocumentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedDocuments` | list<[BatchDeleteDocumentResponseFailedDocument](shapes-1.md#batchdeletedocumentresponsefaileddocument)> |  | A list of documents that could not be removed from the index. Each entry contains an error message that indicates why the document couldn't be removed from the index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchDeleteFeaturedResultsSet`

- Removes one or more sets of featured results. Features results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.BatchDeleteFeaturedResultsSet`
- CLI: `aws kendra batch-delete-featured-results-set`
- boto3: `batch_delete_featured_results_set` (client `kendra`)
- IAM actions: `kendra:BatchDeleteFeaturedResultsSet`

Request (`BatchDeleteFeaturedResultsSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used for featuring results. |
| `FeaturedResultsSetIds` | list<string> | yes | length 1..50 | The identifiers of the featured results sets that you want to delete. |

Response (`BatchDeleteFeaturedResultsSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[BatchDeleteFeaturedResultsSetError](shapes-1.md#batchdeletefeaturedresultsseterror)> |  | The list of errors for the featured results set IDs, explaining why they couldn't be removed from the index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchGetDocumentStatus`

- Returns the indexing status for one or more documents submitted with the [BatchPutDocument](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchPutDocument.html) API.<br>When you use the `BatchPutDocument` API, documents are indexed asynchronously. You can use the `BatchGetDocumentStatus` API to get the current status of a list of documents so that you can determine if they have been successfully indexed.<br>You can also use the `BatchGetDocumentStatus` API to check the status of the [BatchDeleteDocument](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchDeleteDocument.html) API. When a document is deleted from the index, Amazon Kendra returns `NOT_FOUND` as the status.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.BatchGetDocumentStatus`
- CLI: `aws kendra batch-get-document-status`
- boto3: `batch_get_document_status` (client `kendra`)
- IAM actions: `kendra:BatchGetDocumentStatus`

Request (`BatchGetDocumentStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index to add documents to. The index ID is returned by the [CreateIndex](https://docs.aws.amazon.com/kendra/latest/dg/API_CreateIndex.html) API. |
| `DocumentInfoList` | list<[DocumentInfo](shapes-1.md#documentinfo)> | yes | length 1..10 | A list of `DocumentInfo` objects that identify the documents for which to get the status. You identify the documents by their document ID and optional attributes. |

Response (`BatchGetDocumentStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Errors` | list<[BatchGetDocumentStatusResponseError](shapes-1.md#batchgetdocumentstatusresponseerror)> |  | A list of documents that Amazon Kendra couldn't get the status for. The list includes the ID of the document and the reason that the status couldn't be found. |
| `DocumentStatusList` | list<[Status](shapes-2.md#status)> |  | The status of documents. The status indicates if the document is waiting to be indexed, is in the process of indexing, has completed indexing, or failed indexing. If a document failed indexing, the status provides the reason why. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchPutDocument`

- Adds one or more documents to an index.<br>The `BatchPutDocument` API enables you to ingest inline documents or a set of documents stored in an Amazon S3 bucket. Use this API to ingest your text and unstructured text into an index, add custom attributes to the documents, and to attach an access control list to the documents added to the index.<br>The documents are indexed asynchronously. You can see the progress of the batch using Amazon Web Services CloudWatch. Any error messages related to processing the batch are sent to your Amazon Web Services CloudWatch log. You can also use the `BatchGetDocumentStatus` API to monitor the progress of indexing your documents.<br>For an example of ingesting inline documents using Python and Java SDKs, see [Adding files directly to an index](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-binary-doc.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.BatchPutDocument`
- CLI: `aws kendra batch-put-document`
- boto3: `batch_put_document` (client `kendra`)
- IAM actions: `kendra:BatchPutDocument`, `iam:PassRole`

Request (`BatchPutDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index to add the documents to. You need to create the index first using the `CreateIndex` API. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access your S3 bucket. For more information, see [IAM access roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `Documents` | list<[Document](shapes-2.md#document)> | yes | length 1..10 | One or more documents to add to the index.<br>Documents have the following file size limits.<br>- 50 MB total size for any file<br>- 5 MB extracted text for any file<br>For more information, see [Quotas](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html). |
| `CustomDocumentEnrichmentConfiguration` | [CustomDocumentEnrichmentConfiguration](shapes-1.md#customdocumentenrichmentconfiguration) | no |  | Configuration information for altering your document metadata and content during the document ingestion process when you use the `BatchPutDocument` API.<br>For more information on how to create, modify and delete document metadata, or make other content alterations when you ingest documents into Amazon Kendra, see [Customizing document metadata during the ingestion process](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html). |

Response (`BatchPutDocumentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedDocuments` | list<[BatchPutDocumentResponseFailedDocument](shapes-1.md#batchputdocumentresponsefaileddocument)> |  | A list of documents that were not added to the index because the document failed a validation check. Each document contains an error message that indicates why the document couldn't be added to the index.<br>If there was an error adding a document to an index the error is reported in your Amazon Web Services CloudWatch log. For more information, see [Monitoring Amazon Kendra with Amazon CloudWatch logs](https://docs.aws.amazon.com/kendra/latest/dg/cloudwatch-logs.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ClearQuerySuggestions`

- Clears existing query suggestions from an index.<br>This deletes existing suggestions only, not the queries in the query log. After you clear suggestions, Amazon Kendra learns new suggestions based on new queries added to the query log from the time you cleared suggestions. If you do not see any new suggestions, then please allow Amazon Kendra to collect enough queries to learn new suggestions.<br>`ClearQuerySuggestions` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ClearQuerySuggestions`
- CLI: `aws kendra clear-query-suggestions`
- boto3: `clear_query_suggestions` (client `kendra`)
- IAM actions: `kendra:ClearQuerySuggestions`

Request (`ClearQuerySuggestionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to clear query suggestions from. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAccessControlConfiguration`

- Creates an access configuration for your documents. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.<br>You can use this to re-configure your existing document level access control without indexing all of your documents again. For example, your index contains top-secret company documents that only certain employees or users should access. One of these users leaves the company or switches to a team that should be blocked from accessing top-secret documents. The user still has access to top-secret documents because the user had access when your documents were previously indexed. You can create a specific access control configuration for the user with deny access. You can later update the access control configuration to allow access if the user returns to the company and re-joins the 'top-secret' team. You can re-configure access control for your documents as circumstances change.<br>To apply your access control configuration to certain documents, you call the [BatchPutDocument](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchPutDocument.html) API with the `AccessControlConfigurationId` included in the [Document](https://docs.aws.amazon.com/kendra/latest/dg/API_Document.html) object. If you use an S3 bucket as a data source, you update the `.metadata.json` with the `AccessControlConfigurationId` and synchronize your data source. Amazon Kendra currently only supports access control configuration for S3 data sources and documents indexed using the `BatchPutDocument` API.<br>Important:<br>You can't configure access control using `CreateAccessControlConfiguration` for an Amazon Kendra Gen AI Enterprise Edition index. Amazon Kendra will return a `ValidationException` error for a `Gen_AI_ENTERPRISE_EDITION` index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateAccessControlConfiguration`
- CLI: `aws kendra create-access-control-configuration`
- boto3: `create_access_control_configuration` (client `kendra`)
- IAM actions: `kendra:CreateAccessControlConfiguration`

Request (`CreateAccessControlConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index to create an access control configuration for your documents. |
| `Name` | string | yes | length 1..200; pattern `^[\S\s]*$` | A name for the access control configuration. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the access control configuration. |
| `AccessControlList` | list<[Principal](shapes-2.md#principal)> | no |  | Information on principals (users and/or groups) and which documents they should have access to. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. |
| `HierarchicalAccessControlList` | list<[HierarchicalPrincipal](shapes-2.md#hierarchicalprincipal)> | no | length 1..30 | The list of [principal](https://docs.aws.amazon.com/kendra/latest/dg/API_Principal.html) lists that define the hierarchy for which documents users should have access to. |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create an access control configuration. Multiple calls to the `CreateAccessControlConfiguration` API with the same client token will create only one access control configuration. |

Response (`CreateAccessControlConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-zA-Z0-9-]+$` | The identifier of the access control configuration for your documents in an index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDataSource`

- Creates a data source connector that you want to use with an Amazon Kendra index.<br>You specify a name, data source connector type and description for your data source. You also specify configuration information for the data source connector.<br>`CreateDataSource` is a synchronous operation. The operation returns 200 if the data source was successfully created. Otherwise, an exception is raised.<br>For an example of creating an index and data source using the Python SDK, see [Getting started with Python SDK](https://docs.aws.amazon.com/kendra/latest/dg/gs-python.html). For an example of creating an index and data source using the Java SDK, see [Getting started with Java SDK](https://docs.aws.amazon.com/kendra/latest/dg/gs-java.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateDataSource`
- CLI: `aws kendra create-data-source`
- boto3: `create_data_source` (client `kendra`)
- IAM actions: `kendra:CreateDataSource`, `kendra:TagResource`, `iam:PassRole`

Request (`CreateDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the data source connector. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to use with the data source connector. |
| `Type` | [DataSourceType](shapes-1.md#datasourcetype) | yes |  | The type of data source repository. For example, `SHAREPOINT`. |
| `Configuration` | [DataSourceConfiguration](shapes-2.md#datasourceconfiguration) | no |  | Configuration information to connect to your data source repository.<br>You can't specify the `Configuration` parameter when the `Type` parameter is set to `CUSTOM`. If you do, you receive a `ValidationException` exception.<br>The `Configuration` parameter is required for all other data sources. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud to connect to your data source. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the data source connector. |
| `Schedule` | string | no |  | Sets the frequency for Amazon Kendra to check the documents in your data source repository and update the index. If you don't set a schedule Amazon Kendra will not periodically update the index. You can call the `StartDataSourceSyncJob` API to update the index.<br>Specify a `cron-` format schedule string or an empty string to indicate that the index is updated on demand.<br>You can't specify the `Schedule` parameter when the `Type` parameter is set to `CUSTOM`. If you do, you receive a `ValidationException` exception. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the data source and required resources. For more information, see [IAM access roles for Amazon Kendra.](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html).<br>You can't specify the `RoleArn` parameter when the `Type` parameter is set to `CUSTOM`. If you do, you receive a `ValidationException` exception.<br>The `RoleArn` parameter is required for all other data sources. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..200 | A list of key-value pairs that identify or categorize the data source connector. You can also use tags to help control access to the data source connector. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create a data source connector. Multiple calls to the `CreateDataSource` API with the same client token will create only one data source connector. |
| `LanguageCode` | string | no | length 2..10; pattern `^[a-zA-Z-]*$` | The code for a language. This allows you to support a language for all documents when creating the data source connector. English is supported by default. For more information on supported languages, including their codes, see [Adding documents in languages other than English](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-languages.html). |
| `CustomDocumentEnrichmentConfiguration` | [CustomDocumentEnrichmentConfiguration](shapes-1.md#customdocumentenrichmentconfiguration) | no |  | Configuration information for altering document metadata and content during the document ingestion process.<br>For more information on how to create, modify and delete document metadata, or make other content alterations when you ingest documents into Amazon Kendra, see [Customizing document metadata during the ingestion process](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html). |

Response (`CreateDataSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceAlreadyExistException`](shapes-2.md#resourcealreadyexistexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateExperience`

- Creates an Amazon Kendra experience such as a search application. For more information on creating a search application experience, including using the Python and Java SDKs, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateExperience`
- CLI: `aws kendra create-experience`
- boto3: `create_experience` (client `kendra`)
- IAM actions: `kendra:CreateExperience`, `iam:PassRole`

Request (`CreateExperienceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access `Query` API, `GetQuerySuggestions` API, and other required APIs. The role also must include permission to access IAM Identity Center that stores your user and group information. For more information, see [IAM access roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `Configuration` | [ExperienceConfiguration](shapes-2.md#experienceconfiguration) | no |  | Configuration information for your Amazon Kendra experience. This includes `ContentSourceConfiguration`, which specifies the data source IDs and/or FAQ IDs, and `UserIdentityConfiguration`, which specifies the user or group information to grant access to your Amazon Kendra experience. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for your Amazon Kendra experience. |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create your Amazon Kendra experience. Multiple calls to the `CreateExperience` API with the same client token creates only one Amazon Kendra experience. |

Response (`CreateExperienceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateFaq`

- Creates a set of frequently ask questions (FAQs) using a specified FAQ file stored in an Amazon S3 bucket.<br>Adding FAQs to an index is an asynchronous operation.<br>For an example of adding an FAQ to an index using Python and Java SDKs, see [Using your FAQ file](https://docs.aws.amazon.com/kendra/latest/dg/in-creating-faq.html#using-faq-file).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateFaq`
- CLI: `aws kendra create-faq`
- boto3: `create_faq` (client `kendra`)
- IAM actions: `kendra:CreateFaq`, `kendra:TagResource`, `iam:PassRole`

Request (`CreateFaqRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the FAQ. |
| `Name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the FAQ. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the FAQ. |
| `S3Path` | [S3Path](shapes-2.md#s3path) | yes |  | The path to the FAQ file in S3. |
| `RoleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the S3 bucket that contains the FAQ file. For more information, see [IAM access roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..200 | A list of key-value pairs that identify the FAQ. You can use the tags to identify and organize your resources and to control access to resources. |
| `FileFormat` | [FaqFileFormat](shapes-1.md#faqfileformat) | no |  | The format of the FAQ input file. You can choose between a basic CSV format, a CSV format that includes customs attributes in a header, and a JSON format that includes custom attributes.<br>The default format is CSV.<br>The format must match the format of the file stored in the S3 bucket identified in the `S3Path` parameter.<br>For more information, see [Adding questions and answers](https://docs.aws.amazon.com/kendra/latest/dg/in-creating-faq.html). |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create a FAQ. Multiple calls to the `CreateFaqRequest` API with the same client token will create only one FAQ. |
| `LanguageCode` | string | no | length 2..10; pattern `^[a-zA-Z-]*$` | The code for a language. This allows you to support a language for the FAQ document. English is supported by default. For more information on supported languages, including their codes, see [Adding documents in languages other than English](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-languages.html). |

Response (`CreateFaqResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the FAQ. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateFeaturedResultsSet`

- Creates a set of featured results to display at the top of the search results page. Featured results are placed above all other results for certain queries. You map specific queries to specific documents for featuring in the results. If a query contains an exact match, then one or more specific documents are featured in the search results.<br>You can create up to 50 sets of featured results per index. You can request to increase this limit by contacting [Support](http://aws.amazon.com/contact-us/).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateFeaturedResultsSet`
- CLI: `aws kendra create-featured-results-set`
- boto3: `create_featured_results_set` (client `kendra`)
- IAM actions: `kendra:CreateFeaturedResultsSet`, `kendra:TagResource`

Request (`CreateFeaturedResultsSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index that you want to use for featuring results. |
| `FeaturedResultsSetName` | string | yes | length 1..1000; pattern `^[a-zA-Z0-9][ a-zA-Z0-9_-]*$` | A name for the set of featured results. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the set of featured results. |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create a set of featured results. Multiple calls to the `CreateFeaturedResultsSet` API with the same client token will create only one featured results set. |
| `Status` | [FeaturedResultsSetStatus](shapes-1.md#featuredresultssetstatus) | no |  | The current status of the set of featured results. When the value is `ACTIVE`, featured results are ready for use. You can still configure your settings before setting the status to `ACTIVE`. You can set the status to `ACTIVE` or `INACTIVE` using the [UpdateFeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateFeaturedResultsSet.html) API. The queries you specify for featured results must be unique per featured results set for each index, whether the status is `ACTIVE` or `INACTIVE`. |
| `QueryTexts` | list<string> | no | length 0..49 | A list of queries for featuring results. For more information on the list of queries, see [FeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_FeaturedResultsSet.html). |
| `FeaturedDocuments` | list<[FeaturedDocument](shapes-1.md#featureddocument)> | no |  | A list of document IDs for the documents you want to feature at the top of the search results page. For more information on the list of documents, see [FeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_FeaturedResultsSet.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..200 | A list of key-value pairs that identify or categorize the featured results set. You can also use tags to help control access to the featured results set. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols:\_ . : / = + - @. |

Response (`CreateFeaturedResultsSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeaturedResultsSet` | [FeaturedResultsSet](shapes-1.md#featuredresultsset) |  | Information on the set of featured results. This includes the identifier of the featured results set, whether the featured results set is active or inactive, when the featured results set was created, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`FeaturedResultsConflictException`](shapes-1.md#featuredresultsconflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIndex`

- Creates an Amazon Kendra index. Index creation is an asynchronous API. To determine if index creation has completed, check the `Status` field returned from a call to `DescribeIndex`. The `Status` field is set to `ACTIVE` when the index is ready to use.<br>Once the index is active, you can index your documents using the `BatchPutDocument` API or using one of the supported [data sources](https://docs.aws.amazon.com/kendra/latest/dg/data-sources.html).<br>For an example of creating an index and data source using the Python SDK, see [Getting started with Python SDK](https://docs.aws.amazon.com/kendra/latest/dg/gs-python.html). For an example of creating an index and data source using the Java SDK, see [Getting started with Java SDK](https://docs.aws.amazon.com/kendra/latest/dg/gs-java.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateIndex`
- CLI: `aws kendra create-index`
- boto3: `create_index` (client `kendra`)
- IAM actions: `kendra:CreateIndex`, `kendra:TagResource`, `iam:PassRole`

Request (`CreateIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the index. |
| `Edition` | [IndexEdition](shapes-1.md#indexedition) | no |  | The Amazon Kendra edition to use for the index. Choose `DEVELOPER_EDITION` for indexes intended for development, testing, or proof of concept. Use `ENTERPRISE_EDITION` for production. Use `GEN_AI_ENTERPRISE_EDITION` for creating generative AI applications. Once you set the edition for an index, it can't be changed.<br>The `Edition` parameter is optional. If you don't supply a value, the default is `ENTERPRISE_EDITION`.<br>For more information on quota limits for Gen AI Enterprise Edition, Enterprise Edition, and Developer Edition indices, see [Quotas](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html). |
| `RoleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access your Amazon CloudWatch logs and metrics. For more information, see [IAM access roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `ServerSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) | no |  | The identifier of the KMS customer managed key (CMK) that's used to encrypt data indexed by Amazon Kendra. Amazon Kendra doesn't support asymmetric CMKs. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the index. |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create an index. Multiple calls to the `CreateIndex` API with the same client token will create only one index. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..200 | A list of key-value pairs that identify or categorize the index. You can also use tags to help control access to the index. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `UserTokenConfigurations` | list<[UserTokenConfiguration](shapes-2.md#usertokenconfiguration)> | no | length 0..1 | The user token configuration.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use `UserTokenConfigurations` to configure user context policy, Amazon Kendra returns a `ValidationException` error. |
| `UserContextPolicy` | [UserContextPolicy](shapes-2.md#usercontextpolicy) | no |  | The user context policy.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use `ATTRIBUTE_FILTER` to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use `USER_TOKEN` to configure user context policy, Amazon Kendra returns a `ValidationException` error.<br>ATTRIBUTE_FILTER<br>All indexed content is searchable and displayable for all users. If you want to filter search results on user context, you can use the attribute filters of `_user_id` and `_group_ids` or you can provide user and group information in `UserContext`.<br>USER_TOKEN<br>Enables token-based user access control to filter search results on user context. All documents with no access control and all documents accessible to the user will be searchable and displayable. |
| `UserGroupResolutionConfiguration` | [UserGroupResolutionConfiguration](shapes-2.md#usergroupresolutionconfiguration) | no |  | Gets users and groups from IAM Identity Center identity source. To configure this, see [UserGroupResolutionConfiguration](https://docs.aws.amazon.com/kendra/latest/dg/API_UserGroupResolutionConfiguration.html). This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, `UserGroupResolutionConfiguration` isn't supported. |

Response (`CreateIndexResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index. Use this identifier when you query an index, set up a data source, or index a document. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceAlreadyExistException`](shapes-2.md#resourcealreadyexistexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateQuerySuggestionsBlockList`

- Creates a block list to exlcude certain queries from suggestions.<br>Any query that contains words or phrases specified in the block list is blocked or filtered out from being shown as a suggestion.<br>You need to provide the file location of your block list text file in your S3 bucket. In your text file, enter each block word or phrase on a separate line.<br>For information on the current quota limits for block lists, see [Quotas for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html).<br>`CreateQuerySuggestionsBlockList` is currently not supported in the Amazon Web Services GovCloud (US-West) region.<br>For an example of creating a block list for query suggestions using the Python SDK, see [Query suggestions block list](https://docs.aws.amazon.com/kendra/latest/dg/query-suggestions.html#query-suggestions-blocklist).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateQuerySuggestionsBlockList`
- CLI: `aws kendra create-query-suggestions-block-list`
- boto3: `create_query_suggestions_block_list` (client `kendra`)
- IAM actions: `kendra:CreateQuerySuggestionsBlockList`, `kendra:TagResource`, `iam:PassRole`

Request (`CreateQuerySuggestionsBlockListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to create a query suggestions block list for. |
| `Name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A name for the block list.<br>For example, the name 'offensive-words', which includes all offensive words that could appear in user queries and need to be blocked from suggestions. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the block list.<br>For example, the description "List of all offensive words that can appear in user queries and need to be blocked from suggestions." |
| `SourceS3Path` | [S3Path](shapes-2.md#s3path) | yes |  | The S3 path to your block list text file in your S3 bucket.<br>Each block word or phrase should be on a separate line in a text file.<br>For information on the current quota limits for block lists, see [Quotas for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html). |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create a query suggestions block list. |
| `RoleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access your S3 bucket that contains the block list text file. For more information, see [IAM access roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..200 | A list of key-value pairs that identify or categorize the block list. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |

Response (`CreateQuerySuggestionsBlockListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the block list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateThesaurus`

- Creates a thesaurus for an index. The thesaurus contains a list of synonyms in Solr format.<br>For an example of adding a thesaurus file to an index, see [Adding custom synonyms to an index](https://docs.aws.amazon.com/kendra/latest/dg/index-synonyms-adding-thesaurus-file.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.CreateThesaurus`
- CLI: `aws kendra create-thesaurus`
- boto3: `create_thesaurus` (client `kendra`)
- IAM actions: `kendra:CreateThesaurus`, `kendra:TagResource`, `iam:PassRole`

Request (`CreateThesaurusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the thesaurus. |
| `Name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the thesaurus. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description for the thesaurus. |
| `RoleArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access your S3 bucket that contains the thesaurus file. For more information, see [IAM access roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..200 | A list of key-value pairs that identify or categorize the thesaurus. You can also use tags to help control access to the thesaurus. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `SourceS3Path` | [S3Path](shapes-2.md#s3path) | yes |  | The path to the thesaurus file in S3. |
| `ClientToken` | string | no | length 1..100 | A token that you provide to identify the request to create a thesaurus. Multiple calls to the `CreateThesaurus` API with the same client token will create only one thesaurus. |

Response (`CreateThesaurusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the thesaurus. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAccessControlConfiguration`

- Deletes an access control configuration that you created for your documents in an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeleteAccessControlConfiguration`
- CLI: `aws kendra delete-access-control-configuration`
- boto3: `delete_access_control_configuration` (client `kendra`)
- IAM actions: `kendra:DeleteAccessControlConfiguration`

Request (`DeleteAccessControlConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for an access control configuration. |
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9-]+$` | The identifier of the access control configuration you want to delete. |

Response (`DeleteAccessControlConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDataSource`

- Deletes an Amazon Kendra data source connector. An exception is not thrown if the data source is already being deleted. While the data source is being deleted, the `Status` field returned by a call to the `DescribeDataSource` API is set to `DELETING`. For more information, see [Deleting Data Sources](https://docs.aws.amazon.com/kendra/latest/dg/delete-data-source.html).<br>Deleting an entire data source or re-syncing your index after deleting specific documents from a data source could take up to an hour or more, depending on the number of documents you want to delete.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeleteDataSource`
- CLI: `aws kendra delete-data-source`
- boto3: `delete_data_source` (client `kendra`)
- IAM actions: `kendra:DeleteDataSource`

Request (`DeleteDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector you want to delete. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with the data source connector. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteExperience`

- Deletes your Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeleteExperience`
- CLI: `aws kendra delete-experience`
- boto3: `delete_experience` (client `kendra`)
- IAM actions: `kendra:DeleteExperience`

Request (`DeleteExperienceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience you want to delete. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |

Response (`DeleteExperienceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteFaq`

- Removes a FAQ from an index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeleteFaq`
- CLI: `aws kendra delete-faq`
- boto3: `delete_faq` (client `kendra`)
- IAM actions: `kendra:DeleteFaq`

Request (`DeleteFaqRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the FAQ you want to remove. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the FAQ. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIndex`

- Deletes an Amazon Kendra index. An exception is not thrown if the index is already being deleted. While the index is being deleted, the `Status` field returned by a call to the `DescribeIndex` API is set to `DELETING`.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeleteIndex`
- CLI: `aws kendra delete-index`
- boto3: `delete_index` (client `kendra`)
- IAM actions: `kendra:DeleteIndex`

Request (`DeleteIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeletePrincipalMapping`

- Deletes a group so that all users that belong to the group can no longer access documents only available to that group.<br>For example, after deleting the group "Summer Interns", all interns who belonged to that group no longer see intern-only documents in their search results.<br>If you want to delete or replace users or sub groups of a group, you need to use the `PutPrincipalMapping` operation. For example, if a user in the group "Engineering" leaves the engineering team and another user takes their place, you provide an updated list of users or sub groups that belong to the "Engineering" group when calling `PutPrincipalMapping`. You can update your internal list of users or sub groups and input this list when calling `PutPrincipalMapping`.<br>`DeletePrincipalMapping` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeletePrincipalMapping`
- CLI: `aws kendra delete-principal-mapping`
- boto3: `delete_principal_mapping` (client `kendra`)
- IAM actions: `kendra:DeletePrincipalMapping`

Request (`DeletePrincipalMappingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to delete a group from. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source you want to delete a group from.<br>A group can be tied to multiple data sources. You can delete a group from accessing documents in a certain data source. For example, the groups "Research", "Engineering", and "Sales and Marketing" are all tied to the company's documents stored in the data sources Confluence and Salesforce. You want to delete "Research" and "Engineering" groups from Salesforce, so that these groups cannot access customer-related documents stored in Salesforce. Only "Sales and Marketing" should access documents in the Salesforce data source. |
| `GroupId` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the group you want to delete. |
| `OrderingId` | long | no | range 0..32535158400000 | The timestamp identifier you specify to ensure Amazon Kendra does not override the latest `DELETE` action with previous actions. The highest number ID, which is the ordering ID, is the latest action you want to process and apply on top of other actions with lower number IDs. This prevents previous actions with lower number IDs from possibly overriding the latest action.<br>The ordering ID can be the Unix time of the last update you made to a group members list. You would then provide this list when calling `PutPrincipalMapping`. This ensures your `DELETE` action for that updated group with the latest members list doesn't get overwritten by earlier `DELETE` actions for the same group which are yet to be processed.<br>The default ordering ID is the current Unix time in milliseconds that the action was received by Amazon Kendra. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteQuerySuggestionsBlockList`

- Deletes a block list used for query suggestions for an index.<br>A deleted block list might not take effect right away. Amazon Kendra needs to refresh the entire suggestions list to add back the queries that were previously blocked.<br>`DeleteQuerySuggestionsBlockList` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeleteQuerySuggestionsBlockList`
- CLI: `aws kendra delete-query-suggestions-block-list`
- boto3: `delete_query_suggestions_block_list` (client `kendra`)
- IAM actions: `kendra:DeleteQuerySuggestionsBlockList`

Request (`DeleteQuerySuggestionsBlockListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the block list. |
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the block list you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteThesaurus`

- Deletes an Amazon Kendra thesaurus.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DeleteThesaurus`
- CLI: `aws kendra delete-thesaurus`
- boto3: `delete_thesaurus` (client `kendra`)
- IAM actions: `kendra:DeleteThesaurus`

Request (`DeleteThesaurusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the thesaurus you want to delete. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the thesaurus. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeAccessControlConfiguration`

- Gets information about an access control configuration that you created for your documents in an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeAccessControlConfiguration`
- CLI: `aws kendra describe-access-control-configuration`
- boto3: `describe_access_control_configuration` (client `kendra`)
- IAM actions: `kendra:DescribeAccessControlConfiguration`

Request (`DescribeAccessControlConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for an access control configuration. |
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9-]+$` | The identifier of the access control configuration you want to get information on. |

Response (`DescribeAccessControlConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..200; pattern `^[\S\s]*$` | The name for the access control configuration. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The description for the access control configuration. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | The error message containing details if there are issues processing the access control configuration. |
| `AccessControlList` | list<[Principal](shapes-2.md#principal)> |  | Information on principals (users and/or groups) and which documents they should have access to. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. |
| `HierarchicalAccessControlList` | list<[HierarchicalPrincipal](shapes-2.md#hierarchicalprincipal)> | length 1..30 | The list of [principal](https://docs.aws.amazon.com/kendra/latest/dg/API_Principal.html) lists that define the hierarchy for which documents users should have access to. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeDataSource`

- Gets information about an Amazon Kendra data source connector.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeDataSource`
- CLI: `aws kendra describe-data-source`
- boto3: `describe_data_source` (client `kendra`)
- IAM actions: `kendra:DescribeDataSource`

Request (`DescribeDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with the data source connector. |

Response (`DescribeDataSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector. |
| `IndexId` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with the data source connector. |
| `Name` | string | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name for the data source connector. |
| `Type` | [DataSourceType](shapes-1.md#datasourcetype) |  | The type of the data source. For example, `SHAREPOINT`. |
| `Configuration` | [DataSourceConfiguration](shapes-2.md#datasourceconfiguration) |  | Configuration details for the data source connector. This shows how the data source is configured. The configuration options for a data source depend on the data source provider. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) |  | Configuration information for an Amazon Virtual Private Cloud to connect to your data source. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |
| `CreatedAt` | timestamp |  | The Unix timestamp when the data source connector was created. |
| `UpdatedAt` | timestamp |  | The Unix timestamp when the data source connector was last updated. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The description for the data source connector. |
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) |  | The current status of the data source connector. When the status is `ACTIVE` the data source is ready to use. When the status is `FAILED`, the `ErrorMessage` field contains the reason that the data source failed. |
| `Schedule` | string |  | The schedule for Amazon Kendra to update the index. |
| `RoleArn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM role with permission to access the data source and required resources. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a description of the error that caused the data source to fail. |
| `LanguageCode` | string | length 2..10; pattern `^[a-zA-Z-]*$` | The code for a language. This shows a supported language for all documents in the data source. English is supported by default. For more information on supported languages, including their codes, see [Adding documents in languages other than English](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-languages.html). |
| `CustomDocumentEnrichmentConfiguration` | [CustomDocumentEnrichmentConfiguration](shapes-1.md#customdocumentenrichmentconfiguration) |  | Configuration information for altering document metadata and content during the document ingestion process when you describe a data source.<br>For more information on how to create, modify and delete document metadata, or make other content alterations when you ingest documents into Amazon Kendra, see [Customizing document metadata during the ingestion process](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeExperience`

- Gets information about your Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeExperience`
- CLI: `aws kendra describe-experience`
- boto3: `describe_experience` (client `kendra`)
- IAM actions: `kendra:DescribeExperience`

Request (`DescribeExperienceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience you want to get information on. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |

Response (`DescribeExperienceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | Shows the identifier of your Amazon Kendra experience. |
| `IndexId` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | Shows the identifier of the index for your Amazon Kendra experience. |
| `Name` | string | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | Shows the name of your Amazon Kendra experience. |
| `Endpoints` | list<[ExperienceEndpoint](shapes-1.md#experienceendpoint)> | length 1..2 | Shows the endpoint URLs for your Amazon Kendra experiences. The URLs are unique and fully hosted by Amazon Web Services. |
| `Configuration` | [ExperienceConfiguration](shapes-2.md#experienceconfiguration) |  | Shows the configuration information for your Amazon Kendra experience. This includes `ContentSourceConfiguration`, which specifies the data source IDs and/or FAQ IDs, and `UserIdentityConfiguration`, which specifies the user or group information to grant access to your Amazon Kendra experience. |
| `CreatedAt` | timestamp |  | The Unix timestamp when your Amazon Kendra experience was created. |
| `UpdatedAt` | timestamp |  | The Unix timestamp when your Amazon Kendra experience was last updated. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | Shows the description for your Amazon Kendra experience. |
| `Status` | [ExperienceStatus](shapes-1.md#experiencestatus) |  | The current processing status of your Amazon Kendra experience. When the status is `ACTIVE`, your Amazon Kendra experience is ready to use. When the status is `FAILED`, the `ErrorMessage` field contains the reason that this failed. |
| `RoleArn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM role with permission to access the `Query` API, `QuerySuggestions` API, `SubmitFeedback` API, and IAM Identity Center that stores your users and groups information. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | The reason your Amazon Kendra experience could not properly process. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeFaq`

- Gets information about a FAQ.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeFaq`
- CLI: `aws kendra describe-faq`
- boto3: `describe_faq` (client `kendra`)
- IAM actions: `kendra:DescribeFaq`

Request (`DescribeFaqRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the FAQ you want to get information on. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the FAQ. |

Response (`DescribeFaqResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the FAQ. |
| `IndexId` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the FAQ. |
| `Name` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name that you gave the FAQ when it was created. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The description of the FAQ that you provided when it was created. |
| `CreatedAt` | timestamp |  | The Unix timestamp when the FAQ was created. |
| `UpdatedAt` | timestamp |  | The Unix timestamp when the FAQ was last updated. |
| `S3Path` | [S3Path](shapes-2.md#s3path) |  |  |
| `Status` | [FaqStatus](shapes-1.md#faqstatus) |  | The status of the FAQ. It is ready to use when the status is `ACTIVE`. |
| `RoleArn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM role that provides access to the S3 bucket containing the FAQ file. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | If the `Status` field is `FAILED`, the `ErrorMessage` field contains the reason why the FAQ failed. |
| `FileFormat` | [FaqFileFormat](shapes-1.md#faqfileformat) |  | The file format used for the FAQ file. |
| `LanguageCode` | string | length 2..10; pattern `^[a-zA-Z-]*$` | The code for a language. This shows a supported language for the FAQ document. English is supported by default. For more information on supported languages, including their codes, see [Adding documents in languages other than English](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-languages.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeFeaturedResultsSet`

- Gets information about a set of featured results. Features results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeFeaturedResultsSet`
- CLI: `aws kendra describe-featured-results-set`
- boto3: `describe_featured_results_set` (client `kendra`)
- IAM actions: `kendra:DescribeFeaturedResultsSet`

Request (`DescribeFeaturedResultsSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used for featuring results. |
| `FeaturedResultsSetId` | string | yes | length 36..36; pattern `^[a-zA-Z-0-9]*$` | The identifier of the set of featured results that you want to get information on. |

Response (`DescribeFeaturedResultsSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeaturedResultsSetId` | string | length 36..36; pattern `^[a-zA-Z-0-9]*$` | The identifier of the set of featured results. |
| `FeaturedResultsSetName` | string | length 1..1000; pattern `^[a-zA-Z0-9][ a-zA-Z0-9_-]*$` | The name for the set of featured results. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The description for the set of featured results. |
| `Status` | [FeaturedResultsSetStatus](shapes-1.md#featuredresultssetstatus) |  | The current status of the set of featured results. When the value is `ACTIVE`, featured results are ready for use. You can still configure your settings before setting the status to `ACTIVE`. You can set the status to `ACTIVE` or `INACTIVE` using the [UpdateFeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateFeaturedResultsSet.html) API. The queries you specify for featured results must be unique per featured results set for each index, whether the status is `ACTIVE` or `INACTIVE`. |
| `QueryTexts` | list<string> | length 0..49 | The list of queries for featuring results. For more information on the list of queries, see [FeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_FeaturedResultsSet.html). |
| `FeaturedDocumentsWithMetadata` | list<[FeaturedDocumentWithMetadata](shapes-1.md#featureddocumentwithmetadata)> |  | The list of document IDs for the documents you want to feature with their metadata information. For more information on the list of featured documents, see [FeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_FeaturedResultsSet.html). |
| `FeaturedDocumentsMissing` | list<[FeaturedDocumentMissing](shapes-1.md#featureddocumentmissing)> |  | The list of document IDs that don't exist but you have specified as featured documents. Amazon Kendra cannot feature these documents if they don't exist in the index. You can check the status of a document and its ID or check for documents with status errors using the [BatchGetDocumentStatus](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchGetDocumentStatus.html) API. |
| `LastUpdatedTimestamp` | long |  | The timestamp when the set of featured results was last updated. |
| `CreationTimestamp` | long |  | The Unix timestamp when the set of the featured results was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeIndex`

- Gets information about an Amazon Kendra index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeIndex`
- CLI: `aws kendra describe-index`
- boto3: `describe_index` (client `kendra`)
- IAM actions: `kendra:DescribeIndex`

Request (`DescribeIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to get information on. |

Response (`DescribeIndexResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the index. |
| `Id` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index. |
| `Edition` | [IndexEdition](shapes-1.md#indexedition) |  | The Amazon Kendra edition used for the index. You decide the edition when you create the index. |
| `RoleArn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM role that gives Amazon Kendra permission to write to your Amazon CloudWatch logs. |
| `ServerSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) |  | The identifier of the KMS customer master key (CMK) that is used to encrypt your data. Amazon Kendra doesn't support asymmetric CMKs. |
| `Status` | [IndexStatus](shapes-1.md#indexstatus) |  | The current status of the index. When the value is `ACTIVE`, the index is ready for use. If the `Status` field value is `FAILED`, the `ErrorMessage` field contains a message that explains why. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The description for the index. |
| `CreatedAt` | timestamp |  | The Unix timestamp when the index was created. |
| `UpdatedAt` | timestamp |  | The Unix timestamp when the index was last updated. |
| `DocumentMetadataConfigurations` | list<[DocumentMetadataConfiguration](shapes-2.md#documentmetadataconfiguration)> | length 0..500 | Configuration information for document metadata or fields. Document metadata are fields or attributes associated with your documents. For example, the company department name associated with each document. |
| `IndexStatistics` | [IndexStatistics](shapes-2.md#indexstatistics) |  | Provides information about the number of FAQ questions and answers and the number of text documents indexed. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a message that explains why. |
| `CapacityUnits` | [CapacityUnitsConfiguration](shapes-1.md#capacityunitsconfiguration) |  | For Enterprise Edition indexes, you can choose to use additional capacity to meet the needs of your application. This contains the capacity units used for the index. A query or document storage capacity of zero indicates that the index is using the default capacity. For more information on the default capacity for an index and adjusting this, see [Adjusting capacity](https://docs.aws.amazon.com/kendra/latest/dg/adjusting-capacity.html). |
| `UserTokenConfigurations` | list<[UserTokenConfiguration](shapes-2.md#usertokenconfiguration)> | length 0..1 | The user token configuration for the Amazon Kendra index. |
| `UserContextPolicy` | [UserContextPolicy](shapes-2.md#usercontextpolicy) |  | The user context policy for the Amazon Kendra index. |
| `UserGroupResolutionConfiguration` | [UserGroupResolutionConfiguration](shapes-2.md#usergroupresolutionconfiguration) |  | Whether you have enabled IAM Identity Center identity source for your users and groups. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribePrincipalMapping`

- Describes the processing of `PUT` and `DELETE` actions for mapping users to their groups. This includes information on the status of actions currently processing or yet to be processed, when actions were last updated, when actions were received by Amazon Kendra, the latest action that should process and apply after other actions, and useful error messages if an action could not be processed.<br>`DescribePrincipalMapping` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribePrincipalMapping`
- CLI: `aws kendra describe-principal-mapping`
- boto3: `describe_principal_mapping` (client `kendra`)
- IAM actions: `kendra:DescribePrincipalMapping`

Request (`DescribePrincipalMappingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index required to check the processing of `PUT` and `DELETE` actions for mapping users to their groups. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source to check the processing of `PUT` and `DELETE` actions for mapping users to their groups. |
| `GroupId` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the group required to check the processing of `PUT` and `DELETE` actions for mapping users to their groups. |

Response (`DescribePrincipalMappingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IndexId` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | Shows the identifier of the index to see information on the processing of `PUT` and `DELETE` actions for mapping users to their groups. |
| `DataSourceId` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | Shows the identifier of the data source to see information on the processing of `PUT` and `DELETE` actions for mapping users to their groups. |
| `GroupId` | string | length 1..1024; pattern `^\P{C}*$` | Shows the identifier of the group to see information on the processing of `PUT` and `DELETE` actions for mapping users to their groups. |
| `GroupOrderingIdSummaries` | list<[GroupOrderingIdSummary](shapes-1.md#grouporderingidsummary)> | length 0..10 | Shows the following information on the processing of `PUT` and `DELETE` actions for mapping users to their groups:<br>- Status—the status can be either `PROCESSING`, `SUCCEEDED`, `DELETING`, `DELETED`, or `FAILED`.<br>- Last updated—the last date-time an action was updated.<br>- Received—the last date-time an action was received or submitted.<br>- Ordering ID—the latest action that should process and apply after other actions.<br>- Failure reason—the reason an action could not be processed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeQuerySuggestionsBlockList`

- Gets information about a block list used for query suggestions for an index.<br>This is used to check the current settings that are applied to a block list.<br>`DescribeQuerySuggestionsBlockList` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeQuerySuggestionsBlockList`
- CLI: `aws kendra describe-query-suggestions-block-list`
- boto3: `describe_query_suggestions_block_list` (client `kendra`)
- IAM actions: `kendra:DescribeQuerySuggestionsBlockList`

Request (`DescribeQuerySuggestionsBlockListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the block list. |
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the block list you want to get information on. |

Response (`DescribeQuerySuggestionsBlockListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IndexId` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the block list. |
| `Id` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the block list. |
| `Name` | string | length 1..100; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the block list. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The description for the block list. |
| `Status` | [QuerySuggestionsBlockListStatus](shapes-1.md#querysuggestionsblockliststatus) |  | The current status of the block list. When the value is `ACTIVE`, the block list is ready for use. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | The error message containing details if there are issues processing the block list. |
| `CreatedAt` | timestamp |  | The Unix timestamp when a block list for query suggestions was created. |
| `UpdatedAt` | timestamp |  | The Unix timestamp when a block list for query suggestions was last updated. |
| `SourceS3Path` | [S3Path](shapes-2.md#s3path) |  | Shows the current S3 path to your block list text file in your S3 bucket.<br>Each block word or phrase should be on a separate line in a text file.<br>For information on the current quota limits for block lists, see [Quotas for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html). |
| `ItemCount` | integer |  | The current number of valid, non-empty words or phrases in the block list text file. |
| `FileSizeBytes` | long |  | The current size of the block list text file in S3. |
| `RoleArn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The IAM (Identity and Access Management) role used by Amazon Kendra to access the block list text file in S3.<br>The role needs S3 read permissions to your file in S3 and needs to give STS (Security Token Service) assume role permissions to Amazon Kendra. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeQuerySuggestionsConfig`

- Gets information on the settings of query suggestions for an index.<br>This is used to check the current settings applied to query suggestions.<br>`DescribeQuerySuggestionsConfig` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeQuerySuggestionsConfig`
- CLI: `aws kendra describe-query-suggestions-config`
- boto3: `describe_query_suggestions_config` (client `kendra`)
- IAM actions: `kendra:DescribeQuerySuggestionsConfig`

Request (`DescribeQuerySuggestionsConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index with query suggestions that you want to get information on. |

Response (`DescribeQuerySuggestionsConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Mode` | [Mode](shapes-1.md#mode) |  | Whether query suggestions are currently in `ENABLED` mode or `LEARN_ONLY` mode.<br>By default, Amazon Kendra enables query suggestions.`LEARN_ONLY` turns off query suggestions for your users. You can change the mode using the [UpdateQuerySuggestionsConfig](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateQuerySuggestionsConfig.html) API. |
| `Status` | [QuerySuggestionsStatus](shapes-1.md#querysuggestionsstatus) |  | Whether the status of query suggestions settings is currently `ACTIVE` or `UPDATING`.<br>Active means the current settings apply and Updating means your changed settings are in the process of applying. |
| `QueryLogLookBackWindowInDays` | integer |  | How recent your queries are in your query log time window (in days). |
| `IncludeQueriesWithoutUserInformation` | boolean |  | `TRUE` to use all queries, otherwise use only queries that include user information to generate the query suggestions. |
| `MinimumNumberOfQueryingUsers` | integer | range 1..10000 | The minimum number of unique users who must search a query in order for the query to be eligible to suggest to your users. |
| `MinimumQueryCount` | integer | range 1..10000 | The minimum number of times a query must be searched in order for the query to be eligible to suggest to your users. |
| `LastSuggestionsBuildTime` | timestamp |  | The Unix timestamp when query suggestions for an index was last updated.<br>Amazon Kendra automatically updates suggestions every 24 hours, after you change a setting or after you apply a [block list](https://docs.aws.amazon.com/kendra/latest/dg/query-suggestions.html#query-suggestions-blocklist). |
| `LastClearTime` | timestamp |  | The Unix timestamp when query suggestions for an index was last cleared.<br>After you clear suggestions, Amazon Kendra learns new suggestions based on new queries added to the query log from the time you cleared suggestions. Amazon Kendra only considers re-occurences of a query from the time you cleared suggestions. |
| `TotalSuggestionsCount` | integer |  | The current total count of query suggestions for an index.<br>This count can change when you update your query suggestions settings, if you filter out certain queries from suggestions using a block list, and as the query log accumulates more queries for Amazon Kendra to learn from.<br>If the count is much lower than you expected, it could be because Amazon Kendra needs more queries in the query history to learn from or your current query suggestions settings are too strict. |
| `AttributeSuggestionsConfig` | [AttributeSuggestionsDescribeConfig](shapes-2.md#attributesuggestionsdescribeconfig) |  | Configuration information for the document fields/attributes that you want to base query suggestions on. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeThesaurus`

- Gets information about an Amazon Kendra thesaurus.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DescribeThesaurus`
- CLI: `aws kendra describe-thesaurus`
- boto3: `describe_thesaurus` (client `kendra`)
- IAM actions: `kendra:DescribeThesaurus`

Request (`DescribeThesaurusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the thesaurus you want to get information on. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the thesaurus. |

Response (`DescribeThesaurusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the thesaurus. |
| `IndexId` | string | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the thesaurus. |
| `Name` | string | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The thesaurus name. |
| `Description` | string | length 0..1000; pattern `^\P{C}*$` | The thesaurus description. |
| `Status` | [ThesaurusStatus](shapes-2.md#thesaurusstatus) |  | The current status of the thesaurus. When the value is `ACTIVE`, queries are able to use the thesaurus. If the `Status` field value is `FAILED`, the `ErrorMessage` field provides more information.<br>If the status is `ACTIVE_BUT_UPDATE_FAILED`, it means that Amazon Kendra could not ingest the new thesaurus file. The old thesaurus file is still active. |
| `ErrorMessage` | string | length 1..2048; pattern `^\P{C}*$` | When the `Status` field value is `FAILED`, the `ErrorMessage` field provides more information. |
| `CreatedAt` | timestamp |  | The Unix timestamp when the thesaurus was created. |
| `UpdatedAt` | timestamp |  | The Unix timestamp when the thesaurus was last updated. |
| `RoleArn` | string | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | An IAM role that gives Amazon Kendra permissions to access thesaurus file specified in `SourceS3Path`. |
| `SourceS3Path` | [S3Path](shapes-2.md#s3path) |  |  |
| `FileSizeBytes` | long |  | The size of the thesaurus file in bytes. |
| `TermCount` | long |  | The number of unique terms in the thesaurus file. For example, the synonyms `a,b,c` and `a=>d`, the term count would be 4. |
| `SynonymRuleCount` | long |  | The number of synonym rules in the thesaurus file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateEntitiesFromExperience`

- Prevents users or groups in your IAM Identity Center identity source from accessing your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DisassociateEntitiesFromExperience`
- CLI: `aws kendra disassociate-entities-from-experience`
- boto3: `disassociate_entities_from_experience` (client `kendra`)
- IAM actions: `kendra:DisassociateEntitiesFromExperience`

Request (`DisassociateEntitiesFromExperienceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `EntityList` | list<[EntityConfiguration](shapes-1.md#entityconfiguration)> | yes | length 1..40 | Lists users or groups in your IAM Identity Center identity source. |

Response (`DisassociateEntitiesFromExperienceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntityList` | list<[FailedEntity](shapes-1.md#failedentity)> | length 1..25 | Lists the users or groups in your IAM Identity Center identity source that failed to properly remove access to your Amazon Kendra experience. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociatePersonasFromEntities`

- Removes the specific permissions of users or groups in your IAM Identity Center identity source with access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.DisassociatePersonasFromEntities`
- CLI: `aws kendra disassociate-personas-from-entities`
- boto3: `disassociate_personas_from_entities` (client `kendra`)
- IAM actions: `kendra:DisassociatePersonasFromEntities`

Request (`DisassociatePersonasFromEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `EntityIds` | list<string> | yes | length 1..25 | The identifiers of users or groups in your IAM Identity Center identity source. For example, user IDs could be user emails. |

Response (`DisassociatePersonasFromEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEntityList` | list<[FailedEntity](shapes-1.md#failedentity)> | length 1..25 | Lists the users or groups in your IAM Identity Center identity source that failed to properly remove access to your Amazon Kendra experience. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetQuerySuggestions`

- Fetches the queries that are suggested to your users.<br>`GetQuerySuggestions` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.GetQuerySuggestions`
- CLI: `aws kendra get-query-suggestions`
- boto3: `get_query_suggestions` (client `kendra`)
- IAM actions: `kendra:GetQuerySuggestions`

Request (`GetQuerySuggestionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to get query suggestions from. |
| `QueryText` | string | yes | pattern `^\P{C}*$` | The text of a user's query to generate query suggestions.<br>A query is suggested if the query prefix matches what a user starts to type as their query.<br>Amazon Kendra does not show any suggestions if a user types fewer than two characters or more than 60 characters. A query must also have at least one search result and contain at least one word of more than four characters. |
| `MaxSuggestionsCount` | integer | no |  | The maximum number of query suggestions you want to show to your users. |
| `SuggestionTypes` | list<[SuggestionType](shapes-2.md#suggestiontype)> | no |  | The suggestions type to base query suggestions on. The suggestion types are query history or document fields/attributes. You can set one type or the other.<br>If you set query history as your suggestions type, Amazon Kendra suggests queries relevant to your users based on popular queries in the query history.<br>If you set document fields/attributes as your suggestions type, Amazon Kendra suggests queries relevant to your users based on the contents of document fields. |
| `AttributeSuggestionsConfig` | [AttributeSuggestionsGetConfig](shapes-2.md#attributesuggestionsgetconfig) | no |  | Configuration information for the document fields/attributes that you want to base query suggestions on. |

Response (`GetQuerySuggestionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QuerySuggestionsId` | string | length 1..36 | The identifier for a list of query suggestions for an index. |
| `Suggestions` | list<[Suggestion](shapes-2.md#suggestion)> |  | A list of query suggestions for an index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSnapshots`

- Retrieves search metrics data. The data provides a snapshot of how your users interact with your search application and how effective the application is.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.GetSnapshots`
- CLI: `aws kendra get-snapshots`
- boto3: `get_snapshots` (client `kendra`)
- IAM actions: `kendra:GetSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index to get search metrics data. |
| `Interval` | [Interval](shapes-1.md#interval) | yes |  | The time interval or time window to get search metrics data. The time interval uses the time zone of your index. You can view data in the following time windows:<br>- `THIS_WEEK`: The current week, starting on the Sunday and ending on the day before the current date.<br>- `ONE_WEEK_AGO`: The previous week, starting on the Sunday and ending on the following Saturday.<br>- `TWO_WEEKS_AGO`: The week before the previous week, starting on the Sunday and ending on the following Saturday.<br>- `THIS_MONTH`: The current month, starting on the first day of the month and ending on the day before the current date.<br>- `ONE_MONTH_AGO`: The previous month, starting on the first day of the month and ending on the last day of the month.<br>- `TWO_MONTHS_AGO`: The month before the previous month, starting on the first day of the month and ending on last day of the month. |
| `MetricType` | [MetricType](shapes-1.md#metrictype) | yes |  | The metric you want to retrieve. You can specify only one metric per call.<br>For more information about the metrics you can view, see [Gaining insights with search analytics](https://docs.aws.amazon.com/kendra/latest/dg/search-analytics.html). |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of search metrics data. |
| `MaxResults` | integer | no |  | The maximum number of returned data for the metric. |

Response (`GetSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapShotTimeFilter` | [TimeRange](shapes-2.md#timerange) |  | The Unix timestamp for the beginning and end of the time window for the search metrics data. |
| `SnapshotsDataHeader` | list<string> |  | The column headers for the search metrics data. |
| `SnapshotsData` | list<list<string>> |  | The search metrics data. The data returned depends on the metric type you requested. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve the next set of search metrics data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `ListAccessControlConfigurations`

- Lists one or more access control configurations for an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListAccessControlConfigurations`
- CLI: `aws kendra list-access-control-configurations`
- boto3: `list_access_control_configurations` (client `kendra`)
- IAM actions: `kendra:ListAccessControlConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAccessControlConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the access control configuration. |
| `NextToken` | string | no | length 1..2048 | If the previous response was incomplete (because there's more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of access control configurations. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of access control configurations to return. |

Response (`ListAccessControlConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..2048 | If the response is truncated, Amazon Kendra returns this token, which you can use in the subsequent request to retrieve the next set of access control configurations. |
| `AccessControlConfigurations` | list<[AccessControlConfigurationSummary](shapes-1.md#accesscontrolconfigurationsummary)> |  | The details of your access control configurations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDataSourceSyncJobs`

- Gets statistics about synchronizing a data source connector.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListDataSourceSyncJobs`
- CLI: `aws kendra list-data-source-sync-jobs`
- boto3: `list_data_source_sync_jobs` (client `kendra`)
- IAM actions: `kendra:ListDataSourceSyncJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDataSourceSyncJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with the data source connector. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of jobs. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of synchronization jobs to return in the response. If there are fewer results in the list, this response contains only the actual results. |
| `StartTimeFilter` | [TimeRange](shapes-2.md#timerange) | no |  | When specified, the synchronization jobs returned in the list are limited to jobs between the specified dates. |
| `StatusFilter` | [DataSourceSyncJobStatus](shapes-1.md#datasourcesyncjobstatus) | no |  | Only returns synchronization jobs with the `Status` field equal to the specified status. |

Response (`ListDataSourceSyncJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `History` | list<[DataSourceSyncJob](shapes-1.md#datasourcesyncjob)> |  | A history of synchronization jobs for the data source connector. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of jobs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDataSources`

- Lists the data source connectors that you have created.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListDataSources`
- CLI: `aws kendra list-data-sources`
- boto3: `list_data_sources` (client `kendra`)
- IAM actions: `kendra:ListDataSources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDataSourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with one or more data source connectors. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of data source connectors. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of data source connectors to return. |

Response (`ListDataSourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryItems` | list<[DataSourceSummary](shapes-1.md#datasourcesummary)> |  | An array of summary information for one or more data source connector. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of data source connectors. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListEntityPersonas`

- Lists specific permissions of users and groups with access to your Amazon Kendra experience.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListEntityPersonas`
- CLI: `aws kendra list-entity-personas`
- boto3: `list_entity_personas` (client `kendra`)
- IAM actions: `kendra:ListEntityPersonas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListEntityPersonasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of users or groups. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of returned users or groups. |

Response (`ListEntityPersonasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryItems` | list<[PersonasSummary](shapes-1.md#personassummary)> |  | An array of summary information for one or more users or groups. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve the next set of users or groups. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListExperienceEntities`

- Lists users or groups in your IAM Identity Center identity source that are granted access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListExperienceEntities`
- CLI: `aws kendra list-experience-entities`
- boto3: `list_experience_entities` (client `kendra`)
- IAM actions: `kendra:ListExperienceEntities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`ListExperienceEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of users or groups. |

Response (`ListExperienceEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryItems` | list<[ExperienceEntitiesSummary](shapes-1.md#experienceentitiessummary)> |  | An array of summary information for one or more users or groups. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve the next set of users or groups. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListExperiences`

- Lists one or more Amazon Kendra experiences. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListExperiences`
- CLI: `aws kendra list-experiences`
- boto3: `list_experiences` (client `kendra`)
- IAM actions: `kendra:ListExperiences`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListExperiencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Kendra experiences. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of returned Amazon Kendra experiences. |

Response (`ListExperiencesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryItems` | list<[ExperiencesSummary](shapes-1.md#experiencessummary)> |  | An array of summary information for one or more Amazon Kendra experiences. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve the next set of Amazon Kendra experiences. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFaqs`

- Gets a list of FAQs associated with an index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListFaqs`
- CLI: `aws kendra list-faqs`
- boto3: `list_faqs` (client `kendra`)
- IAM actions: `kendra:ListFaqs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListFaqsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The index for the FAQs. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of FAQs. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of FAQs to return in the response. If there are fewer results in the list, this response contains only the actual results. |

Response (`ListFaqsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of FAQs. |
| `FaqSummaryItems` | list<[FaqSummary](shapes-1.md#faqsummary)> |  | Summary information about the FAQs for a specified index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFeaturedResultsSets`

- Lists all your sets of featured results for a given index. Features results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListFeaturedResultsSets`
- CLI: `aws kendra list-featured-results-sets`
- boto3: `list_featured_results_sets` (client `kendra`)
- IAM actions: `kendra:ListFeaturedResultsSets`

Request (`ListFeaturedResultsSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used for featuring results. |
| `NextToken` | string | no | length 1..800 | If the response is truncated, Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of featured results sets. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of featured results sets to return. |

Response (`ListFeaturedResultsSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeaturedResultsSetSummaryItems` | list<[FeaturedResultsSetSummary](shapes-1.md#featuredresultssetsummary)> |  | An array of summary information for one or more featured results sets. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns a pagination token in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListGroupsOlderThanOrderingId`

- Provides a list of groups that are mapped to users before a given ordering or timestamp identifier.<br>`ListGroupsOlderThanOrderingId` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListGroupsOlderThanOrderingId`
- CLI: `aws kendra list-groups-older-than-ordering-id`
- boto3: `list_groups_older_than_ordering_id` (client `kendra`)
- IAM actions: `kendra:ListGroupsOlderThanOrderingId`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListGroupsOlderThanOrderingIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for getting a list of groups mapped to users before a given ordering or timestamp identifier. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source for getting a list of groups mapped to users before a given ordering timestamp identifier. |
| `OrderingId` | long | yes | range 0..32535158400000 | The timestamp identifier used for the latest `PUT` or `DELETE` action for mapping users to their groups. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of groups that are mapped to users before a given ordering or timestamp identifier. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of returned groups that are mapped to users before a given ordering or timestamp identifier. |

Response (`ListGroupsOlderThanOrderingIdResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupsSummaries` | list<[GroupSummary](shapes-1.md#groupsummary)> |  | Summary information for list of groups that are mapped to users before a given ordering or timestamp identifier. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of groups that are mapped to users before a given ordering or timestamp identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIndices`

- Lists the Amazon Kendra indexes that you created.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListIndices`
- CLI: `aws kendra list-indices`
- boto3: `list_indices` (client `kendra`)
- IAM actions: `kendra:ListIndices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListIndicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of indexes. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of indices to return. |

Response (`ListIndicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IndexConfigurationSummaryItems` | list<[IndexConfigurationSummary](shapes-1.md#indexconfigurationsummary)> |  | An array of summary information on the configuration of one or more indexes. |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of indexes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListQuerySuggestionsBlockLists`

- Lists the block lists used for query suggestions for an index.<br>For information on the current quota limits for block lists, see [Quotas for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html).<br>`ListQuerySuggestionsBlockLists` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListQuerySuggestionsBlockLists`
- CLI: `aws kendra list-query-suggestions-block-lists`
- boto3: `list_query_suggestions_block_lists` (client `kendra`)
- IAM actions: `kendra:ListQuerySuggestionsBlockLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListQuerySuggestionsBlockListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for a list of all block lists that exist for that index.<br>For information on the current quota limits for block lists, see [Quotas for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html). |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of block lists (`BlockListSummaryItems`). |
| `MaxResults` | integer | no | range 1..100 | The maximum number of block lists to return. |

Response (`ListQuerySuggestionsBlockListsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlockListSummaryItems` | list<[QuerySuggestionsBlockListSummary](shapes-1.md#querysuggestionsblocklistsummary)> |  | Summary items for a block list.<br>This includes summary items on the block list ID, block list name, when the block list was created, when the block list was last updated, and the count of block words/phrases in the block list.<br>For information on the current quota limits for block lists, see [Quotas for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html). |
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of block lists. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Gets a list of tags associated with a resource. Indexes, FAQs, data sources, and other resources can have tags associated with them.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListTagsForResource`
- CLI: `aws kendra list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `kendra`)
- IAM actions: `kendra:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the index, FAQ, data source, or other resource to get a list of tags for. For example, the ARN of an index is constructed as follows: arn:aws:kendra:your-region:your-account-id:index/index-id For information on how to construct an ARN for all types of Amazon Kendra resources, see [Resource types](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonkendra.html#amazonkendra-resources-for-iam-policies). |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 0..200 | A list of tags associated with the index, FAQ, data source, or other resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceUnavailableException`](shapes-2.md#resourceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListThesauri`

- Lists the thesauri for an index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.ListThesauri`
- CLI: `aws kendra list-thesauri`
- boto3: `list_thesauri` (client `kendra`)
- IAM actions: `kendra:ListThesauri`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListThesauriRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index with one or more thesauri. |
| `NextToken` | string | no | length 1..800 | If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of thesauri (`ThesaurusSummaryItems`). |
| `MaxResults` | integer | no | range 1..100 | The maximum number of thesauri to return. |

Response (`ListThesauriResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..800 | If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of thesauri. |
| `ThesaurusSummaryItems` | list<[ThesaurusSummary](shapes-2.md#thesaurussummary)> |  | An array of summary information for a thesaurus or multiple thesauri. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutPrincipalMapping`

- Maps users to their groups so that you only need to provide the user ID when you issue the query.<br>You can also map sub groups to groups. For example, the group "Company Intellectual Property Teams" includes sub groups "Research" and "Engineering". These sub groups include their own list of users or people who work in these teams. Only users who work in research and engineering, and therefore belong in the intellectual property group, can see top-secret company documents in their search results.<br>This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. For more information, see [Filtering on user context](https://docs.aws.amazon.com/kendra/latest/dg/user-context-filter.html).<br>If more than five `PUT` actions for a group are currently processing, a validation exception is thrown.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.PutPrincipalMapping`
- CLI: `aws kendra put-principal-mapping`
- boto3: `put_principal_mapping` (client `kendra`)
- IAM actions: `kendra:PutPrincipalMapping`, `iam:PassRole`

Request (`PutPrincipalMappingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to map users to their groups. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source you want to map users to their groups.<br>This is useful if a group is tied to multiple data sources, but you only want the group to access documents of a certain data source. For example, the groups "Research", "Engineering", and "Sales and Marketing" are all tied to the company's documents stored in the data sources Confluence and Salesforce. However, "Sales and Marketing" team only needs access to customer-related documents stored in Salesforce. |
| `GroupId` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the group you want to map its users to. |
| `GroupMembers` | [GroupMembers](shapes-2.md#groupmembers) | yes |  | The list that contains your users that belong the same group. This can include sub groups that belong to a group.<br>For example, the group "Company A" includes the user "CEO" and the sub groups "Research", "Engineering", and "Sales and Marketing".<br>If you have more than 1000 users and/or sub groups for a single group, you need to provide the path to the S3 file that lists your users and sub groups for a group. Your sub groups can contain more than 1000 users, but the list of sub groups that belong to a group (and/or users) must be no more than 1000. |
| `OrderingId` | long | no | range 0..32535158400000 | The timestamp identifier you specify to ensure Amazon Kendra doesn't override the latest `PUT` action with previous actions. The highest number ID, which is the ordering ID, is the latest action you want to process and apply on top of other actions with lower number IDs. This prevents previous actions with lower number IDs from possibly overriding the latest action.<br>The ordering ID can be the Unix time of the last update you made to a group members list. You would then provide this list when calling `PutPrincipalMapping`. This ensures your `PUT` action for that updated group with the latest members list doesn't get overwritten by earlier `PUT` actions for the same group which are yet to be processed.<br>The default ordering ID is the current Unix time in milliseconds that the action was received by Amazon Kendra. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role that has access to the S3 file that contains your list of users that belong to a group.<br>For more information, see [IAM roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html#iam-roles-ds). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `Query`

- Searches an index given an input query.<br>Note:<br>If you are working with large language models (LLMs) or implementing retrieval augmented generation (RAG) systems, you can use Amazon Kendra's [Retrieve](https://docs.aws.amazon.com/kendra/latest/APIReference/API_Retrieve.html) API, which can return longer semantically relevant passages. We recommend using the `Retrieve` API instead of filing a service limit increase to increase the `Query` API document excerpt length.<br>You can configure boosting or relevance tuning at the query level to override boosting at the index level, filter based on document fields/attributes and faceted search, and filter based on the user or their group access to documents. You can also include certain fields in the response that might provide useful additional information.<br>A query response contains three types of results.<br>- Relevant suggested answers. The answers can be either a text excerpt or table excerpt. The answer can be highlighted in the excerpt.<br>- Matching FAQs or questions-answer from your FAQ file.<br>- Relevant documents. This result type includes an excerpt of the document with the document title. The searched terms can be highlighted in the excerpt.<br>You can specify that the query return only one type of result using the `QueryResultTypeFilter` parameter. Each query returns the 100 most relevant results. If you filter result type to only question-answers, a maximum of four results are returned. If you filter result type to only answers, a maximum of three results are returned.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use `ATTRIBUTE_FILTER` to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use `USER_TOKEN` to configure user context policy, Amazon Kendra returns a `ValidationException` error.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.Query`
- CLI: `aws kendra query`
- boto3: `query` (client `kendra`)
- IAM actions: `kendra:Query`

Request (`QueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the search. |
| `QueryText` | string | no |  | The input query text for the search. Amazon Kendra truncates queries at 30 token words, which excludes punctuation and stop words. Truncation still applies if you use Boolean or more advanced, complex queries. For example, `Timeoff AND October AND Category:HR` is counted as 3 tokens: `timeoff`, `october`, `hr`. For more information, see [Searching with advanced query syntax](https://docs.aws.amazon.com/kendra/latest/dg/searching-example.html#searching-index-query-syntax) in the Amazon Kendra Developer Guide. |
| `AttributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | Filters search results by document fields/attributes. You can only provide one attribute filter; however, the `AndAllFilters`, `NotFilter`, and `OrAllFilters` parameters contain a list of other filters.<br>The `AttributeFilter` parameter means you can create a set of filtering rules that a document must satisfy to be included in the query results.<br>Note:<br>For Amazon Kendra Gen AI Enterprise Edition indices use `AttributeFilter` to enable document filtering for end users using `_email_id` or include public documents (`_email_id=null`). |
| `Facets` | list<[Facet](shapes-1.md#facet)> | no |  | An array of documents fields/attributes for faceted search. Amazon Kendra returns a count for each field key specified. This helps your users narrow their search. |
| `RequestedDocumentAttributes` | list<string> | no | length 1..100 | An array of document fields/attributes to include in the response. You can limit the response to include certain document fields. By default, all document attributes are included in the response. |
| `QueryResultTypeFilter` | [QueryResultType](shapes-1.md#queryresulttype) | no |  | Sets the type of query result or response. Only results for the specified type are returned. |
| `DocumentRelevanceOverrideConfigurations` | list<[DocumentRelevanceConfiguration](shapes-2.md#documentrelevanceconfiguration)> | no | length 0..500 | Overrides relevance tuning configurations of fields/attributes set at the index level.<br>If you use this API to override the relevance tuning configured at the index level, but there is no relevance tuning configured at the index level, then Amazon Kendra does not apply any relevance tuning.<br>If there is relevance tuning configured for fields at the index level, and you use this API to override only some of these fields, then for the fields you did not override, the importance is set to 1. |
| `PageNumber` | integer | no |  | Query results are returned in pages the size of the `PageSize` parameter. By default, Amazon Kendra returns the first page of results. Use this parameter to get result pages after the first one. |
| `PageSize` | integer | no |  | Sets the number of results that are returned in each page of results. The default page size is 10. The maximum number of results returned is 100. If you ask for more than 100 results, only 100 are returned. |
| `SortingConfiguration` | [SortingConfiguration](shapes-2.md#sortingconfiguration) | no |  | Provides information that determines how the results of the query are sorted. You can set the field that Amazon Kendra should sort the results on, and specify whether the results should be sorted in ascending or descending order. In the case of ties in sorting the results, the results are sorted by relevance.<br>If you don't provide sorting configuration, the results are sorted by the relevance that Amazon Kendra determines for the result. |
| `SortingConfigurations` | list<[SortingConfiguration](shapes-2.md#sortingconfiguration)> | no | length 1.. | Provides configuration information to determine how the results of a query are sorted.<br>You can set upto 3 fields that Amazon Kendra should sort the results on, and specify whether the results should be sorted in ascending or descending order. The sort field quota can be increased.<br>If you don't provide a sorting configuration, the results are sorted by the relevance that Amazon Kendra determines for the result. In the case of ties in sorting the results, the results are sorted by relevance. |
| `UserContext` | [UserContext](shapes-2.md#usercontext) | no |  | The user context token or user and group information. |
| `VisitorId` | string | no | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | Provides an identifier for a specific user. The `VisitorId` should be a unique identifier, such as a GUID. Don't use personally identifiable information, such as the user's email address, as the `VisitorId`. |
| `SpellCorrectionConfiguration` | [SpellCorrectionConfiguration](shapes-2.md#spellcorrectionconfiguration) | no |  | Enables suggested spell corrections for queries. |
| `CollapseConfiguration` | [CollapseConfiguration](shapes-2.md#collapseconfiguration) | no |  | Provides configuration to determine how to group results by document attribute value, and how to display them (collapsed or expanded) under a designated primary document for each group. |

Response (`QueryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryId` | string | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier for the search. You also use `QueryId` to identify the search when using the [SubmitFeedback](https://docs.aws.amazon.com/kendra/latest/APIReference/API_SubmitFeedback.html) API. |
| `ResultItems` | list<[QueryResultItem](shapes-2.md#queryresultitem)> |  | The results of the search. |
| `FacetResults` | list<[FacetResult](shapes-1.md#facetresult)> |  | Contains the facet results. A `FacetResult` contains the counts for each field/attribute key that was specified in the `Facets` input parameter. |
| `TotalNumberOfResults` | integer |  | The total number of items found by the search. However, you can only retrieve up to 100 items. For example, if the search found 192 items, you can only retrieve the first 100 of the items. |
| `Warnings` | list<[Warning](shapes-2.md#warning)> | length 1..1 | A list of warning codes and their messages on problems with your query.<br>Amazon Kendra currently only supports one type of warning, which is a warning on invalid syntax used in the query. For examples of invalid query syntax, see [Searching with advanced query syntax](https://docs.aws.amazon.com/kendra/latest/dg/searching-example.html#searching-index-query-syntax). |
| `SpellCorrectedQueries` | list<[SpellCorrectedQuery](shapes-2.md#spellcorrectedquery)> |  | A list of information related to suggested spell corrections for a query. |
| `FeaturedResultsItems` | list<[FeaturedResultsItem](shapes-2.md#featuredresultsitem)> |  | The list of featured result items. Featured results are displayed at the top of the search results page, placed above all other results for certain queries. If there's an exact match of a query, then certain documents are featured in the search results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `Retrieve`

- Retrieves relevant passages or text excerpts given an input query.<br>This API is similar to the [Query](https://docs.aws.amazon.com/kendra/latest/APIReference/API_Query.html) API. However, by default, the `Query` API only returns excerpt passages of up to 100 token words. With the `Retrieve` API, you can retrieve longer passages of up to 200 token words and up to 100 semantically relevant passages. This doesn't include question-answer or FAQ type responses from your index. The passages are text excerpts that can be semantically extracted from multiple documents and multiple parts of the same document. If in extreme cases your documents produce zero passages using the `Retrieve` API, you can alternatively use the `Query` API and its types of responses.<br>You can also do the following:<br>- Override boosting at the index level<br>- Filter based on document fields or attributes<br>- Filter based on the user or their group access to documents<br>- View the confidence score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates how confident Amazon Kendra is that the response is relevant to the query.<br>Note:<br>Confidence score buckets are currently available only for English.<br>You can also include certain fields in the response that might provide useful additional information.<br>The `Retrieve` API shares the number of [query capacity units](https://docs.aws.amazon.com/kendra/latest/APIReference/API_CapacityUnitsConfiguration.html) that you set for your index. For more information on what's included in a single capacity unit and the default base capacity for an index, see [Adjusting capacity](https://docs.aws.amazon.com/kendra/latest/dg/adjusting-capacity.html).<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use `ATTRIBUTE_FILTER` to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use `USER_TOKEN` to configure user context policy, Amazon Kendra returns a `ValidationException` error.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.Retrieve`
- CLI: `aws kendra retrieve`
- boto3: `retrieve` (client `kendra`)
- IAM actions: `kendra:Retrieve`

Request (`RetrieveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index to retrieve relevant passages for the search. |
| `QueryText` | string | yes |  | The input query text to retrieve relevant passages for the search. Amazon Kendra truncates queries at 30 token words, which excludes punctuation and stop words. Truncation still applies if you use Boolean or more advanced, complex queries. For example, `Timeoff AND October AND Category:HR` is counted as 3 tokens: `timeoff`, `october`, `hr`. For more information, see [Searching with advanced query syntax](https://docs.aws.amazon.com/kendra/latest/dg/searching-example.html#searching-index-query-syntax) in the Amazon Kendra Developer Guide. |
| `AttributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | Filters search results by document fields/attributes. You can only provide one attribute filter; however, the `AndAllFilters`, `NotFilter`, and `OrAllFilters` parameters contain a list of other filters.<br>The `AttributeFilter` parameter means you can create a set of filtering rules that a document must satisfy to be included in the query results.<br>Note:<br>For Amazon Kendra Gen AI Enterprise Edition indices use `AttributeFilter` to enable document filtering for end users using `_email_id` or include public documents (`_email_id=null`). |
| `RequestedDocumentAttributes` | list<string> | no | length 1..100 | A list of document fields/attributes to include in the response. You can limit the response to include certain document fields. By default, all document fields are included in the response. |
| `DocumentRelevanceOverrideConfigurations` | list<[DocumentRelevanceConfiguration](shapes-2.md#documentrelevanceconfiguration)> | no | length 0..500 | Overrides relevance tuning configurations of fields/attributes set at the index level.<br>If you use this API to override the relevance tuning configured at the index level, but there is no relevance tuning configured at the index level, then Amazon Kendra does not apply any relevance tuning.<br>If there is relevance tuning configured for fields at the index level, and you use this API to override only some of these fields, then for the fields you did not override, the importance is set to 1. |
| `PageNumber` | integer | no |  | Retrieved relevant passages are returned in pages the size of the `PageSize` parameter. By default, Amazon Kendra returns the first page of results. Use this parameter to get result pages after the first one. |
| `PageSize` | integer | no |  | Sets the number of retrieved relevant passages that are returned in each page of results. The default page size is 10. The maximum number of results returned is 100. If you ask for more than 100 results, only 100 are returned. |
| `UserContext` | [UserContext](shapes-2.md#usercontext) | no |  | The user context token or user and group information. |

Response (`RetrieveResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryId` | string | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of query used for the search. You also use `QueryId` to identify the search when using the [Submitfeedback](https://docs.aws.amazon.com/kendra/latest/APIReference/API_SubmitFeedback.html) API. |
| `ResultItems` | list<[RetrieveResultItem](shapes-2.md#retrieveresultitem)> |  | The results of the retrieved relevant passages for the search. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartDataSourceSyncJob`

- Starts a synchronization job for a data source connector. If a synchronization job is already in progress, Amazon Kendra returns a `ResourceInUseException` exception.<br>Re-syncing your data source with your index after modifying, adding, or deleting documents from your data source respository could take up to an hour or more, depending on the number of documents to sync.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.StartDataSourceSyncJob`
- CLI: `aws kendra start-data-source-sync-job`
- boto3: `start_data_source_sync_job` (client `kendra`)
- IAM actions: `kendra:StartDataSourceSyncJob`

Request (`StartDataSourceSyncJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector to synchronize. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with the data source connector. |

Response (`StartDataSourceSyncJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExecutionId` | string | length 1..2048 | Identifies a particular synchronization job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopDataSourceSyncJob`

- Stops a synchronization job that is currently running. You can't stop a scheduled synchronization job.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.StopDataSourceSyncJob`
- CLI: `aws kendra stop-data-source-sync-job`
- boto3: `stop_data_source_sync_job` (client `kendra`)
- IAM actions: `kendra:StopDataSourceSyncJob`

Request (`StopDataSourceSyncJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector for which to stop the synchronization jobs. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with the data source connector. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kendra/2019-02-03/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kendra/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
