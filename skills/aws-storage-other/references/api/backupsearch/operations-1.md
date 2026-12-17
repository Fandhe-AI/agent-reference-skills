---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backupsearch/service/2018-05-10/backupsearch-2018-05-10.json
---

# AWS Backup Search operations (backupsearch)

## Signature / Usage

Operations of `backupsearch` (sdkId `BackupSearch`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetSearchJob`, built from the `smithy.api#http` trait; no values or body.

```http
GET /search-jobs/{SearchJobIdentifier} HTTP/1.1
```

## Options / Props

### `GetSearchJob`

- This operation retrieves metadata of a search job, including its progress.
- HTTP: `GET /search-jobs/{SearchJobIdentifier}` (success 200)
- CLI: `aws backupsearch get-search-job`
- boto3: `get_search_job` (client `backupsearch`)
- IAM actions: `backup-search:GetSearchJob`
- Read-only

Request (`GetSearchJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SearchJobIdentifier` | string | uri | yes |  | Required unique string that specifies the search job. |

Response (`GetSearchJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body |  | Returned name of the specified search job. |
| `SearchScopeSummary` | [SearchScopeSummary](shapes-1.md#searchscopesummary) | body |  | Returned summary of the specified search job scope, including:<br>- TotalBackupsToScanCount, the number of recovery points returned by the search.<br>- TotalItemsToScanCount, the number of items returned by the search. |
| `CurrentSearchProgress` | [CurrentSearchProgress](shapes-1.md#currentsearchprogress) | body |  | Returns numbers representing BackupsScannedCount, ItemsScanned, and ItemsMatched. |
| `StatusMessage` | string | body |  | A status message will be returned for either a earch job with a status of `ERRORED` or a status of `COMPLETED` jobs with issues.<br>For example, a message may say that a search contained recovery points unable to be scanned because of a permissions issue. |
| `EncryptionKeyArn` | string | body |  | The encryption key for the specified search job.<br>Example: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. |
| `CompletionTime` | timestamp | body |  | The date and time that a search job completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Status` | [SearchJobState](shapes-1.md#searchjobstate) | body |  | The current status of the specified search job.<br>A search job may have one of the following statuses: `RUNNING`; `COMPLETED`; `STOPPED`; `FAILED`; `TIMED_OUT`; or `EXPIRED` . |
| `SearchScope` | [SearchScope](shapes-1.md#searchscope) | body |  | The search scope is all backup properties input into a search. |
| `ItemFilters` | [ItemFilters](shapes-1.md#itemfilters) | body |  | Item Filters represent all input item properties specified when the search was created. |
| `CreationTime` | timestamp | body |  | The date and time that a search job was created, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `SearchJobIdentifier` | string | body |  | The unique string that identifies the specified search job. |
| `SearchJobArn` | string | body |  | The unique string that identifies the Amazon Resource Name (ARN) of the specified search job. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSearchResultExportJob`

- This operation retrieves the metadata of an export job.<br>An export job is an operation that transmits the results of a search job to a specified S3 bucket in a .csv file.<br>An export job allows you to retain results of a search beyond the search job's scheduled retention of 7 days.
- HTTP: `GET /export-search-jobs/{ExportJobIdentifier}` (success 200)
- CLI: `aws backupsearch get-search-result-export-job`
- boto3: `get_search_result_export_job` (client `backupsearch`)
- IAM actions: `backup-search:GetSearchResultExportJob`
- Read-only

Request (`GetSearchResultExportJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExportJobIdentifier` | string | uri | yes |  | This is the unique string that identifies a specific export job.<br>Required for this operation. |

Response (`GetSearchResultExportJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobIdentifier` | string | body |  | This is the unique string that identifies the specified export job. |
| `ExportJobArn` | string | body |  | The unique Amazon Resource Name (ARN) that uniquely identifies the export job. |
| `Status` | [ExportJobStatus](shapes-1.md#exportjobstatus) | body |  | This is the current status of the export job. |
| `CreationTime` | timestamp | body |  | The date and time that an export job was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CompletionTime` | timestamp | body |  | The date and time that an export job completed, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `StatusMessage` | string | body |  | A status message is a string that is returned for search job with a status of `FAILED`, along with steps to remedy and retry the operation. |
| `ExportSpecification` | [ExportSpecification](shapes-1.md#exportspecification) | body |  | The export specification consists of the destination S3 bucket to which the search results were exported, along with the destination prefix. |
| `SearchJobArn` | string | body |  | The unique string that identifies the Amazon Resource Name (ARN) of the specified search job. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSearchJobBackups`

- This operation returns a list of all backups (recovery points) in a paginated format that were included in the search job.<br>If a search does not display an expected backup in the results, you can call this operation to display each backup included in the search. Any backups that were not included because they have a `FAILED` status from a permissions issue will be displayed, along with a status message.<br>Only recovery points with a backup index that has a status of `ACTIVE` will be included in search results. If the index has any other status, its status will be displayed along with a status message.
- HTTP: `GET /search-jobs/{SearchJobIdentifier}/backups` (success 200)
- CLI: `aws backupsearch list-search-job-backups`
- boto3: `list_search_job_backups` (client `backupsearch`)
- IAM actions: `backup-search:ListSearchJobBackups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Results`
- Read-only

Request (`ListSearchJobBackupsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SearchJobIdentifier` | string | uri | yes |  | The unique string that specifies the search job. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned backups included in a search job.<br>For example, if a request is made to return `MaxResults` number of backups, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000; model default `1000` | The maximum number of resource list items to be returned. |

Response (`ListSearchJobBackupsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[SearchJobBackupsResult](shapes-1.md#searchjobbackupsresult)> | body |  | The recovery points returned the results of a search job |
| `NextToken` | string | body |  | The next item following a partial list of returned backups included in a search job.<br>For example, if a request is made to return `MaxResults` number of backups, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSearchJobResults`

- This operation returns a list of a specified search job.
- HTTP: `GET /search-jobs/{SearchJobIdentifier}/search-results` (success 200)
- CLI: `aws backupsearch list-search-job-results`
- boto3: `list_search_job_results` (client `backupsearch`)
- IAM actions: `backup-search:ListSearchJobResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Results`
- Read-only

Request (`ListSearchJobResultsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SearchJobIdentifier` | string | uri | yes |  | The unique string that specifies the search job. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned search job results.<br>For example, if a request is made to return `MaxResults` number of search job results, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000; model default `1000` | The maximum number of resource list items to be returned. |

Response (`ListSearchJobResultsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[ResultItem](shapes-1.md#resultitem)> | body |  | The results consist of either EBSResultItem or S3ResultItem. |
| `NextToken` | string | body |  | The next item following a partial list of search job results.<br>For example, if a request is made to return `MaxResults` number of backups, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSearchJobs`

- This operation returns a list of search jobs belonging to an account.
- HTTP: `GET /search-jobs` (success 200)
- CLI: `aws backupsearch list-search-jobs`
- boto3: `list_search_jobs` (client `backupsearch`)
- IAM actions: `backup-search:ListSearchJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `SearchJobs`
- Read-only

Request (`ListSearchJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ByStatus` | [SearchJobState](shapes-1.md#searchjobstate) | query `Status` | no |  | Include this parameter to filter list by search job status. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned search jobs.<br>For example, if a request is made to return `MaxResults` number of backups, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000; model default `1000` | The maximum number of resource list items to be returned. |

Response (`ListSearchJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SearchJobs` | list<[SearchJobSummary](shapes-1.md#searchjobsummary)> | body |  | The search jobs among the list, with details of the returned search jobs. |
| `NextToken` | string | body |  | The next item following a partial list of returned backups included in a search job.<br>For example, if a request is made to return `MaxResults` number of backups, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

### `ListSearchResultExportJobs`

- This operation exports search results of a search job to a specified destination S3 bucket.
- HTTP: `GET /export-search-jobs` (success 200)
- CLI: `aws backupsearch list-search-result-export-jobs`
- boto3: `list_search_result_export_jobs` (client `backupsearch`)
- IAM actions: `backup-search:ListSearchResultExportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ExportJobs`
- Read-only

Request (`ListSearchResultExportJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Status` | [ExportJobStatus](shapes-1.md#exportjobstatus) | query `Status` | no |  | The search jobs to be included in the export job can be filtered by including this parameter. |
| `SearchJobIdentifier` | string | query `SearchJobIdentifier` | no |  | The unique string that specifies the search job. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned backups included in a search job.<br>For example, if a request is made to return `MaxResults` number of backups, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000; model default `1000` | The maximum number of resource list items to be returned. |

Response (`ListSearchResultExportJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobs` | list<[ExportJobSummary](shapes-1.md#exportjobsummary)> | body |  | The operation returns the included export jobs. |
| `NextToken` | string | body |  | The next item following a partial list of returned backups included in a search job.<br>For example, if a request is made to return `MaxResults` number of backups, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `ListTagsForResource`

- This operation returns the tags for a resource type.
- HTTP: `GET /tags/{ResourceArn}`
- CLI: `aws backupsearch list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `backupsearch`)
- IAM actions: `backup-search:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the resource.> |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | List of tags returned by the operation. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartSearchJob`

- This operation creates a search job which returns recovery points filtered by SearchScope and items filtered by ItemFilters.<br>You can optionally include ClientToken, EncryptionKeyArn, Name, and/or Tags.
- HTTP: `PUT /search-jobs` (success 200)
- CLI: `aws backupsearch start-search-job`
- boto3: `start_search_job` (client `backupsearch`)
- IAM actions: `backup-search:StartSearchJob`, `backup-search:TagResource`
- Idempotent

Request (`StartSearchJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Tags` | map<string, string> | body | no |  | List of tags returned by the operation. |
| `Name` | string | body | no | length ..500 | Include alphanumeric characters to create a name for this search job. |
| `EncryptionKeyArn` | string | body | no |  | The encryption key for the specified search job. |
| `ClientToken` | string | body | no |  | Include this parameter to allow multiple identical calls for idempotency.<br>A client token is valid for 8 hours after the first request that uses it is completed. After this time, any request with the same token is treated as a new request. |
| `SearchScope` | [SearchScope](shapes-1.md#searchscope) | body | yes |  | This object can contain BackupResourceTypes, BackupResourceArns, BackupResourceCreationTime, BackupResourceTags, and SourceResourceArns to filter the recovery points returned by the search job. |
| `ItemFilters` | [ItemFilters](shapes-1.md#itemfilters) | body | no |  | Item Filters represent all input item properties specified when the search was created.<br>Contains either EBSItemFilters or S3ItemFilters |

Response (`StartSearchJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SearchJobArn` | string | body |  | The unique string that identifies the Amazon Resource Name (ARN) of the specified search job. |
| `CreationTime` | timestamp | body |  | The date and time that a job was created, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `SearchJobIdentifier` | string | body |  | The unique string that specifies the search job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `StartSearchResultExportJob`

- This operations starts a job to export the results of search job to a designated S3 bucket.
- HTTP: `PUT /export-search-jobs` (success 200)
- CLI: `aws backupsearch start-search-result-export-job`
- boto3: `start_search_result_export_job` (client `backupsearch`)
- IAM actions: `backup-search:StartSearchResultExportJob`, `backup-search:TagResource`, `iam:PassRole`
- Idempotent

Request (`StartSearchResultExportJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SearchJobIdentifier` | string | body | yes |  | The unique string that specifies the search job. |
| `ExportSpecification` | [ExportSpecification](shapes-1.md#exportspecification) | body | yes |  | This specification contains a required string of the destination bucket; optionally, you can include the destination prefix. |
| `ClientToken` | string | body | no |  | Include this parameter to allow multiple identical calls for idempotency.<br>A client token is valid for 8 hours after the first request that uses it is completed. After this time, any request with the same token is treated as a new request. |
| `Tags` | map<string, string> | body | no |  | Optional tags to include. A tag is a key-value pair you can use to manage, filter, and search for your resources. Allowed characters include UTF-8 letters, numbers, spaces, and the following characters: + - = . \_ : /. |
| `RoleArn` | string | body | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov):iam::[a-z0-9-]+:role/(.+)$` | This parameter specifies the role ARN used to start the search results export jobs. |

Response (`StartSearchResultExportJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobArn` | string | body |  | This is the unique ARN (Amazon Resource Name) that belongs to the new export job. |
| `ExportJobIdentifier` | string | body |  | This is the unique identifier that specifies the new export job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `StopSearchJob`

- This operations ends a search job.<br>Only a search job with a status of `RUNNING` can be stopped.
- HTTP: `PUT /search-jobs/{SearchJobIdentifier}/actions/cancel` (success 200)
- CLI: `aws backupsearch stop-search-job`
- boto3: `stop_search_job` (client `backupsearch`)
- IAM actions: `backup-search:StopSearchJob`
- Idempotent

Request (`StopSearchJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SearchJobIdentifier` | string | uri | yes |  | The unique string that specifies the search job. |

Response (`StopSearchJobOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- This operation puts tags on the resource you indicate.
- HTTP: `POST /tags/{ResourceArn}`
- CLI: `aws backupsearch tag-resource`
- boto3: `tag_resource` (client `backupsearch`)
- IAM actions: `backup-search:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the resource.<br>This is the resource that will have the indicated tags. |
| `Tags` | map<string, string> | body | yes |  | Required tags to include. A tag is a key-value pair you can use to manage, filter, and search for your resources. Allowed characters include UTF-8 letters, numbers, spaces, and the following characters: + - = . \_ : /. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- This operation removes tags from the specified resource.
- HTTP: `DELETE /tags/{ResourceArn}`
- CLI: `aws backupsearch untag-resource`
- boto3: `untag_resource` (client `backupsearch`)
- IAM actions: `backup-search:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the resource where you want to remove tags. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | This required parameter contains the tag keys you want to remove from the source. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backupsearch/service/2018-05-10/backupsearch-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backupsearch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/backupsearch/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backupsearch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
