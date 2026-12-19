---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json
---

# Amazon Timestream Write operations (timestream-write)

## Signature / Usage

Operations of `timestream-write` (sdkId `Timestream Write`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateBatchLoadTask`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Timestream_20181101.CreateBatchLoadTask
```

## Options / Props

### `CreateBatchLoadTask`

- Creates a new Timestream batch load task. A batch load task processes data from a CSV source in an S3 location and writes to a Timestream table. A mapping from source to target is defined in a batch load task. Errors and events are written to a report at an S3 location. For the report, if the KMS key is not specified, the report will be encrypted with an S3 managed key when `SSE_S3` is the option. Otherwise an error is thrown. For more information, see [Amazon Web Services managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html). For details, see [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.create-batch-load.html).
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.CreateBatchLoadTask`
- CLI: `aws timestream-write create-batch-load-task`
- boto3: `create_batch_load_task` (client `timestream-write`)
- IAM actions: `timestream:CreateBatchLoadTask`, `timestream:WriteRecords`

Request (`CreateBatchLoadTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; sensitive |  |
| `DataModelConfiguration` | [DataModelConfiguration](shapes-1.md#datamodelconfiguration) | no |  |  |
| `DataSourceConfiguration` | [DataSourceConfiguration](shapes-1.md#datasourceconfiguration) | yes |  | Defines configuration details about the data source for a batch load task. |
| `ReportConfiguration` | [ReportConfiguration](shapes-1.md#reportconfiguration) | yes |  |  |
| `TargetDatabaseName` | string | yes | pattern `^[a-zA-Z0-9_.-]+$` | Target Timestream database for a batch load task. |
| `TargetTableName` | string | yes | pattern `^[a-zA-Z0-9_.-]+$` | Target Timestream table for a batch load task. |
| `RecordVersion` | long | no |  |  |

Response (`CreateBatchLoadTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskId` | string | length 3..32; pattern `^[A-Z0-9]+$` | The ID of the batch load task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDatabase`

- Creates a new Timestream database. If the KMS key is not specified, the database will be encrypted with a Timestream managed KMS key located in your account. For more information, see [Amazon Web Services managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html). For details, see [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.create-db.html).
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.CreateDatabase`
- CLI: `aws timestream-write create-database`
- boto3: `create_database` (client `timestream-write`)
- IAM actions: `timestream:CreateDatabase`, `timestream:TagResource`

Request (`CreateDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | pattern `^[a-zA-Z0-9_.-]+$` | The name of the Timestream database. |
| `KmsKeyId` | string | no | length 1..2048 | The KMS key for the database. If the KMS key is not specified, the database will be encrypted with a Timestream managed KMS key located in your account. For more information, see [Amazon Web Services managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of key-value pairs to label the table. |

Response (`CreateDatabaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Database` | [Database](shapes-1.md#database) |  | The newly created Timestream database. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTable`

- Adds a new table to an existing database in your account. In an Amazon Web Services account, table names must be at least unique within each Region if they are in the same database. You might have identical table names in the same Region if the tables are in separate databases. While creating the table, you must specify the table name, database name, and the retention properties. [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html). See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.create-table.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.CreateTable`
- CLI: `aws timestream-write create-table`
- boto3: `create_table` (client `timestream-write`)
- IAM actions: `timestream:CreateTable`, `timestream:TagResource`

Request (`CreateTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes | pattern `^[a-zA-Z0-9_.-]+$` | The name of the Timestream database. |
| `TableName` | string | yes | pattern `^[a-zA-Z0-9_.-]+$` | The name of the Timestream table. |
| `RetentionProperties` | [RetentionProperties](shapes-1.md#retentionproperties) | no |  | The duration for which your time-series data must be stored in the memory store and the magnetic store. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of key-value pairs to label the table. |
| `MagneticStoreWriteProperties` | [MagneticStoreWriteProperties](shapes-1.md#magneticstorewriteproperties) | no |  | Contains properties to set on the table when enabling magnetic store writes. |
| `Schema` | [Schema](shapes-1.md#schema) | no |  | The schema of the table. |

Response (`CreateTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Table` | [Table](shapes-1.md#table) |  | The newly created Timestream table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDatabase`

- Deletes a given Timestream database. This is an irreversible operation. After a database is deleted, the time-series data from its tables cannot be recovered.<br>Note:<br>All tables in the database must be deleted first, or a ValidationException error will be thrown.<br>Due to the nature of distributed retries, the operation can return either success or a ResourceNotFoundException. Clients should consider them equivalent.<br>See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.delete-db.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DeleteDatabase`
- CLI: `aws timestream-write delete-database`
- boto3: `delete_database` (client `timestream-write`)
- IAM actions: `timestream:DeleteDatabase`

Request (`DeleteDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the Timestream database to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTable`

- Deletes a given Timestream table. This is an irreversible operation. After a Timestream database table is deleted, the time-series data stored in the table cannot be recovered.<br>Note:<br>Due to the nature of distributed retries, the operation can return either success or a ResourceNotFoundException. Clients should consider them equivalent.<br>See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.delete-table.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DeleteTable`
- CLI: `aws timestream-write delete-table`
- boto3: `delete_table` (client `timestream-write`)
- IAM actions: `timestream:DeleteTable`

Request (`DeleteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the database where the Timestream database is to be deleted. |
| `TableName` | string | yes |  | The name of the Timestream table to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeBatchLoadTask`

- Returns information about the batch load task, including configurations, mappings, progress, and other details. [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html). See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.describe-batch-load.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DescribeBatchLoadTask`
- CLI: `aws timestream-write describe-batch-load-task`
- boto3: `describe_batch_load_task` (client `timestream-write`)
- IAM actions: `timestream:DescribeBatchLoadTask`

Request (`DescribeBatchLoadTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | yes | length 3..32; pattern `^[A-Z0-9]+$` | The ID of the batch load task. |

Response (`DescribeBatchLoadTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BatchLoadTaskDescription` | [BatchLoadTaskDescription](shapes-1.md#batchloadtaskdescription) |  | Description of the batch load task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeDatabase`

- Returns information about the database, including the database name, time that the database was created, and the total number of tables found within the database. [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html). See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.describe-db.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DescribeDatabase`
- CLI: `aws timestream-write describe-database`
- boto3: `describe_database` (client `timestream-write`)
- IAM actions: `timestream:DescribeDatabase`

Request (`DescribeDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the Timestream database. |

Response (`DescribeDatabaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Database` | [Database](shapes-1.md#database) |  | The name of the Timestream table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeEndpoints`

- Returns a list of available endpoints to make Timestream API calls against. This API operation is available through both the Write and Query APIs.<br>Because the Timestream SDKs are designed to transparently work with the service’s architecture, including the management and mapping of the service endpoints, we don't recommend that you use this API operation unless:<br>- You are using [VPC endpoints (Amazon Web Services PrivateLink) with Timestream](https://docs.aws.amazon.com/timestream/latest/developerguide/VPCEndpoints)<br>- Your application uses a programming language that does not yet have SDK support<br>- You require better control over the client-side implementation<br>For detailed information on how and when to use and implement DescribeEndpoints, see [The Endpoint Discovery Pattern](https://docs.aws.amazon.com/timestream/latest/developerguide/Using.API.html#Using-API.endpoint-discovery).
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DescribeEndpoints`
- CLI: `aws timestream-write describe-endpoints`
- boto3: `describe_endpoints` (client `timestream-write`)
- IAM actions: `timestream:DescribeEndpoints`

Request (`DescribeEndpointsRequest`):

(no members)

Response (`DescribeEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoints` | list<[Endpoint](shapes-1.md#endpoint)> |  | An `Endpoints` object is returned when a `DescribeEndpoints` request is made. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeTable`

- Returns information about the table, including the table name, database name, retention duration of the memory store and the magnetic store. [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html). See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.describe-table.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.DescribeTable`
- CLI: `aws timestream-write describe-table`
- boto3: `describe_table` (client `timestream-write`)
- IAM actions: `timestream:DescribeTable`

Request (`DescribeTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the Timestream database. |
| `TableName` | string | yes |  | The name of the Timestream table. |

Response (`DescribeTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Table` | [Table](shapes-1.md#table) |  | The Timestream table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListBatchLoadTasks`

- Provides a list of batch load tasks, along with the name, status, when the task is resumable until, and other details. See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.list-batch-load-tasks.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ListBatchLoadTasks`
- CLI: `aws timestream-write list-batch-load-tasks`
- boto3: `list_batch_load_tasks` (client `timestream-write`)
- IAM actions: `timestream:ListBatchLoadTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListBatchLoadTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token to specify where to start paginating. This is the NextToken from a previously truncated response. |
| `MaxResults` | integer | no | range 1..100 | The total number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |
| `TaskStatus` | [BatchLoadStatus](shapes-1.md#batchloadstatus) | no |  | Status of the batch load task. |

Response (`ListBatchLoadTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | A token to specify where to start paginating. Provide the next ListBatchLoadTasksRequest. |
| `BatchLoadTasks` | list<[BatchLoadTask](shapes-1.md#batchloadtask)> |  | A list of batch load task details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDatabases`

- Returns a list of your Timestream databases. [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html). See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.list-db.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ListDatabases`
- CLI: `aws timestream-write list-databases`
- boto3: `list_databases` (client `timestream-write`)
- IAM actions: `timestream:ListDatabases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDatabasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The pagination token. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |
| `MaxResults` | integer | no | range 1..20 | The total number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |

Response (`ListDatabasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Databases` | list<[Database](shapes-1.md#database)> |  | A list of database names. |
| `NextToken` | string |  | The pagination token. This parameter is returned when the response is truncated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTables`

- Provides a list of tables, along with the name, status, and retention properties of each table. See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.list-table.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ListTables`
- CLI: `aws timestream-write list-tables`
- boto3: `list_tables` (client `timestream-write`)
- IAM actions: `timestream:ListTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no |  | The name of the Timestream database. |
| `NextToken` | string | no |  | The pagination token. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |
| `MaxResults` | integer | no | range 1..20 | The total number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation. |

Response (`ListTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tables` | list<[Table](shapes-1.md#table)> |  | A list of tables. |
| `NextToken` | string |  | A token to specify where to start paginating. This is the NextToken from a previously truncated response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all tags on a Timestream resource.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ListTagsForResource`
- CLI: `aws timestream-write list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `timestream-write`)
- IAM actions: `timestream:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Timestream resource with tags to be listed. This value is an Amazon Resource Name (ARN). |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags currently associated with the Timestream resource. |

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ResumeBatchLoadTask`

- (no description in the model)
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.ResumeBatchLoadTask`
- CLI: `aws timestream-write resume-batch-load-task`
- boto3: `resume_batch_load_task` (client `timestream-write`)
- IAM actions: `timestream:ResumeBatchLoadTask`

Request (`ResumeBatchLoadTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | yes | length 3..32; pattern `^[A-Z0-9]+$` | The ID of the batch load task to resume. |

Response (`ResumeBatchLoadTaskResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates a set of tags with a Timestream resource. You can then activate these user-defined tags so that they appear on the Billing and Cost Management console for cost allocation tracking.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.TagResource`
- CLI: `aws timestream-write tag-resource`
- boto3: `tag_resource` (client `timestream-write`)
- IAM actions: `timestream:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | Identifies the Timestream resource to which tags should be added. This value is an Amazon Resource Name (ARN). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to be assigned to the Timestream resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the association of tags from a Timestream resource.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.UntagResource`
- CLI: `aws timestream-write untag-resource`
- boto3: `untag_resource` (client `timestream-write`)
- IAM actions: `timestream:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Timestream resource that the tags will be removed from. This value is an Amazon Resource Name (ARN). |
| `TagKeys` | list<string> | yes | length 0..200 | A list of tags keys. Existing tags of the resource whose keys are members of this list will be removed from the Timestream resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDatabase`

- Modifies the KMS key for an existing database. While updating the database, you must specify the database name and the identifier of the new KMS key to be used (`KmsKeyId`). If there are any concurrent `UpdateDatabase` requests, first writer wins.<br>See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.update-db.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.UpdateDatabase`
- CLI: `aws timestream-write update-database`
- boto3: `update_database` (client `timestream-write`)
- IAM actions: `timestream:UpdateDatabase`

Request (`UpdateDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the database. |
| `KmsKeyId` | string | yes | length 1..2048 | The identifier of the new KMS key (`KmsKeyId`) to be used to encrypt the data stored in the database. If the `KmsKeyId` currently registered with the database is the same as the `KmsKeyId` in the request, there will not be any update.<br>You can specify the `KmsKeyId` using any of the following:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-1:111122223333:alias/ExampleAlias` |

Response (`UpdateDatabaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Database` | [Database](shapes-1.md#database) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTable`

- Modifies the retention duration of the memory store and magnetic store for your Timestream table. Note that the change in retention duration takes effect immediately. For example, if the retention period of the memory store was initially set to 2 hours and then changed to 24 hours, the memory store will be capable of holding 24 hours of data, but will be populated with 24 hours of data 22 hours after this change was made. Timestream does not retrieve data from the magnetic store to populate the memory store.<br>See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.update-table.html) for details.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.UpdateTable`
- CLI: `aws timestream-write update-table`
- boto3: `update_table` (client `timestream-write`)
- IAM actions: `timestream:UpdateTable`

Request (`UpdateTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the Timestream database. |
| `TableName` | string | yes |  | The name of the Timestream table. |
| `RetentionProperties` | [RetentionProperties](shapes-1.md#retentionproperties) | no |  | The retention duration of the memory store and the magnetic store. |
| `MagneticStoreWriteProperties` | [MagneticStoreWriteProperties](shapes-1.md#magneticstorewriteproperties) | no |  | Contains properties to set on the table when enabling magnetic store writes. |
| `Schema` | [Schema](shapes-1.md#schema) | no |  | The schema of the table. |

Response (`UpdateTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Table` | [Table](shapes-1.md#table) |  | The updated Timestream table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `WriteRecords`

- Enables you to write your time-series data into Timestream. You can specify a single data point or a batch of data points to be inserted into the system. Timestream offers you a flexible schema that auto detects the column names and data types for your Timestream tables based on the dimension names and data types of the data points you specify when invoking writes into the database.<br>Timestream supports eventual consistency read semantics. This means that when you query data immediately after writing a batch of data into Timestream, the query results might not reflect the results of a recently completed write operation. The results may also include some stale data. If you repeat the query request after a short time, the results should return the latest data. [Service quotas apply](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html).<br>See [code sample](https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.write.html) for details.<br>Upserts<br>You can use the `Version` parameter in a `WriteRecords` request to update data points. Timestream tracks a version number with each record. `Version` defaults to `1` when it's not specified for the record in the request. Timestream updates an existing record’s measure value along with its `Version` when it receives a write request with a higher `Version` number for that record. When it receives an update request where the measure value is the same as that of the existing record, Timestream still updates `Version`, if it is greater than the existing value of `Version`. You can update a data point as many times as desired, as long as the value of `Version` continuously increases.<br>For example, suppose you write a new record without indicating `Version` in the request. Timestream stores this record, and set `Version` to `1`. Now, suppose you try to update this record with a `WriteRecords` request of the same record with a different measure value but, like before, do not provide `Version`. In this case, Timestream will reject this update with a `RejectedRecordsException` since the updated record’s version is not greater than the existing value of Version.<br>However, if you were to resend the update request with `Version` set to `2`, Timestream would then succeed in updating the record’s value, and the `Version` would be set to `2`. Next, suppose you sent a `WriteRecords` request with this same record and an identical measure value, but with `Version` set to `3`. In this case, Timestream would only update `Version` to `3`. Any further updates would need to send a version number greater than `3`, or the update requests would receive a `RejectedRecordsException`.
- HTTP: `POST /` with `X-Amz-Target: Timestream_20181101.WriteRecords`
- CLI: `aws timestream-write write-records`
- boto3: `write_records` (client `timestream-write`)
- IAM actions: `timestream:WriteRecords`

Request (`WriteRecordsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | yes |  | The name of the Timestream database. |
| `TableName` | string | yes |  | The name of the Timestream table. |
| `CommonAttributes` | [Record](shapes-1.md#record) | no |  | A record that contains the common measure, dimension, time, and version attributes shared across all the records in the request. The measure and dimension attributes specified will be merged with the measure and dimension attributes in the records object when the data is written into Timestream. Dimensions may not overlap, or a `ValidationException` will be thrown. In other words, a record must contain dimensions with unique names. |
| `Records` | list<[Record](shapes-1.md#record)> | yes | length 1..100 | An array of records that contain the unique measure, dimension, time, and version attributes for each time-series data point. |

Response (`WriteRecordsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordsIngested` | [RecordsIngested](shapes-1.md#recordsingested) |  | Information on the records ingested by this request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`RejectedRecordsException`](shapes-1.md#rejectedrecordsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ResumeBatchLoadTask`: `timestream:ResumeBatchLoadTask` (linked to https://docs.aws.amazon.com/timestream/latest/developerguide/API_ResumeBatchLoadTask.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/timestream-write/2018-11-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/timestream-write/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
