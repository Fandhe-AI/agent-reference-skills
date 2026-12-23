---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json
---

# Amazon S3 Tables operations (s3tables) (part 1/2)

## Signature / Usage

Operations of `s3tables` (sdkId `S3Tables`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CompleteTableMigration`

- Completes the migration of a table. The table's most recent migration must be in the `succeeded`, `failed` or `cancelled` state. After you complete the migration, you can't sync the table again, and you can write to and maintain the table as you do any other table: compaction starts, and unreferenced file removal follows the table bucket's configuration. You can't undo this operation. Calling it again for the same table returns a `ConflictException`.<br>Permissions<br>- You must have the `s3tables:CompleteTableMigration` permission to use this operation.
- HTTP: `POST /complete-table-migration` (success 204)
- CLI: `aws s3tables complete-table-migration`
- boto3: `complete_table_migration` (client `s3tables`)
- IAM actions: `s3tables:CompleteTableMigration`
- Idempotent

Request (`CompleteTableMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableARN` | string | query `tableARN` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the migrated table to complete the migration of. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateNamespace`

- Creates a namespace. A namespace is a logical grouping of tables within your table bucket, which you can use to organize tables. For more information, see [Create a namespace](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:CreateNamespace` permission to use this operation.
- HTTP: `PUT /namespaces/{tableBucketARN}` (success 200)
- CLI: `aws s3tables create-namespace`
- boto3: `create_namespace` (client `s3tables`)
- IAM actions: `s3tables:CreateNamespace`

Request (`CreateNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket to create the namespace in. |
| `namespace` | list<string> | body | yes | length 1..1 | A name for the namespace. |

Response (`CreateNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableBucketARN` | string | body | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket the namespace was created in. |
| `namespace` | list<string> | body |  | The name of the namespace. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateTable`

- Creates a new table associated with the given namespace in a table bucket. For more information, see [Creating an Amazon S3 table](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-create.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>- You must have the `s3tables:CreateTable` permission to use this operation.<br>- If you use this operation with the optional `metadata` request parameter you must have the `s3tables:PutTableData` permission.<br>- If you use this operation with the optional `encryptionConfiguration` request parameter you must have the `s3tables:PutTableEncryption` permission.<br>- If you use this operation with the `storageClassConfiguration` request parameter, you must have the `s3tables:PutTableStorageClass` permission.<br>- To create a table with tags, you must have the `s3tables:TagResource` permission in addition to `s3tables:CreateTable` permission.<br>Note:<br>Additionally, If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see [Permissions requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html).
- HTTP: `PUT /tables/{tableBucketARN}/{namespace}` (success 200)
- CLI: `aws s3tables create-table`
- boto3: `create_table` (client `s3tables`)
- IAM actions: `s3tables:CreateTable`, `s3tables:PutTableEncryption`, `s3tables:PutTableStorageClass`, `s3tables:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3tables:PutTableData`

Request (`CreateTableRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket to create the table in. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace to associated with the table. |
| `name` | string | body | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name for the table. |
| `format` | [OpenTableFormat](shapes-1.md#opentableformat) | body | yes |  | The format for the table. |
| `metadata` | [TableMetadata](shapes-1.md#tablemetadata) | body | no |  | The metadata for the table. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The encryption configuration to use for the table. This configuration specifies the encryption algorithm and, if using SSE-KMS, the KMS key to use for encrypting the table.<br>Note:<br>If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see [Permissions requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html). |
| `storageClassConfiguration` | [StorageClassConfiguration](shapes-1.md#storageclassconfiguration) | body | no |  | The storage class configuration for the table. If not specified, the table inherits the storage class configuration from its table bucket. Specify this parameter to override the bucket's default storage class for this table. |
| `tags` | map<string, string> | body | no |  | A map of user-defined tags that you would like to apply to the table that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs for, and control access to resources. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).<br>Note:<br>You must have the `s3tables:TagResource` permission in addition to `s3tables:CreateTable` permission to create a table with tags. |

Response (`CreateTableResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableARN` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `versionToken` | string | body | length 1..2048 | The version token of the table. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateTableBucket`

- Creates a table bucket. For more information, see [Creating a table bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>- You must have the `s3tables:CreateTableBucket` permission to use this operation.<br>- If you use this operation with the optional `encryptionConfiguration` parameter you must have the `s3tables:PutTableBucketEncryption` permission.<br>- If you use this operation with the `storageClassConfiguration` request parameter, you must have the `s3tables:PutTableBucketStorageClass` permission.<br>- To create a table bucket with tags, you must have the `s3tables:TagResource` permission in addition to `s3tables:CreateTableBucket` permission.
- HTTP: `PUT /buckets` (success 200)
- CLI: `aws s3tables create-table-bucket`
- boto3: `create_table_bucket` (client `s3tables`)
- IAM actions: `s3tables:CreateTableBucket`, `s3tables:PutTableBucketEncryption`, `s3tables:PutTableBucketPolicy`, `s3tables:PutTableBucketStorageClass`, `s3tables:TagResource`

Request (`CreateTableBucketRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..63; pattern `^[0-9a-z-]*$` | The name for the table bucket. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The encryption configuration to use for the table bucket. This configuration specifies the default encryption settings that will be applied to all tables created in this bucket unless overridden at the table level. The configuration includes the encryption algorithm and, if using SSE-KMS, the KMS key to use. |
| `storageClassConfiguration` | [StorageClassConfiguration](shapes-1.md#storageclassconfiguration) | body | no |  | The default storage class configuration for the table bucket. This configuration will be applied to all new tables created in this bucket unless overridden at the table level. If not specified, the service default storage class will be used. |
| `tags` | map<string, string> | body | no |  | A map of user-defined tags that you would like to apply to the table bucket that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize and control access to resources. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).<br>Note:<br>You must have the `s3tables:TagResource` permission in addition to `s3tables:CreateTableBucket` permisson to create a table bucket with tags. |

Response (`CreateTableBucketResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteNamespace`

- Deletes a namespace. For more information, see [Delete a namespace](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-delete.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:DeleteNamespace` permission to use this operation.
- HTTP: `DELETE /namespaces/{tableBucketARN}/{namespace}` (success 204)
- CLI: `aws s3tables delete-namespace`
- boto3: `delete_namespace` (client `s3tables`)
- IAM actions: `s3tables:DeleteNamespace`
- Idempotent

Request (`DeleteNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket associated with the namespace. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the namespace. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteStorageLensConfiguration`

- Deletes an Amazon S3 Storage Lens for Tables configuration. Send the request to the configuration's home Region. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:DeleteStorageLensConfiguration` permission to use this operation. For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the Amazon Simple Storage Service User Guide.
- HTTP: `DELETE /storagelens/{storageLensId}`
- CLI: `aws s3tables delete-storage-lens-configuration`
- boto3: `delete_storage_lens_configuration` (client `s3tables`)
- IAM actions: `s3tables:DeleteStorageLensConfiguration`
- Idempotent

Request (`DeleteStorageLensConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `storageLensId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_.]+$` | The ID of the S3 Storage Lens configuration. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTable`

- Deletes a table. For more information, see [Deleting an Amazon S3 table](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-delete.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:DeleteTable` permission to use this operation.
- HTTP: `DELETE /tables/{tableBucketARN}/{namespace}/{name}` (success 204)
- CLI: `aws s3tables delete-table`
- boto3: `delete_table` (client `s3tables`)
- IAM actions: `s3tables:DeleteTable`
- Idempotent

Request (`DeleteTableRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket that contains the table. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `versionToken` | string | query `versionToken` | no | length 1..2048 | The version token of the table. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTableBucket`

- Deletes a table bucket. For more information, see [Deleting a table bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:DeleteTableBucket` permission to use this operation.
- HTTP: `DELETE /buckets/{tableBucketARN}` (success 204)
- CLI: `aws s3tables delete-table-bucket`
- boto3: `delete_table_bucket` (client `s3tables`)
- IAM actions: `s3tables:DeleteTableBucket`
- Idempotent

Request (`DeleteTableBucketRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTableBucketEncryption`

- Deletes the encryption configuration for a table bucket.<br>Permissions<br>You must have the `s3tables:DeleteTableBucketEncryption` permission to use this operation.
- HTTP: `DELETE /buckets/{tableBucketARN}/encryption` (success 204)
- CLI: `aws s3tables delete-table-bucket-encryption`
- boto3: `delete_table_bucket_encryption` (client `s3tables`)
- IAM actions: `s3tables:DeleteTableBucketEncryption`
- Idempotent

Request (`DeleteTableBucketEncryptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTableBucketMetricsConfiguration`

- Deletes the metrics configuration for a table bucket.<br>Permissions<br>You must have the `s3tables:DeleteTableBucketMetricsConfiguration` permission to use this operation.
- HTTP: `DELETE /buckets/{tableBucketARN}/metrics` (success 204)
- CLI: `aws s3tables delete-table-bucket-metrics-configuration`
- boto3: `delete_table_bucket_metrics_configuration` (client `s3tables`)
- IAM actions: `s3tables:DeleteTableBucketMetricsConfiguration`
- Idempotent

Request (`DeleteTableBucketMetricsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTableBucketPolicy`

- Deletes a table bucket policy. For more information, see [Deleting a table bucket policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html#table-bucket-policy-delete) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:DeleteTableBucketPolicy` permission to use this operation.
- HTTP: `DELETE /buckets/{tableBucketARN}/policy` (success 204)
- CLI: `aws s3tables delete-table-bucket-policy`
- boto3: `delete_table_bucket_policy` (client `s3tables`)
- IAM actions: `s3tables:DeleteTableBucketPolicy`
- Idempotent

Request (`DeleteTableBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTableBucketReplication`

- Deletes the replication configuration for a table bucket. After deletion, new table updates will no longer be replicated to destination buckets, though existing replicated tables will remain in destination buckets.<br>Permissions<br>You must have the `s3tables:DeleteTableBucketReplication` permission to use this operation.
- HTTP: `DELETE /table-bucket-replication` (success 204)
- CLI: `aws s3tables delete-table-bucket-replication`
- boto3: `delete_table_bucket_replication` (client `s3tables`)
- IAM actions: `s3tables:DeleteTableBucketReplication`
- Idempotent

Request (`DeleteTableBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | query `tableBucketARN` | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `versionToken` | string | query `versionToken` | no | length 1..2048 | A version token from a previous GetTableBucketReplication call. Use this token to ensure you're deleting the expected version of the configuration. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTablePolicy`

- Deletes a table policy. For more information, see [Deleting a table policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html#table-policy-delete) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:DeleteTablePolicy` permission to use this operation.
- HTTP: `DELETE /tables/{tableBucketARN}/{namespace}/{name}/policy` (success 204)
- CLI: `aws s3tables delete-table-policy`
- boto3: `delete_table_policy` (client `s3tables`)
- IAM actions: `s3tables:DeleteTablePolicy`
- Idempotent

Request (`DeleteTablePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket that contains the table. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The table name. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTableReplication`

- Deletes the replication configuration for a specific table. After deletion, new updates to this table will no longer be replicated to destination tables, though existing replicated copies will remain in destination buckets.<br>Permissions<br>You must have the `s3tables:DeleteTableReplication` permission to use this operation.
- HTTP: `DELETE /table-replication` (success 204)
- CLI: `aws s3tables delete-table-replication`
- boto3: `delete_table_replication` (client `s3tables`)
- IAM actions: `s3tables:DeleteTableReplication`
- Idempotent

Request (`DeleteTableReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `versionToken` | string | query `versionToken` | yes |  | A version token from a previous GetTableReplication call. Use this token to ensure you're deleting the expected version of the configuration. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DisassociateTableReplication`

- Disassociates a replica table from replication, making it a standalone writable table. Any in-progress replication to the table stops, and in-flight commits fail without being committed to the table. Disassociating a table from replication is permanent and can't be reversed.<br>You can only disassociate a replica table. If you call this operation on a table that isn't a replica table, including a table that you have already disassociated, the request fails.<br>After you disassociate a table from replication, you can write to the table as you do any other table. `GetTable` no longer returns `managedByService` and `managedTableInformation` for the table, and `ListTables` no longer returns `managedByService` for it. On the source table, `GetTableReplicationStatus` reports a failure for this destination the next time replication to it is attempted.<br>Disassociating a table from replication doesn't change its maintenance configuration. Review the maintenance settings of the table, such as compaction, after you disassociate it.<br>Permissions<br>You must have the `s3tables:DisassociateTableReplication` permission to use this operation.
- HTTP: `PUT /table-replication/disassociate` (success 200)
- CLI: `aws s3tables disassociate-table-replication`
- boto3: `disassociate_table_replication` (client `s3tables`)
- IAM actions: `s3tables:DisassociateTableReplication`

Request (`DisassociateTableReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the replica table to disassociate from replication. |

Response (`DisassociateTableReplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetChannel`

- Gets the current state of a table's channel in Amazon S3 Tables.<br>The operation returns the following information about the channel:<br>- The state of the channel<br>- The approximate number of rows that the channel has buffered and not yet committed to the table<br>- An error code and a message that describe the error, if an error blocks commits<br>The default channel is created the first time that `PutRows` writes to the table. Until then, `GetChannel` fails with a `NotFoundException` error.<br>Permissions<br>To use this operation, you must have the `s3tables:GetChannel` permission on the table.
- HTTP: `GET /tables/channel` (success 200)
- CLI: `aws s3tables get-channel`
- boto3: `get_channel` (client `s3tables`)
- IAM actions: `s3tables:GetChannel`
- Read-only

Request (`GetChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableARN` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table that the channel belongs to. |
| `channelId` | string | query `channelId` | no | length 1..64; pattern `^[a-z0-9-]+$`; model default `"default"` | The identifier of the channel whose state you want to get. If you don't specify a channel, the operation uses `default`. Only `default` is supported. |

Response (`GetChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `state` | [ChannelState](shapes-1.md#channelstate) | body |  | The current state of the channel. The state is one of the following values:<br>- `active` – The channel is operating normally.<br>- `failing` – The channel can't commit rows to the table because of an error that requires your action. For details, see `errorCode` and `errorMessage`. |
| `approximateNumberOfBufferedRows` | long | body |  | The approximate number of rows that the channel has buffered and not yet committed to the table. |
| `errorCode` | [ChannelErrorCode](shapes-1.md#channelerrorcode) | body |  | The code of the error that's blocking the channel from committing buffered rows to the table. For how to fix each error, see `ChannelErrorCode`. `GetChannel` returns this value only when `state` is `failing`. |
| `errorMessage` | string | body |  | A message that describes the error in `errorCode`. `GetChannel` returns this value only together with `errorCode`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetNamespace`

- Gets details about a namespace. For more information, see [Table namespaces](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetNamespace` permission to use this operation.
- HTTP: `GET /namespaces/{tableBucketARN}/{namespace}`
- CLI: `aws s3tables get-namespace`
- boto3: `get_namespace` (client `s3tables`)
- IAM actions: `s3tables:GetNamespace`
- Read-only

Request (`GetNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the namespace. |

Response (`GetNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `namespace` | list<string> | body |  | The name of the namespace. |
| `createdAt` | timestamp | body |  | The date and time the namespace was created at. |
| `createdBy` | string | body | length 12..12; pattern `^[0-9].*$` | The ID of the account that created the namespace. |
| `ownerAccountId` | string | body | length 12..12; pattern `^[0-9].*$` | The ID of the account that owns the namespcace. |
| `namespaceId` | string | body |  | The unique identifier of the namespace. |
| `tableBucketId` | string | body |  | The unique identifier of the table bucket containing this namespace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetStorageLensConfiguration`

- Gets an Amazon S3 Storage Lens for Tables configuration. Send the request to the configuration's home Region. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the Amazon Simple Storage Service User Guide. For a complete list of S3 Storage Lens for Tables metrics, see [Amazon S3 Storage Lens for Tables metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetStorageLensConfiguration` permission to use this operation. For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the Amazon Simple Storage Service User Guide.
- HTTP: `GET /storagelens/{storageLensId}`
- CLI: `aws s3tables get-storage-lens-configuration`
- boto3: `get_storage_lens_configuration` (client `s3tables`)
- IAM actions: `s3tables:GetStorageLensConfiguration`
- Read-only

Request (`GetStorageLensConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `storageLensId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_.]+$` | The ID of the S3 Storage Lens configuration. |

Response (`GetStorageLensConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `storageLensConfiguration` | [StorageLensConfiguration](shapes-1.md#storagelensconfiguration) | body |  | The S3 Storage Lens configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTable`

- Gets details about a table. For more information, see [S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-tables.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetTable` permission to use this operation.
- HTTP: `GET /get-table`
- CLI: `aws s3tables get-table`
- boto3: `get_table` (client `s3tables`)
- IAM actions: `s3tables:GetTable`
- Read-only

Request (`GetTableRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | query `tableBucketARN` | no | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket associated with the table. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[0-9a-z_]*$` | The name of the namespace the table is associated with. |
| `name` | string | query `name` | no | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `tableArn` | string | query `tableArn` | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |

Response (`GetTableResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `type` | [TableType](shapes-1.md#tabletype) | body |  | The type of the table. |
| `tableARN` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `namespace` | list<string> | body |  | The namespace associated with the table. |
| `namespaceId` | string | body |  | The unique identifier of the namespace containing this table. |
| `versionToken` | string | body | length 1..2048 | The version token of the table. |
| `metadataLocation` | string | body | length 1..2048 | The metadata location of the table. |
| `warehouseLocation` | string | body | length 1..2048 | The warehouse location of the table. |
| `createdAt` | timestamp | body |  | The date and time the table bucket was created at. |
| `createdBy` | string | body | length 12..12; pattern `^[0-9].*$` | The ID of the account that created the table. |
| `managedByService` | string | body |  | The service that manages the table. |
| `modifiedAt` | timestamp | body |  | The date and time the table was last modified on. |
| `modifiedBy` | string | body | length 12..12; pattern `^[0-9].*$` | The ID of the account that last modified the table. |
| `ownerAccountId` | string | body | length 12..12; pattern `^[0-9].*$` | The ID of the account that owns the table. |
| `format` | [OpenTableFormat](shapes-1.md#opentableformat) | body |  | The format of the table. |
| `tableBucketId` | string | body |  | The unique identifier of the table bucket containing this table. |
| `managedTableInformation` | [ManagedTableInformation](shapes-1.md#managedtableinformation) | body |  | If this table is managed by S3 Tables, contains additional information such as replication details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableBucket`

- Gets details on a table bucket. For more information, see [Viewing details about an Amazon S3 table bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-details.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetTableBucket` permission to use this operation.
- HTTP: `GET /buckets/{tableBucketARN}`
- CLI: `aws s3tables get-table-bucket`
- boto3: `get_table_bucket` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucket`
- Read-only

Request (`GetTableBucketRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response (`GetTableBucketResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `name` | string | body | length 3..63; pattern `^[0-9a-z-]*$` | The name of the table bucket |
| `ownerAccountId` | string | body | length 12..12; pattern `^[0-9].*$` | The ID of the account that owns the table bucket. |
| `createdAt` | timestamp | body |  | The date and time the table bucket was created. |
| `tableBucketId` | string | body |  | The unique identifier of the table bucket. |
| `type` | [TableBucketType](shapes-1.md#tablebuckettype) | body |  | The type of the table bucket. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableBucketEncryption`

- Gets the encryption configuration for a table bucket.<br>Permissions<br>You must have the `s3tables:GetTableBucketEncryption` permission to use this operation.
- HTTP: `GET /buckets/{tableBucketARN}/encryption`
- CLI: `aws s3tables get-table-bucket-encryption`
- boto3: `get_table_bucket_encryption` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucketEncryption`
- Read-only

Request (`GetTableBucketEncryptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response (`GetTableBucketEncryptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | The encryption configuration for the table bucket. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableBucketLogging`

- Gets the server access logging configuration for a table bucket. For more information, see [Server access logging for table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetTableBucketLogging` permission to use this operation.
- HTTP: `GET /buckets/{tableBucketARN}/logging`
- CLI: `aws s3tables get-table-bucket-logging`
- boto3: `get_table_bucket_logging` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucketLogging`
- Read-only

Request (`GetTableBucketLoggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response (`GetTableBucketLoggingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableBucketLoggingStatus` | [TableBucketLoggingStatus](shapes-1.md#tablebucketloggingstatus) | body |  | The logging status of the table bucket. If logging is disabled, `loggingEnabled` is absent. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetTableBucketLogging`, lines 1984-2003 of the model file, verbatim): To get the server access logging configuration of a table bucket

```json
          {
            "title": "To get the server access logging configuration of a table bucket",
            "documentation": "The following example gets the server access logging configuration of a table bucket that has logging enabled.",
            "input": {
              "tableBucketARN": "arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket"
            },
            "output": {
              "tableBucketLoggingStatus": {
                "loggingEnabled": {
                  "targetBucket": "amzn-s3-demo-destination-bucket",
                  "targetPrefix": "logs/",
                  "targetObjectKeyFormat": {
                    "partitionedPrefix": {
                      "partitionDateSource": "EventTime"
                    }
                  }
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetTableBucketLogging`, lines 2004-2013 of the model file, verbatim): To get the server access logging configuration of a table bucket that has logging disabled

```json
          {
            "title": "To get the server access logging configuration of a table bucket that has logging disabled",
            "documentation": "The following example gets the server access logging configuration of a table bucket that has logging disabled. The response has an empty logging status.",
            "input": {
              "tableBucketARN": "arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket"
            },
            "output": {
              "tableBucketLoggingStatus": {}
            }
          }
```

### `GetTableBucketMaintenanceConfiguration`

- Gets details about a maintenance configuration for a given table bucket. For more information, see [Amazon S3 table bucket maintenance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetTableBucketMaintenanceConfiguration` permission to use this operation.
- HTTP: `GET /buckets/{tableBucketARN}/maintenance`
- CLI: `aws s3tables get-table-bucket-maintenance-configuration`
- boto3: `get_table_bucket_maintenance_configuration` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucketMaintenanceConfiguration`
- Read-only

Request (`GetTableBucketMaintenanceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket associated with the maintenance configuration. |

Response (`GetTableBucketMaintenanceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableBucketARN` | string | body | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket associated with the maintenance configuration. |
| `configuration` | map<[TableBucketMaintenanceType](shapes-1.md#tablebucketmaintenancetype), [TableBucketMaintenanceConfigurationValue](shapes-1.md#tablebucketmaintenanceconfigurationvalue)> | body |  | Details about the maintenance configuration for the table bucket. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableBucketMetricsConfiguration`

- Gets the metrics configuration for a table bucket.<br>Permissions<br>You must have the `s3tables:GetTableBucketMetricsConfiguration` permission to use this operation.
- HTTP: `GET /buckets/{tableBucketARN}/metrics`
- CLI: `aws s3tables get-table-bucket-metrics-configuration`
- boto3: `get_table_bucket_metrics_configuration` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucketMetricsConfiguration`
- Read-only

Request (`GetTableBucketMetricsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response (`GetTableBucketMetricsConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableBucketARN` | string | body | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `id` | string | body |  | The unique identifier of the metrics configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableBucketPolicy`

- Gets details about a table bucket policy. For more information, see [Viewing a table bucket policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html#table-bucket-policy-get) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetTableBucketPolicy` permission to use this operation.
- HTTP: `GET /buckets/{tableBucketARN}/policy`
- CLI: `aws s3tables get-table-bucket-policy`
- boto3: `get_table_bucket_policy` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucketPolicy`
- Read-only

Request (`GetTableBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response (`GetTableBucketPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourcePolicy` | string | body | length 1..20480 | The `JSON` that defines the policy. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableBucketReplication`

- Retrieves the replication configuration for a table bucket.This operation returns the IAM role, `versionToken`, and replication rules that define how tables in this bucket are replicated to other buckets.<br>Permissions<br>You must have the `s3tables:GetTableBucketReplication` permission to use this operation.
- HTTP: `GET /table-bucket-replication` (success 200)
- CLI: `aws s3tables get-table-bucket-replication`
- boto3: `get_table_bucket_replication` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucketReplication`
- Read-only

Request (`GetTableBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | query `tableBucketARN` | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response (`GetTableBucketReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `versionToken` | string | body | length 1..2048 | A version token that represents the current state of the replication configuration. Use this token when updating the configuration to ensure consistency. |
| `configuration` | [TableBucketReplicationConfiguration](shapes-1.md#tablebucketreplicationconfiguration) | body |  | The replication configuration for the table bucket, including the IAM role and replication rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableBucketStorageClass`

- Retrieves the storage class configuration for a specific table. This allows you to view the storage class settings that apply to an individual table, which may differ from the table bucket's default configuration.<br>Permissions<br>You must have the `s3tables:GetTableBucketStorageClass` permission to use this operation.
- HTTP: `GET /buckets/{tableBucketARN}/storage-class`
- CLI: `aws s3tables get-table-bucket-storage-class`
- boto3: `get_table_bucket_storage_class` (client `s3tables`)
- IAM actions: `s3tables:GetTableBucketStorageClass`
- Read-only

Request (`GetTableBucketStorageClassRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response (`GetTableBucketStorageClassResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `storageClassConfiguration` | [StorageClassConfiguration](shapes-1.md#storageclassconfiguration) | body |  | The storage class configuration for the table bucket. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableEncryption`

- Gets the encryption configuration for a table.<br>Permissions<br>You must have the `s3tables:GetTableEncryption` permission to use this operation.
- HTTP: `GET /tables/{tableBucketARN}/{namespace}/{name}/encryption`
- CLI: `aws s3tables get-table-encryption`
- boto3: `get_table_encryption` (client `s3tables`)
- IAM actions: `s3tables:GetTableEncryption`
- Read-only

Request (`GetTableEncryptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket containing the table. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |

Response (`GetTableEncryptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | The encryption configuration for the table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableMaintenanceConfiguration`

- Gets details about the maintenance configuration of a table. For more information, see [S3 Tables maintenance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>- You must have the `s3tables:GetTableMaintenanceConfiguration` permission to use this operation.<br>- You must have the `s3tables:GetTableData` permission to use set the compaction strategy to `sort` or `zorder`.
- HTTP: `GET /tables/{tableBucketARN}/{namespace}/{name}/maintenance`
- CLI: `aws s3tables get-table-maintenance-configuration`
- boto3: `get_table_maintenance_configuration` (client `s3tables`)
- IAM actions: `s3tables:GetTableMaintenanceConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3tables:GetTableData`
- Read-only

Request (`GetTableMaintenanceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |

Response (`GetTableMaintenanceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableARN` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `configuration` | map<[TableMaintenanceType](shapes-1.md#tablemaintenancetype), [TableMaintenanceConfigurationValue](shapes-1.md#tablemaintenanceconfigurationvalue)> | body |  | Details about the maintenance configuration for the table bucket. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableMaintenanceJobStatus`

- Gets the status of a maintenance job for a table. For more information, see [S3 Tables maintenance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetTableMaintenanceJobStatus` permission to use this operation.
- HTTP: `GET /tables/{tableBucketARN}/{namespace}/{name}/maintenance-job-status`
- CLI: `aws s3tables get-table-maintenance-job-status`
- boto3: `get_table_maintenance_job_status` (client `s3tables`)
- IAM actions: `s3tables:GetTableMaintenanceJobStatus`
- Read-only

Request (`GetTableMaintenanceJobStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the namespace the table is associated with. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table containing the maintenance job status you want to check. |

Response (`GetTableMaintenanceJobStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableARN` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `status` | map<[TableMaintenanceJobType](shapes-1.md#tablemaintenancejobtype), [TableMaintenanceJobStatusValue](shapes-1.md#tablemaintenancejobstatusvalue)> | body |  | The status of the maintenance job. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableMetadataLocation`

- Gets the location of the table metadata.<br>Permissions<br>You must have the `s3tables:GetTableMetadataLocation` permission to use this operation.
- HTTP: `GET /tables/{tableBucketARN}/{namespace}/{name}/metadata-location`
- CLI: `aws s3tables get-table-metadata-location`
- boto3: `get_table_metadata_location` (client `s3tables`)
- IAM actions: `s3tables:GetTableMetadataLocation`
- Read-only

Request (`GetTableMetadataLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace of the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |

Response (`GetTableMetadataLocationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `versionToken` | string | body | length 1..2048 | The version token. |
| `metadataLocation` | string | body | length 1..2048 | The metadata location. |
| `warehouseLocation` | string | body | length 1..2048 | The warehouse location. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableMigration`

- Gets the details of a migration, including its state, the reason it failed, its statistics and the location of its reports. Identify the migration by its `migrationId`, or specify the `tableARN` of a destination table to get that table's most recent migration.<br>Permissions<br>- You must have the `s3tables:GetTableMigration` permission to use this operation.
- HTTP: `GET /get-table-migration` (success 200)
- CLI: `aws s3tables get-table-migration`
- boto3: `get_table_migration` (client `s3tables`)
- IAM actions: `s3tables:GetTableMigration`
- Read-only

Request (`GetTableMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `migrationId` | string | query `migrationId` | no | length 1..64; pattern `^[a-z0-9-]+$` | The ID of the migration to get. Specify either `migrationId` or `tableARN`, not both. |
| `tableARN` | string | query `tableARN` | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the destination table. Gets the table's most recent migration. Specify either `tableARN` or `migrationId`, not both. |

Response (`GetTableMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | The ID of the migration. |
| `tableBucketARN` | string | body | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket that contains the destination table. |
| `namespace` | string | body | length 1..255; pattern `^[0-9a-z_]*$` | The namespace of the destination table. |
| `tableARN` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the destination table, once the migration creates it. |
| `name` | string | body | length 1..255; pattern `^[0-9a-z_]*$` | The name of the destination table. |
| `type` | [MigrationType](shapes-1.md#migrationtype) | body |  | The type of the migration. Valid values:<br>- `start` - A migration that `StartTableMigration` started.<br>- `sync` - A migration that `SyncTableMigration` started. |
| `state` | [MigrationState](shapes-1.md#migrationstate) | body |  | The state of the migration. Valid values:<br>- `new` - S3 Tables accepted the request.<br>- `planning` - The migration is checking the source table, its objects and the destination for compatibility, and writing the compatibility reports.<br>- `pendingReview` - Planning finished, and the migration waits for you to continue or cancel it with `UpdateTableMigration`.<br>- `queued` - The migration is waiting to start migrating data.<br>- `migrating` - The migration is running the plan from the `planning` state: it copies data and commits it to the destination table. A migration reaches this state only if `hasValidPlan` is `true`.<br>- `succeeded` - Every planned object migrated.<br>- `failed` - The migration failed. Check `failureReason` for the cause.<br>- `cancelling` - You cancelled the migration, and it is finishing the work in progress.<br>- `cancelled` - The migration is cancelled.<br>A migration ends in the `succeeded`, `failed` or `cancelled` state. You can cancel it until it ends. |
| `roleARN` | string | body | length 20..2048; pattern `^arn:aws[-a-z0-9]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that the migration uses. |
| `reviewMigrationPlan` | boolean | body |  | A Boolean value that specifies whether the migration waits in the `pendingReview` state, so that you can review the compatibility reports before it migrates any data. |
| `hasValidPlan` | boolean | body |  | A Boolean value that specifies whether planning produced a plan that the migration can run. If planning hasn't finished, this value isn't returned. |
| `createdAt` | timestamp | body |  | The date and time that the migration was created. |
| `stateUpdatedAt` | timestamp | body |  | The date and time that the migration's state last changed. |
| `failureReason` | [MigrationFailureReason](shapes-1.md#migrationfailurereason) | body |  | The reason that the migration failed. The code names the cause, such as a migration role that S3 Tables can't assume or an Amazon Web Services Glue table that doesn't exist, or the report that lists the findings. This value is returned only when the migration is in the `failed` state. |
| `planningStats` | [PlanningStats](shapes-1.md#planningstats) | body |  | Statistics about the source and the partitions in the migration. This value is returned after planning finishes. |
| `migrationStats` | [MigrationStats](shapes-1.md#migrationstats) | body |  | The number of objects that migrated, failed or are pending. These counts are set when planning finishes and updated when the migration ends. |
| `sourceType` | [MigrationSourceType](shapes-1.md#migrationsourcetype) | body |  | The type of the migration's source. |
| `source` | [SourceConfiguration](shapes-1.md#sourceconfiguration) | body |  | The source table of the migration. |
| `dataMigration` | [DataMigrationOverview](shapes-1.md#datamigrationoverview) | body |  | The maintenance settings and migration policies for the destination table. |
| `migrationOutput` | [MigrationOutputOverview](shapes-1.md#migrationoutputoverview) | body |  | The bucket and prefixes for the migration's reports, and the location of each report once it is written. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTablePolicy`

- Gets details about a table policy. For more information, see [Viewing a table policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html#table-policy-get) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:GetTablePolicy` permission to use this operation.
- HTTP: `GET /tables/{tableBucketARN}/{namespace}/{name}/policy`
- CLI: `aws s3tables get-table-policy`
- boto3: `get_table_policy` (client `s3tables`)
- IAM actions: `s3tables:GetTablePolicy`
- Read-only

Request (`GetTablePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket that contains the table. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |

Response (`GetTablePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourcePolicy` | string | body | length 1..20480 | The `JSON` that defines the policy. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableRecordExpirationConfiguration`

- Retrieves the expiration configuration settings for records in a table, and the status of the configuration. If the status of the configuration is `enabled`, records expire and are automatically removed from the table after the specified number of days.<br>Permissions<br>You must have the `s3tables:GetTableRecordExpirationConfiguration` permission to use this operation.
- HTTP: `GET /table-record-expiration` (success 200)
- CLI: `aws s3tables get-table-record-expiration-configuration`
- boto3: `get_table_record_expiration_configuration` (client `s3tables`)
- IAM actions: `s3tables:GetTableRecordExpirationConfiguration`
- Read-only

Request (`GetTableRecordExpirationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |

Response (`GetTableRecordExpirationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [TableRecordExpirationConfigurationValue](shapes-1.md#tablerecordexpirationconfigurationvalue) | body |  | The record expiration configuration for the table, including the status and retention settings. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableRecordExpirationJobStatus`

- Retrieves the status, metrics, and details of the latest record expiration job for a table. This includes when the job ran, and whether it succeeded or failed. If the job ran successfully, this also includes statistics about the records that were removed.<br>Permissions<br>You must have the `s3tables:GetTableRecordExpirationJobStatus` permission to use this operation.
- HTTP: `GET /table-record-expiration-job-status` (success 200)
- CLI: `aws s3tables get-table-record-expiration-job-status`
- boto3: `get_table_record_expiration_job_status` (client `s3tables`)
- IAM actions: `s3tables:GetTableRecordExpirationJobStatus`
- Read-only

Request (`GetTableRecordExpirationJobStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |

Response (`GetTableRecordExpirationJobStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [TableRecordExpirationJobStatus](shapes-1.md#tablerecordexpirationjobstatus) | body |  | The current status of the most recent expiration job. |
| `lastRunTimestamp` | timestamp | body |  | The timestamp when the expiration job was last executed. |
| `failureMessage` | string | body |  | If the job failed, this field contains an error message describing the failure reason. |
| `metrics` | [TableRecordExpirationJobMetrics](shapes-1.md#tablerecordexpirationjobmetrics) | body |  | Metrics about the most recent expiration job execution, including the number of records and files deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableReplication`

- Retrieves the replication configuration for a specific table.<br>Permissions<br>You must have the `s3tables:GetTableReplication` permission to use this operation.
- HTTP: `GET /table-replication` (success 200)
- CLI: `aws s3tables get-table-replication`
- boto3: `get_table_replication` (client `s3tables`)
- IAM actions: `s3tables:GetTableReplication`
- Read-only

Request (`GetTableReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |

Response (`GetTableReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `versionToken` | string | body |  | A version token that represents the current state of the table's replication configuration. Use this token when updating the configuration to ensure consistency. |
| `configuration` | [TableReplicationConfiguration](shapes-1.md#tablereplicationconfiguration) | body |  | The replication configuration for the table, including the IAM role and replication rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableReplicationStatus`

- Retrieves the replication status for a table, including the status of replication to each destination. This operation provides visibility into replication health and progress.<br>Permissions<br>You must have the `s3tables:GetTableReplicationStatus` permission to use this operation.
- HTTP: `GET /replication-status`
- CLI: `aws s3tables get-table-replication-status`
- boto3: `get_table_replication_status` (client `s3tables`)
- IAM actions: `s3tables:GetTableReplicationStatus`
- Read-only

Request (`GetTableReplicationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |

Response (`GetTableReplicationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceTableArn` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the source table being replicated. |
| `destinations` | list<[ReplicationDestinationStatusModel](shapes-1.md#replicationdestinationstatusmodel)> | body | length 1..5 | An array of status information for each replication destination, including the current state, last successful update, and any error messages. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableStorageClass`

- Retrieves the storage class configuration for a specific table. This allows you to view the storage class settings that apply to an individual table, which may differ from the table bucket's default configuration.<br>Permissions<br>You must have the `s3tables:GetTableStorageClass` permission to use this operation.
- HTTP: `GET /tables/{tableBucketARN}/{namespace}/{name}/storage-class`
- CLI: `aws s3tables get-table-storage-class`
- boto3: `get_table_storage_class` (client `s3tables`)
- IAM actions: `s3tables:GetTableStorageClass`
- Read-only

Request (`GetTableStorageClassRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket that contains the table. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |

Response (`GetTableStorageClassResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `storageClassConfiguration` | [StorageClassConfiguration](shapes-1.md#storageclassconfiguration) | body |  | The storage class configuration for the table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListNamespaces`

- Lists the namespaces within a table bucket. For more information, see [Table namespaces](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:ListNamespaces` permission to use this operation.
- HTTP: `GET /namespaces/{tableBucketARN}`
- CLI: `aws s3tables list-namespaces`
- boto3: `list_namespaces` (client `s3tables`)
- IAM actions: `s3tables:ListNamespaces`
- Paginated: inputToken `continuationToken`, outputToken `continuationToken`, pageSize `maxNamespaces`, items `namespaces`
- Read-only

Request (`ListNamespacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `prefix` | string | query `prefix` | no | length 1..255 | The prefix of the namespaces. |
| `continuationToken` | string | query `continuationToken` | no | length 1..2048 | `ContinuationToken` indicates to Amazon S3 that the list is being continued on this bucket with a token. `ContinuationToken` is obfuscated and is not a real key. You can use this `ContinuationToken` for pagination of the list results. |
| `maxNamespaces` | integer | query `maxNamespaces` | no | range 1..1000 | The maximum number of namespaces to return in the list. |

Response (`ListNamespacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `namespaces` | list<[NamespaceSummary](shapes-1.md#namespacesummary)> | body |  | A list of namespaces. |
| `continuationToken` | string | body | length 1..2048 | The `ContinuationToken` for pagination of the list results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListStorageLensConfigurations`

- Lists the Amazon S3 Storage Lens for Tables configurations in your account whose home Region is the Region that you send the request to. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the Amazon Simple Storage Service User Guide.<br>Results are paginated. To get the next page of results, pass the `nextToken` from a response in your next request. Continue until a response has no `nextToken`.<br>Permissions<br>You must have the `s3tables:ListStorageLensConfigurations` permission to use this operation. For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the Amazon Simple Storage Service User Guide.
- HTTP: `GET /storagelens`
- CLI: `aws s3tables list-storage-lens-configurations`
- boto3: `list_storage_lens_configurations` (client `s3tables`)
- IAM actions: `s3tables:ListStorageLensConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `storageLensConfigurations`
- Read-only

Request (`ListStorageLensConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The `nextToken` from a previous response, to get the next page of results. |

Response (`ListStorageLensConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | A token to pass as `nextToken` to get the next page of results. If there are no more results, this value isn't returned. |
| `storageLensConfigurations` | list<[StorageLensConfigurationSummary](shapes-1.md#storagelensconfigurationsummary)> | body |  | The S3 Storage Lens configurations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTableBuckets`

- Lists table buckets for your account. For more information, see [S3 Table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:ListTableBuckets` permission to use this operation.
- HTTP: `GET /buckets`
- CLI: `aws s3tables list-table-buckets`
- boto3: `list_table_buckets` (client `s3tables`)
- IAM actions: `s3tables:ListTableBuckets`
- Paginated: inputToken `continuationToken`, outputToken `continuationToken`, pageSize `maxBuckets`, items `tableBuckets`
- Read-only

Request (`ListTableBucketsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `prefix` | string | query `prefix` | no | length 1..63 | The prefix of the table buckets. |
| `continuationToken` | string | query `continuationToken` | no | length 1..2048 | `ContinuationToken` indicates to Amazon S3 that the list is being continued on this bucket with a token. `ContinuationToken` is obfuscated and is not a real key. You can use this `ContinuationToken` for pagination of the list results. |
| `maxBuckets` | integer | query `maxBuckets` | no | range 1..1000 | The maximum number of table buckets to return in the list. |
| `type` | [TableBucketType](shapes-1.md#tablebuckettype) | query `type` | no |  | The type of table buckets to filter by in the list. |

Response (`ListTableBucketsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tableBuckets` | list<[TableBucketSummary](shapes-1.md#tablebucketsummary)> | body |  | A list of table buckets. |
| `continuationToken` | string | body | length 1..2048 | You can use this `ContinuationToken` for pagination of the list results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTableMigrations`

- Lists the migrations whose destination is in a table bucket, a namespace or a table. Specify a `tableBucketARN` to list the migrations into a table bucket, and add a `namespace`, or a `namespace` and a `name`, to narrow the list. Or specify a `tableARN` to list the migrations into a table.<br>Migrations are listed newest first. Results are paginated: use `maxResults` to set the page size, and pass the `nextToken` from a response to retrieve the next page of results. A page can contain fewer migrations than `maxResults`, or none, and still return a `nextToken`. Continue until a response has no `nextToken`.<br>Permissions<br>- You must have the `s3tables:ListTableMigrations` permission to use this operation.
- HTTP: `GET /list-table-migrations` (success 200)
- CLI: `aws s3tables list-table-migrations`
- boto3: `list_table_migrations` (client `s3tables`)
- IAM actions: `s3tables:ListTableMigrations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `migrations`
- Read-only

Request (`ListTableMigrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | query `tableBucketARN` | no | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket to list migrations for. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[0-9a-z_]*$` | The namespace to list migrations for. Requires `tableBucketARN`. |
| `name` | string | query `name` | no | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table to list migrations for. Requires `tableBucketARN` and `namespace`. |
| `tableARN` | string | query `tableARN` | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table to list migrations for. The list includes the migrations into this table. To also list migrations into an earlier table of the same name, specify `tableBucketARN`, `namespace` and `name` instead. Specify either `tableARN` or `tableBucketARN`, not both. |
| `state` | [MigrationState](shapes-1.md#migrationstate) | query `state` | no |  | The state to filter the list by. For the valid values, see the `state` member of `GetTableMigration`. |
| `hasValidPlan` | boolean | query `hasValidPlan` | no |  | The `hasValidPlan` value to filter the list by. Whichever value you specify, `ListTableMigrations` lists a migration only after planning records a result. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of migrations to return, from 1 to 1,000. If you don't specify a value, the default is 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The `nextToken` from a previous response, to get the next page of results. |

Response (`ListTableMigrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrations` | list<[MigrationSummary](shapes-1.md#migrationsummary)> | body |  | The migrations, newest first. |
| `nextToken` | string | body | length 1..2048 | A token to pass as `nextToken` to get the next page of results. If there are no more results, this value isn't returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTables`

- List tables in the given table bucket. For more information, see [S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-tables.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:ListTables` permission to use this operation.
- HTTP: `GET /tables/{tableBucketARN}`
- CLI: `aws s3tables list-tables`
- boto3: `list_tables` (client `s3tables`)
- IAM actions: `s3tables:ListTables`
- Paginated: inputToken `continuationToken`, outputToken `continuationToken`, pageSize `maxTables`, items `tables`
- Read-only

Request (`ListTablesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon resource Name (ARN) of the table bucket. |
| `namespace` | string | query `namespace` | no | length 1..255; pattern `^[0-9a-z_]*$` | The namespace of the tables. |
| `prefix` | string | query `prefix` | no | length 1..255 | The prefix of the tables. |
| `continuationToken` | string | query `continuationToken` | no | length 1..2048 | `ContinuationToken` indicates to Amazon S3 that the list is being continued on this bucket with a token. `ContinuationToken` is obfuscated and is not a real key. You can use this `ContinuationToken` for pagination of the list results. |
| `maxTables` | integer | query `maxTables` | no | range 1..1000 | The maximum number of tables to return. |

Response (`ListTablesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tables` | list<[TableSummary](shapes-1.md#tablesummary)> | body |  | A list of tables. |
| `continuationToken` | string | body | length 1..2048 | You can use this `ContinuationToken` for pagination of the list results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagsForResource`

- Lists all of the tags applied to a specified Amazon S3 Tables resource. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to resources.<br>Note:<br>For a list of S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags).<br>Permissions<br>For tables, table buckets, and S3 Storage Lens for Tables configurations, you must have the `s3tables:ListTagsForResource` permission to use this operation.
- HTTP: `GET /tag/{resourceArn}` (success 200)
- CLI: `aws s3tables list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `s3tables`)
- IAM actions: `s3tables:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:(bucket\|storage-lens)/.+$` | The Amazon Resource Name (ARN) of the Amazon S3 Tables resource that you want to list tags for. The tagged resource can be a table bucket, a table, or an S3 Storage Lens for Tables configuration. For a list of all S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags). |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The user-defined tags that are applied to the resource. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutRows`

- The `PutRows` operation writes rows to a channel of a table in Amazon S3 Tables, so that you can stream data into the table.<br>The following limits apply to each request:<br>- The maximum payload size is 50 MiB (52,428,800 bytes). If the payload is larger, the request fails with a `BadRequestException` error.<br>- The maximum number of rows in a payload is 100,000. If the payload contains more rows, the request fails with a `BadRequestException` error.<br>- Only the `default` channel is supported. If you specify any other `channelId`, the request fails with a `BadRequestException` error.<br>You can gzip-compress the request body and set `Content-Encoding: gzip`. The 50 MiB limit applies to the request body and, if the body is compressed, also to the decompressed body. The data decoded from the payload is also limited to 50 MiB.<br>To send Avro, set `payloadFormat` to `AVRO`. The payload of each request must be a single Apache Avro Object Container File (OCF) with at least one row. To write more files, send a separate request for each one. Each field of the writer schema must match a column of the table. The row limit counts the rows in the file.<br>Permissions<br>To use this operation, you must have all of the following permissions on the table. Amazon S3 Tables doesn't have a separate `s3tables:PutRows` permission.<br>- `s3tables:GetTableData`<br>- `s3tables:PutTableData`<br>- `s3tables:GetTableMetadataLocation`<br>- `s3tables:UpdateTableMetadataLocation`
- HTTP: `POST /tables/rows` (success 200)
- CLI: `aws s3tables put-rows`
- boto3: `put_rows` (client `s3tables`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3tables:GetTableData`, `s3tables:PutTableData`, `s3tables:GetTableMetadataLocation`, `s3tables:UpdateTableMetadataLocation`

Request (`PutRowsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableARN` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table to write rows to. |
| `channelId` | string | query `channelId` | no | length 1..64; pattern `^[a-z0-9-]+$`; model default `"default"` | The identifier of the channel to write rows to. If you don't specify a channel, the operation uses `default`. Only `default` is supported. |
| `payload` | blob | payload | yes |  | The rows to write, encoded in the format that you specify in `payloadFormat`. The maximum payload size is 50 MiB (52,428,800 bytes), and the maximum number of rows is 100,000. |
| `payloadFormat` | [PayloadFormat](shapes-1.md#payloadformat) | header `x-amz-payload-format` | yes |  | Specifies the format of the rows in `payload`. The following values are valid:<br>- `JSON` – Newline-delimited JSON: each row is one JSON object on its own line.<br>- `AVRO` – Apache Avro data in the Object Container File (OCF) format. Other Avro encodings, such as single-object encoding or Avro data without the container, aren't accepted. Each field of the writer schema must match a column of the table. |
| `checksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | (Optional) The algorithm to use to calculate the checksum of the payload. Each `PutRows` request must include a payload checksum. If you use an AWS SDK, the SDK calculates the checksum for you. If the checksum doesn't match the payload, the request fails with a `BadRequestException` error. |

Response (`PutRowsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `acceptedRows` | long | body | range 0.. | The number of rows that the channel accepted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutStorageLensConfiguration`

- Creates a new Amazon S3 Storage Lens for Tables configuration, or replaces an existing configuration that has the same ID. A configuration reports daily metrics about how the data in your table buckets is stored, accessed, and maintained. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the Amazon Simple Storage Service User Guide. For a complete list of S3 Storage Lens for Tables metrics, see [Amazon S3 Storage Lens for Tables metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html) in the Amazon Simple Storage Service User Guide.<br>The Amazon Web Services Region that you send the request to becomes the configuration's home Region, and you can't change it later. You can create a configuration only in a supported home Region.<br>Permissions<br>To use this operation, you must have the following permissions:<br>- `s3tables:PutStorageLensConfiguration`<br>- `s3tables:TagResource` – Required if you specify `tags`.<br>- `s3tables:UntagResource` – Required if the request removes tags from an existing configuration.<br>- `s3tables:CreateTableBucket` and `s3tables:PutTableBucketPolicy` – Required if you enable `storageLensTableDestination`. S3 Storage Lens uses them to create the Amazon Web Services managed table bucket `aws-s3` in your account.<br>- `organizations:DescribeOrganization` and `organizations:ListAWSServiceAccessForOrganization` – Required if you specify `awsOrg`.<br>- `organizations:ListDelegatedAdministrators` – Required if you specify `awsOrg` in a delegated administrator account.<br>- `iam:CreateServiceLinkedRole` – Required if you specify `awsOrg` and the service-linked role `AWSServiceRoleForS3StorageLens` doesn't exist in your account.<br>For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the Amazon Simple Storage Service User Guide.
- HTTP: `PUT /storagelens/{storageLensId}`
- CLI: `aws s3tables put-storage-lens-configuration`
- boto3: `put_storage_lens_configuration` (client `s3tables`)
- IAM actions: `s3tables:PutStorageLensConfiguration`, `s3tables:TagResource`, `s3tables:UntagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3tables:CreateTableBucket`, `s3tables:PutTableBucketPolicy`, `organizations:DescribeOrganization`, `organizations:ListAWSServiceAccessForOrganization`, `organizations:ListDelegatedAdministrators`, `iam:CreateServiceLinkedRole`
- Idempotent

Request (`PutStorageLensConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `storageLensId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_.]+$` | The ID of the S3 Storage Lens configuration. It must match the `id` in `storageLensConfiguration`. |
| `storageLensConfiguration` | [StorageLensConfiguration](shapes-1.md#storagelensconfiguration) | body | yes |  | The S3 Storage Lens configuration. |
| `tags` | map<string, string> | body | no |  | A map of user-defined tags that you would like to apply to the S3 Storage Lens configuration. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs for, and control access to resources. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).<br>If you specify `tags` for an existing configuration, they replace all of its tags. To remove all of its tags, specify an empty map. If you don't specify `tags`, the existing tags don't change. A configuration can have up to 50 tags.<br>Note:<br>You must have the `s3tables:TagResource` permission in addition to the `s3tables:PutStorageLensConfiguration` permission to apply tags. To remove tags from an existing configuration, you must also have the `s3tables:UntagResource` permission. |

Response (`PutStorageLensConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 4..1024; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:storage-lens/.+$` | The Amazon Resource Name (ARN) of the S3 Storage Lens configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableBucketEncryption`

- Sets the encryption configuration for a table bucket.<br>Permissions<br>You must have the `s3tables:PutTableBucketEncryption` permission to use this operation.<br>Note:<br>If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see [Permissions requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html) in the Amazon Simple Storage Service User Guide.
- HTTP: `PUT /buckets/{tableBucketARN}/encryption` (success 200)
- CLI: `aws s3tables put-table-bucket-encryption`
- boto3: `put_table_bucket_encryption` (client `s3tables`)
- IAM actions: `s3tables:PutTableBucketEncryption`
- Idempotent

Request (`PutTableBucketEncryptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | yes |  | The encryption configuration to apply to the table bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableBucketLogging`

- Sets, updates, or removes the server access logging configuration for a table bucket. When logging is enabled, Amazon S3 delivers a record of the requests made to the table bucket and its tables to the target general purpose bucket that you specify. To disable logging, call this operation with an empty `tableBucketLoggingStatus`. For more information, see [Server access logging for table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:PutTableBucketLogging` permission to use this operation.
- HTTP: `PUT /buckets/{tableBucketARN}/logging` (success 204)
- CLI: `aws s3tables put-table-bucket-logging`
- boto3: `put_table_bucket_logging` (client `s3tables`)
- IAM actions: `s3tables:PutTableBucketLogging`
- Idempotent

Request (`PutTableBucketLoggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `tableBucketLoggingStatus` | [TableBucketLoggingStatus](shapes-1.md#tablebucketloggingstatus) | body | yes |  | The logging status to apply to the table bucket. To disable logging, specify an empty `tableBucketLoggingStatus`. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PutTableBucketLogging`, lines 6005-6022 of the model file, verbatim): To enable server access logging for a table bucket

```json
          {
            "title": "To enable server access logging for a table bucket",
            "documentation": "The following example enables server access logging for a table bucket. Logs are delivered to the specified general purpose bucket, with object keys partitioned by the time of the logged events.",
            "input": {
              "tableBucketARN": "arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket",
              "tableBucketLoggingStatus": {
                "loggingEnabled": {
                  "targetBucket": "amzn-s3-demo-destination-bucket",
                  "targetPrefix": "logs/",
                  "targetObjectKeyFormat": {
                    "partitionedPrefix": {
                      "partitionDateSource": "EventTime"
                    }
                  }
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutTableBucketLogging`, lines 6023-6030 of the model file, verbatim): To disable server access logging for a table bucket

```json
          {
            "title": "To disable server access logging for a table bucket",
            "documentation": "The following example disables server access logging for a table bucket by specifying an empty logging status.",
            "input": {
              "tableBucketARN": "arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket",
              "tableBucketLoggingStatus": {}
            }
          }
```

### `PutTableBucketMaintenanceConfiguration`

- Creates a new maintenance configuration or replaces an existing maintenance configuration for a table bucket. For more information, see [Amazon S3 table bucket maintenance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:PutTableBucketMaintenanceConfiguration` permission to use this operation.
- HTTP: `PUT /buckets/{tableBucketARN}/maintenance/{type}` (success 204)
- CLI: `aws s3tables put-table-bucket-maintenance-configuration`
- boto3: `put_table_bucket_maintenance_configuration` (client `s3tables`)
- IAM actions: `s3tables:PutTableBucketMaintenanceConfiguration`

Request (`PutTableBucketMaintenanceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket associated with the maintenance configuration. |
| `type` | [TableBucketMaintenanceType](shapes-1.md#tablebucketmaintenancetype) | uri | yes |  | The type of the maintenance configuration. |
| `value` | [TableBucketMaintenanceConfigurationValue](shapes-1.md#tablebucketmaintenanceconfigurationvalue) | body | yes |  | Defines the values of the maintenance configuration for the table bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableBucketMetricsConfiguration`

- Sets the metrics configuration for a table bucket.<br>Permissions<br>You must have the `s3tables:PutTableBucketMetricsConfiguration` permission to use this operation.
- HTTP: `PUT /buckets/{tableBucketARN}/metrics` (success 204)
- CLI: `aws s3tables put-table-bucket-metrics-configuration`
- boto3: `put_table_bucket_metrics_configuration` (client `s3tables`)
- IAM actions: `s3tables:PutTableBucketMetricsConfiguration`
- Idempotent

Request (`PutTableBucketMetricsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableBucketPolicy`

- Creates a new table bucket policy or replaces an existing table bucket policy for a table bucket. For more information, see [Adding a table bucket policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html#table-bucket-policy-add) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:PutTableBucketPolicy` permission to use this operation.
- HTTP: `PUT /buckets/{tableBucketARN}/policy` (success 200)
- CLI: `aws s3tables put-table-bucket-policy`
- boto3: `put_table_bucket_policy` (client `s3tables`)
- IAM actions: `s3tables:PutTableBucketPolicy`
- Idempotent

Request (`PutTableBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `resourcePolicy` | string | body | yes | length 1..20480 | The `JSON` that defines the policy. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableBucketReplication`

- Creates or updates the replication configuration for a table bucket. This operation defines how tables in the source bucket are replicated to destination buckets. Replication helps ensure data availability and disaster recovery across regions or accounts.<br>Permissions<br>- You must have the `s3tables:PutTableBucketReplication` permission to use this operation. The IAM role specified in the configuration must have permissions to read from the source bucket and write permissions to all destination buckets.<br>- You must also have the following permissions:<br>- `s3tables:GetTable` permission on the source table.<br>- `s3tables:ListTables` permission on the bucket containing the table.<br>- `s3tables:CreateTable` permission for the destination.<br>- `s3tables:CreateNamespace` permission for the destination.<br>- `s3tables:GetTableMaintenanceConfig` permission for the source bucket.<br>- `s3tables:PutTableMaintenanceConfig` permission for the destination bucket.<br>- You must have `iam:PassRole` permission with condition allowing roles to be passed to `replication.s3tables.amazonaws.com`.
- HTTP: `PUT /table-bucket-replication` (success 200)
- CLI: `aws s3tables put-table-bucket-replication`
- boto3: `put_table_bucket_replication` (client `s3tables`)
- IAM actions: `s3tables:PutTableBucketReplication`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3tables:GetTable`, `s3tables:ListTables`, `s3tables:CreateTable`, `s3tables:CreateNamespace`
- Idempotent

Request (`PutTableBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | query `tableBucketARN` | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the source table bucket. |
| `versionToken` | string | query `versionToken` | no | length 1..2048 | A version token from a previous GetTableBucketReplication call. Use this token to ensure you're updating the expected version of the configuration. |
| `configuration` | [TableBucketReplicationConfiguration](shapes-1.md#tablebucketreplicationconfiguration) | body | yes |  | The replication configuration to apply, including the IAM role and replication rules. |

Response (`PutTableBucketReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `versionToken` | string | body | length 1..2048 | A new version token representing the updated replication configuration. |
| `status` | string | body |  | The status of the replication configuration operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableBucketStorageClass`

- Sets or updates the storage class configuration for a table bucket. This configuration serves as the default storage class for all new tables created in the bucket, allowing you to optimize storage costs at the bucket level.<br>Permissions<br>You must have the `s3tables:PutTableBucketStorageClass` permission to use this operation.
- HTTP: `PUT /buckets/{tableBucketARN}/storage-class` (success 200)
- CLI: `aws s3tables put-table-bucket-storage-class`
- boto3: `put_table_bucket_storage_class` (client `s3tables`)
- IAM actions: `s3tables:PutTableBucketStorageClass`
- Idempotent

Request (`PutTableBucketStorageClassRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `storageClassConfiguration` | [StorageClassConfiguration](shapes-1.md#storageclassconfiguration) | body | yes |  | The storage class configuration to apply to the table bucket. This configuration will serve as the default for new tables created in this bucket. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableMaintenanceConfiguration`

- Creates a new maintenance configuration or replaces an existing maintenance configuration for a table. For more information, see [S3 Tables maintenance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:PutTableMaintenanceConfiguration` permission to use this operation.
- HTTP: `PUT /tables/{tableBucketARN}/{namespace}/{name}/maintenance/{type}` (success 204)
- CLI: `aws s3tables put-table-maintenance-configuration`
- boto3: `put_table_maintenance_configuration` (client `s3tables`)
- IAM actions: `s3tables:PutTableMaintenanceConfiguration`

Request (`PutTableMaintenanceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table associated with the maintenance configuration. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace of the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `type` | [TableMaintenanceType](shapes-1.md#tablemaintenancetype) | uri | yes |  | The type of the maintenance configuration. |
| `value` | [TableMaintenanceConfigurationValue](shapes-1.md#tablemaintenanceconfigurationvalue) | body | yes |  | Defines the values of the maintenance configuration for the table. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTablePolicy`

- Creates a new table policy or replaces an existing table policy for a table. For more information, see [Adding a table policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html#table-policy-add) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:PutTablePolicy` permission to use this operation.
- HTTP: `PUT /tables/{tableBucketARN}/{namespace}/{name}/policy` (success 200)
- CLI: `aws s3tables put-table-policy`
- boto3: `put_table_policy` (client `s3tables`)
- IAM actions: `s3tables:PutTablePolicy`
- Idempotent

Request (`PutTablePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket that contains the table. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `resourcePolicy` | string | body | yes | length 1..20480 | The `JSON` that defines the policy. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableRecordExpirationConfiguration`

- Creates or updates the expiration configuration settings for records in a table, including the status of the configuration. If you enable record expiration for a table, records expire and are automatically removed from the table after the number of days that you specify.<br>Permissions<br>You must have the `s3tables:PutTableRecordExpirationConfiguration` permission to use this operation.
- HTTP: `PUT /table-record-expiration` (success 204)
- CLI: `aws s3tables put-table-record-expiration-configuration`
- boto3: `put_table_record_expiration_configuration` (client `s3tables`)
- IAM actions: `s3tables:PutTableRecordExpirationConfiguration`
- Idempotent

Request (`PutTableRecordExpirationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `value` | [TableRecordExpirationConfigurationValue](shapes-1.md#tablerecordexpirationconfigurationvalue) | body | yes |  | The record expiration configuration to apply to the table, including the status (`enabled` or `disabled`) and retention period in days. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutTableReplication`

- Creates or updates the replication configuration for a specific table. This operation allows you to define table-level replication independently of bucket-level replication, providing granular control over which tables are replicated and where.<br>Permissions<br>- You must have the `s3tables:PutTableReplication` permission to use this operation. The IAM role specified in the configuration must have permissions to read from the source table and write to all destination tables.<br>- You must also have the following permissions:<br>- `s3tables:GetTable` permission on the source table being replicated.<br>- `s3tables:CreateTable` permission for the destination.<br>- `s3tables:CreateNamespace` permission for the destination.<br>- `s3tables:GetTableMaintenanceConfig` permission for the source table.<br>- `s3tables:PutTableMaintenanceConfig` permission for the destination table.<br>- You must have `iam:PassRole` permission with condition allowing roles to be passed to `replication.s3tables.amazonaws.com`.
- HTTP: `PUT /table-replication` (success 200)
- CLI: `aws s3tables put-table-replication`
- boto3: `put_table_replication` (client `s3tables`)
- IAM actions: `s3tables:PutTableReplication`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3tables:GetTable`, `s3tables:CreateTable`, `s3tables:CreateNamespace`
- Idempotent

Request (`PutTableReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableArn` | string | query `tableArn` | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the source table. |
| `versionToken` | string | query `versionToken` | no |  | A version token from a previous GetTableReplication call. Use this token to ensure you're updating the expected version of the configuration. |
| `configuration` | [TableReplicationConfiguration](shapes-1.md#tablereplicationconfiguration) | body | yes |  | The replication configuration to apply to the table, including the IAM role and replication rules. |

Response (`PutTableReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `versionToken` | string | body |  | A new version token representing the updated replication configuration. |
| `status` | string | body |  | The status of the replication configuration operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `GetChannel`: `s3tables:GetChannel` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_GetChannel.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/s3tables/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `PutTableBucketReplication` says "s3tables:GetTableMaintenanceConfig permission"; the Service Authorization Reference (Amazon S3 Tables, action `GetTableMaintenanceConfiguration`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, retrieved 2026-12-01) states "Grants permission to retrieve a maintenance configuration on a table"; the IAM actions are `s3tables:GetTableMaintenanceConfiguration` and `s3tables:PutTableMaintenanceConfiguration`; the reference lists no actions `s3tables:GetTableMaintenanceConfig` or `s3tables:PutTableMaintenanceConfig`. The table keeps the model text.
- Source inconsistency: the model documentation of `PutTableReplication` says "s3tables:GetTableMaintenanceConfig permission"; the Service Authorization Reference (Amazon S3 Tables, action `GetTableMaintenanceConfiguration`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, retrieved 2026-12-01) states "Grants permission to retrieve a maintenance configuration on a table"; the IAM actions are `s3tables:GetTableMaintenanceConfiguration` and `s3tables:PutTableMaintenanceConfiguration`; the reference lists no actions `s3tables:GetTableMaintenanceConfig` or `s3tables:PutTableMaintenanceConfig`. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3tables/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
