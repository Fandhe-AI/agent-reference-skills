---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json
---

# Amazon S3 Tables data types (s3tables)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `s3tables`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json#L546-L556 (shape `DataFileFormat`, lines 546-556 of the model file, verbatim):

```json
    "com.amazonaws.s3tables#DataFileFormat": {
      "type": "enum",
      "members": {
        "PARQUET": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "parquet"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The action cannot be performed because you do not have the required permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is invalid or malformed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ChannelErrorCode

- Kind: enum
- Specifies the code of an error that requires your action and that is blocking a channel from committing rows to the table. The following values are possible:<br>- `kms_access_denied` – Amazon S3 Tables doesn't have permission to use the table's AWS Key Management Service (AWS KMS) key. To resolve this error, update the key policy so that Amazon S3 Tables can use the key.<br>- `kms_key_disabled` – The table's AWS KMS key is disabled, pending deletion, or pending import. To resolve this error, enable the key, cancel its scheduled deletion, or import its key material.<br>- `kms_key_not_found` – The table's AWS KMS key doesn't exist, for example because the key was deleted. You can't recover a deleted key or change the encryption key of an existing table. To continue writing rows, create a table that uses a KMS key that exists, and write rows to that table.

| Value | Description |
|---|---|
| `kms_key_disabled` |  |
| `kms_access_denied` |  |
| `kms_key_not_found` |  |

### ChannelState

- Kind: enum
- Specifies the state of a channel. `GetChannel` returns one of the following values:<br>- `active` – The channel is operating normally.<br>- `failing` – The channel can't commit rows to the table because of an error that requires your action. For details, see `errorCode` and `errorMessage` in the `GetChannel` response.

| Value | Description |
|---|---|
| `active` |  |
| `failing` |  |

### ChecksumAlgorithm

- Kind: enum
- Specifies the algorithm to use to calculate the checksum of a `PutRows` payload. The following values are possible:<br>- `CRC32`<br>- `CRC32C`<br>- `CRC64NVME`<br>- `SHA1`<br>- `SHA256`

| Value | Description |
|---|---|
| `CRC32` |  |
| `CRC32C` |  |
| `CRC64NVME` |  |
| `SHA1` |  |
| `SHA256` |  |

### CompressionCodec

- Kind: enum

| Value | Description |
|---|---|
| `zstd` |  |
| `snappy` |  |
| `gzip` |  |
| `uncompressed` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataFileFormat

- Kind: enum

| Value | Description |
|---|---|
| `parquet` |  |

### DataMigrationOverview

- Kind: structure
- The maintenance settings and migration policies for the destination table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maintenanceSettings` | [MaintenanceSettings](shapes-1.md#maintenancesettings) | yes |  | The maintenance settings for the destination table. For when these settings take effect and their default values, see `MaintenanceSettings`. |
| `migrationPolicies` | [MigrationPolicies](shapes-1.md#migrationpolicies) | yes |  | The policies for source data that doesn't fit the destination schema. |

### DataMigrationSettings

- Kind: structure
- The maintenance settings and migration policies for the destination table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maintenanceSettings` | [MaintenanceSettings](shapes-1.md#maintenancesettings) | no |  | The maintenance settings for the destination table. For when these settings take effect and their default values, see `MaintenanceSettings`. |
| `migrationPolicies` | [MigrationPolicies](shapes-1.md#migrationpolicies) | no |  | The policies for source data that doesn't fit the destination schema. |

### DestinationTable

- Kind: structure
- The table that a migration creates in a table bucket and migrates the source into.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableBucketARN` | string | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket to create the table in. |
| `namespace` | string | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace to create the table in. |
| `name` | string | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table to create. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration for the table. If you don't specify one, the table uses the default encryption configuration of its table bucket. If you specify an encryption configuration, the migration role must have the `s3tables:PutTableEncryption` permission. If you choose SSE-KMS, the migration role must have the `kms:DescribeKey`, `kms:GenerateDataKey` and `kms:Decrypt` permissions on the KMS key, and the S3 Tables maintenance principal must have access to it. For more information, see [Permissions requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html). |
| `storageClassConfiguration` | [StorageClassConfiguration](shapes-1.md#storageclassconfiguration) | no |  | The storage class configuration for the table. If you don't specify one, the table inherits the storage class configuration of its table bucket. If you specify a storage class configuration, the migration role must have the `s3tables:PutTableStorageClass` permission. |
| `tags` | map<string, string> | no |  | The tags to add to the table. A tag is a key-value pair that you apply to your resources. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). If you specify tags, the migration role must have the `s3tables:TagResource` permission. |
| `properties` | [MigrationTableProperties](shapes-1.md#migrationtableproperties) | no |  | The properties of the destination table, such as its Iceberg format version and the format of its data files. |
| `schema` | [IcebergSchemaV2](shapes-1.md#icebergschemav2) | no |  | The schema of the table to create. If you don't specify a schema, the migration infers it from the source table, with every column optional. A schema that you specify must include every partition column of the source table. It can leave out other columns only if `unmatchedSourceFieldsPolicy` is `drop`. A struct column must have the same fields as the source column. Column default values aren't supported. If you mark a column as required, every source object must have a value for it: an object with a null value in a required column fails to migrate. The destination table is partitioned in the same way as the source table. To specify fields in `icebergSortOrder`, you must specify a schema. |
| `icebergSortOrder` | [IcebergSortOrder](shapes-1.md#icebergsortorder) | no |  | The sort order of the rows within each data file that the migration writes. A sort order can have up to five fields, each naming a column of the schema that you specify by its field ID, so to use a sort order you must specify a schema. `StartTableMigration` rejects a field that names no column of the schema, or whose transform doesn't fit the column's type. |

### EncryptionConfiguration

- Kind: structure
- Configuration specifying how data should be encrypted. This structure defines the encryption algorithm and optional KMS key to be used for server-side encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sseAlgorithm` | [SSEAlgorithm](shapes-1.md#ssealgorithm) | yes |  | The server-side encryption algorithm to use. Valid values are `AES256` for S3-managed encryption keys, or `aws:kms` for Amazon Web Services KMS-managed encryption keys. If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see [Permissions requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html). |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:kms:[-a-z0-9]*:[0-9]{12}:key/.+)$` | The Amazon Resource Name (ARN) of the KMS key to use for encryption. This field is required only when `sseAlgorithm` is set to `aws:kms`. |

### FindingCategory

- Kind: enum
- The category of a compatibility report finding, by what you change to fix it. Valid values:<br>- `access` - A permission or a request setting. You don't need to change the source.<br>- `metadata` - The Amazon Web Services Glue table definition, or properties of a source object, such as its size, storage class, encryption or Parquet types.<br>- `data` - The contents of a source object, such as a partition value that can't be read, an object overwritten after an earlier migration, or a corrupt file.<br>- `internal` - An internal error in S3 Tables. Retry the migration, and contact Amazon Web Services Support if the error persists.

| Value | Description |
|---|---|
| `access` |  |
| `metadata` |  |
| `data` |  |
| `internal` |  |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- The caller isn't authorized to make the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlueTableSource

- Kind: structure
- An Amazon Web Services Glue Data Catalog table to migrate. The table must be an external Apache Hive table whose data is stored as Parquet in a general purpose bucket in the same account and Region as the table bucket. Views, transactional (ACID) tables, tables in an open table format such as Apache Iceberg, and tables registered with Amazon Web Services Lake Formation can't be migrated. If the table can't be migrated, the migration fails, and the table compatibility report lists the reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `catalogId` | string | yes | length 1..255 | The ID of the Data Catalog that contains the table. It must be your account ID. |
| `databaseName` | string | yes | length 1..255 | The name of the database that contains the table. |
| `tableName` | string | yes | length 1..255 | The name of the table. |

### IcebergCompactionSettings

- Kind: structure
- Contains details about the compaction settings for an Iceberg table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetFileSizeMB` | integer | no | range 1..2147483647 | The target file size for the table in MB. |
| `strategy` | [IcebergCompactionStrategy](shapes-1.md#icebergcompactionstrategy) | no |  | The compaction strategy to use for the table. This determines how files are selected and combined during compaction operations. |

### IcebergCompactionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `auto` |  |
| `binpack` |  |
| `sort` |  |
| `z-order` |  |

### IcebergMetadata

- Kind: structure
- Contains details about the metadata for an Iceberg table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schema` | [IcebergSchema](shapes-1.md#icebergschema) | no |  | The schema for an Iceberg table. Use this property to define table schemas with primitive types only. For schemas that include nested or complex types such as `struct`, `list`, or `map`, use `schemaV2` instead. |
| `schemaV2` | [IcebergSchemaV2](shapes-1.md#icebergschemav2) | no |  | The schema for an Iceberg table. Use this property to define table schemas that include nested or complex data types such as `struct`, `list`, or `map`, in addition to primitive types. For schemas with only primitive types, you can use either `schema` or `schemaV2`. |
| `partitionSpec` | [IcebergPartitionSpec](shapes-1.md#icebergpartitionspec) | no |  | The partition specification for the Iceberg table. Partitioning organizes data into separate files based on the values of one or more fields, which can improve query performance by reducing the amount of data scanned. Each partition field applies a transform (such as identity, year, month, or bucket) to a single field. |
| `writeOrder` | [IcebergSortOrder](shapes-1.md#icebergsortorder) | no |  | The sort order for the Iceberg table. Sort order defines how data is sorted within data files, which can improve query performance by enabling more efficient data skipping and filtering. |
| `properties` | map<string, string> | no |  | A map of custom configuration properties for the Iceberg table. |

### IcebergNullOrder

- Kind: enum

| Value | Description |
|---|---|
| `nulls-first` |  |
| `nulls-last` |  |

### IcebergPartitionField

- Kind: structure
- Defines a single partition field in an Iceberg partition specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceId` | integer | yes |  | The ID of the source schema field to partition by. This must reference a valid field ID from the table schema. |
| `transform` | string | yes |  | The partition transform to apply to the source field. Supported transforms include `identity`, `year`, `month`, `day`, `hour`, `bucket`, and `truncate`. For more information, see the [Apache Iceberg partition transforms documentation](https://iceberg.apache.org/spec/#partition-transforms). |
| `name` | string | yes |  | The name for this partition field. This name is used in the partitioned file paths. |
| `fieldId` | integer | no |  | An optional unique identifier for this partition field. If not specified, S3 Tables automatically assigns a field ID. |

### IcebergPartitionSpec

- Kind: structure
- Defines how data in an Iceberg table is partitioned. Partitioning helps optimize query performance by organizing data into separate files based on field values. Each partition field specifies a transform to apply to a source field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fields` | list<[IcebergPartitionField](shapes-1.md#icebergpartitionfield)> | yes |  | The list of partition fields that define how the table data is partitioned. Each field specifies a source field and a transform to apply. This field is required if `partitionSpec` is provided. |
| `specId` | integer | no |  | The unique identifier for this partition specification. If not specified, defaults to `0`. |

### IcebergSchema

- Kind: structure
- Contains details about the schema for an Iceberg table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fields` | list<[SchemaField](shapes-1.md#schemafield)> | yes |  | The schema fields for the table |

### IcebergSchemaV2

- Kind: structure
- Contains details about the schema for an Iceberg table. This schema format supports nested and complex data types such as `struct`, `list`, and `map`, in addition to primitive types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SchemaV2FieldType](shapes-1.md#schemav2fieldtype) | yes |  | The type of the top-level schema, which is always a `struct` type as defined in the [Apache Iceberg specification](https://iceberg.apache.org/spec/#schemas-and-data-types). This value must be `struct`. |
| `fields` | list<[SchemaV2Field](shapes-1.md#schemav2field)> | yes |  | The schema fields for the table. Each field defines a column in the table, including its name, type, and whether it is required. |
| `schemaId` | integer | no |  | An optional ID for the schema. Apache Iceberg uses schema IDs to track schema evolution. |
| `identifierFieldIds` | list<integer> | no |  | The IDs of the fields that uniquely identify each row in the table. |

### IcebergSnapshotManagementSettings

- Kind: structure
- Contains details about the snapshot management settings for an Iceberg table. The oldest snapshot expires when its age exceeds the `maxSnapshotAgeHours` and the total number of snapshots exceeds the value for the minimum number of snapshots to keep `minSnapshotsToKeep`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minSnapshotsToKeep` | integer | no | range 1..2147483647 | The minimum number of snapshots to keep. |
| `maxSnapshotAgeHours` | integer | no | range 1..2147483647 | The maximum age of a snapshot before it can be expired. |

### IcebergSortDirection

- Kind: enum

| Value | Description |
|---|---|
| `asc` |  |
| `desc` |  |

### IcebergSortField

- Kind: structure
- Defines a single sort field in an Iceberg sort order specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceId` | integer | yes |  | The ID of the source schema field to sort by. This must reference a valid field ID from the table schema. |
| `transform` | string | yes |  | The transform to apply to the source field before sorting. Use `identity` to sort by the field value directly, or specify other transforms as needed. |
| `direction` | [IcebergSortDirection](shapes-1.md#icebergsortdirection) | yes |  | The sort direction. Valid values are `asc` for ascending order or `desc` for descending order. |
| `nullOrder` | [IcebergNullOrder](shapes-1.md#icebergnullorder) | yes |  | Specifies how null values are ordered. Valid values are `nulls-first` to place nulls before non-null values, or `nulls-last` to place nulls after non-null values. |

### IcebergSortOrder

- Kind: structure
- Defines the sort order for data within an Iceberg table. Sorting data can improve query performance by enabling more efficient data skipping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `orderId` | integer | yes |  | The ID of the sort order. Use `1` for a new sort order. Apache Iceberg uses the ID to track changes to a table's sort order. |
| `fields` | list<[IcebergSortField](shapes-1.md#icebergsortfield)> | yes |  | The sort fields that define how data is sorted within files. Each field specifies a source field, sort direction, and null ordering. A sort order for a migration can have at most five fields. |

### IcebergUnreferencedFileRemovalSettings

- Kind: structure
- Contains details about the unreferenced file removal settings for an Iceberg table bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unreferencedDays` | integer | no | range 1..2147483647 | The number of days an object has to be unreferenced before it is marked as non-current. |
| `nonCurrentDays` | integer | no | range 1..2147483647 | The number of days an object has to be non-current before it is deleted. |

### IncompatibleValuesPolicy

- Kind: enum

| Value | Description |
|---|---|
| `fail` |  |
| `setNull` |  |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- The request failed due to an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Not_Yet_Run` |  |
| `Successful` |  |
| `Failed` |  |
| `Disabled` |  |

### LastSuccessfulReplicatedUpdate

- Kind: structure
- Contains information about the most recent successful replication update to a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataLocation` | string | yes | length 1..2048 | The S3 location of the metadata that was successfully replicated. |
| `timestamp` | timestamp | yes |  | The timestamp when the replication update completed successfully. |

### LoggingEnabled

- Kind: structure
- Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a table bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetBucket` | string | yes | length 3..63 | The name of the general purpose bucket that logs are delivered to. The bucket must be in the same Amazon Web Services Region and owned by the same Amazon Web Services account as the table bucket. The bucket can't use SSE-KMS or DSSE-KMS default encryption, can't have S3 Object Lock enabled, and can't have Requester Pays enabled. You can deliver logs from multiple table buckets to the same target bucket. In this case, choose a different `targetPrefix` for each table bucket so that you can tell their log objects apart. |
| `targetPrefix` | string | yes | length ..1024 | The prefix for the keys of the log objects that are delivered to the target bucket. |
| `targetObjectKeyFormat` | [TargetObjectKeyFormat](shapes-1.md#targetobjectkeyformat) | yes |  | The key format of the log objects. Log object keys are always partitioned by date. |

### MaintenanceSettings

- Kind: structure
- The maintenance settings for the destination table. The migration applies them when it creates the table: snapshot management starts then, and compaction starts after you complete the migration. If you don't specify a setting, the migration uses its default: a target file size of 512 MB, the binpack compaction strategy, at least 3 snapshots, and a maximum snapshot age of 120 hours. Unreferenced file removal follows the table bucket's configuration after you complete the migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `icebergCompaction` | [MigrationCompactionSettings](shapes-1.md#migrationcompactionsettings) | no |  | The compaction settings. |
| `icebergSnapshotManagement` | [MigrationSnapshotManagementSettings](shapes-1.md#migrationsnapshotmanagementsettings) | no |  | The snapshot management settings. |

### MaintenanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### ManagedTableInformation

- Kind: structure
- Contains information about tables that are managed by S3 Tables, including replication information for replica tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicationInformation` | [ReplicationInformation](shapes-1.md#replicationinformation) | no |  | If this table is a replica, contains information about the source table from which it is replicated. |

### MethodNotAllowedException

- Kind: structure (error, client, HTTP 405)
- The requested operation is not allowed on this resource. This may occur when attempting to modify a resource that is managed by a service or has restrictions that prevent the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MigrationCompactionSettings

- Kind: structure
- The compaction settings that a migration applies to the destination table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetFileSizeMB` | integer | no | range 64..512; model default `512` | The target size, from 64 to 512 MB, of the data files that the migration writes, and of the files that compaction writes after you complete the migration. The default is 512. |
| `strategy` | [IcebergCompactionStrategy](shapes-1.md#icebergcompactionstrategy) | no | model default `"binpack"` | The compaction strategy. The only valid value is `binpack`, which is the default. The request fails if you specify `auto`, `sort`, or `z-order`. |

### MigrationFailureCode

- Kind: enum
- The reason a migration failed. Each code names the cause, or the report that lists the findings.

| Value | Description |
|---|---|
| `rolePermissions` |  |
| `sourcePermissions` |  |
| `destinationPermissions` |  |
| `resourceNotFound` |  |
| `sourceNotSupported` |  |
| `objectMigrationReport` |  |
| `objectCompatibilityReport` |  |
| `tableCompatibilityReport` |  |
| `internalError` |  |
| `reportBucketNotSupported` |  |

### MigrationFailureReason

- Kind: structure
- The reason that a migration failed: a code and, when there is one, the resource or reason it applies to. This value is returned only when the migration is in the `failed` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [MigrationFailureCode](shapes-1.md#migrationfailurecode) | yes |  | The failure code. It names the cause or the report that lists the findings. Valid values:<br>- `rolePermissions` - S3 Tables couldn't assume the migration role, or the role doesn't have a permission that the migration needs. `detail` is the role ARN.<br>- `sourcePermissions` - The migration role couldn't read the Amazon Web Services Glue table or the source objects. `detail` names the table (`database.table`) or the source bucket.<br>- `destinationPermissions` - The migration role couldn't write to the table bucket, the destination table or the report bucket. `detail` names the destination table or the bucket.<br>- `resourceNotFound` - A resource that you specified doesn't exist, such as the Amazon Web Services Glue table, the source bucket, or the report bucket. `detail` names it.<br>- `sourceNotSupported` - The source table can't be migrated, for example because it is empty, has too many objects, or has columns or partitions that can't be migrated. The table compatibility report lists the findings.<br>- `tableCompatibilityReport` - The migration couldn't create the destination table, for example because a table with that name was created while the migration ran, or the KMS key can't be used. For a sync, the destination table changed after the previous migration. The table compatibility report lists the finding.<br>- `objectCompatibilityReport` - Some source objects can't be migrated, for example because they are archived, or because they were overwritten after an earlier migration migrated them. The object compatibility report lists them.<br>- `objectMigrationReport` - Some source objects failed to migrate. The object migration report lists them and the cause for each.<br>- `reportBucketNotSupported` - The report bucket can't receive the migration's reports, for example because it is in a different Region than the table bucket.<br>- `internalError` - S3 Tables encountered an internal error. Retry the migration, and contact Amazon Web Services Support if the error persists. A migration that waits in the `pendingReview` state for more than 30 days also fails with this code. |
| `detail` | string | no | length 1..1024 | The resource that the failure applies to, such as the role ARN, the Amazon Web Services Glue table (`database.table`) or a bucket. For `sourceNotSupported`, the reason that the source isn't supported, such as `EMPTY_TABLE`. This value isn't returned for the report codes or for `internalError`. |

### MigrationOutputConfiguration

- Kind: structure
- The bucket and prefixes that a migration writes its reports to. Every report goes to one bucket, each under its own prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 12..1024; pattern `^arn:aws[-a-z0-9]*:s3[a-z]*:[-a-z0-9]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the general purpose bucket that the migration writes every report to, for example `arn:aws:s3:::amzn-s3-demo-bucket`. Specify the ARN, not the bucket name. |
| `prefixes` | [MigrationReportPrefixes](shapes-1.md#migrationreportprefixes) | no |  | The key prefix for each report. |

### MigrationOutputOverview

- Kind: structure
- Where a migration writes its reports, and the location of each report once it is written.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 12..1024; pattern `^arn:aws[-a-z0-9]*:s3[a-z]*:[-a-z0-9]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the general purpose bucket that the migration writes every report to. |
| `tableCompatibilityReport` | [ReportOverview](shapes-1.md#reportoverview) | yes |  | The table compatibility report: the sample object that the schema is inferred from, the table-level findings, and one row for each destination column with its type change and how the migration policies apply to it. The migration writes it when planning finishes, before any data migrates. If planning fails, the report might not be written. |
| `objectCompatibilityReport` | [ReportOverview](shapes-1.md#reportoverview) | yes |  | The object compatibility report: one row for each source object under the source table's location, with whether the migration includes the object and its most severe finding. The migration writes it when planning finishes. If planning fails, the report might not be written. |
| `objectMigrationReport` | [ReportOverview](shapes-1.md#reportoverview) | yes |  | The object migration report: one row for each source object that the migration tried to migrate, with whether it migrated, how it was transformed, and why it failed. The migration writes it once, when the migration ends. It isn't written if planning fails or if a sync has nothing to migrate. |

### MigrationPolicies

- Kind: structure
- The policies for source data that doesn't fit the destination schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unmatchedSourceFieldsPolicy` | [UnmatchedSourceFieldsPolicy](shapes-1.md#unmatchedsourcefieldspolicy) | no | model default `"fail"` | The migration policy for a source field that has no matching column in the destination schema. Valid values:<br>- `fail` - Fails the migration. Source objects under the table location that no Amazon Web Services Glue partition references, including objects in a subdirectory of an unpartitioned table, also fail the migration. This is the default.<br>- `drop` - Leaves source columns that the destination schema doesn't have out of the destination table, and doesn't migrate source objects outside the Amazon Web Services Glue table's partition locations.<br>A destination schema that leaves out a partition column or a field of a struct column fails the migration under either value. |
| `incompatibleValuesPolicy` | [IncompatibleValuesPolicy](shapes-1.md#incompatiblevaluespolicy) | no | model default `"fail"` | The migration policy for a source value that the destination column's type can't hold. Valid values:<br>- `fail` - Fails the migration. This is the default.<br>- `setNull` - Writes null for a value that the destination column's type can't hold. If a column's or nested field's type in a source object is incompatible with the destination type, that column or field is null for that whole object.<br>A value that would be written as null in a required column, or a type that migration doesn't support, fails the migration under either value. |

### MigrationReportPrefixes

- Kind: structure
- The key prefix for each report. If you don't specify a prefix for a report, its keys start at the root of the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableCompatibilityReport` | string | no | length ..512 | The key prefix for the table compatibility report, up to 512 bytes. If not specified, the report's keys start at the root of the bucket. |
| `objectCompatibilityReport` | string | no | length ..512 | The key prefix for the object compatibility report, up to 512 bytes. If not specified, the report's keys start at the root of the bucket. |
| `objectMigrationReport` | string | no | length ..512 | The key prefix for the object migration report, up to 512 bytes. If not specified, the report's keys start at the root of the bucket. |

### MigrationRequestedState

- Kind: enum

| Value | Description |
|---|---|
| `queued` |  |
| `cancelled` |  |

### MigrationSnapshotManagementSettings

- Kind: structure
- The snapshot management settings that a migration applies to the destination table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minSnapshotsToKeep` | integer | no | range 3..; model default `3` | The minimum number of snapshots to keep. The value must be 3 or more. The default is 3. |
| `maxSnapshotAgeHours` | integer | no | range 1..2147483647; model default `120` | The maximum age, in hours, of a snapshot before it can be expired. The default is 120. |

### MigrationSourceType

- Kind: enum
- The type of source that a migration reads from. It names the member that is set in `SourceConfiguration`.

| Value | Description |
|---|---|
| `glueTable` |  |

### MigrationState

- Kind: enum

| Value | Description |
|---|---|
| `new` |  |
| `planning` |  |
| `pendingReview` |  |
| `queued` |  |
| `migrating` |  |
| `succeeded` |  |
| `failed` |  |
| `cancelling` |  |
| `cancelled` |  |

### MigrationStats

- Kind: structure
- The number of source objects that migrated, failed or are pending. For a sync, the counts can include objects that earlier migrations migrated. The counts are set when planning finishes and updated when the migration ends.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectsMigrated` | long | no |  | The number of source objects whose data the migration wrote to the destination table. Migrated data can be queried after the migration commits it. If the migration fails or is cancelled, some migrated objects might not be committed. |
| `objectsFailedMigration` | long | no |  | The number of source objects that didn't migrate, because they failed or because another object, such as an object in the same partition, failed. The object migration report lists the cause for each object. |
| `objectsPendingMigration` | long | no |  | The number of source objects that haven't migrated or failed yet. When a migration fails or is cancelled, these are the objects that it didn't migrate. |

### MigrationSummary

- Kind: structure
- A summary of a migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The ID of the migration. |
| `tableBucketARN` | string | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket that contains the destination table. |
| `namespace` | string | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace of the destination table. |
| `tableARN` | string | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the destination table, once the migration creates it. |
| `name` | string | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the destination table. |
| `type` | [MigrationType](shapes-1.md#migrationtype) | yes |  | The type of the migration. Valid values:<br>- `start` - A migration that `StartTableMigration` started.<br>- `sync` - A migration that `SyncTableMigration` started. |
| `state` | [MigrationState](shapes-1.md#migrationstate) | yes |  | The state of the migration. Valid values:<br>- `new` - S3 Tables accepted the request.<br>- `planning` - The migration is checking the source table, its objects and the destination for compatibility, and writing the compatibility reports.<br>- `pendingReview` - Planning finished, and the migration waits for you to continue or cancel it with `UpdateTableMigration`.<br>- `queued` - The migration is waiting to start migrating data.<br>- `migrating` - The migration is running the plan from the `planning` state: it copies data and commits it to the destination table. A migration reaches this state only if `hasValidPlan` is `true`.<br>- `succeeded` - Every planned object migrated.<br>- `failed` - The migration failed. Check `failureReason` for the cause.<br>- `cancelling` - You cancelled the migration, and it is finishing the work in progress.<br>- `cancelled` - The migration is cancelled. |
| `hasValidPlan` | boolean | no |  | A Boolean value that specifies whether planning produced a plan that the migration can run. If planning hasn't finished, this value isn't returned. |
| `createdAt` | timestamp | yes |  | The date and time that the migration was created. |
| `stateUpdatedAt` | timestamp | yes |  | The date and time that the migration's state last changed. |

### MigrationTableProperties

- Kind: structure
- The properties of the data files that a migration writes. The migration also sets the compression codec and dictionary encoding as the destination table's write properties, so they remain the table's defaults after you complete the migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `writeFormat` | [DataFileFormat](shapes-1.md#datafileformat) | no | model default `"parquet"` | The file format of the data files. The only supported format is `parquet`, the default. |
| `icebergFormatVersion` | integer | no | model default `2` | The Iceberg format version of the destination table. Valid values are `2` and `3`. The default is `2`. |
| `compressionCodec` | [CompressionCodec](shapes-1.md#compressioncodec) | no | model default `"zstd"` | The compression codec of the data files. The default is `zstd`. |
| `dictionaryEncoding` | boolean | no | model default `true` | Specifies whether the data files use dictionary encoding. The default is `true`. |

### MigrationType

- Kind: enum

| Value | Description |
|---|---|
| `start` |  |
| `sync` |  |

### NamespaceSummary

- Kind: structure
- Contains details about a namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | list<string> | yes |  | The name of the namespace. |
| `createdAt` | timestamp | yes |  | The date and time the namespace was created at. |
| `createdBy` | string | yes | length 12..12; pattern `^[0-9].*$` | The ID of the account that created the namespace. |
| `ownerAccountId` | string | yes | length 12..12; pattern `^[0-9].*$` | The ID of the account that owns the namespace. |
| `namespaceId` | string | no |  | The system-assigned unique identifier for the namespace. |
| `tableBucketId` | string | no |  | The system-assigned unique identifier for the table bucket that contains this namespace. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The request was rejected because the specified resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpenTableFormat

- Kind: enum

| Value | Description |
|---|---|
| `ICEBERG` |  |

### PartitionDateSource

- Kind: enum

| Value | Description |
|---|---|
| `EventTime` |  |
| `DeliveryTime` |  |

### PartitionedPrefix

- Kind: structure
- Amazon S3 keys for log objects are partitioned in the following format: `[targetPrefix][SourceAccountId]/[SourceRegion]/[SourceTableBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partitionDateSource` | [PartitionDateSource](shapes-1.md#partitiondatesource) | yes |  | The date to use for the log object key partitions. Valid values are `EventTime`, the time that the requests in the log were made, and `DeliveryTime`, the time that the log was delivered. |

### PayloadFormat

- Kind: enum
- Specifies the format of the rows in a `PutRows` payload. The following values are possible:<br>- `JSON` – Newline-delimited JSON: each row is one JSON object on its own line.<br>- `AVRO` – Apache Avro data in the Object Container File (OCF) format. Other Avro encodings, such as single-object encoding or Avro data without the container, aren't accepted. Each field of the writer schema must match a column of the table.

| Value | Description |
|---|---|
| `JSON` |  |
| `AVRO` |  |

### PlanningStats

- Kind: structure
- Statistics about the source and the partitions in a migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectsScanned` | long | no |  | The number of source objects that the migration found under the source table's location, whether or not it migrates them. The object compatibility report has one row for each. |
| `objectsPlanned` | long | no |  | The number of source objects in the migration. For a start, these are the source objects in the Amazon Web Services Glue table's partitions, or under the table's location if the table isn't partitioned. For a sync, these are all the source objects of the table after the sync, including objects that earlier migrations migrated. |
| `partitionCount` | long | no |  | The number of partitions in the destination table after this migration, or 0 if the source table isn't partitioned. This value is returned when planning produces a valid plan. |

### ReplicationDestination

- Kind: structure
- Specifies a destination table bucket for replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationTableBucketARN` | string | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the destination table bucket where tables will be replicated. |
| `metrics` | [ReplicationMetrics](shapes-1.md#replicationmetrics) | no |  | The replication metrics configuration for a destination. If you don't specify `metrics`, Amazon S3 Tables doesn't publish replication metrics for the destination. |

### ReplicationDestinationStatusModel

- Kind: structure
- Contains status information for a replication destination, including the current replication state, last successful update, and any error messages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicationStatus` | [ReplicationStatus](shapes-1.md#replicationstatus) | yes |  | The current status of replication to this destination. |
| `destinationTableBucketArn` | string | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the destination table bucket. |
| `destinationTableArn` | string | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the destination table. |
| `lastSuccessfulReplicatedUpdate` | [LastSuccessfulReplicatedUpdate](shapes-1.md#lastsuccessfulreplicatedupdate) | no |  | Information about the most recent successful replication update to this destination. |
| `failureMessage` | string | no |  | If replication has failed, this field contains an error message describing the failure reason. |

### ReplicationInformation

- Kind: structure
- Contains information about the source of a replicated table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceTableARN` | string | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the source table from which this table is replicated. |

### ReplicationMetrics

- Kind: structure
- Specifies the replication metrics configuration for a destination. For more information, see [Using S3 Tables replication metrics](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-metrics.html) in the Amazon Simple Storage Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ReplicationMetricsStatus](shapes-1.md#replicationmetricsstatus) | yes |  | The status of the replication metrics configuration. Valid values:<br>- `enabled` – S3 Tables publishes replication metrics for the destination.<br>- `disabled` – S3 Tables doesn't publish replication metrics for the destination. |

### ReplicationMetricsStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### ReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `completed` |  |
| `failed` |  |

### ReportOverview

- Kind: structure
- A report of a migration: the prefix it is written under and, once it is written, its key, its checksum and, for the compatibility reports, the number of blocking findings in each category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | no | length ..512 | The key prefix that the report is written under. |
| `key` | string | no | length 1..1024 | The key of the report object in the bucket. For the object compatibility and object migration reports, this is the report's manifest; for the table compatibility report, it is the report itself. This value is returned after the migration writes the report. A migration doesn't always write every report. For example, a migration that fails during planning doesn't write the object migration report. |
| `checksumCRC64NVME` | string | no | length 12..12; pattern `^[A-Za-z0-9+/]{11}=$` | The Base64-encoded CRC64NVME checksum of the object that `key` names. For a report that has a manifest, the manifest lists the checksum of each report file. This value is returned after the migration writes the report. |
| `invalidFindings` | map<[FindingCategory](shapes-1.md#findingcategory), long> | no |  | For the compatibility reports, the number of blocking findings in each category. The object compatibility report counts each blocked object once, under its most severe finding. Categories with no blocking findings are left out. |

### S3BucketDestination

- Kind: structure
- A general purpose bucket that S3 Storage Lens exports daily metrics files to. The bucket policy must allow S3 Storage Lens for Tables to write the export files to the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [StorageLensOutputFormat](shapes-1.md#storagelensoutputformat) | yes |  | The format of the export files. |
| `outputSchemaVersion` | [StorageLensOutputSchemaVersion](shapes-1.md#storagelensoutputschemaversion) | yes |  | The schema version of the export files. |
| `accountId` | string | yes | length 12..12; pattern `^[0-9].*$` | The ID of the account that owns the bucket. |
| `arn` | string | yes | length 12..1024; pattern `^arn:aws[-a-z0-9]*:s3[a-z]*:[-a-z0-9]*:([0-9]{12})?:.+$` | The Amazon Resource Name (ARN) of the bucket, such as `arn:aws:s3:::amzn-s3-demo-bucket`. |
| `prefix` | string | no | length 1..1024 | The prefix in the bucket where S3 Storage Lens delivers the export files. |
| `encryption` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The server-side encryption for the export files. To use SSE-KMS, set `sseAlgorithm` to `aws:kms` and specify `kmsKeyArn`. The KMS key must be in the same Region as the configuration. |

### SSEAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `aws:kms` |  |

### SchemaField

- Kind: structure
- Contains details about a schema field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | integer | no |  | An optional unique identifier for the schema field. Field IDs are used by Apache Iceberg to track schema evolution and maintain compatibility across schema changes. If not specified, S3 Tables automatically assigns field IDs. |
| `name` | string | yes |  | The name of the field. |
| `type` | string | yes |  | The field type. S3 Tables supports all Apache Iceberg primitive types. For more information, see the [Apache Iceberg documentation](https://iceberg.apache.org/spec/#primitive-types). |
| `required` | boolean | no | model default `false` | A Boolean value that specifies whether values are required for each row in this field. By default, this is `false` and null values are allowed in the field. If this is `true` the field does not allow null values. |

### SchemaV2Field

- Kind: structure
- Contains details about a schema field. This field format supports nested and complex data types such as `struct`, `list`, and `map`, in addition to primitive types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | integer | yes |  | The unique identifier for the schema field. Field IDs are used by Apache Iceberg to track schema evolution and maintain compatibility across schema changes. |
| `name` | string | yes |  | The name of the field. |
| `type` | document | yes |  | The data type of the field. This can be a primitive type string such as `boolean`, `int`, `long`, `float`, `double`, `string`, `binary`, `date`, `timestamp`, or `timestamptz`, or a complex type represented as a JSON object for nested types such as `struct`, `list`, or `map`. For more information, see the [Apache Iceberg schemas and data types documentation](https://iceberg.apache.org/spec/#schemas-and-data-types). |
| `required` | boolean | yes |  | A Boolean value that specifies whether values are required for each row in this field. If this is `true`, the field does not allow null values. |
| `doc` | string | no |  | An optional description of the field. |

### SchemaV2FieldType

- Kind: enum

| Value | Description |
|---|---|
| `struct` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The request failed because the service is temporarily unavailable. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceConfiguration

- Kind: union
- The source to migrate from. Set exactly one member, and set `sourceType` to match it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueTable` | [GlueTableSource](shapes-1.md#gluetablesource) | no |  | An Amazon Web Services Glue Data Catalog table to migrate. The table must be an external Apache Hive table whose data is stored as Parquet in a general purpose bucket in the same account and Region as the table bucket. Views, transactional (ACID) tables, tables in an open table format such as Apache Iceberg, and tables registered with Amazon Web Services Lake Formation can't be migrated. If the table can't be migrated, the migration fails, and the table compatibility report lists the reason. |

### StorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `INTELLIGENT_TIERING` |  |

### StorageClassConfiguration

- Kind: structure
- The configuration details for the storage class of tables or table buckets. This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageClass` | [StorageClass](shapes-1.md#storageclass) | yes |  | The storage class for the table or table bucket. Valid values include storage classes optimized for different access patterns and cost profiles. |

### StorageLensAwsOrg

- Kind: structure
- The Amazon Web Services organization for an organization-level S3 Storage Lens configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..2048; pattern `^arn:aws[-a-z0-9]*:organizations::[0-9]{12}:organization/[a-z]-[a-z0-9]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services organization that your account belongs to, such as `arn:aws:organizations::111122223333:organization/o-exampleorgid`. |

### StorageLensConfiguration

- Kind: structure
- An Amazon S3 Storage Lens for Tables configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_.]+$` | The ID of the S3 Storage Lens configuration. In a `PutStorageLensConfiguration` request, it must match `storageLensId`. |
| `advancedMetricsCategories` | list<[StorageLensMetricsCategoryType](shapes-1.md#storagelensmetricscategorytype)> | yes |  | The metrics categories that S3 Storage Lens collects advanced metrics for. Every configuration includes the basic storage metrics. Advanced metrics are optional and incur charges. To collect only the basic storage metrics, specify an empty list. Each category can appear in the list only once. Valid values:<br>- `StorageMetrics` - How much data your tables store, such as meterable bytes and file counts by Apache Iceberg file type (data files, delete files, metadata files, and manifest files), and each table's maintenance settings. Specify this category to collect the advanced storage metrics in addition to the basic storage metrics.<br>- `ActivityMetrics` - How your tables are accessed, such as request counts by request type, bytes uploaded and downloaded, error counts by status code, and request latency.<br>- `MaintenanceMetrics` - What managed table maintenance did, such as the outcomes of compaction, unreferenced file removal, and snapshot expiration, including the files that each operation removed and any errors that occurred. |
| `include` | [StorageLensScope](shapes-1.md#storagelensscope) | no |  | The table buckets and Regions to include in the configuration. You can specify `include` or `exclude`, but not both. If you specify `include`, it must contain at least one table bucket or Region. |
| `exclude` | [StorageLensScope](shapes-1.md#storagelensscope) | no |  | The table buckets and Regions to exclude from the configuration. You can specify `include` or `exclude`, but not both. If you specify `exclude`, it must contain at least one table bucket or Region. |
| `dataExport` | [StorageLensDataExport](shapes-1.md#storagelensdataexport) | no |  | The properties of your S3 Storage Lens metrics export, including the destinations, schema, and format. If you specify `dataExport`, you must specify at least one destination. |
| `isEnabled` | boolean | yes |  | Specifies whether the S3 Storage Lens configuration is enabled. |
| `awsOrg` | [StorageLensAwsOrg](shapes-1.md#storagelensawsorg) | no |  | The Amazon Web Services organization for an organization-level configuration. To create an organization-level configuration, you must send the request from the organization's management account or from a delegated administrator account for S3 Storage Lens, and trusted access for S3 Storage Lens must be enabled in Amazon Web Services Organizations. An organization-level configuration can't include or exclude specific table buckets. |
| `storageLensArn` | string | no | length 4..1024; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:storage-lens/.+$` | The Amazon Resource Name (ARN) of the S3 Storage Lens configuration, such as `arn:aws:s3tables:us-east-1:111122223333:storage-lens/example-configuration`. This property is read-only. S3 Storage Lens ignores it in a `PutStorageLensConfiguration` request. |

### StorageLensConfigurationItem

- Kind: structure
- Specifies whether an S3 Storage Lens feature, such as publishing metrics to Amazon CloudWatch, is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isEnabled` | boolean | yes |  | Specifies whether the feature is enabled. |

### StorageLensConfigurationSummary

- Kind: structure
- Contains details about an S3 Storage Lens configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `homeRegion` | string | yes | length 5..30; pattern `^[a-z0-9-]+$` | The home Region of the S3 Storage Lens configuration. S3 Storage Lens stores the configuration's metrics in this Region. |
| `id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_.]+$` | The ID of the S3 Storage Lens configuration. |
| `storageLensArn` | string | yes | length 4..1024; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:storage-lens/.+$` | The Amazon Resource Name (ARN) of the S3 Storage Lens configuration. |
| `isEnabled` | boolean | no |  | Specifies whether the S3 Storage Lens configuration is enabled. |

### StorageLensDataExport

- Kind: structure
- The properties of your S3 Storage Lens metrics export, including the destinations, schema, and format. You must specify at least one destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchMetrics` | [StorageLensConfigurationItem](shapes-1.md#storagelensconfigurationitem) | no |  | Specifies whether S3 Storage Lens publishes metrics to Amazon CloudWatch. |
| `s3BucketDestination` | [S3BucketDestination](shapes-1.md#s3bucketdestination) | no |  | The general purpose bucket that S3 Storage Lens exports metrics files to. |
| `storageLensTableDestination` | [StorageLensTableDestination](shapes-1.md#storagelenstabledestination) | no |  | Specifies whether S3 Storage Lens exports metrics to read-only tables in the Amazon Web Services managed table bucket `aws-s3`. |

### StorageLensMetricsCategoryType

- Kind: enum
- A category of S3 Storage Lens for Tables metrics.

| Value | Description |
|---|---|
| `ActivityMetrics` |  |
| `MaintenanceMetrics` |  |
| `StorageMetrics` |  |

### StorageLensOutputFormat

- Kind: enum
- The format of S3 Storage Lens metrics export files.

| Value | Description |
|---|---|
| `CSV` |  |
| `Parquet` |  |

### StorageLensOutputSchemaVersion

- Kind: enum
- The schema version of S3 Storage Lens metrics export files.

| Value | Description |
|---|---|
| `V_1` |  |

### StorageLensScope

- Kind: structure
- The table buckets and Regions that an S3 Storage Lens configuration includes or excludes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableBuckets` | list<string> | no |  | The Amazon Resource Names (ARNs) of the table buckets, up to 50. |
| `regions` | list<string> | no |  | The Regions, such as `us-east-1`, up to 50. A configuration can report on table buckets in Regions other than its home Region. |

### StorageLensTableDestination

- Kind: structure
- Configures S3 Storage Lens to export metrics to read-only Apache Iceberg tables in the Amazon Web Services managed table bucket `aws-s3` in your account. This stores your metrics in a structured, queryable table format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isEnabled` | boolean | yes |  | Specifies whether the export to tables is enabled. When set to `true`, S3 Storage Lens exports metrics to tables in addition to any other destinations that you configure. |
| `encryption` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The server-side encryption for the tables that S3 Storage Lens exports metrics to. To use SSE-KMS, set `sseAlgorithm` to `aws:kms` and specify `kmsKeyArn`. The KMS key must be in the same Region as the configuration. After S3 Storage Lens creates the tables, you can't change their encryption. |

### TableBucketLoggingStatus

- Kind: structure
- The server access logging status of a table bucket. To enable logging, specify `loggingEnabled`. To disable logging, specify an empty `TableBucketLoggingStatus`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loggingEnabled` | [LoggingEnabled](shapes-1.md#loggingenabled) | no |  | Where logs for the table bucket are delivered and how the log objects are named. Must be populated to enable logging. |

### TableBucketMaintenanceConfigurationValue

- Kind: structure
- Details about the values that define the maintenance configuration for a table bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [MaintenanceStatus](shapes-1.md#maintenancestatus) | no |  | The status of the maintenance configuration. |
| `settings` | [TableBucketMaintenanceSettings](shapes-1.md#tablebucketmaintenancesettings) | no |  | Contains details about the settings of the maintenance configuration. |

### TableBucketMaintenanceSettings

- Kind: union
- Contains details about the maintenance settings for the table bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `icebergUnreferencedFileRemoval` | [IcebergUnreferencedFileRemovalSettings](shapes-1.md#icebergunreferencedfileremovalsettings) | no |  | The unreferenced file removal settings for the table bucket. |

### TableBucketMaintenanceType

- Kind: enum

| Value | Description |
|---|---|
| `icebergUnreferencedFileRemoval` |  |

### TableBucketReplicationConfiguration

- Kind: structure
- The replication configuration for a table bucket. This configuration defines how tables in the source bucket are replicated to destination table buckets, including the IAM role used for replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | string | yes | length 20..2048; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that S3 Tables assumes to replicate tables on your behalf. |
| `rules` | list<[TableBucketReplicationRule](shapes-1.md#tablebucketreplicationrule)> | yes | length 1..1 | An array of replication rules that define which tables to replicate and where to replicate them. |

### TableBucketReplicationRule

- Kind: structure
- Defines a rule for replicating tables from a source table bucket to one or more destination table buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinations` | list<[ReplicationDestination](shapes-1.md#replicationdestination)> | yes | length 1..5 | An array of destination table buckets where tables should be replicated. |

### TableBucketSummary

- Kind: structure
- Contains details about a table bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `name` | string | yes | length 3..63; pattern `^[0-9a-z-]*$` | The name of the table bucket. |
| `ownerAccountId` | string | yes | length 12..12; pattern `^[0-9].*$` | The ID of the account that owns the table bucket. |
| `createdAt` | timestamp | yes |  | The date and time the table bucket was created at. |
| `tableBucketId` | string | no |  | The system-assigned unique identifier for the table bucket. |
| `type` | [TableBucketType](shapes-1.md#tablebuckettype) | no |  | The type of the table bucket. |

### TableBucketType

- Kind: enum

| Value | Description |
|---|---|
| `customer` |  |
| `aws` |  |

### TableMaintenanceConfigurationValue

- Kind: structure
- The values that define a maintenance configuration for a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [MaintenanceStatus](shapes-1.md#maintenancestatus) | no |  | The status of the maintenance configuration. |
| `settings` | [TableMaintenanceSettings](shapes-1.md#tablemaintenancesettings) | no |  | Contains details about the settings for the maintenance configuration. |

### TableMaintenanceJobStatusValue

- Kind: structure
- Details about the status of a maintenance job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [JobStatus](shapes-1.md#jobstatus) | yes |  | The status of the job. |
| `lastRunTimestamp` | timestamp | no |  | The date and time that the maintenance job was last run. |
| `failureMessage` | string | no |  | The failure message of a failed job. |

### TableMaintenanceJobType

- Kind: enum

| Value | Description |
|---|---|
| `icebergCompaction` |  |
| `icebergSnapshotManagement` |  |
| `icebergUnreferencedFileRemoval` |  |

### TableMaintenanceSettings

- Kind: union
- Contains details about maintenance settings for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `icebergCompaction` | [IcebergCompactionSettings](shapes-1.md#icebergcompactionsettings) | no |  | Contains details about the Iceberg compaction settings for the table. |
| `icebergSnapshotManagement` | [IcebergSnapshotManagementSettings](shapes-1.md#icebergsnapshotmanagementsettings) | no |  | Contains details about the Iceberg snapshot management settings for the table. |

### TableMaintenanceType

- Kind: enum

| Value | Description |
|---|---|
| `icebergCompaction` |  |
| `icebergSnapshotManagement` |  |

### TableMetadata

- Kind: union
- Contains details about the table metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iceberg` | [IcebergMetadata](shapes-1.md#icebergmetadata) | no |  | Contains details about the metadata of an Iceberg table. |

### TableRecordExpirationConfigurationValue

- Kind: structure
- The expiration configuration settings for records in a table, and the status of the configuration. If the status of the configuration is enabled, records expire and are automatically removed after the number of days specified in the record expiration settings for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [TableRecordExpirationStatus](shapes-1.md#tablerecordexpirationstatus) | no |  | The status of the expiration settings for records in the table. |
| `settings` | [TableRecordExpirationSettings](shapes-1.md#tablerecordexpirationsettings) | no |  | The expiration settings for records in the table. |

### TableRecordExpirationJobMetrics

- Kind: structure
- Provides metrics for the record expiration job that most recently ran for a table. The metrics provide insight into the amount of data that was removed when the job ran.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deletedDataFiles` | long | no |  | The total number of data files that were removed when the job ran. |
| `deletedRecords` | long | no |  | The total number of records that were removed when the job ran. |
| `removedFilesSize` | long | no |  | The total size (in bytes) of the data files that were removed when the job ran. |

### TableRecordExpirationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `NotYetRun` |  |
| `Successful` |  |
| `Failed` |  |
| `Disabled` |  |

### TableRecordExpirationSettings

- Kind: structure
- The record expiration setting that specifies when records expire and are automatically removed from a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `days` | integer | no | range 1..2147483647 | If you enable record expiration for a table, you can specify the number of days to retain your table records. For example, to retain your table records for one year, set this value to `365`. |

### TableRecordExpirationStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### TableReplicationConfiguration

- Kind: structure
- The replication configuration for an individual table. This configuration defines how the table is replicated to destination tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | string | yes | length 20..2048; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that S3 Tables assumes to replicate the table on your behalf. |
| `rules` | list<[TableReplicationRule](shapes-1.md#tablereplicationrule)> | yes | length 1..1 | An array of replication rules that define where this table should be replicated. |

### TableReplicationRule

- Kind: structure
- Defines a rule for replicating a table to one or more destination tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinations` | list<[ReplicationDestination](shapes-1.md#replicationdestination)> | yes | length 1..5 | An array of destination table buckets where this table should be replicated. |

### TableSummary

- Kind: structure
- Contains details about a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | list<string> | yes |  | The name of the namespace. |
| `name` | string | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `type` | [TableType](shapes-1.md#tabletype) | yes |  | The type of the table. |
| `tableARN` | string | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `createdAt` | timestamp | yes |  | The date and time the table was created at. |
| `modifiedAt` | timestamp | yes |  | The date and time the table was last modified at. |
| `managedByService` | string | no |  | The Amazon Web Services service managing this table, if applicable. For example, a replicated table is managed by the S3 Tables replication service. |
| `namespaceId` | string | no |  | The unique identifier for the namespace that contains this table. |
| `tableBucketId` | string | no |  | The unique identifier for the table bucket that contains this table. |

### TableType

- Kind: enum

| Value | Description |
|---|---|
| `customer` |  |
| `aws` |  |

### TargetObjectKeyFormat

- Kind: structure
- The key format of the log objects. Only `partitionedPrefix` is supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partitionedPrefix` | [PartitionedPrefix](shapes-1.md#partitionedprefix) | yes |  | Partitions log object keys by date. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnmatchedSourceFieldsPolicy

- Kind: enum

| Value | Description |
|---|---|
| `fail` |  |
| `drop` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
