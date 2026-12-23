---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json
---

# Amazon OpenSearch Service operations (opensearch) (part 2/2)

## Signature / Usage

Operations of `opensearch` (sdkId `OpenSearch`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelIngestionJob`, built from the `smithy.api#http` trait; no values or body.

```http
POST /2021-01-01/opensearch/domain/{DomainName}/ingestionJob/{IngestionJobId}/cancel HTTP/1.1
```

## Options / Props

### `CancelIngestionJob`

- Cancels an in-progress ingestion job. Documents that were already indexed before the cancellation remain in the index.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/ingestionJob/{IngestionJobId}/cancel` (success 200)
- CLI: `aws opensearch cancel-ingestion-job`
- boto3: `cancel_ingestion_job` (client `opensearch`)
- IAM actions: `es:CancelIngestionJob`

Request (`CancelIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion job belongs to. |
| `IngestionJobId` | string | uri | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job to cancel. |

Response (`CancelIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionJobId` | string | body | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the cancelled ingestion job. |
| `DomainName` | string | body | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion job belongs to. |
| `IngestionJobName` | string | body | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the cancelled ingestion job. |
| `Status` | [IngestionJobStatus](shapes-3.md#ingestionjobstatus) | body |  | The current status of the ingestion job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIngestionJob`

- Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an index in an OpenSearch Service domain. An ingestion job scans the source bucket, indexes the documents it finds, and then completes. To continuously ingest new data as it arrives, use `CreateIngestionStream` instead.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/ingestionJob` (success 200)
- CLI: `aws opensearch create-ingestion-job`
- boto3: `create_ingestion_job` (client `opensearch`)
- IAM actions: `es:AddTags`, `es:CreateIngestionJob`

Request (`CreateIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to ingest data into. |
| `IngestionJobName` | string | body | yes | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion job. The name must be unique within the domain. |
| `IndexName` | string | body | yes | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index to ingest documents into. |
| `FailureIndexName` | string | body | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index where documents that fail to be ingested are recorded. |
| `Source` | [IngestionJobSource](shapes-3.md#ingestionjobsource) | body | yes |  | The Amazon S3 source to ingest data from. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | body | no |  | A list of tags to add to the ingestion job upon creation. You can specify up to 50 tags. |

Response (`CreateIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionJobDetail` | [IngestionJobDetail](shapes-3.md#ingestionjobdetail) | body |  | Details about the created ingestion job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIngestionStream`

- Creates an ingestion stream that continuously ingests data from Amazon S3 buckets into an index in an OpenSearch Service domain. An ingestion stream processes Amazon S3 event notifications delivered to an Amazon SQS queue and ingests new objects as they arrive. The stream continues to ingest data until you delete it. To perform a one-time bulk ingestion instead, use `CreateIngestionJob`.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/ingestionStream` (success 200)
- CLI: `aws opensearch create-ingestion-stream`
- boto3: `create_ingestion_stream` (client `opensearch`)
- IAM actions: `es:AddTags`, `es:CreateIngestionStream`, `iam:PassRole`

Request (`CreateIngestionStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to ingest data into. |
| `IngestionStreamName` | string | body | yes | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion stream. The name must be unique within the domain. |
| `IndexName` | string | body | yes | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index to ingest documents into. |
| `FailureIndexName` | string | body | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index where documents that fail to be ingested are recorded. |
| `Source` | [IngestionStreamSource](shapes-3.md#ingestionstreamsource) | body | yes |  | The Amazon S3 source to ingest data from, including the Amazon SQS queue that receives Amazon S3 event notifications. |
| `RoleArn` | string | body | yes | length 20..2048; pattern `^arn:aws[a-z-]*:iam::\d{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that OpenSearch Service assumes to read data from the source. You must use a role that is in the same account as the domain. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | body | no |  | A list of tags to add to the ingestion stream upon creation. You can specify up to 50 tags. |

Response (`CreateIngestionStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionStreamDetail` | [IngestionStreamDetail](shapes-3.md#ingestionstreamdetail) | body |  | Details about the created ingestion stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteIngestionStream`

- Deletes an ingestion stream. Documents that were already indexed by the stream remain in the index.
- HTTP: `DELETE /2021-01-01/opensearch/domain/{DomainName}/ingestionStream/{IngestionStreamId}` (success 200)
- CLI: `aws opensearch delete-ingestion-stream`
- boto3: `delete_ingestion_stream` (client `opensearch`)
- IAM actions: `es:DeleteIngestionStream`
- Idempotent

Request (`DeleteIngestionStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion stream belongs to. |
| `IngestionStreamId` | string | uri | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream to delete. |

Response (`DeleteIngestionStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionStreamId` | string | body | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the deleted ingestion stream. |
| `DomainName` | string | body | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion stream belonged to. |
| `IngestionStreamName` | string | body | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the deleted ingestion stream. |
| `Status` | [IngestionStreamStatus](shapes-3.md#ingestionstreamstatus) | body |  | The current status of the ingestion stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIngestionJob`

- Returns information about an ingestion job, including its configuration, status, and processing state.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/ingestionJob/{IngestionJobId}` (success 200)
- CLI: `aws opensearch get-ingestion-job`
- boto3: `get_ingestion_job` (client `opensearch`)
- IAM actions: `es:GetIngestionJob`
- Read-only

Request (`GetIngestionJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion job belongs to. |
| `IngestionJobId` | string | uri | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job to retrieve. |

Response (`GetIngestionJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionJobDetail` | [IngestionJobDetail](shapes-3.md#ingestionjobdetail) | body |  | Details about the requested ingestion job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIngestionStream`

- Returns information about an ingestion stream, including its configuration, status, and processing state.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/ingestionStream/{IngestionStreamId}` (success 200)
- CLI: `aws opensearch get-ingestion-stream`
- boto3: `get_ingestion_stream` (client `opensearch`)
- IAM actions: `es:GetIngestionStream`
- Read-only

Request (`GetIngestionStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion stream belongs to. |
| `IngestionStreamId` | string | uri | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream to retrieve. |

Response (`GetIngestionStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionStreamDetail` | [IngestionStreamDetail](shapes-3.md#ingestionstreamdetail) | body |  | Details about the requested ingestion stream. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetMigration`

- Retrieves the current status and progress of a migration job, including the number of exported and imported objects and error details if the migration failed.
- HTTP: `GET /2021-01-01/opensearch/app-migrations/{migrationId}` (success 200)
- CLI: `aws opensearch get-migration`
- boto3: `get_migration` (client `opensearch`)
- IAM actions: `es:GetMigration`

Request (`GetMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `migrationId` | string | uri | yes |  | The unique identifier of the migration job to retrieve. |

Response (`GetMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | body |  | The unique identifier of the migration job. |
| `status` | string | body |  | The current status of the migration job. Valid values are `PENDING`, `IN_PROGRESS`, `SUCCEEDED`, and `FAILED`. |
| `applicationId` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application associated with the migration. |
| `source` | [MigrationSource](shapes-1.md#migrationsource) | body |  | The source configuration for the migration, including the data source ARN. |
| `exportedCount` | integer | body | model default `0` | The number of saved objects exported from the source data source. |
| `importedCount` | integer | body | model default `0` | The number of saved objects successfully imported into the target workspace. |
| `error` | [MigrationError](shapes-1.md#migrationerror) | body |  | Error details if the migration failed or completed with errors. |
| `createdAt` | timestamp | body |  | The date and time when the migration job was created. |
| `updatedAt` | timestamp | body |  | The date and time when the migration job was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetPackageVersionHistory`

- Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message, and plugin properties (if the package is a zip plugin package). For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `GET /2021-01-01/packages/{PackageID}/history` (success 200)
- CLI: `aws opensearch get-package-version-history`
- boto3: `get_package_version_history` (client `opensearch`)
- IAM actions: `es:GetPackageVersionHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetPackageVersionHistoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | The unique identifier of the package. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `GetPackageVersionHistory` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `GetPackageVersionHistory` operations, which returns results in the next page. |

Response (`GetPackageVersionHistoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | body | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | The unique identifier of the package. |
| `PackageVersionHistoryList` | list<[PackageVersionHistory](shapes-2.md#packageversionhistory)> | body |  | A list of package versions, along with their creation time and commit message. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetUpgradeHistory`

- Retrieves the complete history of the last 10 upgrades performed on an Amazon OpenSearch Service domain.
- HTTP: `GET /2021-01-01/opensearch/upgradeDomain/{DomainName}/history` (success 200)
- CLI: `aws opensearch get-upgrade-history`
- boto3: `get_upgrade_history` (client `opensearch`)
- IAM actions: `es:GetUpgradeHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetUpgradeHistoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of an existing domain. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `GetUpgradeHistory` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `GetUpgradeHistory` operations, which returns results in the next page. |

Response (`GetUpgradeHistoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradeHistories` | list<[UpgradeHistory](shapes-3.md#upgradehistory)> | body |  | A list of objects corresponding to each upgrade or upgrade eligibility check performed on a domain. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetUpgradeStatus`

- Returns the most recent status of the last upgrade or upgrade eligibility check performed on an Amazon OpenSearch Service domain.
- HTTP: `GET /2021-01-01/opensearch/upgradeDomain/{DomainName}/status` (success 200)
- CLI: `aws opensearch get-upgrade-status`
- boto3: `get_upgrade_status` (client `opensearch`)
- IAM actions: `es:GetUpgradeStatus`

Request (`GetUpgradeStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The domain of the domain to get upgrade status information for. |

Response (`GetUpgradeStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradeStep` | [UpgradeStep](shapes-3.md#upgradestep) | body |  | One of three steps that an upgrade or upgrade eligibility check goes through. |
| `StepStatus` | [UpgradeStatus](shapes-3.md#upgradestatus) | body |  | The status of the current step that an upgrade is on. |
| `UpgradeName` | string | body |  | A string that describes the update. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `InsightFeedback`

- Submits feedback for an existing insight in an Amazon OpenSearch Service domain. Allows users to provide a thumbs up or thumbs down rating and optional text feedback for a specific insight.
- HTTP: `POST /2021-01-01/opensearch/insight-feedback` (success 200)
- CLI: `aws opensearch insight-feedback`
- boto3: `insight_feedback` (client `opensearch`)
- IAM actions: `es:InsightFeedback`

Request (`InsightFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Entity` | [InsightFeedbackEntity](shapes-1.md#insightfeedbackentity) | body | yes |  | The entity for which to submit insight feedback. Specifies the type and value of the entity, such as a domain name. |
| `InsightId` | string | body | yes | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the insight for which to submit feedback. |
| `Thumbs` | [InsightFeedbackThumbs](shapes-1.md#insightfeedbackthumbs) | body | yes |  | The thumbs up or thumbs down feedback for the insight. Possible values are `Up` and `Down`. |
| `FeedbackText` | string | body | no | length 0..1000 | Optional text feedback providing additional details about the insight. Maximum length is 1000 characters. |

Response (`InsightFeedbackResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [InsightResponseStatus](shapes-1.md#insightresponsestatus) | body |  | The status of the feedback submission. Possible values are `SUCCESS` and `ERROR`. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListApplications`

- Lists all OpenSearch applications under your account.
- HTTP: `GET /2021-01-01/opensearch/list-applications` (success 200)
- CLI: `aws opensearch list-applications`
- boto3: `list_applications` (client `opensearch`)
- IAM actions: `es:ListApplications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ApplicationSummaries`, pageSize `maxResults`

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  |  |
| `statuses` | list<[ApplicationStatus](shapes-1.md#applicationstatus)> | query `statuses` | no |  | Filters the list of OpenSearch applications by status. Possible values: `CREATING`, `UPDATING`, `DELETING`, `FAILED`, `ACTIVE`, and `DELETED`. |
| `maxResults` | integer | query `maxResults` | no | range ..100; model default `0` |  |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationSummaries` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> | body |  | Summarizes OpenSearch applications, including ID, ARN, name, endpoint, status, creation time, and last update time. |
| `nextToken` | string | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDataSourceAttachments`

- Returns a paginated list of all data source attachments for an OpenSearch application, including attachments in all states (`PENDING`, `ATTACHED`, and `FAILED`).
- HTTP: `POST /2021-01-01/opensearch/application/{id}/listDataSourceAttachments` (success 200)
- CLI: `aws opensearch list-data-source-attachments`
- boto3: `list_data_source_attachments` (client `opensearch`)
- IAM actions: `es:ListDataSourceAttachments`

Request (`ListDataSourceAttachmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier or name of the OpenSearch application to list attachments for. |
| `nextToken` | string | body | no |  | The pagination token from a previous call to retrieve the next set of results. |
| `maxResults` | integer | body | no | model default `0` | The maximum number of results to return per page. The default is 50. |

Response (`ListDataSourceAttachmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attachments` | list<[DataSourceAttachmentSummary](shapes-1.md#datasourceattachmentsummary)> | body |  | A list of data source attachment summaries for the specified application. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent call to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDataSources`

- Lists direct-query data sources for a specific domain. For more information, see For more information, see [Working with Amazon OpenSearch Service direct queries with Amazon S3](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/direct-query-s3.html).
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/dataSource` (success 200)
- CLI: `aws opensearch list-data-sources`
- boto3: `list_data_sources` (client `opensearch`)
- IAM actions: `es:ListDataSources`

Request (`ListDataSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |

Response (`ListDataSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSources` | list<[DataSourceDetails](shapes-2.md#datasourcedetails)> | body |  | A list of data sources associated with specified domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDirectQueryDataSources`

- Lists an inventory of all the direct query data sources that you have configured within Amazon OpenSearch Service.
- HTTP: `GET /2021-01-01/opensearch/directQueryDataSource` (success 200)
- CLI: `aws opensearch list-direct-query-data-sources`
- boto3: `list_direct_query_data_sources` (client `opensearch`)
- IAM actions: `es:ListDirectQueryDataSources`

Request (`ListDirectQueryDataSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nexttoken` | no |  |  |

Response (`ListDirectQueryDataSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  |  |
| `DirectQueryDataSources` | list<[DirectQueryDataSource](shapes-2.md#directquerydatasource)> | body |  | A list of the direct query data sources that are returned by the `ListDirectQueryDataSources` API operation. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDomainMaintenances`

- A list of maintenance actions for the domain.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/domainMaintenances` (success 200)
- CLI: `aws opensearch list-domain-maintenances`
- boto3: `list_domain_maintenances` (client `opensearch`)
- IAM actions: `es:ListDomainMaintenances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDomainMaintenancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `Action` | [MaintenanceType](shapes-1.md#maintenancetype) | query `action` | no |  | The name of the action. |
| `Status` | [MaintenanceStatus](shapes-1.md#maintenancestatus) | query `status` | no |  | The status of the action. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListDomainMaintenances` operation returns a `nextToken`, include the returned `nextToken` in subsequent `ListDomainMaintenances` operations, which returns results in the next page. |

Response (`ListDomainMaintenancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainMaintenances` | list<[DomainMaintenanceDetails](shapes-1.md#domainmaintenancedetails)> | body |  | A list of the submitted maintenance actions. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDomainNames`

- Returns the names of all Amazon OpenSearch Service domains owned by the current user in the active Region.
- HTTP: `GET /2021-01-01/domain` (success 200)
- CLI: `aws opensearch list-domain-names`
- boto3: `list_domain_names` (client `opensearch`)
- IAM actions: `es:ListDomainNames`

Request (`ListDomainNamesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EngineType` | [EngineType](shapes-1.md#enginetype) | query `engineType` | no |  | Filters the output by domain engine type. |

Response (`ListDomainNamesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainNames` | list<[DomainInfo](shapes-1.md#domaininfo)> | body |  | The names of all OpenSearch Service domains owned by the current user and their respective engine types. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDomainsForPackage`

- Lists all Amazon OpenSearch Service domains associated with a given package. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `GET /2021-01-01/packages/{PackageID}/domains` (success 200)
- CLI: `aws opensearch list-domains-for-package`
- boto3: `list_domains_for_package` (client `opensearch`)
- IAM actions: `es:ListDomainsForPackage`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDomainsForPackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | The unique identifier of the package for which to list associated domains. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListDomainsForPackage` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListDomainsForPackage` operations, which returns results in the next page. |

Response (`ListDomainsForPackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetailsList` | list<[DomainPackageDetails](shapes-2.md#domainpackagedetails)> | body |  | Information about all domains associated with a package. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIngestionJobs`

- Returns a list of ingestion jobs in a domain.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/ingestionJobs` (success 200)
- CLI: `aws opensearch list-ingestion-jobs`
- boto3: `list_ingestion_jobs` (client `opensearch`)
- IAM actions: `es:ListIngestionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IngestionJobSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListIngestionJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to list ingestion jobs for. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. Valid values are 1 to 100. If you don't specify a value, the default is 100. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListIngestionJobs` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListIngestionJobs` operations, which returns results in the next page. |

Response (`ListIngestionJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionJobSummaries` | list<[IngestionJobSummary](shapes-3.md#ingestionjobsummary)> | body |  | Summary information about each ingestion job. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIngestionStreams`

- Returns a list of ingestion streams in a domain.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/ingestionStreams` (success 200)
- CLI: `aws opensearch list-ingestion-streams`
- boto3: `list_ingestion_streams` (client `opensearch`)
- IAM actions: `es:ListIngestionStreams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IngestionStreamSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListIngestionStreamsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to list ingestion streams for. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. Valid values are 1 to 100. If you don't specify a value, the default is 100. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListIngestionStreams` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListIngestionStreams` operations, which returns results in the next page. |

Response (`ListIngestionStreamsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IngestionStreamSummaries` | list<[IngestionStreamSummary](shapes-3.md#ingestionstreamsummary)> | body |  | Summary information about each ingestion stream. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListInsights`

- Lists insights for an Amazon OpenSearch Service domain or Amazon Web Services account. Returns a paginated list of insights based on the specified entity, filters, time range, and sort order.
- HTTP: `POST /2021-01-01/opensearch/insights` (success 200)
- CLI: `aws opensearch list-insights`
- boto3: `list_insights` (client `opensearch`)
- IAM actions: `es:ListInsights`

Request (`ListInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Entity` | [InsightEntity](shapes-1.md#insightentity) | body | yes |  | The entity for which to list insights. Specifies the type and value of the entity, such as a domain name or Amazon Web Services account ID. |
| `TimeRange` | [InsightTimeRange](shapes-1.md#insighttimerange) | body | no |  | The time range for filtering insights, specified as epoch millisecond timestamps. |
| `SortOrder` | [InsightSortOrder](shapes-1.md#insightsortorder) | body | no |  | The sort order for the results. Possible values are `ASC` (ascending) and `DESC` (descending). |
| `MaxResults` | integer | body | no | range 1..500 | An optional parameter that specifies the maximum number of results to return. You can use `NextToken` to get the next page of results. Valid values are 1 to 500. |
| `NextToken` | string | body | no |  | If your initial `ListInsights` operation returns a `NextToken`, include the returned `NextToken` in subsequent `ListInsights` operations to retrieve the next page of results. |

Response (`ListInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Insights` | list<[Insight](shapes-1.md#insight)> | body |  | The list of insights returned for the specified entity. |
| `NextToken` | string | body |  | When `NextToken` is returned, there are more results available. The value of `NextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListInstanceTypeDetails`

- Lists all instance types and available features for a given OpenSearch or Elasticsearch version.
- HTTP: `GET /2021-01-01/opensearch/instanceTypeDetails/{EngineVersion}` (success 200)
- CLI: `aws opensearch list-instance-type-details`
- boto3: `list_instance_type_details` (client `opensearch`)
- IAM actions: `es:ListElasticsearchInstanceTypeDetails`, `es:ListInstanceTypeDetails`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListInstanceTypeDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EngineVersion` | string | uri | yes | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | The version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y. Defaults to the latest version of OpenSearch. |
| `DomainName` | string | query `domainName` | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListInstanceTypeDetails` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListInstanceTypeDetails` operations, which returns results in the next page. |
| `RetrieveAZs` | boolean | query `retrieveAZs` | no |  | An optional parameter that specifies the Availability Zones for the domain. |
| `InstanceType` | string | query `instanceType` | no | length 10..40; pattern `^.*\..*\.search$` | An optional parameter that lists information for a given instance type. |

Response (`ListInstanceTypeDetailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InstanceTypeDetails` | list<[InstanceTypeDetails](shapes-2.md#instancetypedetails)> | body |  | Lists all supported instance types and features for the given OpenSearch or Elasticsearch version. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListMigrations`

- Lists migration jobs for an Amazon OpenSearch Service application. You can filter results by migration status. Use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /2021-01-01/opensearch/app-migrations` (success 200)
- CLI: `aws opensearch list-migrations`
- boto3: `list_migrations` (client `opensearch`)
- IAM actions: `es:ListMigrations`

Request (`ListMigrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | query `applicationId` | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application to list migrations for. |
| `status` | string | query `status` | no |  | Filters the results by migration status. Valid values are `PENDING`, `IN_PROGRESS`, `SUCCEEDED`, and `FAILED`. |
| `maxResults` | integer | query `maxResults` | no | model default `0` | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no |  | The pagination token from a previous call to retrieve the next set of results. |

Response (`ListMigrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrations` | list<[MigrationSummary](shapes-1.md#migrationsummary)> | body |  | A list of migration job summaries for the specified application. |
| `nextToken` | string | body |  | The pagination token to use in a subsequent call to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListPackagesForDomain`

- Lists all packages associated with an Amazon OpenSearch Service domain. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `GET /2021-01-01/domain/{DomainName}/packages` (success 200)
- CLI: `aws opensearch list-packages-for-domain`
- boto3: `list_packages_for_domain` (client `opensearch`)
- IAM actions: `es:ListPackagesForDomain`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPackagesForDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain for which you want to list associated packages. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListPackagesForDomain` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListPackagesForDomain` operations, which returns results in the next page. |

Response (`ListPackagesForDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetailsList` | list<[DomainPackageDetails](shapes-2.md#domainpackagedetails)> | body |  | List of all packages associated with a domain. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListScheduledActions`

- Retrieves a list of configuration changes that are scheduled for a domain. These changes can be [service software updates](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/service-software.html) or [blue/green Auto-Tune enhancements](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html#auto-tune-types).
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/scheduledActions` (success 200)
- CLI: `aws opensearch list-scheduled-actions`
- boto3: `list_scheduled_actions` (client `opensearch`)
- IAM actions: `es:ListScheduledActions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListScheduledActionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListScheduledActions` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListScheduledActions` operations, which returns results in the next page. |

Response (`ListScheduledActionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActions` | list<[ScheduledAction](shapes-2.md#scheduledaction)> | body |  | A list of actions that are scheduled for the domain. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTags`

- Returns all resource tags for an Amazon OpenSearch Service domain, data source, or application. For more information, see [Tagging Amazon OpenSearch Service resources](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-awsresourcetagging.html).
- HTTP: `GET /2021-01-01/tags` (success 200)
- CLI: `aws opensearch list-tags`
- boto3: `list_tags` (client `opensearch`)
- IAM actions: `es:ListTags`

Request (`ListTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ARN` | string | query `arn` | yes | length 20..2048; pattern `.*` | Amazon Resource Name (ARN) for the domain, data source, or application to view tags for. |

Response (`ListTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TagList` | list<[Tag](shapes-2.md#tag)> | body |  | List of resource tags associated with the specified domain, data source, or application. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListVersions`

- Lists all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports.
- HTTP: `GET /2021-01-01/opensearch/versions` (success 200)
- CLI: `aws opensearch list-versions`
- boto3: `list_versions` (client `opensearch`)
- IAM actions: `es:ListElasticsearchVersions`, `es:ListVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListVersions` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListVersions` operations, which returns results in the next page. |

Response (`ListVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Versions` | list<string> | body |  | A list of all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListVpcEndpointAccess`

- Retrieves information about each Amazon Web Services principal that is allowed to access a given Amazon OpenSearch Service domain through the use of an interface VPC endpoint.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/listVpcEndpointAccess` (success 200)
- CLI: `aws opensearch list-vpc-endpoint-access`
- boto3: `list_vpc_endpoint_access` (client `opensearch`)
- IAM actions: `es:ListVpcEndpointAccess`

Request (`ListVpcEndpointAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch Service domain to retrieve access information for. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListVpcEndpointAccess` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListVpcEndpointAccess` operations, which returns results in the next page. |

Response (`ListVpcEndpointAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedPrincipalList` | list<[AuthorizedPrincipal](shapes-2.md#authorizedprincipal)> | body |  | A list of [IAM principals](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html) that can currently access the domain. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `ListVpcEndpoints`

- Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current Amazon Web Services account and Region.
- HTTP: `GET /2021-01-01/opensearch/vpcEndpoints` (success 200)
- CLI: `aws opensearch list-vpc-endpoints`
- boto3: `list_vpc_endpoints` (client `opensearch`)
- IAM actions: `es:ListVpcEndpoints`

Request (`ListVpcEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListVpcEndpoints` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListVpcEndpoints` operations, which returns results in the next page. |

Response (`ListVpcEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointSummaryList` | list<[VpcEndpointSummary](shapes-3.md#vpcendpointsummary)> | body |  | Information about each endpoint. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception)

### `ListVpcEndpointsForDomain`

- Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/vpcEndpoints` (success 200)
- CLI: `aws opensearch list-vpc-endpoints-for-domain`
- boto3: `list_vpc_endpoints_for_domain` (client `opensearch`)
- IAM actions: `es:ListVpcEndpointsForDomain`

Request (`ListVpcEndpointsForDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to list associated VPC endpoints for. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `ListEndpointsForDomain` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListEndpointsForDomain` operations, which returns results in the next page. |

Response (`ListVpcEndpointsForDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointSummaryList` | list<[VpcEndpointSummary](shapes-3.md#vpcendpointsummary)> | body |  | Information about each endpoint associated with the domain. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `PurchaseReservedInstanceOffering`

- Allows you to purchase Amazon OpenSearch Service Reserved Instances.
- HTTP: `POST /2021-01-01/opensearch/purchaseReservedInstanceOffering` (success 200)
- CLI: `aws opensearch purchase-reserved-instance-offering`
- boto3: `purchase_reserved_instance_offering` (client `opensearch`)
- IAM actions: `es:PurchaseReservedElasticsearchInstanceOffering`, `es:PurchaseReservedInstanceOffering`

Request (`PurchaseReservedInstanceOfferingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReservedInstanceOfferingId` | string | body | yes | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The ID of the Reserved Instance offering to purchase. |
| `ReservationName` | string | body | yes | length 5..64; pattern `.*` | A customer-specified identifier to track this reservation. |
| `InstanceCount` | integer | body | no | range 1.. | The number of OpenSearch instances to reserve. |

Response (`PurchaseReservedInstanceOfferingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstanceId` | string | body | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The ID of the Reserved Instance offering that was purchased. |
| `ReservationName` | string | body | length 5..64; pattern `.*` | The customer-specified identifier used to track this reservation. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutDefaultApplicationSetting`

- Sets the default application to the application with the specified ARN.<br>To remove the default application, use the `GetDefaultApplicationSetting` operation to get the current default and then call the `PutDefaultApplicationSetting` with the current applications ARN and the `setAsDefault` parameter set to `false`.
- HTTP: `PUT /2021-01-01/opensearch/defaultApplicationSetting` (success 200)
- CLI: `aws opensearch put-default-application-setting`
- boto3: `put_default_application_setting` (client `opensearch`)
- IAM actions: `es:PutDefaultApplicationSetting`

Request (`PutDefaultApplicationSettingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationArn` | string | body | yes | length 20..2048; pattern `.*` |  |
| `setAsDefault` | boolean | body | yes |  | Set to true to set the specified ARN as the default application. Set to false to clear the default application. |

Response (`PutDefaultApplicationSettingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | length 20..2048; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `RegisterCapability`

- Registers a capability for an OpenSearch UI application. Use this operation to enable specific capabilities, such as AI features, for a given application. The capability configuration defines the type and settings of the capability to register. For more information about the AI features, see [Agentic AI for OpenSearch UI](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application-ai-assistant.html).
- HTTP: `POST /2021-01-01/opensearch/application/{applicationId}/capability/register` (success 200)
- CLI: `aws opensearch register-capability`
- boto3: `register_capability` (client `opensearch`)
- IAM actions: `es:RegisterCapability`

Request (`RegisterCapabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch UI application to register the capability for. |
| `capabilityName` | string | body | yes | length 3..30; pattern `^[a-zA-Z0-9-]+$` | The name of the capability to register. Must be between 3 and 30 characters and contain only alphanumeric characters and hyphens. This identifies the type of capability being enabled for the application. For registering AI Assistant capability, use `ai-capability` |
| `capabilityConfig` | [CapabilityBaseRequestConfig](shapes-1.md#capabilitybaserequestconfig) | body | yes |  | The configuration settings for the capability being registered. This includes capability-specific settings such as AI configuration. |

Response (`RegisterCapabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capabilityName` | string | body | length 3..30; pattern `^[a-zA-Z0-9-]+$` | The name of the registered capability. |
| `applicationId` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch UI application. |
| `status` | [CapabilityStatus](shapes-1.md#capabilitystatus) | body |  | The current status of the capability. Possible values: `creating`, `create_failed`, `active`, `updating`, `update_failed`, `deleting`, `delete_failed`. |
| `capabilityConfig` | [CapabilityBaseResponseConfig](shapes-1.md#capabilitybaseresponseconfig) | body |  | The configuration settings for the registered capability. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-3.md#validationexception)

### `RejectInboundConnection`

- Allows the remote Amazon OpenSearch Service domain owner to reject an inbound cross-cluster connection request.
- HTTP: `PUT /2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/reject` (success 200)
- CLI: `aws opensearch reject-inbound-connection`
- boto3: `reject_inbound_connection` (client `opensearch`)
- IAM actions: `es:RejectInboundConnection`, `es:RejectInboundCrossClusterSearchConnection`

Request (`RejectInboundConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes | length 10..256; pattern `^[a-z][a-z0-9\-]+$` | The unique identifier of the inbound connection to reject. |

Response (`RejectInboundConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [InboundConnection](shapes-1.md#inboundconnection) | body |  | Contains details about the rejected inbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `RemoveReplicationPeer`

- Stops replicating a domain to its peer. Replication ends for both domains, and each domain keeps the data it holds at that point. Neither domain is deleted.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/removePeer` (success 200)
- CLI: `aws opensearch remove-replication-peer`
- boto3: `remove_replication_peer` (client `opensearch`)
- IAM actions: `es:RemoveReplicationPeer`

Request (`RemoveReplicationPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `PeerDomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the peer to stop replicating with. Both domains are named so that the request identifies exactly one replication relationship. |

Response (`RemoveReplicationPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainArn` | string | body | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain that is no longer replicating. |
| `Status` | [ReplicationStatus](shapes-2.md#replicationstatus) | body |  | The state of the replication relationship. This is `PENDING_REMOVAL` while replication is being stopped. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `RemoveTags`

- Removes the specified set of tags from an Amazon OpenSearch Service domain, data source, or application. For more information, see [Tagging Amazon OpenSearch Service resources](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains.html#managedomains-awsresorcetagging).
- HTTP: `POST /2021-01-01/tags-removal` (success 200)
- CLI: `aws opensearch remove-tags`
- boto3: `remove_tags` (client `opensearch`)
- IAM actions: `es:RemoveTags`

Request (`RemoveTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ARN` | string | body | yes | length 20..2048; pattern `.*` | The Amazon Resource Name (ARN) of the domain, data source, or application from which you want to delete the specified tags. |
| `TagKeys` | list<string> | body | yes |  | The list of tag keys to remove from the domain, data source, or application. |

Response: none

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-3.md#validationexception)

### `RevokeVpcEndpointAccess`

- Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/revokeVpcEndpointAccess` (success 200)
- CLI: `aws opensearch revoke-vpc-endpoint-access`
- boto3: `revoke_vpc_endpoint_access` (client `opensearch`)
- IAM actions: `es:RevokeVpcEndpointAccess`

Request (`RevokeVpcEndpointAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch Service domain. |
| `Account` | string | body | no | pattern `^[0-9]+$` | The account ID to revoke access from. |
| `Service` | [AWSServicePrincipal](shapes-1.md#awsserviceprincipal) | body | no |  | The service SP to revoke access from. |
| `ServiceOptions` | [ServiceOptions](shapes-2.md#serviceoptions) | body | no |  | The options for the service, including the supported Regions for the endpoint access. |

Response (`RevokeVpcEndpointAccessResponse`):

(no members)

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `RollbackServiceSoftwareUpdate`

- Rolls back a service software update for a domain to the previous version. For more information, see [Service software updates in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/service-software.html).
- HTTP: `POST /2021-01-01/opensearch/serviceSoftwareUpdate/rollback` (success 200)
- CLI: `aws opensearch rollback-service-software-update`
- boto3: `rollback_service_software_update` (client `opensearch`)
- IAM actions: `es:RollbackElasticsearchServiceSoftwareUpdate`, `es:RollbackServiceSoftwareUpdate`

Request (`RollbackServiceSoftwareUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to roll back the service software update on. |

Response (`RollbackServiceSoftwareUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RollbackServiceSoftwareOptions` | [RollbackServiceSoftwareOptions](shapes-2.md#rollbackservicesoftwareoptions) | body |  | The rollback options for the service software update. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartDomainMaintenance`

- Starts the node maintenance process on the data node. These processes can include a node reboot, an Opensearch or Elasticsearch process restart, or a Dashboard or Kibana restart.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/domainMaintenance` (success 200)
- CLI: `aws opensearch start-domain-maintenance`
- boto3: `start_domain_maintenance` (client `opensearch`)
- IAM actions: `es:StartDomainMaintenance`

Request (`StartDomainMaintenanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `Action` | [MaintenanceType](shapes-1.md#maintenancetype) | body | yes |  | The name of the action. |
| `NodeId` | string | body | no | length 10..40 | The ID of the data node. |

Response (`StartDomainMaintenanceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MaintenanceId` | string | body | length 1..100; pattern `^([\s\S]*)$` | The request ID of requested action. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartMigration`

- Initiates a migration job to migrate saved objects from a data source to an Amazon OpenSearch Service application workspace. Saved objects include dashboards, visualizations, index patterns, and searches. You can specify export filters to control the scope of the migration and a conflict resolution strategy for handling existing objects in the target workspace.
- HTTP: `POST /2021-01-01/opensearch/app-migrations` (success 200)
- CLI: `aws opensearch start-migration`
- boto3: `start_migration` (client `opensearch`)
- IAM actions: `es:StartMigration`

Request (`StartMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | body | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application to migrate saved objects into. |
| `migrationOptions` | [MigrationOptions](shapes-2.md#migrationoptions) | body | yes |  | The configuration options for the migration, including the source data source, target workspace, export filters, and conflict resolution strategy. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon OpenSearch Service ignores the request but does not return an error. |

Response (`StartMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | body |  | The unique identifier of the migration job. |
| `status` | string | body |  | The initial status of the migration job. The status is `PENDING` when a migration is first created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartServiceSoftwareUpdate`

- Schedules a service software update for an Amazon OpenSearch Service domain. For more information, see [Service software updates in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/service-software.html).
- HTTP: `POST /2021-01-01/opensearch/serviceSoftwareUpdate/start` (success 200)
- CLI: `aws opensearch start-service-software-update`
- boto3: `start_service_software_update` (client `opensearch`)
- IAM actions: `es:StartElasticsearchServiceSoftwareUpdate`, `es:StartServiceSoftwareUpdate`

Request (`StartServiceSoftwareUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that you want to update to the latest service software. |
| `ScheduleAt` | [ScheduleAt](shapes-2.md#scheduleat) | body | no |  | When to start the service software update.<br>- `NOW` - Immediately schedules the update to happen in the current hour if there's capacity available.<br>- `TIMESTAMP` - Lets you specify a custom date and time to apply the update. If you specify this value, you must also provide a value for `DesiredStartTime`.<br>- `OFF_PEAK_WINDOW` - Marks the update to be picked up during an upcoming off-peak window. There's no guarantee that the update will happen during the next immediate window. Depending on capacity, it might happen in subsequent days.<br>Default: `NOW` if you don't specify a value for `DesiredStartTime`, and `TIMESTAMP` if you do. |
| `DesiredStartTime` | long | body | no |  | The Epoch timestamp when you want the service software update to start. You only need to specify this parameter if you set `ScheduleAt` to `TIMESTAMP`. |

Response (`StartServiceSoftwareUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServiceSoftwareOptions` | [ServiceSoftwareOptions](shapes-2.md#servicesoftwareoptions) | body |  | The current status of the OpenSearch Service software update. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `SwitchoverReplication`

- Promotes a secondary domain to primary, coordinating with the current primary so that no writes are lost. Use this operation for planned role changes, such as testing your recovery procedure or moving write traffic to another Region.<br>Call this operation in the Region of the domain you want to promote. If the current primary is unreachable, use the `FailoverReplication` operation instead.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/switchover` (success 200)
- CLI: `aws opensearch switchover-replication`
- boto3: `switchover_replication` (client `opensearch`)
- IAM actions: `es:SwitchoverReplication`

Request (`SwitchoverReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `PeerDomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the relationship's current primary. The request is rejected if this domain is no longer the peer of the domain you are calling. |

Response (`SwitchoverReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainArn` | string | body | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain being promoted. |
| `Status` | [ReplicationStatus](shapes-2.md#replicationstatus) | body |  | The state of the replication relationship. This is `SWITCHING_OVER` while the promotion is in progress. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateApplication`

- Updates the configuration and settings of an existing OpenSearch application.
- HTTP: `PUT /2021-01-01/opensearch/application/{id}` (success 200)
- CLI: `aws opensearch update-application`
- boto3: `update_application` (client `opensearch`)
- IAM actions: `es:UpdateApplication`

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier for the OpenSearch application to be updated. |
| `dataSources` | list<[DataSource](shapes-1.md#datasource)> | body | no |  | The data sources to associate with the OpenSearch application. |
| `appConfigs` | list<[AppConfig](shapes-1.md#appconfig)> | body | no | length 0..200 | The configuration settings to modify for the OpenSearch application. |
| `iamIdentityCenterOptions` | [IamIdentityCenterOptionsInput](shapes-1.md#iamidentitycenteroptionsinput) | body | no |  | Configuration settings for integrating IAM Identity Center with the OpenSearch application. |

Response (`UpdateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the updated OpenSearch application. |
| `name` | string | body | length 3..30; pattern `^[a-z][a-z0-9\-]+$` | The name of the updated OpenSearch application. |
| `arn` | string | body | length 20..2048; pattern `.*` |  |
| `dataSources` | list<[DataSource](shapes-1.md#datasource)> | body |  | The data sources associated with the updated OpenSearch application. |
| `iamIdentityCenterOptions` | [IamIdentityCenterOptions](shapes-1.md#iamidentitycenteroptions) | body |  | The IAM Identity Center configuration for the updated OpenSearch application. |
| `appConfigs` | list<[AppConfig](shapes-1.md#appconfig)> | body | length 0..200 | The configuration settings for the updated OpenSearch application. |
| `createdAt` | timestamp | body |  | The timestamp when the OpenSearch application was originally created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the OpenSearch application was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateClone`

- Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change the retention period. Specify exactly one of `TrafficSplitOptions`, `CutoverOptions`, or `RetentionOptions` in each request.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/clone` (success 200)
- CLI: `aws opensearch update-clone`
- boto3: `update_clone` (client `opensearch`)
- IAM actions: `es:UpdateClone`

Request (`UpdateCloneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that has a cloned blue/green upgrade in progress. |
| `TrafficSplitOptions` | [TrafficSplitRequestOptions](shapes-3.md#trafficsplitrequestoptions) | body | no |  | Shifts a percentage of search traffic from the primary cluster to the cloned cluster. |
| `CutoverOptions` | [CutoverRequestOptions](shapes-1.md#cutoverrequestoptions) | body | no |  | Cuts the domain over to the cloned cluster or back to the primary cluster. |
| `RetentionOptions` | [RetentionOptions](shapes-2.md#retentionoptions) | body | no |  | Changes the retention period, or ends it after cutover completes. |

Response (`UpdateCloneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | body | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `ChangeId` | string | body | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the configuration change. Use it with `DescribeDomainChangeProgress` to track the change. |
| `CutoverOptions` | [CutoverOptions](shapes-1.md#cutoveroptions) | body |  | The requested cutover target and the status of the cutover. |
| `TrafficSplitOptions` | [TrafficSplitOptions](shapes-3.md#trafficsplitoptions) | body |  | The current and requested traffic split, and the status of the traffic shift. |
| `RetentionOptions` | [RetentionOptions](shapes-2.md#retentionoptions) | body |  | The retention settings for the upgrade. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateDataSource`

- Updates a direct-query data source. For more information, see [Working with Amazon OpenSearch Service data source integrations with Amazon S3](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/direct-query-s3-creating.html).
- HTTP: `PUT /2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}` (success 200)
- CLI: `aws opensearch update-data-source`
- boto3: `update_data_source` (client `opensearch`)
- IAM actions: `es:UpdateDataSource`, `iam:PassRole`

Request (`UpdateDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `Name` | string | uri | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | The name of the data source to modify. |
| `DataSourceType` | [DataSourceType](shapes-2.md#datasourcetype) | body | yes |  | The type of data source. |
| `Description` | string | body | no | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A new description of the data source. |
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body | no |  | The status of the data source update. |

Response (`UpdateDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | body |  | A message associated with the updated data source. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateDirectQueryDataSource`

- Updates the configuration or properties of an existing direct query data source in Amazon OpenSearch Service.
- HTTP: `PUT /2021-01-01/opensearch/directQueryDataSource/{DataSourceName}` (success 200)
- CLI: `aws opensearch update-direct-query-data-source`
- boto3: `update_direct_query_data_source` (client `opensearch`)
- IAM actions: `es:UpdateDirectQueryDataSource`, `iam:PassRole`

Request (`UpdateDirectQueryDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSourceName` | string | uri | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | A unique, user-defined label to identify the data source within your OpenSearch Service environment. |
| `DataSourceType` | [DirectQueryDataSourceType](shapes-2.md#directquerydatasourcetype) | body | yes |  | The supported Amazon Web Services service that you want to use as the source for direct queries in OpenSearch Service. |
| `Description` | string | body | no | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | An optional text field for providing additional context and details about the data source. |
| `OpenSearchArns` | list<string> | body | no |  | An optional list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the direct query data source. This field is required for CloudWatchLogs and SecurityLake datasource types. |
| `DataSourceAccessPolicy` | string | body | no | length 0..102400; pattern `.*` | An optional IAM access policy document that defines the updated permissions for accessing the direct query data source. The policy document must be in valid JSON format and follow IAM policy syntax. If not specified, the existing access policy if present remains unchanged. |

Response (`UpdateDirectQueryDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | body |  | The unique, system-generated identifier that represents the data source. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateDomainConfig`

- Modifies the cluster configuration of the specified Amazon OpenSearch Service domain.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/config` (success 200)
- CLI: `aws opensearch update-domain-config`
- boto3: `update_domain_config` (client `opensearch`)
- IAM actions: `es:UpdateDomainConfig`, `es:UpdateElasticsearchDomainConfig`, `iam:PassRole`

Request (`UpdateDomainConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that you're updating. |
| `ClusterConfig` | [ClusterConfig](shapes-3.md#clusterconfig) | body | no |  | Changes that you want to make to the cluster configuration, such as the instance type and number of EC2 instances. |
| `EBSOptions` | [EBSOptions](shapes-3.md#ebsoptions) | body | no |  | The type and size of the EBS volume to attach to instances in the domain. |
| `SnapshotOptions` | [SnapshotOptions](shapes-2.md#snapshotoptions) | body | no |  | Option to set the time, in UTC format, for the daily automated snapshot. Default value is `0` hours. |
| `VPCOptions` | [VPCOptions](shapes-3.md#vpcoptions) | body | no |  | Options to specify the subnets and security groups for a VPC endpoint. For more information, see [Launching your Amazon OpenSearch Service domains using a VPC](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/vpc.html). |
| `CognitoOptions` | [CognitoOptions](shapes-1.md#cognitooptions) | body | no |  | Key-value pairs to configure Amazon Cognito authentication for OpenSearch Dashboards. |
| `AdvancedOptions` | map<string, string> | body | no |  | Key-value pairs to specify advanced configuration options. The following key-value pairs are supported:<br>- `"rest.action.multi.allow_explicit_index": "true" \| "false"` - Note the use of a string rather than a boolean. Specifies whether explicit references to indexes are allowed inside the body of HTTP requests. If you want to configure access policies for domain sub-resources, such as specific indexes and domain APIs, you must disable this property. Default is true.<br>- `"indices.fielddata.cache.size": "80"` - Note the use of a string rather than a boolean. Specifies the percentage of heap space allocated to field data. Default is unbounded.<br>- `"indices.query.bool.max_clause_count": "1024"` - Note the use of a string rather than a boolean. Specifies the maximum number of clauses allowed in a Lucene boolean query. Default is 1,024. Queries with more than the permitted number of clauses result in a `TooManyClauses` error.<br>For more information, see [Advanced cluster parameters](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html#createdomain-configure-advanced-options). |
| `AccessPolicies` | string | body | no | length 0..102400; pattern `.*` | Identity and Access Management (IAM) access policy as a JSON-formatted string. |
| `IPAddressType` | [IPAddressType](shapes-1.md#ipaddresstype) | body | no |  | Specify either dual stack or IPv4 as your IP address type. Dual stack allows you to share domain resources across IPv4 and IPv6 address types, and is the recommended option. If your IP address type is currently set to dual stack, you can't change it. |
| `LogPublishingOptions` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | body | no |  | Options to publish OpenSearch logs to Amazon CloudWatch Logs. |
| `CatalogOptions` | [CatalogOptions](shapes-2.md#catalogoptions) | body | no |  | Options for publishing the domain's data to a data catalog, such as a service-managed Amazon S3 Tables catalog. |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | body | no |  | Encryption at rest options for the domain. |
| `DomainEndpointOptions` | [DomainEndpointOptions](shapes-2.md#domainendpointoptions) | body | no |  | Additional options for the domain endpoint, such as whether to require HTTPS for all traffic. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | body | no |  | Node-to-node encryption options for the domain. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptionsInput](shapes-2.md#advancedsecurityoptionsinput) | body | no |  | Options for fine-grained access control. |
| `IdentityCenterOptions` | [IdentityCenterOptionsInput](shapes-2.md#identitycenteroptionsinput) | body | no |  |  |
| `AutoTuneOptions` | [AutoTuneOptions](shapes-2.md#autotuneoptions) | body | no |  | Options for Auto-Tune. |
| `DryRun` | boolean | body | no |  | This flag, when set to True, specifies whether the `UpdateDomain` request should return the results of a dry run analysis without actually applying the change. A dry run determines what type of deployment the update will cause. |
| `DryRunMode` | [DryRunMode](shapes-1.md#dryrunmode) | body | no |  | The type of dry run to perform.<br>- `Basic` only returns the type of deployment (blue/green or dynamic) that the update will cause.<br>- `Verbose` runs an additional check to validate the changes you're making. For more information, see [Validating a domain update](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-configuration-changes#validation-check). |
| `OffPeakWindowOptions` | [OffPeakWindowOptions](shapes-3.md#offpeakwindowoptions) | body | no |  | Off-peak window options for the domain. |
| `SoftwareUpdateOptions` | [SoftwareUpdateOptions](shapes-2.md#softwareupdateoptions) | body | no |  | Service software update options for the domain. |
| `AIMLOptions` | [AIMLOptionsInput](shapes-2.md#aimloptionsinput) | body | no |  | Options for all machine learning features for the specified domain. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | body | no |  | Specifies the deployment strategy options for the domain. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseRequestOptions](shapes-1.md#automatedsnapshotpauserequestoptions) | body | no |  | Specifies the automated snapshot pause options for the domain.<br>Important:<br>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.<br>Maximum suspension duration: 3 days. |
| `UseCase` | [DomainUseCase](shapes-1.md#domainusecase) | body | no |  | The primary use case for the domain. For valid values, see `DomainUseCase`. |
| `EngineMode` | [EngineMode](shapes-1.md#enginemode) | body | no |  | The engine mode for the domain. The engine mode can't be changed after the domain is created. For valid values, see `EngineMode`. |
| `AcceptedWarnings` | list<string> | body | no | length 0..25 | A list of advisory warning codes to accept for this configuration change. By default, any advisory warning blocks the change. Include the code of each warning you want to accept so the change can proceed. You can find warning codes in the `ValidationFailures` list returned by `DescribeDomainChangeProgress` and `DescribeDryRunProgress`. Critical validation failures cannot be accepted and always block the change. If you omit this parameter or pass an empty list, all warnings block the change. For more information, see [Validating a domain update](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-configuration-changes#validation-check). |

Response (`UpdateDomainConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainConfig` | [DomainConfig](shapes-3.md#domainconfig) | body |  | The status of the updated domain. |
| `DryRunResults` | [DryRunResults](shapes-1.md#dryrunresults) | body |  | Results of the dry run performed in the update domain request. |
| `DryRunProgressStatus` | [DryRunProgressStatus](shapes-3.md#dryrunprogressstatus) | body |  | The status of the dry run being performed on the domain, if any. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateIndex`

- Updates an existing OpenSearch index schema and semantic enrichment configuration. This operation allows modification of field mappings and semantic search settings for text fields. Changes to semantic enrichment configuration will apply to newly ingested documents.
- HTTP: `PUT /2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}` (success 200)
- CLI: `aws opensearch update-index`
- boto3: `update_index` (client `opensearch`)
- IAM actions: `es:UpdateIndex`

Request (`UpdateIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `IndexName` | string | uri | yes | length 1..255; pattern `^(?!\.\.?$)[^_ ,:"+/*\\\|?#><A-Z-][^ ,:"+/*\\\|?#><A-Z]*$` | The name of the index to update. |
| `IndexSchema` | document | body | yes |  | The updated JSON schema for the index including any changes to mappings, settings, and semantic enrichment configuration. |

Response (`UpdateIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [IndexStatus](shapes-1.md#indexstatus) | body |  | The status of the index update operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdatePackage`

- Updates a package for use with Amazon OpenSearch Service domains. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `POST /2021-01-01/packages/update` (success 200)
- CLI: `aws opensearch update-package`
- boto3: `update_package` (client `opensearch`)
- IAM actions: `es:UpdatePackage`

Request (`UpdatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | body | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | The unique identifier for the package. |
| `PackageSource` | [PackageSource](shapes-2.md#packagesource) | body | yes |  | Amazon S3 bucket and key for the package. |
| `PackageDescription` | string | body | no | length 0..1024 | A new description of the package. |
| `CommitMessage` | string | body | no | length 0..160 | Commit message for the updated file, which is shown as part of `GetPackageVersionHistoryResponse`. |
| `PackageConfiguration` | [PackageConfiguration](shapes-2.md#packageconfiguration) | body | no |  | The updated configuration details for a package. |
| `PackageEncryptionOptions` | [PackageEncryptionOptions](shapes-2.md#packageencryptionoptions) | body | no |  | Encryption options for a package. |

Response (`UpdatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetails` | [PackageDetails](shapes-2.md#packagedetails) | body |  | Information about a package. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdatePackageScope`

- Updates the scope of a package. Scope of the package defines users who can view and associate a package.
- HTTP: `POST /2021-01-01/packages/updateScope` (success 200)
- CLI: `aws opensearch update-package-scope`
- boto3: `update_package_scope` (client `opensearch`)
- IAM actions: `es:UpdatePackageScope`

Request (`UpdatePackageScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | body | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | ID of the package whose scope is being updated. |
| `Operation` | [PackageScopeOperationEnum](shapes-2.md#packagescopeoperationenum) | body | yes |  | The operation to perform on the package scope (e.g., add/remove/override users). |
| `PackageUserList` | list<string> | body | yes |  | List of users to be added or removed from the package scope. |

Response (`UpdatePackageScopeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | body | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | ID of the package whose scope was updated. |
| `Operation` | [PackageScopeOperationEnum](shapes-2.md#packagescopeoperationenum) | body |  | The operation that was performed on the package scope. |
| `PackageUserList` | list<string> | body |  | List of users who have access to the package after the scope update. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateScheduledAction`

- Reschedules a planned domain configuration change for a later time. This change can be a scheduled [service software update](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/service-software.html) or a [blue/green Auto-Tune enhancement](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html#auto-tune-types).
- HTTP: `PUT /2021-01-01/opensearch/domain/{DomainName}/scheduledAction/update` (success 200)
- CLI: `aws opensearch update-scheduled-action`
- boto3: `update_scheduled_action` (client `opensearch`)
- IAM actions: `es:UpdateScheduledAction`

Request (`UpdateScheduledActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to reschedule an action for. |
| `ActionID` | string | body | yes |  | The unique identifier of the action to reschedule. To retrieve this ID, send a [ListScheduledActions](https://docs.aws.amazon.com/opensearch-service/latest/APIReference/API_ListScheduledActions.html) request. |
| `ActionType` | [ActionType](shapes-1.md#actiontype) | body | yes |  | The type of action to reschedule. Can be one of `SERVICE_SOFTWARE_UPDATE`, `JVM_HEAP_SIZE_TUNING`, or `JVM_YOUNG_GEN_TUNING`. To retrieve this value, send a [ListScheduledActions](https://docs.aws.amazon.com/opensearch-service/latest/APIReference/API_ListScheduledActions.html) request. |
| `ScheduleAt` | [ScheduleAt](shapes-2.md#scheduleat) | body | yes |  | When to schedule the action.<br>- `NOW` - Immediately schedules the update to happen in the current hour if there's capacity available.<br>- `TIMESTAMP` - Lets you specify a custom date and time to apply the update. If you specify this value, you must also provide a value for `DesiredStartTime`.<br>- `OFF_PEAK_WINDOW` - Marks the action to be picked up during an upcoming off-peak window. There's no guarantee that the change will be implemented during the next immediate window. Depending on capacity, it might happen in subsequent days. |
| `DesiredStartTime` | long | body | no |  | The time to implement the change, in Coordinated Universal Time (UTC). Only specify this parameter if you set `ScheduleAt` to `TIMESTAMP`. |

Response (`UpdateScheduledActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduledAction` | [ScheduledAction](shapes-2.md#scheduledaction) | body |  | Information about the rescheduled action. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`SlotNotAvailableException`](shapes-2.md#slotnotavailableexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateVpcEndpoint`

- Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.
- HTTP: `POST /2021-01-01/opensearch/vpcEndpoints/update` (success 200)
- CLI: `aws opensearch update-vpc-endpoint`
- boto3: `update_vpc_endpoint` (client `opensearch`)
- IAM actions: `es:UpdateVpcEndpoint`

Request (`UpdateVpcEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcEndpointId` | string | body | yes | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | The unique identifier of the endpoint. |
| `VpcOptions` | [VPCOptions](shapes-3.md#vpcoptions) | body | yes |  | The security groups and/or subnets to add, remove, or modify. |

Response (`UpdateVpcEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpoint` | [VpcEndpoint](shapes-3.md#vpcendpoint) | body |  | The endpoint to be updated. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpgradeDomain`

- Allows you to either upgrade your Amazon OpenSearch Service domain or perform an upgrade eligibility check to a compatible version of OpenSearch or Elasticsearch.
- HTTP: `POST /2021-01-01/opensearch/upgradeDomain` (success 200)
- CLI: `aws opensearch upgrade-domain`
- boto3: `upgrade_domain` (client `opensearch`)
- IAM actions: `es:UpgradeDomain`, `es:UpgradeElasticsearchDomain`

Request (`UpgradeDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the OpenSearch Service domain that you want to upgrade. |
| `TargetVersion` | string | body | yes | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | OpenSearch or Elasticsearch version to which you want to upgrade, in the format Opensearch_X.Y or Elasticsearch_X.Y. |
| `PerformCheckOnly` | boolean | body | no |  | When true, indicates that an upgrade eligibility check needs to be performed. Does not actually perform the upgrade. |
| `AdvancedOptions` | map<string, string> | body | no |  | Only supports the `override_main_response_version` parameter and not other advanced options. You can only include this option when upgrading to an OpenSearch version. Specifies whether the domain reports its version as 7.10 so that it continues to work with Elasticsearch OSS clients and plugins. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOverrideOptions](shapes-2.md#deploymentstrategyoverrideoptions) | body | no |  | Overrides the deployment strategy for this upgrade. To run a cloned blue/green upgrade, set `DeploymentStrategy` to `ClonedBlueGreen`. |

Response (`UpgradeDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradeId` | string | body |  | The unique identifier of the domain upgrade. |
| `DomainName` | string | body | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that was upgraded. |
| `TargetVersion` | string | body | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | OpenSearch or Elasticsearch version that the domain was upgraded to. |
| `PerformCheckOnly` | boolean | body |  | When true, indicates that an upgrade eligibility check was performed. |
| `AdvancedOptions` | map<string, string> | body |  | The advanced options configuration for the domain. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOverrideOptions](shapes-2.md#deploymentstrategyoverrideoptions) | body |  | The deployment strategy override used for the upgrade. |
| `ChangeProgressDetails` | [ChangeProgressDetails](shapes-1.md#changeprogressdetails) | body |  | Container for information about a configuration change happening on a domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearch.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/opensearch/2021-01-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 1 operation(s) to a different set of actions (the documentation's set is shown). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearch/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
