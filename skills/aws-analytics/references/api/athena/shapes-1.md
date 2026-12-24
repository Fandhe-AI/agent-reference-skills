---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/athena/service/2017-05-18/athena-2017-05-18.json
---

# Amazon Athena data types (athena)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `athena`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/athena/service/2017-05-18/athena-2017-05-18.json#L1510-L1520 (shape `AuthenticationType`, lines 1510-1520 of the model file, verbatim):

```json
    "com.amazonaws.athena#AuthenticationType": {
      "type": "enum",
      "members": {
        "DIRECTORY_IDENTITY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DIRECTORY_IDENTITY"
          }
        }
      }
    },
```

## Options / Props

### AclConfiguration

- Kind: structure
- Indicates that an Amazon S3 canned ACL should be set to control ownership of stored query results, including data files inserted by Athena as the result of statements like CTAS or INSERT INTO. When Athena stores query results in Amazon S3, the canned ACL is set with the `x-amz-acl` request header. For more information about S3 Object Ownership, see [Object Ownership settings](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html#object-ownership-overview) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3AclOption` | [S3AclOption](shapes-1.md#s3acloption) | yes |  | The Amazon S3 canned ACL that Athena should specify when storing query results, including data files inserted by Athena as the result of statements like CTAS or INSERT INTO. Currently the only supported canned ACL is `BUCKET_OWNER_FULL_CONTROL`. If a query runs in a workgroup and the workgroup overrides client-side settings, then the Amazon S3 canned ACL specified in the workgroup's settings is used for all queries that run in the workgroup. For more information about Amazon S3 canned ACLs, see [Canned ACL](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html#canned-acl) in the Amazon S3 User Guide. |

### ApplicationDPUSizes

- Kind: structure
- Contains the application runtime IDs and their supported DPU sizes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationRuntimeId` | string | no | length 1..128 | The name of the supported application runtime (for example, `Athena notebook version 1`). |
| `SupportedDPUSizes` | list<integer> | no |  | A list of the supported DPU sizes that the application runtime supports. |

### AthenaError

- Kind: structure
- Provides information about an Athena query error. The `AthenaError` feature provides standardized error information to help you understand failed queries and take steps after a query failure occurs. `AthenaError` includes an `ErrorCategory` field that specifies whether the cause of the failed query is due to system error, user error, or other error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCategory` | integer | no | range 1..3 | An integer value that specifies the category of a query failure error. The following list shows the category for each integer value.<br>1 - System<br>2 - User<br>3 - Other |
| `ErrorType` | integer | no | range 0..9999 | An integer value that provides specific information about an Athena query error. For the meaning of specific values, see the [Error Type Reference](https://docs.aws.amazon.com/athena/latest/ug/error-reference.html#error-reference-error-type-reference) in the Amazon Athena User Guide. |
| `Retryable` | boolean | no | model default `false` | True if the query might succeed if resubmitted. |
| `ErrorMessage` | string | no |  | Contains a short description of the error that occurred. |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `DIRECTORY_IDENTITY` |  |

### CalculationConfiguration

- Kind: structure
- Contains configuration information for the calculation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeBlock` | string | no | length 0..68000 | A string that contains the code for the calculation. |

### CalculationExecutionState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `QUEUED` |  |
| `RUNNING` |  |
| `CANCELING` |  |
| `CANCELED` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### CalculationResult

- Kind: structure
- Contains information about an application-specific calculation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StdOutS3Uri` | string | no | length 0..1024; pattern `^(https\|s3\|S3)://([^/]+)/?(.*)$` | The Amazon S3 location of the `stdout` file for the calculation. |
| `StdErrorS3Uri` | string | no | length 0..1024; pattern `^(https\|s3\|S3)://([^/]+)/?(.*)$` | The Amazon S3 location of the `stderr` error messages file for the calculation. |
| `ResultS3Uri` | string | no | length 0..1024; pattern `^(https\|s3\|S3)://([^/]+)/?(.*)$` | The Amazon S3 location of the folder for the calculation results. |
| `ResultType` | string | no | length 1..256; pattern `^\w+\/[-+.\w]+$` | The data format of the calculation result. |

### CalculationStatistics

- Kind: structure
- Contains statistics for a notebook calculation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DpuExecutionInMillis` | long | no |  | The data processing unit execution time in milliseconds for the calculation. |
| `Progress` | string | no | length 1..1024 | The progress of the calculation. |

### CalculationStatus

- Kind: structure
- Contains information about the status of a notebook calculation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubmissionDateTime` | timestamp | no |  | The date and time the calculation was submitted for processing. |
| `CompletionDateTime` | timestamp | no |  | The date and time the calculation completed processing. |
| `State` | [CalculationExecutionState](shapes-1.md#calculationexecutionstate) | no |  | The state of the calculation execution. A description of each state follows.<br>`CREATING` - The calculation is in the process of being created.<br>`CREATED` - The calculation has been created and is ready to run.<br>`QUEUED` - The calculation has been queued for processing.<br>`RUNNING` - The calculation is running.<br>`CANCELING` - A request to cancel the calculation has been received and the system is working to stop it.<br>`CANCELED` - The calculation is no longer running as the result of a cancel request.<br>`COMPLETED` - The calculation has completed without error.<br>`FAILED` - The calculation failed and is no longer running. |
| `StateChangeReason` | string | no | length 1..1024 | The reason for the calculation state change (for example, the calculation was canceled because the session was terminated). |

### CalculationSummary

- Kind: structure
- Summary information for a notebook calculation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CalculationExecutionId` | string | no | length 1..36 | The calculation execution UUID. |
| `Description` | string | no | length 1..1024 | A description of the calculation. |
| `Status` | [CalculationStatus](shapes-1.md#calculationstatus) | no |  | Contains information about the status of the calculation. |

### CapacityAllocation

- Kind: structure
- Contains the submission time of a single allocation request for a capacity reservation and the most recent status of the attempted allocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CapacityAllocationStatus](shapes-1.md#capacityallocationstatus) | yes |  | The status of the capacity allocation. |
| `StatusMessage` | string | no |  | The status message of the capacity allocation. |
| `RequestTime` | timestamp | yes |  | The time when the capacity allocation was requested. |
| `RequestCompletionTime` | timestamp | no |  | The time when the capacity allocation request was completed. |

### CapacityAllocationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### CapacityAssignment

- Kind: structure
- A mapping between one or more workgroups and a capacity reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkGroupNames` | list<string> | no |  | The list of workgroup names for the capacity assignment. |

### CapacityAssignmentConfiguration

- Kind: structure
- Assigns Athena workgroups (and hence their queries) to capacity reservations. A capacity reservation can have only one capacity assignment configuration, but the capacity assignment configuration can be made up of multiple individual assignments. Each assignment specifies how Athena queries can consume capacity from the capacity reservation that their workgroup is mapped to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the reservation that the capacity assignment configuration is for. |
| `CapacityAssignments` | list<[CapacityAssignment](shapes-1.md#capacityassignment)> | no |  | The list of assignments that make up the capacity assignment configuration. |

### CapacityReservation

- Kind: structure
- A reservation for a specified number of data processing units (DPUs). When a reservation is initially created, it has no DPUs. Athena allocates DPUs until the allocated amount equals the requested amount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the capacity reservation. |
| `Status` | [CapacityReservationStatus](shapes-1.md#capacityreservationstatus) | yes |  | The status of the capacity reservation. |
| `TargetDpus` | integer | yes | range 4.. | The number of data processing units requested. |
| `AllocatedDpus` | integer | yes | range 0.. | The number of data processing units currently allocated. |
| `LastAllocation` | [CapacityAllocation](shapes-1.md#capacityallocation) | no |  |  |
| `LastSuccessfulAllocationTime` | timestamp | no |  | The time of the most recent capacity allocation that succeeded. |
| `CreationTime` | timestamp | yes |  | The time in UTC epoch millis when the capacity reservation was created. |

### CapacityReservationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `FAILED` |  |
| `UPDATE_PENDING` |  |

### Classification

- Kind: structure
- A classification refers to a set of specific configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128 | The name of the configuration classification. |
| `Properties` | map<string, string> | no |  | A set of properties specified within a configuration classification. |

### CloudWatchLoggingConfiguration

- Kind: structure
- Configuration settings for delivering logs to Amazon CloudWatch log groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Enables CloudWatch logging. |
| `LogGroup` | string | no | length 1..512; pattern `^[a-zA-Z0-9._/-]+$` | The name of the log group in Amazon CloudWatch Logs where you want to publish your logs. |
| `LogStreamNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | Prefix for the CloudWatch log stream name. |
| `LogTypes` | map<string, list<string>> | no |  | The types of logs that you want to publish to CloudWatch. |

### Column

- Kind: structure
- Contains metadata for a column in a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the column. |
| `Type` | string | no | length 0..4096; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The data type of the column. |
| `Comment` | string | no | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Optional information about the column. |

### ColumnInfo

- Kind: structure
- Information about the columns in a query execution result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogName` | string | no |  | The catalog to which the query results belong. |
| `SchemaName` | string | no |  | The schema name (database name) to which the query results belong. |
| `TableName` | string | no |  | The table name for the query results. |
| `Name` | string | yes |  | The name of the column. |
| `Label` | string | no |  | A column label. |
| `Type` | string | yes |  | The data type of the column. |
| `Precision` | integer | no | model default `0` | For `DECIMAL` data types, specifies the total number of digits, up to 38. For performance reasons, we recommend up to 18 digits. |
| `Scale` | integer | no | model default `0` | For `DECIMAL` data types, specifies the total number of digits in the fractional part of the value. Defaults to 0. |
| `Nullable` | [ColumnNullable](shapes-1.md#columnnullable) | no |  | Unsupported constraint. This value always shows as `UNKNOWN`. |
| `CaseSensitive` | boolean | no | model default `false` | Indicates whether values in the column are case-sensitive. |

### ColumnNullable

- Kind: enum

| Value | Description |
|---|---|
| `NOT_NULL` |  |
| `NULLABLE` |  |
| `UNKNOWN` |  |

### CompatibilityConfidence

- Kind: enum

| Value | Description |
|---|---|
| `NO_TRANSLATION_NEEDED` |  |
| `TRANSLATED_TO_TARGET_DIALECT` |  |
| `TRANSLATION_NEEDS_HUMAN_REVIEW` |  |

### CompatibilityContext

- Kind: structure
- Identifies the original query that a DuckDB query was translated from as part of a compatibility validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 38..38; pattern `^\S+$` | The unique ID of the translation. |
| `SourceQueryExecutionId` | string | no | length 1..128; pattern `^\S+$` | The ID of the original query execution that was translated. |
| `SourceWorkGroup` | string | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup that ran the original query. |

### CompatibilityResult

- Kind: structure
- The result of translating a query to DuckDB, and of validating the translated query, if performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 38..38; pattern `^\S+$` | The unique ID of the translation. |
| `TargetQuery` | string | no | length 1..262144 | The translated query string for DuckDB. |
| `Status` | [CompatibilityStatus](shapes-1.md#compatibilitystatus) | no |  | The status of the translation, and of the validation if one was run. Valid values are `SUCCEEDED` and `FAILED`. |
| `Confidence` | [CompatibilityConfidence](shapes-1.md#compatibilityconfidence) | no |  | The confidence that the translated query is equivalent to the original query. Valid values are `NO_TRANSLATION_NEEDED`, `TRANSLATED_TO_TARGET_DIALECT`, and `TRANSLATION_NEEDS_HUMAN_REVIEW`. |
| `SourceQueryExecutionId` | string | no | length 1..128; pattern `^\S+$` | The ID of a previous query execution whose translation result was reused for this query, if any. |
| `TargetQueryExecutionId` | string | no | length 1..128; pattern `^\S+$` | The ID of the query execution that ran the translated query on DuckDB for validation. |
| `TargetQueryExecutionAttempts` | list<string> | no | length 0..10 | The IDs of all query executions that were attempted to validate the translated query on DuckDB. Present only when the translated query was validated. |
| `ResultSummary` | string | no | length 0..8192 | A JSON-formatted summary of the validation, including execution and data validation checks, the checks that passed and failed, and the execution times of the original and translated queries. |

### CompatibilityStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `DYNAMODB` |  |
| `MYSQL` |  |
| `POSTGRESQL` |  |
| `REDSHIFT` |  |
| `ORACLE` |  |
| `SYNAPSE` |  |
| `SQLSERVER` |  |
| `DB2` |  |
| `OPENSEARCH` |  |
| `BIGQUERY` |  |
| `GOOGLECLOUDSTORAGE` |  |
| `HBASE` |  |
| `DOCUMENTDB` |  |
| `CMDB` |  |
| `TPCDS` |  |
| `TIMESTREAM` |  |
| `SAPHANA` |  |
| `SNOWFLAKE` |  |
| `DATALAKEGEN2` |  |
| `DB2AS400` |  |

### CustomerContentEncryptionConfiguration

- Kind: structure
- Specifies the customer managed KMS key that is used to encrypt the user's data stores in Athena. When an Amazon Web Services managed key is used, this value is null. This setting does not apply to Athena SQL workgroups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKey` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:key/?[a-zA-Z_0-9+=,.@\-_/]+\|arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:alias/?[a-zA-Z_0-9+=,.@\-_/]+\|alias/[a-zA-Z0-9/_-]+\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The customer managed KMS key that is used to encrypt the user's data stores in Athena. |

### DataCatalog

- Kind: structure
- Contains information about a data catalog in an Amazon Web Services account.<br>Note:<br>In the Athena console, data catalogs are listed as "data sources" on the Data sources page under the Data source name column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog. The catalog name must be unique for the Amazon Web Services account and can use a maximum of 127 alphanumeric, underscore, at sign, or hyphen characters. The remainder of the length constraint of 256 is reserved for use by Athena. |
| `Description` | string | no | length 1..1024 | An optional description of the data catalog. |
| `Type` | [DataCatalogType](shapes-1.md#datacatalogtype) | yes |  | The type of data catalog to create: `LAMBDA` for a federated catalog, `GLUE` for an Glue Data Catalog, and `HIVE` for an external Apache Hive metastore. `FEDERATED` is a federated catalog for which Athena creates the connection and the Lambda function for you based on the parameters that you pass. |
| `Parameters` | map<string, string> | no |  | Specifies the Lambda function or functions to use for the data catalog. This is a mapping whose values depend on the catalog type.<br>- For the `HIVE` data catalog type, use the following syntax. The `metadata-function` parameter is required. `The sdk-version` parameter is optional and defaults to the currently supported version.<br>`metadata-function=lambda_arn, sdk-version=version_number`<br>- For the `LAMBDA` data catalog type, use one of the following sets of required parameters, but not both.<br>- If you have one Lambda function that processes metadata and another for reading the actual data, use the following syntax. Both parameters are required.<br>`metadata-function=lambda_arn, record-function=lambda_arn`<br>- If you have a composite Lambda function that processes both metadata and data, use the following syntax to specify your Lambda function.<br>`function=lambda_arn`<br>- The `GLUE` type takes a catalog ID parameter and is required. The `catalog_id` is the account ID of the Amazon Web Services account to which the Glue catalog belongs.<br>`catalog-id=catalog_id`<br>- The `GLUE` data catalog type also applies to the default `AwsDataCatalog` that already exists in your account, of which you can have only one and cannot modify.<br>- The `FEDERATED` data catalog type uses one of the following parameters, but not both. Use `connection-arn` for an existing Glue connection. Use `connection-type` and `connection-properties` to specify the configuration setting for a new connection.<br>- `connection-arn:<glue_connection_arn_to_reuse>`<br>- `connection-type:MYSQL\|REDSHIFT\|...., connection-properties:"<json_string>"`<br>For `<json_string>` , use escaped JSON text, as in the following example.<br>`"{\"spill_bucket\":\"my_spill\",\"spill_prefix\":\"athena-spill\",\"host\":\"abc12345.snowflakecomputing.com\",\"port\":\"1234\",\"warehouse\":\"DEV_WH\",\"database\":\"TEST\",\"schema\":\"PUBLIC\",\"SecretArn\":\"arn:aws:secretsmanager:ap-south-1:111122223333:secret:snowflake-XHb67j\"}"` |
| `Status` | [DataCatalogStatus](shapes-1.md#datacatalogstatus) | no |  | The status of the creation or deletion of the data catalog.<br>- The `LAMBDA`, `GLUE`, and `HIVE` data catalog types are created synchronously. Their status is either `CREATE_COMPLETE` or `CREATE_FAILED`.<br>- The `FEDERATED` data catalog type is created asynchronously.<br>Data catalog creation status:<br>- `CREATE_IN_PROGRESS`: Federated data catalog creation in progress.<br>- `CREATE_COMPLETE`: Data catalog creation complete.<br>- `CREATE_FAILED`: Data catalog could not be created.<br>- `CREATE_FAILED_CLEANUP_IN_PROGRESS`: Federated data catalog creation failed and is being removed.<br>- `CREATE_FAILED_CLEANUP_COMPLETE`: Federated data catalog creation failed and was removed.<br>- `CREATE_FAILED_CLEANUP_FAILED`: Federated data catalog creation failed but could not be removed.<br>Data catalog deletion status:<br>- `DELETE_IN_PROGRESS`: Federated data catalog deletion in progress.<br>- `DELETE_COMPLETE`: Federated data catalog deleted.<br>- `DELETE_FAILED`: Federated data catalog could not be deleted. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of connection for a `FEDERATED` data catalog (for example, `REDSHIFT`, `MYSQL`, or `SQLSERVER`). For information about individual connectors, see [Available data source connectors](https://docs.aws.amazon.com/athena/latest/ug/connectors-available.html). |
| `Error` | string | no |  | Text of the error that occurred during data catalog creation or deletion. |

### DataCatalogStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `CREATE_FAILED` |  |
| `CREATE_FAILED_CLEANUP_IN_PROGRESS` |  |
| `CREATE_FAILED_CLEANUP_COMPLETE` |  |
| `CREATE_FAILED_CLEANUP_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_COMPLETE` |  |
| `DELETE_FAILED` |  |

### DataCatalogSummary

- Kind: structure
- The summary information for the data catalog, which includes its name and type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogName` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog. The catalog name is unique for the Amazon Web Services account and can use a maximum of 127 alphanumeric, underscore, at sign, or hyphen characters. The remainder of the length constraint of 256 is reserved for use by Athena. |
| `Type` | [DataCatalogType](shapes-1.md#datacatalogtype) | no |  | The data catalog type. |
| `Status` | [DataCatalogStatus](shapes-1.md#datacatalogstatus) | no |  | The status of the creation or deletion of the data catalog.<br>- The `LAMBDA`, `GLUE`, and `HIVE` data catalog types are created synchronously. Their status is either `CREATE_COMPLETE` or `CREATE_FAILED`.<br>- The `FEDERATED` data catalog type is created asynchronously.<br>Data catalog creation status:<br>- `CREATE_IN_PROGRESS`: Federated data catalog creation in progress.<br>- `CREATE_COMPLETE`: Data catalog creation complete.<br>- `CREATE_FAILED`: Data catalog could not be created.<br>- `CREATE_FAILED_CLEANUP_IN_PROGRESS`: Federated data catalog creation failed and is being removed.<br>- `CREATE_FAILED_CLEANUP_COMPLETE`: Federated data catalog creation failed and was removed.<br>- `CREATE_FAILED_CLEANUP_FAILED`: Federated data catalog creation failed but could not be removed.<br>Data catalog deletion status:<br>- `DELETE_IN_PROGRESS`: Federated data catalog deletion in progress.<br>- `DELETE_COMPLETE`: Federated data catalog deleted.<br>- `DELETE_FAILED`: Federated data catalog could not be deleted. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of connection for a `FEDERATED` data catalog (for example, `REDSHIFT`, `MYSQL`, or `SQLSERVER`). For information about individual connectors, see [Available data source connectors](https://docs.aws.amazon.com/athena/latest/ug/connectors-available.html). |
| `Error` | string | no |  | Text of the error that occurred during data catalog creation or deletion. |

### DataCatalogType

- Kind: enum

| Value | Description |
|---|---|
| `LAMBDA` |  |
| `GLUE` |  |
| `HIVE` |  |
| `FEDERATED` |  |

### Database

- Kind: structure
- Contains metadata information for a database in a data catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the database. |
| `Description` | string | no | length 1..1024 | An optional description of the database. |
| `Parameters` | map<string, string> | no |  | A set of custom key/value pairs. |

### DatabaseAttributes

- Kind: enum
- A database property that can be requested in the `AttributesToGet` parameter of `ListDatabases`.

| Value | Description |
|---|---|
| `NAME` |  |

### Datum

- Kind: structure
- A piece of data (a field in the table).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VarCharValue` | string | no |  | The value of the datum. |

### EncryptionConfiguration

- Kind: structure
- If query and calculation results are encrypted in Amazon S3, indicates the encryption option used (for example, `SSE_KMS` or `CSE_KMS`) and key information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionOption` | [EncryptionOption](shapes-1.md#encryptionoption) | yes |  | Indicates whether Amazon S3 server-side encryption with Amazon S3-managed keys (`SSE_S3`), server-side encryption with KMS-managed keys (`SSE_KMS`), or client-side encryption with KMS-managed keys (`CSE_KMS`) is used.<br>If a query runs in a workgroup and the workgroup overrides client-side settings, then the workgroup's setting for encryption is used. It specifies whether query results must be encrypted, for all queries that run in this workgroup. |
| `KmsKey` | string | no |  | For `SSE_KMS` and `CSE_KMS`, this is the KMS key ARN or ID. |

### EncryptionOption

- Kind: enum

| Value | Description |
|---|---|
| `SSE_S3` |  |
| `SSE_KMS` |  |
| `CSE_KMS` |  |

### EngineConfiguration

- Kind: structure
- The engine configuration for the workgroup, which includes the minimum/maximum number of Data Processing Units (DPU) that queries should use when running in provisioned capacity. If not specified, Athena uses default values (Default value for min is 4 and for max is Minimum of 124 and allocated DPUs).<br>To specify DPU values for PC queries the WG containing EngineConfiguration should have the following values: The name of the Classifications should be `athena-query-engine-properties`, with the only allowed properties as `max-dpu-count` and `min-dpu-count`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoordinatorDpuSize` | integer | no | range 1..1 | The number of DPUs to use for the coordinator. A coordinator is a special executor that orchestrates processing work and manages other executors in a notebook session. The default is 1. |
| `MaxConcurrentDpus` | integer | no | range 2..5000; model default `20` | The maximum number of DPUs that can run concurrently. |
| `DefaultExecutorDpuSize` | integer | no | range 1..1 | The default number of DPUs to use for executors. An executor is the smallest unit of compute that a notebook session can request from Athena. The default is 1. |
| `AdditionalConfigs` | map<string, string> | no |  | Contains additional notebook engine `MAP<string, string>` parameter mappings in the form of key-value pairs. To specify an Athena notebook that the Jupyter server will download and serve, specify a value for the StartSessionRequest$NotebookVersion field, and then add a key named `NotebookId` to `AdditionalConfigs` that has the value of the Athena notebook ID. |
| `SparkProperties` | map<string, string> | no |  | Specifies custom jar files and Spark properties for use cases like cluster encryption, table formats, and general Spark tuning. |
| `Classifications` | list<[Classification](shapes-1.md#classification)> | no |  | The configuration classifications that can be specified for the engine. |

### EngineVersion

- Kind: structure
- The Athena engine version for running queries, or the PySpark engine version for running sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedEngineVersion` | string | no | length 1..128 | The engine version requested by the user. Possible values are determined by the output of `ListEngineVersions`, including AUTO. The default is AUTO. |
| `EffectiveEngineVersion` | string | no | length 1..128 | Read only. The engine version on which the query runs. If the user requests a valid engine version other than Auto, the effective engine version is the same as the engine version that the user requested. If the user requests Auto, the effective engine version is chosen by Athena. When a request to update the engine version is made by a `CreateWorkGroup` or `UpdateWorkGroup` operation, the `EffectiveEngineVersion` field is ignored. |

### ExecutorState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `REGISTERED` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `FAILED` |  |

### ExecutorType

- Kind: enum

| Value | Description |
|---|---|
| `COORDINATOR` |  |
| `GATEWAY` |  |
| `WORKER` |  |

### ExecutorsSummary

- Kind: structure
- Contains summary information about an executor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutorId` | string | yes | length 0..100000; pattern `.*` | The UUID of the executor. |
| `ExecutorType` | [ExecutorType](shapes-1.md#executortype) | no |  | The type of executor used for the application (`COORDINATOR`, `GATEWAY`, or `WORKER`). |
| `StartDateTime` | long | no |  | The date and time that the executor started. |
| `TerminationDateTime` | long | no |  | The date and time that the executor was terminated. |
| `ExecutorState` | [ExecutorState](shapes-1.md#executorstate) | no |  | The processing state of the executor. A description of each state follows.<br>`CREATING` - The executor is being started, including acquiring resources.<br>`CREATED` - The executor has been started.<br>`REGISTERED` - The executor has been registered.<br>`TERMINATING` - The executor is in the process of shutting down.<br>`TERMINATED` - The executor is no longer running.<br>`FAILED` - Due to a failure, the executor is no longer running. |
| `ExecutorSize` | long | no |  | The smallest unit of compute that a session can request from Athena. Size is measured in data processing unit (DPU) values, a relative measure of processing power. |

### FilterDefinition

- Kind: structure
- A string for searching notebook names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^(?!.*[/:\\])[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]+$` | The name of the notebook to search for. |

### IdentityCenterConfiguration

- Kind: structure
- Specifies whether the workgroup is IAM Identity Center supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableIdentityCenter` | boolean | no |  | Specifies whether the workgroup is IAM Identity Center supported. |
| `IdentityCenterInstanceArn` | string | no | length 0..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The IAM Identity Center instance ARN that the workgroup associates to. |

### InternalServerException

- Kind: structure (error, server)
- Indicates a platform issue, which may be due to a transient condition or outage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- Indicates that something is wrong with the input to the request. For example, a required parameter may be missing or out of range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AthenaErrorCode` | string | no | length 1..256 |  |
| `Message` | string | no |  |  |

### ManagedLoggingConfiguration

- Kind: structure
- Configuration settings for delivering logs to Amazon S3 buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Enables mamanged log persistence. |
| `KmsKey` | string | no | length 1..2048; pattern `^(arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:key/?[a-zA-Z_0-9+=,.@\-_/]+\|arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:alias/?[a-zA-Z_0-9+=,.@\-_/]+\|alias/[a-zA-Z0-9/_-]+\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The KMS key ARN to encrypt the logs stored in managed log persistence. |

### ManagedQueryResultsConfiguration

- Kind: structure
- The configuration for storing results in Athena owned storage, which includes whether this feature is enabled; whether encryption configuration, if any, is used for encrypting query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | If set to true, allows you to store query results in Athena owned storage. If set to false, workgroup member stores query results in location specified under `ResultConfiguration$OutputLocation`. The default is false. A workgroup cannot have the `ResultConfiguration$OutputLocation` parameter when you set this field to true. |
| `EncryptionConfiguration` | [ManagedQueryResultsEncryptionConfiguration](shapes-1.md#managedqueryresultsencryptionconfiguration) | no |  | If you encrypt query and calculation results in Athena owned storage, this field indicates the encryption option (for example, SSE_KMS or CSE_KMS) and key information. |

### ManagedQueryResultsConfigurationUpdates

- Kind: structure
- Updates the configuration for managed query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | If set to true, specifies that Athena manages query results in Athena owned storage. |
| `EncryptionConfiguration` | [ManagedQueryResultsEncryptionConfiguration](shapes-1.md#managedqueryresultsencryptionconfiguration) | no |  | If you encrypt query and calculation results in Athena owned storage, this field indicates the encryption option (for example, SSE_KMS or CSE_KMS) and key information. |
| `RemoveEncryptionConfiguration` | boolean | no |  | If set to true, it removes workgroup from Athena owned storage. The existing query results are cleaned up after 24hrs. You must provide query results in location specified under `ResultConfiguration$OutputLocation`. |

### ManagedQueryResultsEncryptionConfiguration

- Kind: structure
- If you encrypt query and calculation results in Athena owned storage, this field indicates the encryption option (for example, SSE_KMS or CSE_KMS) and key information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKey` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:key/?[a-zA-Z_0-9+=,.@\-_/]+\|arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:alias/?[a-zA-Z_0-9+=,.@\-_/]+\|alias/[a-zA-Z0-9/_-]+\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The ARN of an KMS key for encrypting managed query results. |

### MetadataException

- Kind: structure (error, client)
- An exception that Athena received when it called a custom metastore. Occurs if the error is not caused by user input (`InvalidRequestException`) or from the Athena platform (`InternalServerException`). For example, if a user-created Lambda function is missing permissions, the Lambda `4XX` exception is returned in a `MetadataException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MonitoringConfiguration

- Kind: structure
- Contains the configuration settings for managed log persistence, delivering logs to Amazon S3 buckets, Amazon CloudWatch log groups etc.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLoggingConfiguration` | [CloudWatchLoggingConfiguration](shapes-1.md#cloudwatchloggingconfiguration) | no |  | Configuration settings for delivering logs to Amazon CloudWatch log groups. |
| `ManagedLoggingConfiguration` | [ManagedLoggingConfiguration](shapes-1.md#managedloggingconfiguration) | no |  | Configuration settings for managed log persistence. |
| `S3LoggingConfiguration` | [S3LoggingConfiguration](shapes-1.md#s3loggingconfiguration) | no |  | Configuration settings for delivering logs to Amazon S3 buckets. |

### NamedQuery

- Kind: structure
- A query, where `QueryString` contains the SQL statements that make up the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The query name. |
| `Description` | string | no | length 1..1024 | The query description. |
| `Database` | string | yes | length 1..255 | The database to which the query belongs. |
| `QueryString` | string | yes | length 1..262144 | The SQL statements that make up the query. |
| `NamedQueryId` | string | no | length 1..128; pattern `^\S+$` | The unique identifier of the query. |
| `WorkGroup` | string | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup that contains the named query. |
| `CompatibilityResult` | [NamedQueryCompatibilityResult](shapes-1.md#namedquerycompatibilityresult) | no |  | The result of translating the named query to DuckDB, if a translation has been performed. |

### NamedQueryCompatibilityResult

- Kind: structure
- The result of translating a named query to DuckDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 38..38; pattern `^\S+$` | The unique ID of the translation. |
| `TargetQuery` | string | no | length 1..262144 | The translated query string for DuckDB. |
| `Status` | [CompatibilityStatus](shapes-1.md#compatibilitystatus) | no |  | The status of the translation. Valid values are `SUCCEEDED` and `FAILED`. |
| `Confidence` | [CompatibilityConfidence](shapes-1.md#compatibilityconfidence) | no |  | The confidence that the translated query is equivalent to the original query. Valid values are `NO_TRANSLATION_NEEDED`, `TRANSLATED_TO_TARGET_DIALECT`, and `TRANSLATION_NEEDS_HUMAN_REVIEW`. |
| `ResultSummary` | string | no | length 0..8192 | A JSON-formatted summary of the translation, including any validation checks that were run and their results. |

### NotebookMetadata

- Kind: structure
- Contains metadata for notebook, including the notebook name, ID, workgroup, and time created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookId` | string | no | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The notebook ID. |
| `Name` | string | no | length 1..255; pattern `^(?!.*[/:\\])[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]+$` | The name of the notebook. |
| `WorkGroup` | string | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the Spark enabled workgroup to which the notebook belongs. |
| `CreationTime` | timestamp | no |  | The time when the notebook was created. |
| `Type` | [NotebookType](shapes-1.md#notebooktype) | no |  | The type of notebook. Currently, the only valid type is `IPYNB`. |
| `LastModifiedTime` | timestamp | no |  | The time when the notebook was last modified. |

### NotebookSessionSummary

- Kind: structure
- Contains the notebook session ID and notebook session creation time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | no | length 1..256 | The notebook session ID. |
| `CreationTime` | timestamp | no |  | The time when the notebook session was created. |

### NotebookType

- Kind: enum

| Value | Description |
|---|---|
| `IPYNB` |  |

### PreparedStatement

- Kind: structure
- A prepared SQL statement for use with Athena.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatementName` | string | no | length 1..256; pattern `^[a-zA-Z_][a-zA-Z0-9_@:]{1,256}$` | The name of the prepared statement. |
| `QueryStatement` | string | no | length 1..262144 | The query string for the prepared statement. |
| `WorkGroupName` | string | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup to which the prepared statement belongs. |
| `Description` | string | no | length 1..1024 | The description of the prepared statement. |
| `LastModifiedTime` | timestamp | no |  | The last modified time of the prepared statement. |

### PreparedStatementSummary

- Kind: structure
- The name and last modified time of the prepared statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatementName` | string | no | length 1..256; pattern `^[a-zA-Z_][a-zA-Z0-9_@:]{1,256}$` | The name of the prepared statement. |
| `LastModifiedTime` | timestamp | no |  | The last modified time of the prepared statement. |

### QueryExecution

- Kind: structure
- Information about a single instance of a query execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryExecutionId` | string | no | length 1..128; pattern `^\S+$` | The unique identifier for each query execution. |
| `Query` | string | no | length 1..262144 | The SQL query statements which the query execution ran. |
| `StatementType` | [StatementType](shapes-1.md#statementtype) | no |  | The type of query statement that was run. `DDL` indicates DDL query statements. `DML` indicates DML (Data Manipulation Language) query statements, such as `CREATE TABLE AS SELECT`. `UTILITY` indicates query statements other than DDL and DML, such as `SHOW CREATE TABLE`, `EXPLAIN`, `DESCRIBE`, or `SHOW TABLES`. |
| `ManagedQueryResultsConfiguration` | [ManagedQueryResultsConfiguration](shapes-1.md#managedqueryresultsconfiguration) | no |  | The configuration for storing results in Athena owned storage, which includes whether this feature is enabled; whether encryption configuration, if any, is used for encrypting query results. |
| `ResultConfiguration` | [ResultConfiguration](shapes-1.md#resultconfiguration) | no |  | The location in Amazon S3 where query and calculation results are stored and the encryption option, if any, used for query results. These are known as "client-side settings". If workgroup settings override client-side settings, then the query uses the location for the query results and the encryption configuration that are specified for the workgroup. |
| `ResultReuseConfiguration` | [ResultReuseConfiguration](shapes-1.md#resultreuseconfiguration) | no |  | Specifies the query result reuse behavior that was used for the query. |
| `QueryExecutionContext` | [QueryExecutionContext](shapes-1.md#queryexecutioncontext) | no |  | The database in which the query execution occurred. |
| `Status` | [QueryExecutionStatus](shapes-1.md#queryexecutionstatus) | no |  | The completion date, current state, submission time, and state change reason (if applicable) for the query execution. |
| `Statistics` | [QueryExecutionStatistics](shapes-1.md#queryexecutionstatistics) | no |  | Query execution statistics, such as the amount of data scanned, the amount of time that the query took to process, and the type of statement that was run. |
| `WorkGroup` | string | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup in which the query ran. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) | no |  | The engine version that executed the query. |
| `ExecutionParameters` | list<string> | no | length 1.. | A list of values for the parameters in a query. The values are applied sequentially to the parameters in the query in the order in which the parameters occur. The list of parameters is not returned in the response. |
| `SubstatementType` | string | no |  | The kind of query statement that was run. |
| `QueryResultsS3AccessGrantsConfiguration` | [QueryResultsS3AccessGrantsConfiguration](shapes-1.md#queryresultss3accessgrantsconfiguration) | no |  | Specifies whether Amazon S3 access grants are enabled for query results. |
| `EngineConfiguration` | [EngineConfiguration](shapes-1.md#engineconfiguration) | no |  | The effective engine configuration that was applied to the query, such as the minimum and maximum number of DPUs used when the query runs in a capacity reservation. |
| `CompatibilityResult` | [CompatibilityResult](shapes-1.md#compatibilityresult) | no |  | The result of translating this query to DuckDB, and of validating the translated query, if performed. Returned only for queries in the `SUCCEEDED` state. |
| `CompatibilityContext` | [CompatibilityContext](shapes-1.md#compatibilitycontext) | no |  | For a query that ran on DuckDB as part of a compatibility validation, identifies the original query that it was translated from. |

### QueryExecutionContext

- Kind: structure
- The database and data catalog context in which the query execution occurs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Database` | string | no | length 1..255 | The name of the database used in the query execution. The database must exist in the catalog. |
| `Catalog` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog used in the query execution. |

### QueryExecutionState

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### QueryExecutionStatistics

- Kind: structure
- The amount of data scanned during the query execution and the amount of time that it took to execute, and the type of statement that was run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineExecutionTimeInMillis` | long | no |  | The number of milliseconds that the query took to execute. |
| `DataScannedInBytes` | long | no |  | The number of bytes in the data that was queried. |
| `DataManifestLocation` | string | no |  | The location and file name of a data manifest file. The manifest file is saved to the Athena query results location in Amazon S3. The manifest file tracks files that the query wrote to Amazon S3. If the query fails, the manifest file also tracks files that the query intended to write. The manifest is useful for identifying orphaned files resulting from a failed query. For more information, see [Working with Query Results, Output Files, and Query History](https://docs.aws.amazon.com/athena/latest/ug/querying.html) in the Amazon Athena User Guide. |
| `TotalExecutionTimeInMillis` | long | no |  | The number of milliseconds that Athena took to run the query. |
| `QueryQueueTimeInMillis` | long | no |  | The number of milliseconds that the query was in your query queue waiting for resources. Note that if transient errors occur, Athena might automatically add the query back to the queue. |
| `ServicePreProcessingTimeInMillis` | long | no |  | The number of milliseconds that Athena took to preprocess the query before submitting the query to the query engine. |
| `QueryPlanningTimeInMillis` | long | no |  | The number of milliseconds that Athena took to plan the query processing flow. This includes the time spent retrieving table partitions from the data source. Note that because the query engine performs the query planning, query planning time is a subset of engine processing time. |
| `ServiceProcessingTimeInMillis` | long | no |  | The number of milliseconds that Athena took to finalize and publish the query results after the query engine finished running the query. |
| `ResultReuseInformation` | [ResultReuseInformation](shapes-1.md#resultreuseinformation) | no |  | Contains information about whether previous query results were reused for the query. |
| `DpuCount` | double | no |  | The number of Data Processing Units (DPUs) that Athena used to run the query. |
| `DpuConsumedInMillis` | long | no |  | The compute that the query consumed, in DPU-milliseconds (the number of DPUs multiplied by the time, in milliseconds, that they were used). |

### QueryExecutionStatus

- Kind: structure
- The completion date, current state, submission time, and state change reason (if applicable) for the query execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [QueryExecutionState](shapes-1.md#queryexecutionstate) | no |  | The state of query execution. `QUEUED` indicates that the query has been submitted to the service, and Athena will execute the query as soon as resources are available. `RUNNING` indicates that the query is in execution phase. `SUCCEEDED` indicates that the query completed without errors. `FAILED` indicates that the query experienced an error and did not complete processing. `CANCELLED` indicates that a user input interrupted query execution.<br>Note:<br>For queries that experience certain transient errors, the state transitions from `RUNNING` back to `QUEUED`. The `FAILED` state is always terminal with no automatic retry. |
| `StateChangeReason` | string | no |  | Further detail about the status of the query. |
| `SubmissionDateTime` | timestamp | no |  | The date and time that the query was submitted. |
| `CompletionDateTime` | timestamp | no |  | The date and time that the query completed. |
| `AthenaError` | [AthenaError](shapes-1.md#athenaerror) | no |  | Provides information about an Athena query error. |

### QueryResultType

- Kind: enum

| Value | Description |
|---|---|
| `DATA_MANIFEST` |  |
| `DATA_ROWS` |  |

### QueryResultsS3AccessGrantsConfiguration

- Kind: structure
- Specifies whether Amazon S3 access grants are enabled for query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableS3AccessGrants` | boolean | yes |  | Specifies whether Amazon S3 access grants are enabled for query results. |
| `CreateUserLevelPrefix` | boolean | no |  | When enabled, appends the user ID as an Amazon S3 path prefix to the query result output location. |
| `AuthenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | yes |  | The authentication type used for Amazon S3 access grants. Currently, only `DIRECTORY_IDENTITY` is supported. |

### QueryRuntimeStatistics

- Kind: structure
- The query execution timeline, statistics on input and output rows and bytes, and the different query stages that form the query execution plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timeline` | [QueryRuntimeStatisticsTimeline](shapes-1.md#queryruntimestatisticstimeline) | no |  |  |
| `Rows` | [QueryRuntimeStatisticsRows](shapes-1.md#queryruntimestatisticsrows) | no |  |  |
| `OutputStage` | [QueryStage](shapes-1.md#querystage) | no |  | Stage statistics such as input and output rows and bytes, execution time, and stage state. This information also includes substages and the query stage plan. |

### QueryRuntimeStatisticsRows

- Kind: structure
- Statistics such as input rows and bytes read by the query, rows and bytes output by the query, and the number of rows written by the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputRows` | long | no |  | The number of rows read to execute the query. |
| `InputBytes` | long | no |  | The number of bytes read to execute the query. |
| `OutputBytes` | long | no |  | The number of bytes returned by the query. |
| `OutputRows` | long | no |  | The number of rows returned by the query. |

### QueryRuntimeStatisticsTimeline

- Kind: structure
- Timeline statistics such as query queue time, planning time, execution time, service processing time, and total execution time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryQueueTimeInMillis` | long | no |  | The number of milliseconds that the query was in your query queue waiting for resources. Note that if transient errors occur, Athena might automatically add the query back to the queue. |
| `ServicePreProcessingTimeInMillis` | long | no |  | The number of milliseconds that Athena spends on preprocessing before it submits the query to the engine. |
| `QueryPlanningTimeInMillis` | long | no |  | The number of milliseconds that Athena took to plan the query processing flow. This includes the time spent retrieving table partitions from the data source. Note that because the query engine performs the query planning, query planning time is a subset of engine processing time. |
| `EngineExecutionTimeInMillis` | long | no |  | The number of milliseconds that the query took to execute. |
| `ServiceProcessingTimeInMillis` | long | no |  | The number of milliseconds that Athena took to finalize and publish the query results after the query engine finished running the query. |
| `TotalExecutionTimeInMillis` | long | no |  | The number of milliseconds that Athena took to run the query. |

### QueryStage

- Kind: structure
- Stage statistics such as input and output rows and bytes, execution time and stage state. This information also includes substages and the query stage plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StageId` | long | no |  | The identifier for a stage. |
| `State` | string | no |  | State of the stage after query execution. |
| `OutputBytes` | long | no |  | The number of bytes output from the stage after execution. |
| `OutputRows` | long | no |  | The number of rows output from the stage after execution. |
| `InputBytes` | long | no |  | The number of bytes input into the stage for execution. |
| `InputRows` | long | no |  | The number of rows input into the stage for execution. |
| `ExecutionTime` | long | no |  | Time taken to execute this stage. |
| `QueryStagePlan` | [QueryStagePlanNode](shapes-1.md#querystageplannode) | no |  | Stage plan information such as name, identifier, sub plans, and source stages. |
| `SubStages` | list<[QueryStage](shapes-1.md#querystage)> | no |  | List of sub query stages that form this stage execution plan. |

### QueryStagePlanNode

- Kind: structure
- Stage plan information such as name, identifier, sub plans, and remote sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Name of the query stage plan that describes the operation this stage is performing as part of query execution. |
| `Identifier` | string | no |  | Information about the operation this query stage plan node is performing. |
| `Children` | list<[QueryStagePlanNode](shapes-1.md#querystageplannode)> | no |  | Stage plan information such as name, identifier, sub plans, and remote sources of child plan nodes/ |
| `RemoteSources` | list<string> | no |  | Source plan node IDs. |

### RangeNotSatisfiableException

- Kind: structure (error, client, HTTP 416)
- The byte range specified in the `Range` header cannot be satisfied for the query result. Returned with HTTP status code 416.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing why the requested range cannot be satisfied. |

### ResourceNotFoundException

- Kind: structure (error, client)
- A resource, such as a workgroup, was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 1..1011 | The name of the Amazon resource. |

### ResultConfiguration

- Kind: structure
- The location in Amazon S3 where query and calculation results are stored and the encryption option, if any, used for query and calculation results. These are known as "client-side settings". If workgroup settings override client-side settings, then the query uses the workgroup settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputLocation` | string | no |  | The location in Amazon S3 where your query and calculation results are stored, such as `s3://path/to/query/bucket/`. To run the query, you must specify the query results location using one of the ways: either for individual queries using either this setting (client-side), or in the workgroup, using WorkGroupConfiguration. If none of them is set, Athena issues an error that no output location is provided. If workgroup settings override client-side settings, then the query uses the settings specified for the workgroup. See WorkGroupConfiguration$EnforceWorkGroupConfiguration. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | If query and calculation results are encrypted in Amazon S3, indicates the encryption option used (for example, `SSE_KMS` or `CSE_KMS`) and key information. This is a client-side setting. If workgroup settings override client-side settings, then the query uses the encryption configuration that is specified for the workgroup, and also uses the location for storing query results specified in the workgroup. See WorkGroupConfiguration$EnforceWorkGroupConfiguration and [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `ExpectedBucketOwner` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that you expect to be the owner of the Amazon S3 bucket specified by ResultConfiguration$OutputLocation. If set, Athena uses the value for `ExpectedBucketOwner` when it makes Amazon S3 calls to your specified output location. If the `ExpectedBucketOwner` Amazon Web Services account ID does not match the actual owner of the Amazon S3 bucket, the call fails with a permissions error.<br>This is a client-side setting. If workgroup settings override client-side settings, then the query uses the `ExpectedBucketOwner` setting that is specified for the workgroup, and also uses the location for storing query results specified in the workgroup. See WorkGroupConfiguration$EnforceWorkGroupConfiguration and [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `AclConfiguration` | [AclConfiguration](shapes-1.md#aclconfiguration) | no |  | Indicates that an Amazon S3 canned ACL should be set to control ownership of stored query results. Currently the only supported canned ACL is `BUCKET_OWNER_FULL_CONTROL`. This is a client-side setting. If workgroup settings override client-side settings, then the query uses the ACL configuration that is specified for the workgroup, and also uses the location for storing query results specified in the workgroup. For more information, see WorkGroupConfiguration$EnforceWorkGroupConfiguration and [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |

### ResultConfigurationUpdates

- Kind: structure
- The information about the updates in the query results, such as output location and encryption configuration for the query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputLocation` | string | no |  | The location in Amazon S3 where your query and calculation results are stored, such as `s3://path/to/query/bucket/`. If workgroup settings override client-side settings, then the query uses the location for the query results and the encryption configuration that are specified for the workgroup. The "workgroup settings override" is specified in `EnforceWorkGroupConfiguration` (true/false) in the `WorkGroupConfiguration`. See WorkGroupConfiguration$EnforceWorkGroupConfiguration. |
| `RemoveOutputLocation` | boolean | no |  | If set to "true", indicates that the previously-specified query results location (also known as a client-side setting) for queries in this workgroup should be ignored and set to null. If set to "false" or not set, and a value is present in the `OutputLocation` in `ResultConfigurationUpdates` (the client-side setting), the `OutputLocation` in the workgroup's `ResultConfiguration` will be updated with the new value. For more information, see [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration for query and calculation results. |
| `RemoveEncryptionConfiguration` | boolean | no |  | If set to "true", indicates that the previously-specified encryption configuration (also known as the client-side setting) for queries in this workgroup should be ignored and set to null. If set to "false" or not set, and a value is present in the `EncryptionConfiguration` in `ResultConfigurationUpdates` (the client-side setting), the `EncryptionConfiguration` in the workgroup's `ResultConfiguration` will be updated with the new value. For more information, see [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `ExpectedBucketOwner` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that you expect to be the owner of the Amazon S3 bucket specified by ResultConfiguration$OutputLocation. If set, Athena uses the value for `ExpectedBucketOwner` when it makes Amazon S3 calls to your specified output location. If the `ExpectedBucketOwner` Amazon Web Services account ID does not match the actual owner of the Amazon S3 bucket, the call fails with a permissions error.<br>If workgroup settings override client-side settings, then the query uses the `ExpectedBucketOwner` setting that is specified for the workgroup, and also uses the location for storing query results specified in the workgroup. See WorkGroupConfiguration$EnforceWorkGroupConfiguration and [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `RemoveExpectedBucketOwner` | boolean | no |  | If set to "true", removes the Amazon Web Services account ID previously specified for ResultConfiguration$ExpectedBucketOwner. If set to "false" or not set, and a value is present in the `ExpectedBucketOwner` in `ResultConfigurationUpdates` (the client-side setting), the `ExpectedBucketOwner` in the workgroup's `ResultConfiguration` is updated with the new value. For more information, see [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `AclConfiguration` | [AclConfiguration](shapes-1.md#aclconfiguration) | no |  | The ACL configuration for the query results. |
| `RemoveAclConfiguration` | boolean | no |  | If set to `true`, indicates that the previously-specified ACL configuration for queries in this workgroup should be ignored and set to null. If set to `false` or not set, and a value is present in the `AclConfiguration` of `ResultConfigurationUpdates`, the `AclConfiguration` in the workgroup's `ResultConfiguration` is updated with the new value. For more information, see [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |

### ResultReuseByAgeConfiguration

- Kind: structure
- Specifies whether previous query results are reused, and if so, their maximum age.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | True if previous query results can be reused when the query is run; otherwise, false. The default is false. |
| `MaxAgeInMinutes` | integer | no | range 0..10080 | Specifies, in minutes, the maximum age of a previous query result that Athena should consider for reuse. The default is 60. |

### ResultReuseConfiguration

- Kind: structure
- Specifies the query result reuse behavior for the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultReuseByAgeConfiguration` | [ResultReuseByAgeConfiguration](shapes-1.md#resultreusebyageconfiguration) | no |  | Specifies whether previous query results are reused, and if so, their maximum age. |

### ResultReuseInformation

- Kind: structure
- Contains information about whether the result of a previous query was reused.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReusedPreviousResult` | boolean | yes | model default `false` | True if a previous query result was reused; false if the result was generated from a new run of the query. |

### ResultSet

- Kind: structure
- The metadata and rows that make up a query result set. The metadata describes the column structure and data types. To return a `ResultSet` object, use GetQueryResults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rows` | list<[Row](shapes-1.md#row)> | no |  | The rows in the table. |
| `ResultSetMetadata` | [ResultSetMetadata](shapes-1.md#resultsetmetadata) | no |  | The metadata that describes the column structure and data types of a table of query results. |

### ResultSetMetadata

- Kind: structure
- The metadata that describes the column structure and data types of a table of query results. To return a `ResultSetMetadata` object, use GetQueryResults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnInfo` | list<[ColumnInfo](shapes-1.md#columninfo)> | no |  | Information about the columns returned in a query result metadata. |

### Row

- Kind: structure
- The rows that make up a query result table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | list<[Datum](shapes-1.md#datum)> | no |  | The data that populates a row in a query result table. |

### S3AclOption

- Kind: enum

| Value | Description |
|---|---|
| `BUCKET_OWNER_FULL_CONTROL` |  |

### S3LoggingConfiguration

- Kind: structure
- Configuration settings for delivering logs to Amazon S3 buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Enables S3 log delivery. |
| `KmsKey` | string | no | length 1..2048; pattern `^(arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:key/?[a-zA-Z_0-9+=,.@\-_/]+\|arn:aws[a-z\-]*:kms:([a-z0-9\-]+):\d{12}:alias/?[a-zA-Z_0-9+=,.@\-_/]+\|alias/[a-zA-Z0-9/_-]+\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})$` | The KMS key ARN to encrypt the logs published to the given Amazon S3 destination. |
| `LogLocation` | string | no | length 0..1024; pattern `^s3://[a-z0-9][a-z0-9\-]*[a-z0-9](/.*)?$` | The Amazon S3 destination URI for log publishing. |

### SessionAlreadyExistsException

- Kind: structure (error, client)
- The specified session already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SessionConfiguration

- Kind: structure
- Contains session configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the execution role used to access user resources for Spark sessions and Identity Center enabled workgroups. This property applies only to Spark enabled workgroups and Identity Center enabled workgroups. |
| `WorkingDirectory` | string | no |  | The Amazon S3 location that stores information for the notebook. |
| `IdleTimeoutSeconds` | long | no |  | The idle timeout in seconds for the session. |
| `SessionIdleTimeoutInMinutes` | integer | no | range 1..480 | The idle timeout in seconds for the session. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  |  |

### SessionState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `IDLE` |  |
| `BUSY` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `DEGRADED` |  |
| `FAILED` |  |

### SessionStatistics

- Kind: structure
- Contains statistics for a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DpuExecutionInMillis` | long | no |  | The data processing unit execution time for a session in milliseconds. |

### SessionStatus

- Kind: structure
- Contains information about the status of a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDateTime` | timestamp | no |  | The date and time that the session started. |
| `LastModifiedDateTime` | timestamp | no |  | The most recent date and time that the session was modified. |
| `EndDateTime` | timestamp | no |  | The date and time that the session ended. |
| `IdleSinceDateTime` | timestamp | no |  | The date and time starting at which the session became idle. Can be empty if the session is not currently idle. |
| `State` | [SessionState](shapes-1.md#sessionstate) | no |  | The state of the session. A description of each state follows.<br>`CREATING` - The session is being started, including acquiring resources.<br>`CREATED` - The session has been started.<br>`IDLE` - The session is able to accept a calculation.<br>`BUSY` - The session is processing another task and is unable to accept a calculation.<br>`TERMINATING` - The session is in the process of shutting down.<br>`TERMINATED` - The session and its resources are no longer running.<br>`DEGRADED` - The session has no healthy coordinators.<br>`FAILED` - Due to a failure, the session and its resources are no longer running. |
| `StateChangeReason` | string | no | length 1..1024 | The reason for the session state change (for example, canceled because the session was terminated). |

### SessionSummary

- Kind: structure
- Contains summary information about a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | no | length 1..256 | The session ID. |
| `Description` | string | no | length 1..1024 | The session description. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) | no |  | The engine version used by the session (for example, `PySpark engine version 3`). |
| `NotebookVersion` | string | no | length 1..128 | The notebook version. |
| `Status` | [SessionStatus](shapes-1.md#sessionstatus) | no |  | Contains information about the session status. |

### StatementType

- Kind: enum

| Value | Description |
|---|---|
| `DDL` |  |
| `DML` |  |
| `UTILITY` |  |

### SystemTableName

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |

### SystemTableStatus

- Kind: structure
- The enablement status of a single system table. Because system tables are enabled at the account level, every status reflects the same account-wide state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | [SystemTableType](shapes-1.md#systemtabletype) | yes |  | The name of the system table, such as `QUERY_EXECUTIONS`. |
| `Enabled` | boolean | yes |  | Indicates whether the system table is enabled for the account. |

### SystemTableType

- Kind: enum

| Value | Description |
|---|---|
| `QUERY_EXECUTIONS` |  |

### TableAttributes

- Kind: enum
- A table property that can be requested in the `AttributesToGet` parameter of `ListTableMetadata`.

| Value | Description |
|---|---|
| `NAME` |  |
| `TABLE_TYPE` |  |

### TableMetadata

- Kind: structure
- Contains metadata for a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the table. |
| `CreateTime` | timestamp | no |  | The time that the table was created. |
| `LastAccessTime` | timestamp | no |  | The last time the table was accessed. |
| `TableType` | string | no | length 0..255 | The type of table. In Athena, only `EXTERNAL_TABLE` is supported. |
| `Columns` | list<[Column](shapes-1.md#column)> | no |  | A list of the columns in the table. |
| `PartitionKeys` | list<[Column](shapes-1.md#column)> | no |  | A list of the partition keys in the table. |
| `Parameters` | map<string, string> | no |  | A set of custom key/value pairs for table properties. |

### Tag

- Kind: structure
- A label that you assign to a resource. Athena resources include workgroups, data catalogs, and capacity reservations. Each tag consists of a key and an optional value, both of which you define. For example, you can use tags to categorize Athena resources by purpose, owner, or environment. Use a consistent set of tag keys to make it easier to search and filter the resources in your account. For best practices, see [Tagging Best Practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html). Tag keys can be from 1 to 128 UTF-8 Unicode characters, and tag values can be from 0 to 256 UTF-8 Unicode characters. Tags can use letters and numbers representable in UTF-8, and the following characters: + - = . \_ : / @. Tag keys and values are case-sensitive. Tag keys must be unique per resource. If you specify more than one tag, separate them by commas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | A tag key. The tag key length is from 1 to 128 Unicode characters in UTF-8. You can use letters and numbers representable in UTF-8, and the following characters: + - = . \_ : / @. Tag keys are case-sensitive and must be unique per resource. |
| `Value` | string | no | length 0..256 | A tag value. The tag value length is from 0 to 256 Unicode characters in UTF-8. You can use letters and numbers representable in UTF-8, and the following characters: + - = . \_ : / @. Tag values are case-sensitive. |

### ThrottleReason

- Kind: enum
- The reason for the query throttling, for example, when it exceeds the concurrent query limit.

| Value | Description |
|---|---|
| `CONCURRENT_QUERY_LIMIT_EXCEEDED` |  |

### TooManyRequestsException

- Kind: structure (error, client)
- Indicates that the request was throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ThrottleReason](shapes-1.md#throttlereason) | no |  |  |

### UnprocessedNamedQueryId

- Kind: structure
- Information about a named query ID that could not be processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamedQueryId` | string | no | length 1..128; pattern `^\S+$` | The unique identifier of the named query. |
| `ErrorCode` | string | no | length 1..256 | The error code returned when the processing request for the named query failed, if applicable. |
| `ErrorMessage` | string | no |  | The error message returned when the processing request for the named query failed, if applicable. |

### UnprocessedPreparedStatementName

- Kind: structure
- The name of a prepared statement that could not be returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatementName` | string | no | length 1..256; pattern `^[a-zA-Z_][a-zA-Z0-9_@:]{1,256}$` | The name of a prepared statement that could not be returned due to an error. |
| `ErrorCode` | string | no | length 1..256 | The error code returned when the request for the prepared statement failed. |
| `ErrorMessage` | string | no |  | The error message containing the reason why the prepared statement could not be returned. The following error messages are possible:<br>- `INVALID_INPUT` - The name of the prepared statement that was provided is not valid (for example, the name is too long).<br>- `STATEMENT_NOT_FOUND` - A prepared statement with the name provided could not be found.<br>- `UNAUTHORIZED` - The requester does not have permission to access the workgroup that contains the prepared statement. |

### UnprocessedQueryExecutionId

- Kind: structure
- Describes a query execution that failed to process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryExecutionId` | string | no | length 1..128; pattern `^\S+$` | The unique identifier of the query execution. |
| `ErrorCode` | string | no | length 1..256 | The error code returned when the query execution failed to process, if applicable. |
| `ErrorMessage` | string | no |  | The error message returned when the query execution failed to process, if applicable. |

### WorkGroup

- Kind: structure
- A workgroup, which contains a name, description, creation time, state, and other configuration, listed under WorkGroup$Configuration. Each workgroup enables you to isolate queries for you or your group of users from other queries in the same account, to configure the query results location and the encryption configuration (known as workgroup settings), to enable sending query metrics to Amazon CloudWatch, and to establish per-query data usage control limits for all queries in a workgroup. The workgroup settings override is specified in `EnforceWorkGroupConfiguration` (true/false) in the `WorkGroupConfiguration`. See WorkGroupConfiguration$EnforceWorkGroupConfiguration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup name. |
| `State` | [WorkGroupState](shapes-1.md#workgroupstate) | no |  | The state of the workgroup: ENABLED or DISABLED. |
| `Configuration` | [WorkGroupConfiguration](shapes-1.md#workgroupconfiguration) | no |  | The configuration of the workgroup, which includes the location in Amazon S3 where query and calculation results are stored, the encryption configuration, if any, used for query and calculation results; whether the Amazon CloudWatch Metrics are enabled for the workgroup; whether workgroup settings override client-side settings; and the data usage limits for the amount of data scanned per query or per workgroup. The workgroup settings override is specified in `EnforceWorkGroupConfiguration` (true/false) in the `WorkGroupConfiguration`. See WorkGroupConfiguration$EnforceWorkGroupConfiguration. |
| `Description` | string | no | length 0..1024 | The workgroup description. |
| `CreationTime` | timestamp | no |  | The date and time the workgroup was created. |
| `IdentityCenterApplicationArn` | string | no | length 0..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the IAM Identity Center enabled application associated with the workgroup. |

### WorkGroupConfiguration

- Kind: structure
- The configuration of the workgroup, which includes the location in Amazon S3 where query and calculation results are stored, the encryption option, if any, used for query and calculation results, whether the Amazon CloudWatch Metrics are enabled for the workgroup and whether workgroup settings override query settings, and the data usage limits for the amount of data scanned per query or per workgroup. The workgroup settings override is specified in `EnforceWorkGroupConfiguration` (true/false) in the `WorkGroupConfiguration`. See WorkGroupConfiguration$EnforceWorkGroupConfiguration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultConfiguration` | [ResultConfiguration](shapes-1.md#resultconfiguration) | no |  | The configuration for the workgroup, which includes the location in Amazon S3 where query and calculation results are stored and the encryption option, if any, used for query and calculation results. To run the query, you must specify the query results location using one of the ways: either in the workgroup using this setting, or for individual queries (client-side), using ResultConfiguration$OutputLocation. If none of them is set, Athena issues an error that no output location is provided. |
| `ManagedQueryResultsConfiguration` | [ManagedQueryResultsConfiguration](shapes-1.md#managedqueryresultsconfiguration) | no |  | The configuration for storing results in Athena owned storage, which includes whether this feature is enabled; whether encryption configuration, if any, is used for encrypting query results. |
| `EnforceWorkGroupConfiguration` | boolean | no |  | If set to "true", the settings for the workgroup override client-side settings. If set to "false", client-side settings are used. This property is not required for Apache Spark enabled workgroups. For more information, see [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `PublishCloudWatchMetricsEnabled` | boolean | no |  | Indicates that the Amazon CloudWatch metrics are enabled for the workgroup. |
| `BytesScannedCutoffPerQuery` | long | no | range 10000000.. | The upper data usage limit (cutoff) for the amount of bytes a single query in a workgroup is allowed to scan. |
| `RequesterPaysEnabled` | boolean | no |  | If set to `true`, allows members assigned to a workgroup to reference Amazon S3 Requester Pays buckets in queries. If set to `false`, workgroup members cannot query data from Requester Pays buckets, and queries that retrieve data from Requester Pays buckets cause an error. The default is `false`. For more information about Requester Pays buckets, see [Requester Pays Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/RequesterPaysBuckets.html) in the Amazon Simple Storage Service Developer Guide. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) | no |  | The engine version that all queries running on the workgroup use. |
| `AdditionalConfiguration` | string | no | length 1..128 | Specifies a user defined JSON string that is passed to the notebook engine. |
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the execution role used to access user resources for Spark sessions and IAM Identity Center enabled workgroups. This property applies only to Spark enabled workgroups and IAM Identity Center enabled workgroups. The property is required for IAM Identity Center enabled workgroups. |
| `MonitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | Contains the configuration settings for managed log persistence, delivering logs to Amazon S3 buckets, Amazon CloudWatch log groups etc. |
| `EngineConfiguration` | [EngineConfiguration](shapes-1.md#engineconfiguration) | no |  |  |
| `CustomerContentEncryptionConfiguration` | [CustomerContentEncryptionConfiguration](shapes-1.md#customercontentencryptionconfiguration) | no |  | Specifies the KMS key that is used to encrypt the user's data stores in Athena. This setting does not apply to Athena SQL workgroups. |
| `EnableMinimumEncryptionConfiguration` | boolean | no |  | Enforces a minimal level of encryption for the workgroup for query and calculation results that are written to Amazon S3. When enabled, workgroup users can set encryption only to the minimum level set by the administrator or higher when they submit queries.<br>The `EnforceWorkGroupConfiguration` setting takes precedence over the `EnableMinimumEncryptionConfiguration` flag. This means that if `EnforceWorkGroupConfiguration` is true, the `EnableMinimumEncryptionConfiguration` flag is ignored, and the workgroup configuration for encryption is used. |
| `IdentityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | no |  | Specifies whether the workgroup is IAM Identity Center supported. |
| `QueryResultsS3AccessGrantsConfiguration` | [QueryResultsS3AccessGrantsConfiguration](shapes-1.md#queryresultss3accessgrantsconfiguration) | no |  | Specifies whether Amazon S3 access grants are enabled for query results. |
| `SystemTableStatuses` | list<[SystemTableStatus](shapes-1.md#systemtablestatus)> | no | length 0..50 | The read-only enablement status of each system table for the account. This field is returned by GetWorkGroup and is ignored on write. |

### WorkGroupConfigurationUpdates

- Kind: structure
- The configuration information that will be updated for this workgroup, which includes the location in Amazon S3 where query and calculation results are stored, the encryption option, if any, used for query results, whether the Amazon CloudWatch Metrics are enabled for the workgroup, whether the workgroup settings override the client-side settings, and the data usage limit for the amount of bytes scanned per query, if it is specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnforceWorkGroupConfiguration` | boolean | no |  | If set to "true", the settings for the workgroup override client-side settings. If set to "false" client-side settings are used. For more information, see [Workgroup Settings Override Client-Side Settings](https://docs.aws.amazon.com/athena/latest/ug/workgroups-settings-override.html). |
| `ResultConfigurationUpdates` | [ResultConfigurationUpdates](shapes-1.md#resultconfigurationupdates) | no |  | The result configuration information about the queries in this workgroup that will be updated. Includes the updated results location and an updated option for encrypting query results. |
| `ManagedQueryResultsConfigurationUpdates` | [ManagedQueryResultsConfigurationUpdates](shapes-1.md#managedqueryresultsconfigurationupdates) | no |  | Updates configuration information for managed query results in the workgroup. |
| `PublishCloudWatchMetricsEnabled` | boolean | no |  | Indicates whether this workgroup enables publishing metrics to Amazon CloudWatch. |
| `BytesScannedCutoffPerQuery` | long | no | range 10000000.. | The upper limit (cutoff) for the amount of bytes a single query in a workgroup is allowed to scan. |
| `RemoveBytesScannedCutoffPerQuery` | boolean | no |  | Indicates that the data usage control limit per query is removed. WorkGroupConfiguration$BytesScannedCutoffPerQuery |
| `RequesterPaysEnabled` | boolean | no |  | If set to `true`, allows members assigned to a workgroup to specify Amazon S3 Requester Pays buckets in queries. If set to `false`, workgroup members cannot query data from Requester Pays buckets, and queries that retrieve data from Requester Pays buckets cause an error. The default is `false`. For more information about Requester Pays buckets, see [Requester Pays Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/RequesterPaysBuckets.html) in the Amazon Simple Storage Service Developer Guide. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) | no |  | The engine version requested when a workgroup is updated. After the update, all queries on the workgroup run on the requested engine version. If no value was previously set, the default is Auto. |
| `RemoveCustomerContentEncryptionConfiguration` | boolean | no |  | Removes content encryption configuration from an Apache Spark-enabled Athena workgroup. |
| `AdditionalConfiguration` | string | no | length 1..128 | Contains a user defined string in JSON format for a Spark-enabled workgroup. |
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the execution role used to access user resources for Spark sessions and Identity Center enabled workgroups. This property applies only to Spark enabled workgroups and Identity Center enabled workgroups. |
| `CustomerContentEncryptionConfiguration` | [CustomerContentEncryptionConfiguration](shapes-1.md#customercontentencryptionconfiguration) | no |  |  |
| `EnableMinimumEncryptionConfiguration` | boolean | no |  | Enforces a minimal level of encryption for the workgroup for query and calculation results that are written to Amazon S3. When enabled, workgroup users can set encryption only to the minimum level set by the administrator or higher when they submit queries. This setting does not apply to Spark-enabled workgroups.<br>The `EnforceWorkGroupConfiguration` setting takes precedence over the `EnableMinimumEncryptionConfiguration` flag. This means that if `EnforceWorkGroupConfiguration` is true, the `EnableMinimumEncryptionConfiguration` flag is ignored, and the workgroup configuration for encryption is used. |
| `QueryResultsS3AccessGrantsConfiguration` | [QueryResultsS3AccessGrantsConfiguration](shapes-1.md#queryresultss3accessgrantsconfiguration) | no |  | Specifies whether Amazon S3 access grants are enabled for query results. |
| `MonitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | Contains the configuration settings for managed log persistence, delivering logs to Amazon S3 buckets, Amazon CloudWatch log groups etc. |
| `EngineConfiguration` | [EngineConfiguration](shapes-1.md#engineconfiguration) | no |  |  |

### WorkGroupState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### WorkGroupSummary

- Kind: structure
- The summary information for the workgroup, which includes its name, state, description, and the date and time it was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup. |
| `State` | [WorkGroupState](shapes-1.md#workgroupstate) | no |  | The state of the workgroup. |
| `Description` | string | no | length 0..1024 | The workgroup description. |
| `CreationTime` | timestamp | no |  | The workgroup creation date and time. |
| `EngineVersion` | [EngineVersion](shapes-1.md#engineversion) | no |  | The engine version setting for all queries on the workgroup. |
| `IdentityCenterApplicationArn` | string | no | length 0..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the IAM Identity Center enabled application associated with the workgroup. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/athena/service/2017-05-18/athena-2017-05-18.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
