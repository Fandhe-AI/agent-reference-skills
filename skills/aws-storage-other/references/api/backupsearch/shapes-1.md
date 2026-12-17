---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backupsearch/service/2018-05-10/backupsearch-2018-05-10.json
---

# AWS Backup Search data types (backupsearch)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `backupsearch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backupsearch/service/2018-05-10/backupsearch-2018-05-10.json#L728-L741 (shape `ExportSpecification`, lines 728-741 of the model file, verbatim):

```json
    "com.amazonaws.backupsearch#ExportSpecification": {
      "type": "union",
      "members": {
        "s3ExportSpecification": {
          "target": "com.amazonaws.backupsearch#S3ExportSpecification",
          "traits": {
            "smithy.api#documentation": "<p>This specifies the destination Amazon S3 bucket for the export job. And, if included, it also specifies the destination prefix.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>This contains the export specification object.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | User does not have sufficient access to perform this action. |

### BackupCreationTimeFilter

- Kind: structure
- This filters by recovery points within the CreatedAfter and CreatedBefore timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | This timestamp includes recovery points only created after the specified time. |
| `CreatedBefore` | timestamp | no |  | This timestamp includes recovery points only created before the specified time. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This exception occurs when a conflict with a previous successful operation is detected. This generally occurs when the previous operation did not have time to propagate to the host serving the current request.<br>A retry (with appropriate backoff logic) is the recommended response to this exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Updating or deleting a resource can cause an inconsistent state. |
| `resourceId` | string | yes |  | Identifier of the resource affected. |
| `resourceType` | string | yes |  | Type of the resource affected. |

### CurrentSearchProgress

- Kind: structure
- This contains information results retrieved from a search job that may not have completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointsScannedCount` | integer | no |  | This number is the sum of all backups that have been scanned so far during a search job. |
| `ItemsScannedCount` | long | no |  | This number is the sum of all items that have been scanned so far during a search job. |
| `ItemsMatchedCount` | long | no |  | This number is the sum of all items that match the item filters in a search job in progress. |

### EBSItemFilter

- Kind: structure
- This contains arrays of objects, which may include CreationTimes time condition objects, FilePaths string objects, LastModificationTimes time condition objects,

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilePaths` | list<[StringCondition](shapes-1.md#stringcondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one file path is included, the results will return only items that match the file path.<br>If more than one file path is included, the results will return all items that match any of the file paths. |
| `Sizes` | list<[LongCondition](shapes-1.md#longcondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one is included, the results will return only items that match.<br>If more than one is included, the results will return all items that match any of the included values. |
| `CreationTimes` | list<[TimeCondition](shapes-1.md#timecondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one is included, the results will return only items that match.<br>If more than one is included, the results will return all items that match any of the included values. |
| `LastModificationTimes` | list<[TimeCondition](shapes-1.md#timecondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one is included, the results will return only items that match.<br>If more than one is included, the results will return all items that match any of the included values. |

### EBSResultItem

- Kind: structure
- These are the items returned in the results of a search of Amazon EBS backup metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupResourceArn` | string | no |  | These are one or more items in the results that match values for the Amazon Resource Name (ARN) of recovery points returned in a search of Amazon EBS backup metadata. |
| `SourceResourceArn` | string | no |  | These are one or more items in the results that match values for the Amazon Resource Name (ARN) of source resources returned in a search of Amazon EBS backup metadata. |
| `BackupVaultName` | string | no |  | The name of the backup vault. |
| `FileSystemIdentifier` | string | no |  | These are one or more items in the results that match values for file systems returned in a search of Amazon EBS backup metadata. |
| `FilePath` | string | no | sensitive | These are one or more items in the results that match values for file paths returned in a search of Amazon EBS backup metadata. |
| `FileSize` | long | no |  | These are one or more items in the results that match values for file sizes returned in a search of Amazon EBS backup metadata. |
| `CreationTime` | timestamp | no |  | These are one or more items in the results that match values for creation times returned in a search of Amazon EBS backup metadata. |
| `LastModifiedTime` | timestamp | no |  | These are one or more items in the results that match values for Last Modified Time returned in a search of Amazon EBS backup metadata. |

### ExportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### ExportJobSummary

- Kind: structure
- This is the summary of an export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportJobIdentifier` | string | yes |  | This is the unique string that identifies a specific export job. |
| `ExportJobArn` | string | no |  | This is the unique ARN (Amazon Resource Name) that belongs to the new export job. |
| `Status` | [ExportJobStatus](shapes-1.md#exportjobstatus) | no |  | The status of the export job is one of the following:<br>`CREATED`; `RUNNING`; `FAILED`; or `COMPLETED`. |
| `CreationTime` | timestamp | no |  | This is a timestamp of the time the export job was created. |
| `CompletionTime` | timestamp | no |  | This is a timestamp of the time the export job compeleted. |
| `StatusMessage` | string | no |  | A status message is a string that is returned for an export job.<br>A status message is included for any status other than `COMPLETED` without issues. |
| `SearchJobArn` | string | no |  | The unique string that identifies the Amazon Resource Name (ARN) of the specified search job. |

### ExportSpecification

- Kind: union
- This contains the export specification object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3ExportSpecification` | [S3ExportSpecification](shapes-1.md#s3exportspecification) | no |  | This specifies the destination Amazon S3 bucket for the export job. And, if included, it also specifies the destination prefix. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Unexpected error during processing of request. |
| `retryAfterSeconds` | integer | no |  | Retry the call after number of seconds. |

### ItemFilters

- Kind: structure
- Item Filters represent all input item properties specified when the search was created.<br>Contains either EBSItemFilters or S3ItemFilters

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ItemFilters` | list<[S3ItemFilter](shapes-1.md#s3itemfilter)> | no | length 0..10 | This array can contain CreationTimes, ETags, ObjectKeys, Sizes, or VersionIds objects. |
| `EBSItemFilters` | list<[EBSItemFilter](shapes-1.md#ebsitemfilter)> | no | length 0..10 | This array can contain CreationTimes, FilePaths, LastModificationTimes, or Sizes objects. |

### LongCondition

- Kind: structure
- The long condition contains a `Value` and can optionally contain an `Operator`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | yes |  | The value of an item included in one of the search item filters. |
| `Operator` | [LongConditionOperator](shapes-1.md#longconditionoperator) | no | model default `"EQUALS_TO"` | A string that defines what values will be returned.<br>If this is included, avoid combinations of operators that will return all possible values. For example, including both `EQUALS_TO` and `NOT_EQUALS_TO` with a value of `4` will return all values. |

### LongConditionOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS_TO` |  |
| `NOT_EQUALS_TO` |  |
| `LESS_THAN_EQUAL_TO` |  |
| `GREATER_THAN_EQUAL_TO` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource was not found for this request.<br>Confirm the resource information, such as the ARN or type is correct and exists, then retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Request references a resource which does not exist. |
| `resourceId` | string | yes |  | Hypothetical identifier of the resource affected. |
| `resourceType` | string | yes |  | Hypothetical type of the resource affected. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `EBS` |  |

### ResultItem

- Kind: union
- This is an object representing the item returned in the results of a search for a specific resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ResultItem` | [S3ResultItem](shapes-1.md#s3resultitem) | no |  | These are items returned in the search results of an Amazon S3 search. |
| `EBSResultItem` | [EBSResultItem](shapes-1.md#ebsresultitem) | no |  | These are items returned in the search results of an Amazon EBS search. |

### S3ExportSpecification

- Kind: structure
- This specification contains a required string of the destination bucket; optionally, you can include the destination prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationBucket` | string | yes |  | This specifies the destination Amazon S3 bucket for the export job. |
| `DestinationPrefix` | string | no |  | This specifies the prefix for the destination Amazon S3 bucket for the export job. |

### S3ItemFilter

- Kind: structure
- This contains arrays of objects, which may include ObjectKeys, Sizes, CreationTimes, VersionIds, and/or Etags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectKeys` | list<[StringCondition](shapes-1.md#stringcondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one value is included, the results will return only items that match the value.<br>If more than one value is included, the results will return all items that match any of the values. |
| `Sizes` | list<[LongCondition](shapes-1.md#longcondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one value is included, the results will return only items that match the value.<br>If more than one value is included, the results will return all items that match any of the values. |
| `CreationTimes` | list<[TimeCondition](shapes-1.md#timecondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one value is included, the results will return only items that match the value.<br>If more than one value is included, the results will return all items that match any of the values. |
| `VersionIds` | list<[StringCondition](shapes-1.md#stringcondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one value is included, the results will return only items that match the value.<br>If more than one value is included, the results will return all items that match any of the values. |
| `ETags` | list<[StringCondition](shapes-1.md#stringcondition)> | no | length 1..10 | You can include 1 to 10 values.<br>If one value is included, the results will return only items that match the value.<br>If more than one value is included, the results will return all items that match any of the values. |

### S3ResultItem

- Kind: structure
- These are the items returned in the results of a search of Amazon S3 backup metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupResourceArn` | string | no |  | These are items in the returned results that match recovery point Amazon Resource Names (ARN) input during a search of Amazon S3 backup metadata. |
| `SourceResourceArn` | string | no |  | These are items in the returned results that match source Amazon Resource Names (ARN) input during a search of Amazon S3 backup metadata. |
| `BackupVaultName` | string | no |  | The name of the backup vault. |
| `ObjectKey` | string | no | sensitive | This is one or more items returned in the results of a search of Amazon S3 backup metadata that match the values input for object key. |
| `ObjectSize` | long | no |  | These are items in the returned results that match values for object size(s) input during a search of Amazon S3 backup metadata. |
| `CreationTime` | timestamp | no |  | These are one or more items in the returned results that match values for item creation time input during a search of Amazon S3 backup metadata. |
| `ETag` | string | no |  | These are one or more items in the returned results that match values for ETags input during a search of Amazon S3 backup metadata. |
| `VersionId` | string | no |  | These are one or more items in the returned results that match values for version IDs input during a search of Amazon S3 backup metadata. |

### SearchJobBackupsResult

- Kind: structure
- This contains the information about recovery points returned in results of a search job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SearchJobState](shapes-1.md#searchjobstate) | no |  | This is the status of the search job backup result. |
| `StatusMessage` | string | no |  | This is the status message included with the results. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | This is the resource type of the search. |
| `BackupResourceArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the backup resources. |
| `SourceResourceArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the source resources. |
| `IndexCreationTime` | timestamp | no |  | This is the creation time of the backup index. |
| `BackupCreationTime` | timestamp | no |  | This is the creation time of the backup (recovery point). |

### SearchJobState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `FAILED` |  |

### SearchJobSummary

- Kind: structure
- This is information pertaining to a search job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchJobIdentifier` | string | no |  | The unique string that specifies the search job. |
| `SearchJobArn` | string | no |  | The unique string that identifies the Amazon Resource Name (ARN) of the specified search job. |
| `Name` | string | no |  | This is the name of the search job. |
| `Status` | [SearchJobState](shapes-1.md#searchjobstate) | no |  | This is the status of the search job. |
| `CreationTime` | timestamp | no |  | This is the creation time of the search job. |
| `CompletionTime` | timestamp | no |  | This is the completion time of the search job. |
| `SearchScopeSummary` | [SearchScopeSummary](shapes-1.md#searchscopesummary) | no |  | Returned summary of the specified search job scope, including:<br>- TotalBackupsToScanCount, the number of recovery points returned by the search.<br>- TotalItemsToScanCount, the number of items returned by the search. |
| `StatusMessage` | string | no |  | A status message will be returned for either a earch job with a status of `ERRORED` or a status of `COMPLETED` jobs with issues.<br>For example, a message may say that a search contained recovery points unable to be scanned because of a permissions issue. |

### SearchScope

- Kind: structure
- The search scope is all backup properties input into a search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupResourceTypes` | list<[ResourceType](shapes-1.md#resourcetype)> | yes | length 1..1 | The resource types included in a search.<br>Eligible resource types include S3 and EBS. |
| `BackupResourceCreationTime` | [BackupCreationTimeFilter](shapes-1.md#backupcreationtimefilter) | no |  | This is the time a backup resource was created. |
| `SourceResourceArns` | list<string> | no | length 0..50 | The Amazon Resource Name (ARN) that uniquely identifies the source resources. |
| `BackupResourceArns` | list<string> | no | length 0..50 | The Amazon Resource Name (ARN) that uniquely identifies the backup resources. |
| `BackupResourceTags` | map<string, string> | no |  | These are one or more tags on the backup (recovery point). |

### SearchScopeSummary

- Kind: structure
- The summary of the specified search job scope, including:<br>- TotalBackupsToScanCount, the number of recovery points returned by the search.<br>- TotalItemsToScanCount, the number of items returned by the search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalRecoveryPointsToScanCount` | integer | no |  | This is the count of the total number of backups that will be scanned in a search. |
| `TotalItemsToScanCount` | long | no |  | This is the count of the total number of items that will be scanned in a search. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request denied due to exceeding the quota limits permitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | This request was not successful due to a service quota exceeding limits. |
| `resourceId` | string | yes |  | Identifier of the resource. |
| `resourceType` | string | yes |  | Type of resource. |
| `serviceCode` | string | yes |  | This is the code unique to the originating service with the quota. |
| `quotaCode` | string | yes |  | This is the code specific to the quota type. |

### StringCondition

- Kind: structure
- This contains the value of the string and can contain one or more operators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes |  | The value of the string. |
| `Operator` | [StringConditionOperator](shapes-1.md#stringconditionoperator) | no | model default `"EQUALS_TO"` | A string that defines what values will be returned.<br>If this is included, avoid combinations of operators that will return all possible values. For example, including both `EQUALS_TO` and `NOT_EQUALS_TO` with a value of `4` will return all values. |

### StringConditionOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS_TO` |  |
| `NOT_EQUALS_TO` |  |
| `CONTAINS` |  |
| `DOES_NOT_CONTAIN` |  |
| `BEGINS_WITH` |  |
| `ENDS_WITH` |  |
| `DOES_NOT_BEGIN_WITH` |  |
| `DOES_NOT_END_WITH` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Request was unsuccessful due to request throttling. |
| `serviceCode` | string | no |  | This is the code unique to the originating service. |
| `quotaCode` | string | no |  | This is the code unique to the originating service with the quota. |
| `retryAfterSeconds` | integer | no |  | Retry the call after number of seconds. |

### TimeCondition

- Kind: structure
- A time condition denotes a creation time, last modification time, or other time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | timestamp | yes |  | This is the timestamp value of the time condition. |
| `Operator` | [TimeConditionOperator](shapes-1.md#timeconditionoperator) | no | model default `"EQUALS_TO"` | A string that defines what values will be returned.<br>If this is included, avoid combinations of operators that will return all possible values. For example, including both `EQUALS_TO` and `NOT_EQUALS_TO` with a value of `4` will return all values. |

### TimeConditionOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS_TO` |  |
| `NOT_EQUALS_TO` |  |
| `LESS_THAN_EQUAL_TO` |  |
| `GREATER_THAN_EQUAL_TO` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The input fails to satisfy the constraints specified by an Amazon service. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backupsearch/service/2018-05-10/backupsearch-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
