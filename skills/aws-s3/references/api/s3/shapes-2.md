---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json
---

# Amazon Simple Storage Service data types (s3) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `s3`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json#L42079-L42085 (shape `ParquetInput`, lines 42079-42085 of the model file, verbatim):

```json
    "com.amazonaws.s3#ParquetInput": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Container for Parquet.</p>"
      }
    },
```

## Options / Props

### LoggingEnabled

- Kind: structure
- Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a bucket. For more information, see [PUT Bucket logging](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTlogging.html) in the Amazon S3 API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetBucket` | string | yes |  | Specifies the bucket where you want Amazon S3 to store server access logs. You can have your logs delivered to any bucket that you own, including the same bucket that is being logged. You can also configure multiple buckets to deliver their logs to the same target bucket. In this case, you should choose a different `TargetPrefix` for each source bucket so that the delivered log files can be distinguished by key. |
| `TargetGrants` | list<[TargetGrant](shapes-2.md#targetgrant)> | no |  | Container for granting information.<br>Buckets that use the bucket owner enforced setting for Object Ownership don't support target grants. For more information, see [Permissions for server access log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general) in the Amazon S3 User Guide. |
| `TargetPrefix` | string | yes |  | A prefix for all log object keys. If you store log files from multiple Amazon S3 buckets in a single bucket, you can use a prefix to distinguish which log files came from which bucket. |
| `TargetObjectKeyFormat` | [TargetObjectKeyFormat](shapes-2.md#targetobjectkeyformat) | no |  | Amazon S3 key format for log objects. |

### MFADelete

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### MFADeleteStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### MetadataConfiguration

- Kind: structure
- The S3 Metadata configuration for a general purpose bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JournalTableConfiguration` | [JournalTableConfiguration](shapes-1.md#journaltableconfiguration) | yes |  | The journal table configuration for a metadata configuration. |
| `InventoryTableConfiguration` | [InventoryTableConfiguration](shapes-1.md#inventorytableconfiguration) | no |  | The inventory table configuration for a metadata configuration. |
| `AnnotationTableConfiguration` | [AnnotationTableConfiguration](shapes-1.md#annotationtableconfiguration) | no |  | Optional annotation table configuration to include with the metadata configuration. |

### MetadataConfigurationResult

- Kind: structure
- The S3 Metadata configuration for a general purpose bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationResult` | [DestinationResult](shapes-1.md#destinationresult) | yes |  | The destination settings for a metadata configuration. |
| `JournalTableConfigurationResult` | [JournalTableConfigurationResult](shapes-1.md#journaltableconfigurationresult) | no |  | The journal table configuration for a metadata configuration. |
| `InventoryTableConfigurationResult` | [InventoryTableConfigurationResult](shapes-1.md#inventorytableconfigurationresult) | no |  | The inventory table configuration for a metadata configuration. |
| `AnnotationTableConfigurationResult` | [AnnotationTableConfigurationResult](shapes-1.md#annotationtableconfigurationresult) | no |  | The annotation table configuration result, if an annotation table is configured. |

### MetadataDirective

- Kind: enum

| Value | Description |
|---|---|
| `COPY` |  |
| `REPLACE` |  |

### MetadataEntry

- Kind: structure
- A metadata key-value pair to store with an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Name of the object. |
| `Value` | string | no |  | Value of the object. |

### MetadataTableConfiguration

- Kind: structure
- The V1 S3 Metadata configuration for a general purpose bucket.<br>Note:<br>If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your configuration by using [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html) so that you can expire journal table records and create a live inventory table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesDestination` | [S3TablesDestination](shapes-2.md#s3tablesdestination) | yes |  | The destination information for the metadata table configuration. The destination table bucket must be in the same Region and Amazon Web Services account as the general purpose bucket. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket. |

### MetadataTableConfigurationResult

- Kind: structure
- The V1 S3 Metadata configuration for a general purpose bucket. The destination table bucket must be in the same Region and Amazon Web Services account as the general purpose bucket. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket.<br>Note:<br>If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your configuration by using [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html) so that you can expire journal table records and create a live inventory table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3TablesDestinationResult` | [S3TablesDestinationResult](shapes-2.md#s3tablesdestinationresult) | yes |  | The destination information for the metadata table configuration. The destination table bucket must be in the same Region and Amazon Web Services account as the general purpose bucket. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket. |

### MetadataTableEncryptionConfiguration

- Kind: structure
- The encryption settings for an S3 Metadata journal table or inventory table configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseAlgorithm` | [TableSseAlgorithm](shapes-2.md#tablessealgorithm) | yes |  | The encryption type specified for a metadata table. To specify server-side encryption with Key Management Service (KMS) keys (SSE-KMS), use the `aws:kms` value. To specify server-side encryption with Amazon S3 managed keys (SSE-S3), use the `AES256` value. |
| `KmsKeyArn` | string | no |  | If server-side encryption with Key Management Service (KMS) keys (SSE-KMS) is specified, you must also specify the KMS key Amazon Resource Name (ARN). You must specify a customer-managed KMS key that's located in the same Region as the general purpose bucket that corresponds to the metadata table configuration. |

### Metrics

- Kind: structure
- A container specifying replication metrics-related settings enabling replication metrics and events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MetricsStatus](shapes-2.md#metricsstatus) | yes |  | Specifies whether the replication metrics are enabled. |
| `EventThreshold` | [ReplicationTimeValue](shapes-2.md#replicationtimevalue) | no |  | A container specifying the time threshold for emitting the `s3:Replication:OperationMissedThreshold` event. |

### MetricsAndOperator

- Kind: structure
- A conjunction (logical AND) of predicates, which is used in evaluating a metrics filter. The operator must have at least two predicates, and an object must match all of the predicates in order for the filter to apply.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | The prefix used when evaluating an AND predicate. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags used when evaluating an AND predicate.<br>Note:<br>`Tag` filters are not supported for directory buckets. |
| `AccessPointArn` | string | no |  | The access point ARN used when evaluating an `AND` predicate. |

### MetricsConfiguration

- Kind: structure
- Specifies a metrics configuration for the CloudWatch request metrics (specified by the metrics configuration ID) from an Amazon S3 bucket. If you're updating an existing metrics configuration, note that this is a full replacement of the existing metrics configuration. If you don't include the elements you want to keep, they are erased. For more information, see [PutBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTMetricConfiguration.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID used to identify the metrics configuration. The ID has a 64 character limit and can only contain letters, numbers, periods, dashes, and underscores. |
| `Filter` | [MetricsFilter](shapes-2.md#metricsfilter) | no |  | Specifies a metrics configuration filter. The metrics configuration will only include objects that meet the filter's criteria. A filter must be a prefix, an object tag, an access point ARN, or a conjunction (MetricsAndOperator).<br>Note:<br>Metrics configurations for directory buckets do not support tag filters. |

### MetricsFilter

- Kind: union
- Specifies a metrics configuration filter. The metrics configuration only includes objects that meet the filter's criteria. A filter must be a prefix, an object tag, an access point ARN, or a conjunction (MetricsAndOperator). For more information, see [PutBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketMetricsConfiguration.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | The prefix used when evaluating a metrics filter. |
| `Tag` | [Tag](shapes-2.md#tag) | no |  | The tag used when evaluating a metrics filter.<br>Note:<br>`Tag` filters are not supported for directory buckets. |
| `AccessPointArn` | string | no |  | The access point ARN used when evaluating a metrics filter. |
| `And` | [MetricsAndOperator](shapes-2.md#metricsandoperator) | no |  | A conjunction (logical AND) of predicates, which is used in evaluating a metrics filter. The operator must have at least two predicates, and an object must match all of the predicates in order for the filter to apply. |

### MetricsStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### MultipartUpload

- Kind: structure
- Container for the `MultipartUpload` for the Amazon S3 object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UploadId` | string | no |  | Upload ID that identifies the multipart upload. |
| `Key` | string | no | length 1.. | Key of the object for which the multipart upload was initiated. |
| `Initiated` | timestamp | no |  | Date and time at which the multipart upload was initiated. |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | no |  | The class of storage used to store the object.<br>Note:<br>Directory buckets - Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `Owner` | [Owner](shapes-2.md#owner) | no |  | Specifies the owner of the object that is part of the multipart upload.<br>Note:<br>Directory buckets - The bucket owner is returned as the object owner for all the objects. |
| `Initiator` | [Initiator](shapes-1.md#initiator) | no |  | Identifies who initiated the multipart upload. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | no |  | The algorithm that was used to create a checksum of the object. |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | no |  | The checksum type that is used to calculate the object’s checksum value. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `VersionId` | string | no |  | Version ID of the object.<br>Returns the Version ID of the object for the multipart upload, if bucket versioning is enabled.<br>Note:<br>This functionality is not supported for directory buckets. |

### MultipartUploadStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |

### NoSuchAnnotation

- Kind: structure (error, client, HTTP 404)
- The specified annotation does not exist on this object.

(no members)

### NoSuchBucket

- Kind: structure (error, client, HTTP 404)
- The specified bucket does not exist.

(no members)

### NoSuchKey

- Kind: structure (error, client, HTTP 404)
- The specified key does not exist.

(no members)

### NoSuchPart

- Kind: structure (error, client, HTTP 404)
- The specified multipart upload part does not exist. Either the part has not been uploaded, or the part number exceeds the number of parts in the completed object.

(no members)

### NoSuchUpload

- Kind: structure (error, client, HTTP 404)
- The specified multipart upload does not exist. The upload ID might be invalid, or the multipart upload might have been aborted or completed.

(no members)

### NoncurrentVersionExpiration

- Kind: structure
- Specifies when noncurrent object versions expire. Upon expiration, Amazon S3 permanently deletes the noncurrent object versions. You set this lifecycle configuration action on a bucket that has versioning enabled (or suspended) to request that Amazon S3 delete noncurrent object versions at a specific period in the object's lifetime.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoncurrentDays` | integer | no |  | Specifies the number of days an object is noncurrent before Amazon S3 can perform the associated action. The value must be a non-zero positive integer. For information about the noncurrent days calculations, see [How Amazon S3 Calculates When an Object Became Noncurrent](https://docs.aws.amazon.com/AmazonS3/latest/dev/intro-lifecycle-rules.html#non-current-days-calculations) in the Amazon S3 User Guide.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |
| `NewerNoncurrentVersions` | integer | no |  | Specifies how many noncurrent versions Amazon S3 will retain. You can specify up to 100 noncurrent versions to retain. Amazon S3 will permanently delete any additional noncurrent versions beyond the specified number to retain. For more information about noncurrent versions, see [Lifecycle configuration elements](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html) in the Amazon S3 User Guide.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |

### NoncurrentVersionTransition

- Kind: structure
- Container for the transition rule that describes when noncurrent objects transition to the `STANDARD_IA`, `ONEZONE_IA`, `INTELLIGENT_TIERING`, `GLACIER_IR`, `GLACIER`, or `DEEP_ARCHIVE` storage class. If your bucket is versioning-enabled (or versioning is suspended), you can set this action to request that Amazon S3 transition noncurrent object versions to the `STANDARD_IA`, `ONEZONE_IA`, `INTELLIGENT_TIERING`, `GLACIER_IR`, `GLACIER`, or `DEEP_ARCHIVE` storage class at a specific period in the object's lifetime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoncurrentDays` | integer | no |  | Specifies the number of days an object is noncurrent before Amazon S3 can perform the associated action. For information about the noncurrent days calculations, see [How Amazon S3 Calculates How Long an Object Has Been Noncurrent](https://docs.aws.amazon.com/AmazonS3/latest/dev/intro-lifecycle-rules.html#non-current-days-calculations) in the Amazon S3 User Guide. |
| `StorageClass` | [TransitionStorageClass](shapes-2.md#transitionstorageclass) | no |  | The class of storage used to store the object. |
| `NewerNoncurrentVersions` | integer | no |  | Specifies how many noncurrent versions Amazon S3 will retain in the same storage class before transitioning objects. You can specify up to 100 noncurrent versions to retain. Amazon S3 will transition any additional noncurrent versions beyond the specified number to retain. For more information about noncurrent versions, see [Lifecycle configuration elements](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html) in the Amazon S3 User Guide. |

### NotFound

- Kind: structure (error, client)
- The specified content does not exist.

(no members)

### NotificationConfiguration

- Kind: structure
- A container for specifying the notification configuration of the bucket. If this element is empty, notifications are turned off for the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicConfigurations` | list<[TopicConfiguration](shapes-2.md#topicconfiguration)> | no |  | The topic to which notifications are sent and the events for which notifications are generated. |
| `QueueConfigurations` | list<[QueueConfiguration](shapes-2.md#queueconfiguration)> | no |  | The Amazon Simple Queue Service queues to publish messages to and the events for which to publish messages. |
| `LambdaFunctionConfigurations` | list<[LambdaFunctionConfiguration](shapes-1.md#lambdafunctionconfiguration)> | no |  | Describes the Lambda functions to invoke and the events for which to invoke them. |
| `EventBridgeConfiguration` | [EventBridgeConfiguration](shapes-1.md#eventbridgeconfiguration) | no |  | Enables delivery of events to Amazon EventBridge. |

### NotificationConfigurationFilter

- Kind: structure
- Specifies object key name filtering rules. For information about key name filtering, see [Configuring event notifications using object key name filtering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-filtering.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [S3KeyFilter](shapes-2.md#s3keyfilter) | no |  |  |

### Object

- Kind: structure
- An object consists of data and its descriptive metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1.. | The name that you assign to an object. You use the object key to retrieve the object. |
| `LastModified` | timestamp | no |  | Creation date of the object. |
| `ETag` | string | no |  | The entity tag is a hash of the object. The ETag reflects changes only to the contents of an object, not its metadata. The ETag may or may not be an MD5 digest of the object data. Whether or not it is depends on how the object was created and how it is encrypted as described below:<br>- Objects created by the PUT Object, POST Object, or Copy operation, or through the Amazon Web Services Management Console, and are encrypted by SSE-S3 or plaintext, have ETags that are an MD5 digest of their object data.<br>- Objects created by the PUT Object, POST Object, or Copy operation, or through the Amazon Web Services Management Console, and are encrypted by SSE-C or SSE-KMS, have ETags that are not an MD5 digest of their object data.<br>- If an object is created by either the Multipart Upload or Part Copy operation, the ETag is not an MD5 digest, regardless of the method of encryption. If an object is larger than 16 MB, the Amazon Web Services Management Console will upload or copy that object as a Multipart Upload, and therefore the ETag will not be an MD5 digest.<br>Note:<br>Directory buckets - MD5 is not supported by directory buckets. |
| `ChecksumAlgorithm` | list<[ChecksumAlgorithm](shapes-1.md#checksumalgorithm)> | no |  | The algorithm that was used to create a checksum of the object. |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | no |  | The checksum type that is used to calculate the object’s checksum value. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `Size` | long | no |  | Size in bytes of the object |
| `StorageClass` | [ObjectStorageClass](shapes-2.md#objectstorageclass) | no |  | The class of storage used to store the object.<br>Note:<br>Directory buckets - Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `Owner` | [Owner](shapes-2.md#owner) | no |  | The owner of the object<br>Note:<br>Directory buckets - The bucket owner is returned as the object owner. |
| `RestoreStatus` | [RestoreStatus](shapes-2.md#restorestatus) | no |  | Specifies the restoration status of an object. Objects in certain storage classes must be restored before they can be retrieved. For more information about these storage classes and how to work with archived objects, see [Working with archived objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/archived-objects.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |

### ObjectAlreadyInActiveTierError

- Kind: structure (error, client, HTTP 403)
- This action is not allowed against this storage tier.

(no members)

### ObjectAttributes

- Kind: enum

| Value | Description |
|---|---|
| `ETag` |  |
| `Checksum` |  |
| `ObjectParts` |  |
| `StorageClass` |  |
| `ObjectSize` |  |

### ObjectCannedACL

- Kind: enum

| Value | Description |
|---|---|
| `private` |  |
| `public-read` |  |
| `public-read-write` |  |
| `authenticated-read` |  |
| `aws-exec-read` |  |
| `bucket-owner-read` |  |
| `bucket-owner-full-control` |  |

### ObjectEncryption

- Kind: union
- The updated server-side encryption type for this object. The `UpdateObjectEncryption` operation supports the SSE-S3 and SSE-KMS encryption types.<br>Valid Values: `SSES3` | `SSEKMS`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSEKMS` | [SSEKMSEncryption](shapes-2.md#ssekmsencryption) | no |  | Specifies to update the object encryption type to server-side encryption with Key Management Service (KMS) keys (SSE-KMS). |

### ObjectIdentifier

- Kind: structure
- Object Identifier is unique value to identify objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1.. | Key name of the object.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |
| `VersionId` | string | no |  | Version ID for the specific version of the object to delete.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ETag` | string | no |  | An entity tag (ETag) is an identifier assigned by a web server to a specific version of a resource found at a URL. This header field makes the request method conditional on `ETags`.<br>Note:<br>Entity tags (ETags) for S3 Express One Zone are random alphanumeric strings unique to the object. |
| `LastModifiedTime` | timestamp | no |  | If present, the objects are deleted only if its modification times matches the provided `Timestamp`.<br>Note:<br>This functionality is only supported for directory buckets. |
| `Size` | long | no |  | If present, the objects are deleted only if its size matches the provided size in bytes.<br>Note:<br>This functionality is only supported for directory buckets. |

### ObjectLockConfiguration

- Kind: structure
- The container element for Object Lock configuration parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectLockEnabled` | [ObjectLockEnabled](shapes-2.md#objectlockenabled) | no |  | Indicates whether this bucket has an Object Lock configuration enabled. Enable `ObjectLockEnabled` when you apply `ObjectLockConfiguration` to a bucket. |
| `Rule` | [ObjectLockRule](shapes-2.md#objectlockrule) | no |  | Specifies the Object Lock rule for the specified object. Enable the this rule when you apply `ObjectLockConfiguration` to a bucket. Bucket settings require both a mode and a period. The period can be either `Days` or `Years` but you must select one. You cannot specify `Days` and `Years` at the same time. |

### ObjectLockEnabled

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |

### ObjectLockEventHold

- Kind: enum

| Value | Description |
|---|---|
| `ON` |  |
| `OFF` |  |

### ObjectLockLegalHold

- Kind: structure
- A legal hold configuration for an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ObjectLockLegalHoldStatus](shapes-2.md#objectlocklegalholdstatus) | no |  | Indicates whether the specified object has a legal hold in place. |

### ObjectLockLegalHoldStatus

- Kind: enum

| Value | Description |
|---|---|
| `ON` |  |
| `OFF` |  |

### ObjectLockMode

- Kind: enum

| Value | Description |
|---|---|
| `GOVERNANCE` |  |
| `COMPLIANCE` |  |

### ObjectLockRetention

- Kind: structure
- A Retention configuration for an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ObjectLockRetentionMode](shapes-2.md#objectlockretentionmode) | no |  | Indicates the Retention mode for the specified object. |
| `RetainUntilDate` | timestamp | no |  | The date on which this Object Lock Retention will expire. |
| `EventHold` | [ObjectLockEventHold](shapes-2.md#objectlockeventhold) | no |  | The event hold status for the object. Set to `ON` to enable an event hold or `OFF` to disable it. |
| `EventHoldDuration` | [EventHoldDuration](shapes-1.md#eventholdduration) | no |  | The event hold duration for the object. Specifies how long the object remains protected after the event hold is released. |

### ObjectLockRetentionMode

- Kind: enum

| Value | Description |
|---|---|
| `GOVERNANCE` |  |
| `COMPLIANCE` |  |

### ObjectLockRule

- Kind: structure
- The container element for an Object Lock rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultRetention` | [DefaultRetention](shapes-1.md#defaultretention) | no |  | The default Object Lock retention settings for new objects in this bucket. You can specify:<br>- A default retention period, by using `Days` or `Years`.<br>- A default event hold duration, by using `DefaultEventHold`. This setting also uses days or years.<br>You can set one or both. You cannot use days and years in the same setting. |

### ObjectNotInActiveTierError

- Kind: structure (error, client, HTTP 403)
- The source object of the COPY action is not in the active tier and is only stored in Amazon S3 Glacier.

(no members)

### ObjectOwnership

- Kind: enum
- The container element for object ownership for a bucket's ownership controls.<br>`BucketOwnerPreferred` - Objects uploaded to the bucket change ownership to the bucket owner if the objects are uploaded with the `bucket-owner-full-control` canned ACL.<br>`ObjectWriter` - The uploading account will own the object if the object is uploaded with the `bucket-owner-full-control` canned ACL.<br>`BucketOwnerEnforced` - Access control lists (ACLs) are disabled and no longer affect permissions. The bucket owner automatically owns and has full control over every object in the bucket. The bucket only accepts PUT requests that don't specify an ACL or specify bucket owner full control ACLs (such as the predefined `bucket-owner-full-control` canned ACL or a custom ACL in XML format that grants the same permissions).<br>By default, `ObjectOwnership` is set to `BucketOwnerEnforced` and ACLs are disabled. We recommend keeping ACLs disabled, except in uncommon use cases where you must control access for each object individually. For more information about S3 Object Ownership, see [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. Directory buckets use the bucket owner enforced setting for S3 Object Ownership.

| Value | Description |
|---|---|
| `BucketOwnerPreferred` |  |
| `ObjectWriter` |  |
| `BucketOwnerEnforced` |  |

### ObjectPart

- Kind: structure
- A container for elements related to an individual part.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartNumber` | integer | no |  | The part number identifying the part. This value is a positive integer between 1 and 10,000. |
| `Size` | long | no |  | The size of the uploaded part in bytes. |
| `ChecksumCRC32` | string | no |  | The Base64 encoded, 32-bit `CRC32` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC32` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | no |  | The Base64 encoded, 32-bit `CRC32C` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC32C` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | no |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC64NVME` checksum algorithm, or if the object was uploaded without a checksum (and Amazon S3 added the default checksum, `CRC64NVME`, to the uploaded object). For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA1` | string | no |  | The Base64 encoded, 160-bit `SHA1` checksum of the part. This checksum is present if the multipart upload request was created with the `SHA1` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | no |  | The Base64 encoded, 256-bit `SHA256` checksum of the part. This checksum is present if the multipart upload request was created with the `SHA256` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | no |  | The Base64 encoded, 512-bit `SHA512` digest of the part. This checksum is present if the multipart upload request was created with the `SHA512` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumMD5` | string | no |  | The Base64 encoded, 128-bit `MD5` digest of the part. This checksum is present if the multipart upload request was created with the `MD5` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH64` | string | no |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH64` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH3` | string | no |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH3` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH128` | string | no |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH128` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |

### ObjectStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `REDUCED_REDUNDANCY` |  |
| `GLACIER` |  |
| `STANDARD_IA` |  |
| `ONEZONE_IA` |  |
| `INTELLIGENT_TIERING` |  |
| `DEEP_ARCHIVE` |  |
| `OUTPOSTS` |  |
| `GLACIER_IR` |  |
| `SNOW` |  |
| `EXPRESS_ONEZONE` |  |
| `FSX_OPENZFS` |  |
| `FSX_ONTAP` |  |
| `AWS_BACKUP_WARM` |  |
| `AWS_BACKUP_LOW_COST_WARM` |  |

### ObjectVersion

- Kind: structure
- The version of an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ETag` | string | no |  | The entity tag is an MD5 hash of that version of the object. |
| `ChecksumAlgorithm` | list<[ChecksumAlgorithm](shapes-1.md#checksumalgorithm)> | no |  | The algorithm that was used to create a checksum of the object. |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | no |  | The checksum type that is used to calculate the object’s checksum value. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `Size` | long | no |  | Size in bytes of the object. |
| `StorageClass` | [ObjectVersionStorageClass](shapes-2.md#objectversionstorageclass) | no |  | The class of storage used to store the object. |
| `Key` | string | no | length 1.. | The object key. |
| `VersionId` | string | no |  | Version ID of an object. |
| `IsLatest` | boolean | no |  | Specifies whether the object is (true) or is not (false) the latest version of an object. |
| `LastModified` | timestamp | no |  | Date and time when the object was last modified. |
| `Owner` | [Owner](shapes-2.md#owner) | no |  | Specifies the owner of the object. |
| `RestoreStatus` | [RestoreStatus](shapes-2.md#restorestatus) | no |  | Specifies the restoration status of an object. Objects in certain storage classes must be restored before they can be retrieved. For more information about these storage classes and how to work with archived objects, see [Working with archived objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/archived-objects.html) in the Amazon S3 User Guide. |

### ObjectVersionStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |

### OptionalObjectAttributes

- Kind: enum

| Value | Description |
|---|---|
| `RestoreStatus` |  |

### OutputLocation

- Kind: structure
- Describes the location where the restore job's output is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3Location](shapes-2.md#s3location) | no |  | Describes an S3 location that will receive the results of the restore request. |

### OutputSerialization

- Kind: structure
- Describes how results of the Select job are serialized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CSV` | [CSVOutput](shapes-1.md#csvoutput) | no |  | Describes the serialization of CSV-encoded Select results. |
| `JSON` | [JSONOutput](shapes-1.md#jsonoutput) | no |  | Specifies JSON as request's output serialization format. |

### Owner

- Kind: structure
- Container for the owner's display name and ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayName` | string | no |  |  |
| `ID` | string | no |  | Container for the ID of the owner. |

### OwnerOverride

- Kind: enum

| Value | Description |
|---|---|
| `Destination` |  |

### OwnershipControls

- Kind: structure
- The container element for a bucket's ownership controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[OwnershipControlsRule](shapes-2.md#ownershipcontrolsrule)> | yes |  | The container element for an ownership control rule. |

### OwnershipControlsRule

- Kind: structure
- The container element for an ownership control rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectOwnership` | [ObjectOwnership](shapes-2.md#objectownership) | yes |  |  |

### ParquetInput

- Kind: structure
- Container for Parquet.

(no members)

### Part

- Kind: structure
- Container for elements related to a part.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartNumber` | integer | no |  | Part number identifying the part. This is a positive integer between 1 and 10,000. |
| `LastModified` | timestamp | no |  | Date and time at which the part was uploaded. |
| `ETag` | string | no |  | Entity tag returned when the part was uploaded. |
| `Size` | long | no |  | Size in bytes of the uploaded part data. |
| `ChecksumCRC32` | string | no |  | The Base64 encoded, 32-bit `CRC32` checksum of the part. This checksum is present if the object was uploaded with the `CRC32` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | no |  | The Base64 encoded, 32-bit `CRC32C` checksum of the part. This checksum is present if the object was uploaded with the `CRC32C` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | no |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC64NVME` checksum algorithm, or if the object was uploaded without a checksum (and Amazon S3 added the default checksum, `CRC64NVME`, to the uploaded object). For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA1` | string | no |  | The Base64 encoded, 160-bit `SHA1` checksum of the part. This checksum is present if the object was uploaded with the `SHA1` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | no |  | The Base64 encoded, 256-bit `SHA256` checksum of the part. This checksum is present if the object was uploaded with the `SHA256` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | no |  | The Base64 encoded, 512-bit `SHA512` digest of the part. This checksum is present if the multipart upload request was created with the `SHA512` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumMD5` | string | no |  | The Base64 encoded, 128-bit `MD5` digest of the part. This checksum is present if the multipart upload request was created with the `MD5` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH64` | string | no |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH64` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH3` | string | no |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH3` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH128` | string | no |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH128` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |

### PartitionDateSource

- Kind: enum

| Value | Description |
|---|---|
| `EventTime` |  |
| `DeliveryTime` |  |

### PartitionedPrefix

- Kind: structure
- Amazon S3 keys for log objects are partitioned in the following format:<br>`[DestinationPrefix][SourceAccountId]/[SourceRegion]/[SourceBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]`<br>PartitionedPrefix defaults to EventTime delivery when server access logs are delivered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionDateSource` | [PartitionDateSource](shapes-2.md#partitiondatesource) | no |  | Specifies the partition date source for the partitioned prefix. `PartitionDateSource` can be `EventTime` or `DeliveryTime`.<br>For `DeliveryTime`, the time in the log file names corresponds to the delivery time for the log files.<br>For `EventTime`, The logs delivered are for a specific day only. The year, month, and day correspond to the day on which the event occurred, and the hour, minutes and seconds are set to 00 in the key. |

### Payer

- Kind: enum

| Value | Description |
|---|---|
| `Requester` |  |
| `BucketOwner` |  |

### Permission

- Kind: enum

| Value | Description |
|---|---|
| `FULL_CONTROL` |  |
| `WRITE` |  |
| `WRITE_ACP` |  |
| `READ` |  |
| `READ_ACP` |  |

### PolicyStatus

- Kind: structure
- The container element for a bucket's policy status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsPublic` | boolean | no |  | The policy status for this bucket. `TRUE` indicates that this bucket is public. `FALSE` indicates that the bucket is not public. |

### Progress

- Kind: structure
- This data type contains information about progress of an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BytesScanned` | long | no |  | The current number of object bytes scanned. |
| `BytesProcessed` | long | no |  | The current number of uncompressed object bytes processed. |
| `BytesReturned` | long | no |  | The current number of bytes of records payload data returned. |

### ProgressEvent

- Kind: structure
- This data type contains information about the progress event of an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Details` | [Progress](shapes-2.md#progress) | no |  | The Progress event details. |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `http` |  |
| `https` |  |

### PublicAccessBlockConfiguration

- Kind: structure
- The PublicAccessBlock configuration that you want to apply to this Amazon S3 bucket. You can enable the configuration options in any combination. Bucket-level settings work alongside account-level settings (which may inherit from organization-level policies). For more information about when Amazon S3 considers a bucket or object public, see [The Meaning of "Public"](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html#access-control-block-public-access-policy-status) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockPublicAcls` | boolean | no |  | Specifies whether Amazon S3 should block public access control lists (ACLs) for this bucket and objects in this bucket. Setting this element to `TRUE` causes the following behavior:<br>- PUT Bucket ACL and PUT Object ACL calls fail if the specified ACL is public.<br>- PUT Object calls fail if the request includes a public ACL.<br>- PUT Bucket calls fail if the request includes a public ACL.<br>Enabling this setting doesn't affect existing policies or ACLs. |
| `IgnorePublicAcls` | boolean | no |  | Specifies whether Amazon S3 should ignore public ACLs for this bucket and objects in this bucket. Setting this element to `TRUE` causes Amazon S3 to ignore all public ACLs on this bucket and objects in this bucket.<br>Enabling this setting doesn't affect the persistence of any existing ACLs and doesn't prevent new public ACLs from being set. |
| `BlockPublicPolicy` | boolean | no |  | Specifies whether Amazon S3 should block public bucket policies for this bucket. Setting this element to `TRUE` causes Amazon S3 to reject calls to PUT Bucket policy if the specified bucket policy allows public access.<br>Enabling this setting doesn't affect existing bucket policies. |
| `RestrictPublicBuckets` | boolean | no |  | Specifies whether Amazon S3 should restrict public bucket policies for this bucket. Setting this element to `TRUE` restricts access to this bucket to only Amazon Web Services service principals and authorized users within this account if the bucket has a public policy.<br>Enabling this setting doesn't affect previously stored bucket policies, except that public and cross-account access within any public bucket policy, including non-public delegation to specific accounts, is blocked. |

### QueueConfiguration

- Kind: structure
- Specifies the configuration for publishing messages to an Amazon Simple Queue Service (Amazon SQS) queue when Amazon S3 detects specified events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  |  |
| `QueueArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SQS queue to which Amazon S3 publishes a message when it detects events of the specified type. |
| `Events` | list<[Event](shapes-1.md#event)> | yes |  | A collection of bucket events for which to send notifications |
| `Filter` | [NotificationConfigurationFilter](shapes-2.md#notificationconfigurationfilter) | no |  |  |

### QuoteFields

- Kind: enum

| Value | Description |
|---|---|
| `ALWAYS` |  |
| `ASNEEDED` |  |

### RecordExpiration

- Kind: structure
- The journal table record expiration settings for a journal table in an S3 Metadata configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expiration` | [ExpirationState](shapes-1.md#expirationstate) | yes |  | Specifies whether journal table record expiration is enabled or disabled. |
| `Days` | integer | no |  | If you enable journal table record expiration, you can set the number of days to retain your journal table records. Journal table records must be retained for a minimum of 7 days. To set this value, specify any whole number from `7` to `2147483647`. For example, to retain your journal table records for one year, set this value to `365`. |

### RecordsEvent

- Kind: structure
- The container for the records event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payload` | blob | no |  | The byte array of partial, one or more result records. S3 Select doesn't guarantee that a record will be self-contained in one record frame. To ensure continuous streaming of data, S3 Select might split the same record across multiple record frames instead of aggregating the results in memory. Some S3 clients (for example, the SDK for Java) handle this behavior by creating a `ByteStream` out of the response by default. Other clients might not handle this behavior by default. In those cases, you must aggregate the results on the client side and parse the response. |

### Redirect

- Kind: structure
- Specifies how requests are redirected. In the event of an error, you can specify a different error code to return.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostName` | string | no |  | The host name to use in the redirect request. |
| `HttpRedirectCode` | string | no |  | The HTTP redirect code to use on the response. Not required if one of the siblings is present. |
| `Protocol` | [Protocol](shapes-2.md#protocol) | no |  | Protocol to use when redirecting requests. The default is the protocol that is used in the original request. |
| `ReplaceKeyPrefixWith` | string | no |  | The object key prefix to use in the redirect request. For example, to redirect requests for all pages with prefix `docs/` (objects in the `docs/` folder) to `documents/`, you can set a condition block with `KeyPrefixEquals` set to `docs/` and in the Redirect set `ReplaceKeyPrefixWith` to `/documents`. Not required if one of the siblings is present. Can be present only if `ReplaceKeyWith` is not provided.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |
| `ReplaceKeyWith` | string | no |  | The specific object key to use in the redirect request. For example, redirect request to `error.html`. Not required if one of the siblings is present. Can be present only if `ReplaceKeyPrefixWith` is not provided.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |

### RedirectAllRequestsTo

- Kind: structure
- Specifies the redirect behavior of all requests to a website endpoint of an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostName` | string | yes |  | Name of the host where requests are redirected. |
| `Protocol` | [Protocol](shapes-2.md#protocol) | no |  | Protocol to use when redirecting requests. The default is the protocol that is used in the original request. |

### ReplicaModifications

- Kind: structure
- A filter that you can specify for selection for modifications on replicas. Amazon S3 doesn't replicate replica modifications by default. In the latest version of replication configuration (when `Filter` is specified), you can specify this element and set the status to `Enabled` to replicate modifications on replicas.<br>Note:<br>If you don't specify the `Filter` element, Amazon S3 assumes that the replication configuration is the earlier version, V1. In the earlier version, this element is not allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ReplicaModificationsStatus](shapes-2.md#replicamodificationsstatus) | yes |  | Specifies whether Amazon S3 replicates modifications on replicas. |

### ReplicaModificationsStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ReplicationConfiguration

- Kind: structure
- A container for replication rules. You can add up to 1,000 rules. The maximum size of a replication configuration is 2 MB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Role` | string | yes |  | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that Amazon S3 assumes when replicating objects. For more information, see [How to Set Up Replication](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication-how-setup.html) in the Amazon S3 User Guide. |
| `Rules` | list<[ReplicationRule](shapes-2.md#replicationrule)> | yes |  | A container for one or more replication rules. A replication configuration must have at least one rule and can contain a maximum of 1,000 rules. |

### ReplicationRule

- Kind: structure
- Specifies which Amazon S3 objects to replicate and where to store the replicas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ID` | string | no |  | A unique identifier for the rule. The maximum value is 255 characters. |
| `Priority` | integer | no |  | The priority indicates which rule has precedence whenever two or more replication rules conflict. Amazon S3 will attempt to replicate objects according to all replication rules. However, if there are two or more rules with the same destination bucket, then objects will be replicated according to the rule with the highest priority. The higher the number, the higher the priority.<br>For more information, see [Replication](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication.html) in the Amazon S3 User Guide. |
| `Prefix` | string | no | deprecated | An object key name prefix that identifies the object or objects to which the rule applies. The maximum prefix length is 1,024 characters. To include all objects in a bucket, specify an empty string.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |
| `Filter` | [ReplicationRuleFilter](shapes-2.md#replicationrulefilter) | no |  |  |
| `Status` | [ReplicationRuleStatus](shapes-2.md#replicationrulestatus) | yes |  | Specifies whether the rule is enabled. |
| `SourceSelectionCriteria` | [SourceSelectionCriteria](shapes-2.md#sourceselectioncriteria) | no |  | A container that describes additional filters for identifying the source objects that you want to replicate. You can choose to enable or disable the replication of these objects. Currently, Amazon S3 supports only the filter that you can specify for objects created with server-side encryption using a customer managed key stored in Amazon Web Services Key Management Service (SSE-KMS). |
| `ExistingObjectReplication` | [ExistingObjectReplication](shapes-1.md#existingobjectreplication) | no |  | Optional configuration to replicate existing source bucket objects.<br>Note:<br>This parameter is no longer supported. To replicate existing objects, see [Replicating existing objects with S3 Batch Replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-batch-replication-batch.html) in the Amazon S3 User Guide. |
| `Destination` | [Destination](shapes-1.md#destination) | yes |  | A container for information about the replication destination and its configurations including enabling the S3 Replication Time Control (S3 RTC). |
| `DeleteMarkerReplication` | [DeleteMarkerReplication](shapes-1.md#deletemarkerreplication) | no |  |  |

### ReplicationRuleAndOperator

- Kind: structure
- A container for specifying rule filters. The filters determine the subset of objects to which the rule applies. This element is required only if you specify more than one filter.<br>For example:<br>- If you specify both a `Prefix` and a `Tag` filter, wrap these filters in an `And` tag.<br>- If you specify a filter based on multiple tags, wrap the `Tag` elements in an `And` tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | An object key name prefix that identifies the subset of objects to which the rule applies. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | An array of tags containing key and value pairs. |
| `Not` | [ReplicationRuleNotOperator](shapes-2.md#replicationrulenotoperator) | no |  | A container for specifying filters that exclude matching objects from the replication rule. |

### ReplicationRuleFilter

- Kind: structure
- A filter that identifies the subset of objects to which the replication rule applies. A `Filter` must specify exactly one `Prefix`, `Tag`, `And`, or `Not` child element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | An object key name prefix that identifies the subset of objects to which the rule applies.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |
| `Tag` | [Tag](shapes-2.md#tag) | no |  | A container for specifying a tag key and value.<br>The rule applies only to objects that have the tag in their tag set. |
| `And` | [ReplicationRuleAndOperator](shapes-2.md#replicationruleandoperator) | no |  | A container for specifying rule filters. The filters determine the subset of objects to which the rule applies. This element is required only if you specify more than one filter. For example:<br>- If you specify both a `Prefix` and a `Tag` filter, wrap these filters in an `And` tag.<br>- If you specify a filter based on multiple tags, wrap the `Tag` elements in an `And` tag. |
| `Not` | [ReplicationRuleNotOperator](shapes-2.md#replicationrulenotoperator) | no |  | A container for specifying filters that exclude matching objects from the replication rule. |

### ReplicationRuleNotOperator

- Kind: structure
- A container for specifying a filter that excludes matching objects from the replication rule. Specify exactly one `Prefix`, `Tag`, or `Or` child element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | An object key name prefix that identifies objects to exclude from the replication rule. |
| `Tag` | [Tag](shapes-2.md#tag) | no |  | A tag key and value that identify objects to exclude from the replication rule. |
| `Or` | [ReplicationRuleOrOperator](shapes-2.md#replicationruleoroperator) | no |  | A container for specifying prefixes and tags. An object is excluded from the replication rule if it matches any of the specified filters. |

### ReplicationRuleOrOperator

- Kind: structure
- A container for specifying one or more prefix or tag filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefixes` | list<string> | no |  | An array of object key name prefixes. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | An array of tags containing key and value pairs. |

### ReplicationRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `PENDING` |  |
| `FAILED` |  |
| `REPLICA` |  |
| `COMPLETED` |  |

### ReplicationTime

- Kind: structure
- A container specifying S3 Replication Time Control (S3 RTC) related information, including whether S3 RTC is enabled and the time when all objects and operations on objects must be replicated. Must be specified together with a `Metrics` block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ReplicationTimeStatus](shapes-2.md#replicationtimestatus) | yes |  | Specifies whether the replication time is enabled. |
| `Time` | [ReplicationTimeValue](shapes-2.md#replicationtimevalue) | yes |  | A container specifying the time by which replication should be complete for all objects and operations on objects. |

### ReplicationTimeStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ReplicationTimeValue

- Kind: structure
- A container specifying the time value for S3 Replication Time Control (S3 RTC) and replication metrics `EventThreshold`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Minutes` | integer | no |  | Contains an integer specifying time in minutes.<br>Valid value: 15 |

### RequestCharged

- Kind: enum
- If present, indicates that the requester was successfully charged for the request. For more information, see [Using Requester Pays buckets for storage transfers and usage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html) in the Amazon Simple Storage Service user guide.<br>Note:<br>This functionality is not supported for directory buckets.

| Value | Description |
|---|---|
| `requester` |  |

### RequestPayer

- Kind: enum
- Confirms that the requester knows that they will be charged for the request. Bucket owners need not specify this parameter in their requests. If either the source or destination S3 bucket has Requester Pays enabled, the requester will pay for the corresponding charges. For information about downloading objects from Requester Pays buckets, see [Downloading Objects in Requester Pays Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/ObjectsinRequesterPaysBuckets.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets.

| Value | Description |
|---|---|
| `requester` |  |

### RequestPaymentConfiguration

- Kind: structure
- Container for Payer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Payer` | [Payer](shapes-2.md#payer) | yes |  | Specifies who pays for the download and request fees. |

### RequestProgress

- Kind: structure
- Container for specifying if periodic `QueryProgress` messages should be sent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specifies whether periodic QueryProgress frames should be sent. Valid values: TRUE, FALSE. Default value: FALSE. |

### RestoreRequest

- Kind: structure
- Container for restore job parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Days` | integer | no |  | Lifetime of the active copy in days. Do not use with restores that specify `OutputLocation`.<br>The Days element is required for regular restores, and must not be provided for select requests. |
| `GlacierJobParameters` | [GlacierJobParameters](shapes-1.md#glacierjobparameters) | no |  | S3 Glacier related parameters pertaining to this job. Do not use with restores that specify `OutputLocation`. |
| `Type` | [RestoreRequestType](shapes-2.md#restorerequesttype) | no |  | Important:<br>Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](http://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/)<br>Type of restore request. |
| `Tier` | [Tier](shapes-2.md#tier) | no |  | Retrieval tier at which the restore will be processed. |
| `Description` | string | no |  | The optional description for the job. |
| `SelectParameters` | [SelectParameters](shapes-2.md#selectparameters) | no |  | Important:<br>Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](http://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/)<br>Describes the parameters for Select job types. |
| `OutputLocation` | [OutputLocation](shapes-2.md#outputlocation) | no |  | Describes the location where the restore job's output is stored. |

### RestoreRequestType

- Kind: enum

| Value | Description |
|---|---|
| `SELECT` |  |

### RestoreStatus

- Kind: structure
- Specifies the restoration status of an object. Objects in certain storage classes must be restored before they can be retrieved. For more information about these storage classes and how to work with archived objects, see [Working with archived objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/archived-objects.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsRestoreInProgress` | boolean | no |  | Specifies whether the object is currently being restored. If the object restoration is in progress, the header returns the value `TRUE`. For example:<br>`x-amz-optional-object-attributes: IsRestoreInProgress="true"`<br>If the object restoration has completed, the header returns the value `FALSE`. For example:<br>`x-amz-optional-object-attributes: IsRestoreInProgress="false", RestoreExpiryDate="2012-12-21T00:00:00.000Z"`<br>If the object hasn't been restored, there is no header response. |
| `RestoreExpiryDate` | timestamp | no |  | Indicates when the restored copy will expire. This value is populated only if the object has already been restored. For example:<br>`x-amz-optional-object-attributes: IsRestoreInProgress="false", RestoreExpiryDate="2012-12-21T00:00:00.000Z"` |

### RoutingRule

- Kind: structure
- Specifies the redirect behavior and when a redirect is applied. For more information about routing rules, see [Configuring advanced conditional redirects](https://docs.aws.amazon.com/AmazonS3/latest/dev/how-to-page-redirect.html#advanced-conditional-redirects) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Condition` | [Condition](shapes-1.md#condition) | no |  | A container for describing a condition that must be met for the specified redirect to apply. For example, 1. If request is for pages in the `/docs` folder, redirect to the `/documents` folder. 2. If request results in HTTP error 4xx, redirect request to another host where you might process the error. |
| `Redirect` | [Redirect](shapes-2.md#redirect) | yes |  | Container for redirect information. You can redirect requests to another host, to another page, or with another protocol. In the event of an error, you can specify a different error code to return. |

### S3KeyFilter

- Kind: structure
- A container for object key name prefix and suffix filtering rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterRules` | list<[FilterRule](shapes-1.md#filterrule)> | no |  |  |

### S3Location

- Kind: structure
- Describes an Amazon S3 location that will receive the results of the restore request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes |  | The name of the bucket where the restore results will be placed. |
| `Prefix` | string | yes |  | The prefix that is prepended to the restore results for this request. |
| `Encryption` | [Encryption](shapes-1.md#encryption) | no |  |  |
| `CannedACL` | [ObjectCannedACL](shapes-2.md#objectcannedacl) | no |  | The canned ACL to apply to the restore results. |
| `AccessControlList` | list<[Grant](shapes-1.md#grant)> | no |  | A list of grants that control access to the staged results. |
| `Tagging` | [Tagging](shapes-2.md#tagging) | no |  | The tag-set that is applied to the restore results. |
| `UserMetadata` | list<[MetadataEntry](shapes-2.md#metadataentry)> | no |  | A list of metadata to store with the restore results in S3. |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | no |  | The class of storage used to store the restore results. |

### S3TablesBucketType

- Kind: enum

| Value | Description |
|---|---|
| `aws` |  |
| `customer` |  |

### S3TablesDestination

- Kind: structure
- The destination information for a V1 S3 Metadata configuration. The destination table bucket must be in the same Region and Amazon Web Services account as the general purpose bucket. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket.<br>Note:<br>If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your configuration by using [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html) so that you can expire journal table records and create a live inventory table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableBucketArn` | string | yes |  | The Amazon Resource Name (ARN) for the table bucket that's specified as the destination in the metadata table configuration. The destination table bucket must be in the same Region and Amazon Web Services account as the general purpose bucket. |
| `TableName` | string | yes |  | The name for the metadata table in your metadata table configuration. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket. |

### S3TablesDestinationResult

- Kind: structure
- The destination information for a V1 S3 Metadata configuration. The destination table bucket must be in the same Region and Amazon Web Services account as the general purpose bucket. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket.<br>Note:<br>If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your configuration by using [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html) so that you can expire journal table records and create a live inventory table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableBucketArn` | string | yes |  | The Amazon Resource Name (ARN) for the table bucket that's specified as the destination in the metadata table configuration. The destination table bucket must be in the same Region and Amazon Web Services account as the general purpose bucket. |
| `TableName` | string | yes |  | The name for the metadata table in your metadata table configuration. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket. |
| `TableArn` | string | yes |  | The Amazon Resource Name (ARN) for the metadata table in the metadata table configuration. The specified metadata table name must be unique within the `aws_s3_metadata` namespace in the destination table bucket. |
| `TableNamespace` | string | yes |  | The table bucket namespace for the metadata table in your metadata table configuration. This value is always `aws_s3_metadata`. |

### SSEKMS

- Kind: structure
- Specifies the use of SSE-KMS to encrypt delivered inventory reports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | sensitive | Specifies the ID of the Key Management Service (KMS) symmetric encryption customer managed key to use for encrypting inventory reports. |

### SSEKMSEncryption

- Kind: structure
- If `SSEKMS` is specified for `ObjectEncryption`, this data type specifies the Amazon Web Services KMS key Amazon Resource Name (ARN) to use and whether to use an S3 Bucket Key for server-side encryption using Key Management Service (KMS) keys (SSE-KMS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSKeyArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z0-9-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-zA-Z0-9-]+$`; sensitive | Specifies the Amazon Web Services KMS key Amazon Resource Name (ARN) to use for the updated server-side encryption type. Required if `ObjectEncryption` specifies `SSEKMS`.<br>Note:<br>You must specify the full Amazon Web Services KMS key ARN. The KMS key ID and KMS key alias aren't supported.<br>Pattern: (`arn:aws[-a-z0-9]*:kms:[-a-z0-9]*:[0-9]{12}:key/.+`) |
| `BucketKeyEnabled` | boolean | no |  | Specifies whether Amazon S3 should use an S3 Bucket Key for object encryption with server-side encryption using Key Management Service (KMS) keys (SSE-KMS). If this value isn't specified, it defaults to `false`. Setting this value to `true` causes Amazon S3 to use an S3 Bucket Key for object encryption with SSE-KMS. For more information, see [Using Amazon S3 Bucket Keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html) in the Amazon S3 User Guide.<br>Valid Values: `true` \| `false` |

### SSES3

- Kind: structure
- Specifies the use of SSE-S3 to encrypt delivered inventory reports.

(no members)

### ScanRange

- Kind: structure
- Specifies the byte range of the object to get the records from. A record is processed when its first byte is contained by the range. This parameter is optional, but when specified, it must not be empty. See RFC 2616, Section 14.35.1 about how to specify the start and end of the range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | long | no |  | Specifies the start of the byte range. This parameter is optional. Valid values: non-negative integers. The default value is 0. If only `start` is supplied, it means scan from that point to the end of the file. For example, `<scanrange><start>50</start></scanrange>` means scan from byte 50 until the end of the file. |
| `End` | long | no |  | Specifies the end of the byte range. This parameter is optional. Valid values: non-negative integers. The default value is one less than the size of the object being queried. If only the End parameter is supplied, it is interpreted to mean scan the last N bytes of the file. For example, `<scanrange><end>50</end></scanrange>` means scan the last 50 bytes. |

### SelectObjectContentEventStream

- Kind: union
- The container for selecting objects from a content event stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Records` | [RecordsEvent](shapes-2.md#recordsevent) | no |  | The Records Event. |
| `Stats` | [StatsEvent](shapes-2.md#statsevent) | no |  | The Stats Event. |
| `Progress` | [ProgressEvent](shapes-2.md#progressevent) | no |  | The Progress Event. |
| `Cont` | [ContinuationEvent](shapes-1.md#continuationevent) | no |  | The Continuation Event. |
| `End` | [EndEvent](shapes-1.md#endevent) | no |  | The End Event. |

### SelectParameters

- Kind: structure
- Important:<br>Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](http://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/)<br>Describes the parameters for Select job types.<br>Learn [How to optimize querying your data in Amazon S3](http://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/) using [Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/what-is.html), [S3 Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transforming-objects.html), or client-side filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputSerialization` | [InputSerialization](shapes-1.md#inputserialization) | yes |  | Describes the serialization format of the object. |
| `ExpressionType` | [ExpressionType](shapes-1.md#expressiontype) | yes |  | The type of the provided expression (for example, SQL). |
| `Expression` | string | yes |  | Important:<br>Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](http://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/)<br>The expression that is used to query the object. |
| `OutputSerialization` | [OutputSerialization](shapes-2.md#outputserialization) | yes |  | Describes how the results of the Select job are serialized. |

### ServerSideEncryption

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `aws:fsx` |  |
| `aws:backup` |  |
| `aws:kms` |  |
| `aws:kms:dsse` |  |

### ServerSideEncryptionByDefault

- Kind: structure
- Describes the default server-side encryption to apply to new objects in the bucket. If a PUT Object request doesn't specify any server-side encryption, this default encryption will be applied. For more information, see [PutBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTencryption.html).<br>Note:<br>- General purpose buckets - If you don't specify a customer managed key at configuration, Amazon S3 automatically creates an Amazon Web Services KMS key (`aws/s3`) in your Amazon Web Services account the first time that you add an object encrypted with SSE-KMS to a bucket. By default, Amazon S3 uses this KMS key for SSE-KMS.<br>- Directory buckets - Your SSE-KMS configuration can only support 1 [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) per directory bucket's lifetime. The [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk) (`aws/s3`) isn't supported.<br>- Directory buckets - For directory buckets, there are only two supported options for server-side encryption: SSE-S3 and SSE-KMS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSEAlgorithm` | [ServerSideEncryption](shapes-2.md#serversideencryption) | yes |  | Server-side encryption algorithm to use for the default encryption.<br>Note:<br>For directory buckets, there are only two supported values for server-side encryption: `AES256` and `aws:kms`. |
| `KMSMasterKeyID` | string | no | sensitive | Amazon Web Services Key Management Service (KMS) customer managed key ID to use for the default encryption.<br>Note:<br>- General purpose buckets - This parameter is allowed if and only if `SSEAlgorithm` is set to `aws:kms` or `aws:kms:dsse`.<br>- Directory buckets - This parameter is allowed if and only if `SSEAlgorithm` is set to `aws:kms`.<br>You can specify the key ID, key alias, or the Amazon Resource Name (ARN) of the KMS key.<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key Alias: `alias/alias-name`<br>If you are using encryption with cross-account or Amazon Web Services service operations, you must use a fully qualified KMS key ARN. For more information, see [Using encryption for cross-account operations](https://docs.aws.amazon.com/AmazonS3/latest/dev/bucket-encryption.html#bucket-encryption-update-bucket-policy).<br>Note:<br>- General purpose buckets - If you're specifying a customer managed KMS key, we recommend using a fully qualified KMS key ARN. If you use a KMS key alias instead, then KMS resolves the key within the requester’s account. This behavior can result in data that's encrypted with a KMS key that belongs to the requester, and not the bucket owner. Also, if you use a key ID, you can run into a LogDestination undeliverable error when creating a VPC flow log.<br>- Directory buckets - When you specify an [KMS customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) for encryption in your directory bucket, only use the key ID or key ARN. The key alias format of the KMS key isn't supported.<br>Important:<br>Amazon S3 only supports symmetric encryption KMS keys. For more information, see [Asymmetric keys in Amazon Web Services KMS](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Amazon Web Services Key Management Service Developer Guide. |

### ServerSideEncryptionConfiguration

- Kind: structure
- Specifies the default server-side-encryption configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[ServerSideEncryptionRule](shapes-2.md#serversideencryptionrule)> | yes |  | Container for information about a particular server-side encryption configuration rule. |

### ServerSideEncryptionRule

- Kind: structure
- Specifies the default server-side encryption configuration.<br>Note:<br>- General purpose buckets - If you're specifying a customer managed KMS key, we recommend using a fully qualified KMS key ARN. If you use a KMS key alias instead, then KMS resolves the key within the requester’s account. This behavior can result in data that's encrypted with a KMS key that belongs to the requester, and not the bucket owner.<br>- Directory buckets - When you specify an [KMS customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) for encryption in your directory bucket, only use the key ID or key ARN. The key alias format of the KMS key isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplyServerSideEncryptionByDefault` | [ServerSideEncryptionByDefault](shapes-2.md#serversideencryptionbydefault) | no |  | Specifies the default server-side encryption to apply to new objects in the bucket. If a PUT Object request doesn't specify any server-side encryption, this default encryption will be applied. |
| `BucketKeyEnabled` | boolean | no |  | Specifies whether Amazon S3 should use an S3 Bucket Key with server-side encryption using KMS (SSE-KMS) for new objects in the bucket. Existing objects are not affected. Setting the `BucketKeyEnabled` element to `true` causes Amazon S3 to use an S3 Bucket Key.<br>Note:<br>- General purpose buckets - By default, S3 Bucket Key is not enabled. For more information, see [Amazon S3 Bucket Keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/bucket-key.html) in the Amazon S3 User Guide.<br>- Directory buckets - S3 Bucket Keys are always enabled for `GET` and `PUT` operations in a directory bucket and can’t be disabled. S3 Bucket Keys aren't supported, when you copy SSE-KMS encrypted objects from general purpose buckets to directory buckets, from directory buckets to general purpose buckets, or between directory buckets, through [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html), [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html), [the Copy operation in Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-Batch-Ops), or [the import jobs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-import-job). In this case, Amazon S3 makes a call to KMS every time a copy request is made for a KMS-encrypted object. |
| `BlockedEncryptionTypes` | [BlockedEncryptionTypes](shapes-1.md#blockedencryptiontypes) | no |  | A bucket-level setting for Amazon S3 general purpose buckets used to prevent the upload of new objects encrypted with the specified server-side encryption type. For example, blocking an encryption type will block `PutObject`, `CopyObject`, `PostObject`, multipart upload, and replication requests to the bucket for objects with the specified encryption type. However, you can continue to read and list any pre-existing objects already encrypted with the specified encryption type. For more information, see [Blocking or unblocking SSE-C for a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/blocking-unblocking-s3-c-encryption-gpb.html).<br>Note:<br>Currently, this parameter only supports blocking or unblocking server-side encryption with customer-provided keys (SSE-C). For more information about SSE-C, see [Using server-side encryption with customer-provided keys (SSE-C)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html). |

### SessionCredentials

- Kind: structure
- The established temporary security credentials of the session.<br>Note:<br>Directory buckets - These session credentials are only supported for the authentication and authorization of Zonal endpoint API operations on directory buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | yes |  | A unique identifier that's associated with a secret access key. The access key ID and the secret access key are used together to sign programmatic Amazon Web Services requests cryptographically. |
| `SecretAccessKey` | string | yes | sensitive | A key that's used with the access key ID to cryptographically sign programmatic Amazon Web Services requests. Signing a request identifies the sender and prevents the request from being altered. |
| `SessionToken` | string | yes | sensitive | A part of the temporary security credentials. The session token is used to validate the temporary security credentials. |
| `Expiration` | timestamp | yes |  | Temporary security credentials expire after a specified interval. After temporary credentials expire, any calls that you make with those credentials will fail. So you must generate a new set of temporary credentials. Temporary credentials cannot be extended or refreshed beyond the original specified interval. |

### SessionMode

- Kind: enum

| Value | Description |
|---|---|
| `ReadOnly` |  |
| `ReadWrite` |  |

### SimplePrefix

- Kind: structure
- To use simple format for S3 keys for log objects, set SimplePrefix to an empty object.<br>`[DestinationPrefix][YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]`

(no members)

### SourceSelectionCriteria

- Kind: structure
- A container that describes additional filters for identifying the source objects that you want to replicate. You can choose to enable or disable the replication of these objects. Currently, Amazon S3 supports only the filter that you can specify for objects created with server-side encryption using a customer managed key stored in Amazon Web Services Key Management Service (SSE-KMS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseKmsEncryptedObjects` | [SseKmsEncryptedObjects](shapes-2.md#ssekmsencryptedobjects) | no |  | A container for filter information for the selection of Amazon S3 objects encrypted with Amazon Web Services KMS. If you include `SourceSelectionCriteria` in the replication configuration, this element is required. |
| `ReplicaModifications` | [ReplicaModifications](shapes-2.md#replicamodifications) | no |  | A filter that you can specify for selections for modifications on replicas. Amazon S3 doesn't replicate replica modifications by default. In the latest version of replication configuration (when `Filter` is specified), you can specify this element and set the status to `Enabled` to replicate modifications on replicas.<br>Note:<br>If you don't specify the `Filter` element, Amazon S3 assumes that the replication configuration is the earlier version, V1. In the earlier version, this element is not allowed |

### SseKmsEncryptedObjects

- Kind: structure
- A container for filter information for the selection of S3 objects encrypted with Amazon Web Services KMS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SseKmsEncryptedObjectsStatus](shapes-2.md#ssekmsencryptedobjectsstatus) | yes |  | Specifies whether Amazon S3 replicates objects created with server-side encryption using an Amazon Web Services KMS key stored in Amazon Web Services Key Management Service. |

### SseKmsEncryptedObjectsStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### Stats

- Kind: structure
- Container for the stats details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BytesScanned` | long | no |  | The total number of object bytes scanned. |
| `BytesProcessed` | long | no |  | The total number of uncompressed object bytes processed. |
| `BytesReturned` | long | no |  | The total number of bytes of records payload data returned. |

### StatsEvent

- Kind: structure
- Container for the Stats Event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Details` | [Stats](shapes-2.md#stats) | no |  | The Stats event details. |

### StorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `REDUCED_REDUNDANCY` |  |
| `STANDARD_IA` |  |
| `ONEZONE_IA` |  |
| `INTELLIGENT_TIERING` |  |
| `GLACIER` |  |
| `DEEP_ARCHIVE` |  |
| `OUTPOSTS` |  |
| `GLACIER_IR` |  |
| `SNOW` |  |
| `EXPRESS_ONEZONE` |  |
| `FSX_OPENZFS` |  |
| `FSX_ONTAP` |  |
| `AWS_BACKUP_WARM` |  |
| `AWS_BACKUP_LOW_COST_WARM` |  |

### StorageClassAnalysis

- Kind: structure
- Specifies data related to access patterns to be collected and made available to analyze the tradeoffs between different storage classes for an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataExport` | [StorageClassAnalysisDataExport](shapes-2.md#storageclassanalysisdataexport) | no |  | Specifies how data related to the storage class analysis for an Amazon S3 bucket should be exported. |

### StorageClassAnalysisDataExport

- Kind: structure
- Container for data related to the storage class analysis for an Amazon S3 bucket for export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputSchemaVersion` | [StorageClassAnalysisSchemaVersion](shapes-2.md#storageclassanalysisschemaversion) | yes |  | The version of the output schema to use when exporting data. Must be `V_1`. |
| `Destination` | [AnalyticsExportDestination](shapes-1.md#analyticsexportdestination) | yes |  | The place to store the data for an analysis. |

### StorageClassAnalysisSchemaVersion

- Kind: enum

| Value | Description |
|---|---|
| `V_1` |  |

### TableSseAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `aws:kms` |  |
| `AES256` |  |

### Tag

- Kind: structure
- A container of a key value name pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1.. | Name of the object key. |
| `Value` | string | yes |  | Value of the tag. |

### Tagging

- Kind: structure
- Container for `TagSet` elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSet` | list<[Tag](shapes-2.md#tag)> | yes |  | A collection for a set of tags |

### TaggingDirective

- Kind: enum

| Value | Description |
|---|---|
| `COPY` |  |
| `REPLACE` |  |

### TargetGrant

- Kind: structure
- Container for granting information.<br>Buckets that use the bucket owner enforced setting for Object Ownership don't support target grants. For more information, see [Permissions server access log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Grantee` | [Grantee](shapes-1.md#grantee) | no |  | Container for the person being granted permissions. |
| `Permission` | [BucketLogsPermission](shapes-1.md#bucketlogspermission) | no |  | Logging permissions assigned to the grantee for the bucket. |

### TargetObjectKeyFormat

- Kind: structure
- Amazon S3 key format for log objects. Only one format, PartitionedPrefix or SimplePrefix, is allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SimplePrefix` | [SimplePrefix](shapes-2.md#simpleprefix) | no |  | To use the simple format for S3 keys for log objects. To specify SimplePrefix format, set SimplePrefix to {}. |
| `PartitionedPrefix` | [PartitionedPrefix](shapes-2.md#partitionedprefix) | no |  | Partitioned S3 key for log objects. |

### Tier

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Bulk` |  |
| `Expedited` |  |

### Tiering

- Kind: structure
- The S3 Intelligent-Tiering storage class is designed to optimize storage costs by automatically moving data to the most cost-effective storage access tier, without additional operational overhead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Days` | integer | yes |  | The number of consecutive days of no access after which an object will be eligible to be transitioned to the corresponding tier. The minimum number of days specified for Archive Access tier must be at least 90 days and Deep Archive Access tier must be at least 180 days. The maximum can be up to 2 years (730 days). |
| `AccessTier` | [IntelligentTieringAccessTier](shapes-1.md#intelligenttieringaccesstier) | yes |  | S3 Intelligent-Tiering access tier. See [Storage class for automatically optimizing frequently and infrequently accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html#sc-dynamic-data-access) for a list of access tiers in the S3 Intelligent-Tiering storage class. |

### TooManyParts

- Kind: structure (error, client, HTTP 400)
- You have attempted to add more parts than the maximum of 10000 that are allowed for this object. You can use the CopyObject operation to copy this object to another and then add more data to the newly copied object.

(no members)

### TopicConfiguration

- Kind: structure
- A container for specifying the configuration for publication of messages to an Amazon Simple Notification Service (Amazon SNS) topic when Amazon S3 detects specified events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  |  |
| `TopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to which Amazon S3 publishes a message when it detects events of the specified type. |
| `Events` | list<[Event](shapes-1.md#event)> | yes |  | The Amazon S3 bucket event about which to send notifications. For more information, see [Supported Event Types](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html) in the Amazon S3 User Guide. |
| `Filter` | [NotificationConfigurationFilter](shapes-2.md#notificationconfigurationfilter) | no |  |  |

### Transition

- Kind: structure
- Specifies when an object transitions to a specified storage class. For more information about Amazon S3 lifecycle configuration rules, see [Transitioning Objects Using Amazon S3 Lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/dev/lifecycle-transition-general-considerations.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | Indicates when objects are transitioned to the specified storage class. The date value must be in ISO 8601 format. The time is always midnight UTC. |
| `Days` | integer | no |  | Indicates the number of days after creation when objects are transitioned to the specified storage class. The value can be `0` or any positive integer. Be aware that some storage classes have a minimum storage duration and that you're charged for transitioning objects before their minimum storage duration. For more information, see [Constraints and considerations for transitions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html#lifecycle-configuration-constraints) in the Amazon S3 User Guide. |
| `StorageClass` | [TransitionStorageClass](shapes-2.md#transitionstorageclass) | no |  | The storage class to which you want the object to transition. |

### TransitionDefaultMinimumObjectSize

- Kind: enum

| Value | Description |
|---|---|
| `varies_by_storage_class` |  |
| `all_storage_classes_128K` |  |

### TransitionStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `GLACIER` |  |
| `STANDARD_IA` |  |
| `ONEZONE_IA` |  |
| `INTELLIGENT_TIERING` |  |
| `DEEP_ARCHIVE` |  |
| `GLACIER_IR` |  |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `CanonicalUser` |  |
| `AmazonCustomerByEmail` |  |
| `Group` |  |

### UnsupportedMediaType

- Kind: structure (error, client, HTTP 415)
- The annotation payload is not valid UTF-8 encoded text.

(no members)

### UseSourceMultiRegionKey

- Kind: structure
- A container for configuring the use of the related multi-Region KMS key in the destination Amazon Web Services Region for replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [UseSourceMultiRegionKeyStatus](shapes-2.md#usesourcemultiregionkeystatus) | yes |  | Specifies whether Amazon S3 uses the related multi-Region KMS key in the destination Amazon Web Services Region to encrypt the replica. |

### UseSourceMultiRegionKeyStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### VersioningConfiguration

- Kind: structure
- Describes the versioning state of an Amazon S3 bucket. For more information, see [PUT Bucket versioning](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTVersioningStatus.html) in the Amazon S3 API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MFADelete` | [MFADelete](shapes-2.md#mfadelete) | no |  | Specifies whether MFA delete is enabled in the bucket versioning configuration. This element is only returned if the bucket has been configured with MFA delete. If the bucket has never been so configured, this element is not returned. |
| `Status` | [BucketVersioningStatus](shapes-1.md#bucketversioningstatus) | no |  | The versioning state of the bucket. |

### WebsiteConfiguration

- Kind: structure
- Specifies website configuration parameters for an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorDocument` | [ErrorDocument](shapes-1.md#errordocument) | no |  | The name of the error document for the website. |
| `IndexDocument` | [IndexDocument](shapes-1.md#indexdocument) | no |  | The name of the index document for the website. |
| `RedirectAllRequestsTo` | [RedirectAllRequestsTo](shapes-2.md#redirectallrequeststo) | no |  | The redirect behavior for every request to this bucket's website endpoint.<br>Important:<br>If you specify this property, you can't specify any other property. |
| `RoutingRules` | list<[RoutingRule](shapes-2.md#routingrule)> | no |  | Rules that define when a redirect is applied and the redirect behavior. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `ReplicationRule`: `Prefix` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); the model description of `ExistingObjectReplication` says "This parameter is no longer supported. To replicate existing objects, see Replicating existing objects with S3 Batch Replication in the Amazon S3 User Guide.".

## Related

- [README](README.md)
