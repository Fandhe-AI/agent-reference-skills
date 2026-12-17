---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json
---

# Amazon S3 Tables operations (s3tables) (part 2/2)

## Signature / Usage

Operations of `s3tables` (sdkId `S3Tables`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `RenameTable`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /tables/{tableBucketARN}/{namespace}/{name}/rename HTTP/1.1
```

## Options / Props

### `RenameTable`

- Renames a table or a namespace. For more information, see [S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-tables.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3tables:RenameTable` permission to use this operation.
- HTTP: `PUT /tables/{tableBucketARN}/{namespace}/{name}/rename` (success 204)
- CLI: `aws s3tables rename-table`
- boto3: `rename_table` (client `s3tables`)
- IAM actions: `s3tables:RenameTable`

Request (`RenameTableRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace associated with the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The current name of the table. |
| `newNamespaceName` | string | body | no | length 1..255; pattern `^[0-9a-z_]*$` | The new name for the namespace. |
| `newName` | string | body | no | length 1..255; pattern `^[0-9a-z_]*$` | The new name for the table. |
| `versionToken` | string | body | no | length 1..2048 | The version token of the table. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartTableMigration`

- Starts migrating an Amazon Web Services Glue Data Catalog table into a new table in a table bucket. The migration runs asynchronously: this operation returns the migration ID and its initial state, and you track progress with `GetTableMigration`.<br>The namespace must already exist. If a table with the specified name already exists, the request fails with a `ConflictException`. The request has no client token. If a request times out, call `ListTableMigrations` to check whether the migration started before you retry.<br>The migration creates the table during planning and commits data to it as it runs. Until you call `CompleteTableMigration`, you can read the table, but you can't write to it. If the migration fails or is cancelled, the table and the data already committed to it remain.<br>The migration first checks the source and the destination, and writes the table compatibility and object compatibility reports to the bucket that you specify in `migrationOutput`. If you set `reviewMigrationPlan` to `true`, the migration waits in the `pendingReview` state so that you can review the reports, and continues only when you call `UpdateTableMigration` with `requestedState` set to `queued`. Otherwise, it continues to migrate the data, and writes the object migration report when the migration ends. If planning fails, the migration writes no object migration report.<br>Permissions<br>- You must have the `s3tables:StartTableMigration` permission to use this operation.<br>- You must have the `iam:PassRole` permission on the role that you specify in `roleARN`, with a condition that allows passing it to `migration.s3tables.amazonaws.com`. Set the `iam:AssociatedResourceArn` condition key to the table bucket ARN.<br>- If `destinationTable` specifies SSE-KMS encryption, you must have the `kms:DescribeKey` and `kms:GenerateDataKey` permissions on the KMS key. You must also grant the S3 Tables maintenance principal access to the key. For more information, see [Permissions requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html).
- HTTP: `POST /start-table-migration` (success 202)
- CLI: `aws s3tables start-table-migration`
- boto3: `start_table_migration` (client `s3tables`)
- IAM actions: `s3tables:StartTableMigration`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:DescribeKey`, `kms:GenerateDataKey`

Request (`StartTableMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `roleARN` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that the migration uses to read the source table and its data and to write the destination table and the reports. The role must be in your account, and its trust policy must allow `migration.s3tables.amazonaws.com` to assume it. You can limit the trust policy to the destination table bucket with the `aws:SourceArn` and `aws:SourceAccount` condition keys. |
| `destinationTable` | [DestinationTable](shapes-1.md#destinationtable) | body | yes |  | The table to create and migrate the source into. |
| `sourceType` | [MigrationSourceType](shapes-1.md#migrationsourcetype) | body | yes |  | The type of the source. It must match the member that you set in `source`. |
| `source` | [SourceConfiguration](shapes-1.md#sourceconfiguration) | body | yes |  | The source table to migrate. |
| `dataMigration` | [DataMigrationSettings](shapes-1.md#datamigrationsettings) | body | no |  | The maintenance settings and migration policies for the destination table. |
| `reviewMigrationPlan` | boolean | body | no | model default `false` | Specifies whether the migration waits in the `pendingReview` state, so that you can review the compatibility reports before it migrates any data. Valid values:<br>- `true` - The migration waits in `pendingReview` until you call `UpdateTableMigration` with `requestedState` set to `queued`. If you don't continue or cancel the migration within 30 days, the migration fails with `internalError`.<br>- `false` - The migration continues without waiting for review. This is the default. |
| `migrationOutput` | [MigrationOutputConfiguration](shapes-1.md#migrationoutputconfiguration) | body | yes |  | The bucket and prefixes that the migration writes its reports to. The bucket must be a general purpose bucket in your account and in the same Region as the table bucket, and the migration role must be able to write objects to it. Otherwise, the migration fails when it writes its first report. |

Response (`StartTableMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | The ID of the migration. |
| `state` | [MigrationState](shapes-1.md#migrationstate) | body |  | The state of the migration when the request is accepted, such as `planning`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SyncTableMigration`

- Migrates the changes in the source table since the previous start or sync, such as added and deleted source objects, into the destination table. The sync runs asynchronously: this operation returns the migration ID of the sync and its initial state, and you track progress with `GetTableMigration`.<br>A sync uses the source, destination, and data migration settings of the table's migration, and plans the work and writes its reports in the same way as `StartTableMigration`. You can sync after a start or sync that succeeded, failed, or was cancelled, if an earlier start or sync of the table has a valid plan (`hasValidPlan`). You can't sync a table while a start or sync is in progress for it, and you can sync a table until you call `CompleteTableMigration` for it.<br>If you overwrite a source object after an earlier migration migrated it, the sync fails. If no earlier start or sync of the table has a valid plan, you can't sync the table. To migrate it again, delete the destination table and start a new migration.<br>Permissions<br>- You must have the `s3tables:SyncTableMigration` permission to use this operation.<br>- You must have the `iam:PassRole` permission on the role that you specify in `roleARN`, with a condition that allows passing it to `migration.s3tables.amazonaws.com`. Set the `iam:AssociatedResourceArn` condition key to the table ARN.
- HTTP: `POST /sync-table-migration` (success 202)
- CLI: `aws s3tables sync-table-migration`
- boto3: `sync_table_migration` (client `s3tables`)
- IAM actions: `s3tables:SyncTableMigration`, `iam:PassRole`

Request (`SyncTableMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `roleARN` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that the sync uses to read the source table and its data and to write the destination table and the reports. The role must be in your account, and its trust policy must allow `migration.s3tables.amazonaws.com` to assume it. You can limit the trust policy to the destination table bucket with the `aws:SourceArn` and `aws:SourceAccount` condition keys. |
| `tableARN` | string | body | yes | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the destination table to sync. The table must have a migration, and you must not have called `CompleteTableMigration` for it. |
| `reviewMigrationPlan` | boolean | body | no | model default `false` | Specifies whether the sync waits in the `pendingReview` state, so that you can review the compatibility reports before it migrates any data. Valid values:<br>- `true` - The sync waits in `pendingReview` until you call `UpdateTableMigration` with `requestedState` set to `queued`. If you don't continue or cancel the sync within 30 days, the sync fails with `internalError`.<br>- `false` - The sync continues without waiting for review. This is the default. |
| `migrationOutput` | [MigrationOutputConfiguration](shapes-1.md#migrationoutputconfiguration) | body | yes |  | The bucket and prefixes that the sync writes its reports to. The bucket must be a general purpose bucket in your account and in the same Region as the table bucket, and the migration role must be able to write objects to it. Otherwise, the migration fails when it writes its first report. |

Response (`SyncTableMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | The migration ID of the sync. |
| `state` | [MigrationState](shapes-1.md#migrationstate) | body |  | The state of the migration when the request is accepted, such as `planning`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TagResource`

- Applies one or more user-defined tags to an Amazon S3 Tables resource or updates existing tags. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to your resources. You can add up to 50 tags for each S3 resource.<br>Note:<br>For a list of S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags).<br>Permissions<br>For tables, table buckets, and S3 Storage Lens for Tables configurations, you must have the `s3tables:TagResource` permission to use this operation.
- HTTP: `POST /tag/{resourceArn}` (success 200)
- CLI: `aws s3tables tag-resource`
- boto3: `tag_resource` (client `s3tables`)
- IAM actions: `s3tables:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:(bucket\|storage-lens)/.+$` | The Amazon Resource Name (ARN) of the Amazon S3 Tables resource that you're applying tags to. The tagged resource can be a table bucket, a table, or an S3 Storage Lens for Tables configuration. For a list of all S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags). |
| `tags` | map<string, string> | body | yes |  | The user-defined tag that you want to add to the specified S3 Tables resource. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UntagResource`

- Removes the specified user-defined tags from an Amazon S3 Tables resource. You can pass one or more tag keys.<br>Note:<br>For a list of S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags).<br>Permissions<br>For tables, table buckets, and S3 Storage Lens for Tables configurations, you must have the `s3tables:UntagResource` permission to use this operation.
- HTTP: `DELETE /tag/{resourceArn}` (success 204)
- CLI: `aws s3tables untag-resource`
- boto3: `untag_resource` (client `s3tables`)
- IAM actions: `s3tables:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:(bucket\|storage-lens)/.+$` | The Amazon Resource Name (ARN) of the Amazon S3 Tables resource that you're removing tags from. The tagged resource can be a table bucket, a table, or an S3 Storage Lens for Tables configuration. For a list of all S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags). |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The array of tag keys that you're removing from the S3 Tables resource. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateTableMetadataLocation`

- Updates the metadata location for a table. The metadata location of a table must be an S3 URI that begins with the table's warehouse location. The metadata location for an Apache Iceberg table must end with `.metadata.json`, or if the metadata file is Gzip-compressed, `.metadata.json.gz`.<br>Permissions<br>You must have the `s3tables:UpdateTableMetadataLocation` permission to use this operation.
- HTTP: `PUT /tables/{tableBucketARN}/{namespace}/{name}/metadata-location`
- CLI: `aws s3tables update-table-metadata-location`
- boto3: `update_table_metadata_location` (client `s3tables`)
- IAM actions: `s3tables:UpdateTableMetadataLocation`

Request (`UpdateTableMetadataLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableBucketARN` | string | uri | yes | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})$` | The Amazon Resource Name (ARN) of the table bucket. |
| `namespace` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The namespace of the table. |
| `name` | string | uri | yes | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `versionToken` | string | body | yes | length 1..2048 | The version token of the table. |
| `metadataLocation` | string | body | yes | length 1..2048 | The new metadata location for the table. |

Response (`UpdateTableMetadataLocationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..255; pattern `^[0-9a-z_]*$` | The name of the table. |
| `tableARN` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the table. |
| `namespace` | list<string> | body |  | The namespace the table is associated with. |
| `versionToken` | string | body | length 1..2048 | The version token of the table. |
| `metadataLocation` | string | body | length 1..2048 | The metadata location of the table. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateTableMigration`

- Requests a state change for a migration. Identify the migration by its `migrationId` or by the `tableARN` of its destination table.<br>Set `requestedState` to `queued` to continue a migration in the `pendingReview` state. The migration then moves to `queued` or `migrating`. Set it to `cancelled` to cancel a migration that's `new`, `planning`, `pendingReview`, `queued`, or `migrating`. A migration in the `new` state moves directly to `cancelled`. From the other states, the migration moves to `cancelling` and finishes the work in progress. It then ends in the `cancelled` state, or in the `failed` state if any objects failed to migrate. Data that the migration already committed stays in the destination table.<br>If you request `queued` for a migration that's already `queued` or `migrating`, the request fails with a `ConflictException`. From any other state except `pendingReview`, it fails with a `BadRequestException`.<br>Permissions<br>- You must have the `s3tables:UpdateTableMigration` permission to use this operation.
- HTTP: `POST /update-table-migration` (success 200)
- CLI: `aws s3tables update-table-migration`
- boto3: `update_table_migration` (client `s3tables`)
- IAM actions: `s3tables:UpdateTableMigration`

Request (`UpdateTableMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tableARN` | string | query `tableARN` | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the destination table. Updates the table's most recent migration. Until the migration creates the destination table, specify `migrationId`. Specify either `tableARN` or `migrationId`, not both. |
| `migrationId` | string | query `migrationId` | no | length 1..64; pattern `^[a-z0-9-]+$` | The ID of the migration to update. Specify either `migrationId` or `tableARN`, not both. |
| `requestedState` | [MigrationRequestedState](shapes-1.md#migrationrequestedstate) | body | yes |  | The state to move the migration to: `queued` to continue a migration in the `pendingReview` state, or `cancelled` to cancel a migration in the `new`, `planning`, `pendingReview`, `queued`, or `migrating` state. |
| `updateDescription` | string | body | no | length 0..1024 | A description of the update, up to 1,024 characters, with no control characters. `GetTableMigration` doesn't return it. |

Response (`UpdateTableMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | body | length 1..64; pattern `^[a-z0-9-]+$` | The ID of the migration. |
| `state` | [MigrationState](shapes-1.md#migrationstate) | body |  | The state of the migration after the update, such as `queued`, `migrating` or `cancelling`. |
| `tableARN` | string | body | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63}/table/[a-zA-Z0-9-_]{1,255})$` | The Amazon Resource Name (ARN) of the destination table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/s3tables/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 4 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3tables/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
