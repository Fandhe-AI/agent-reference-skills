---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json
---

# AWS S3 Control data types (s3-control) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `s3-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json#L22719-L22725 (shape `S3DeleteObjectTaggingOperation`, lines 22719-22725 of the model file, verbatim):

```json
    "com.amazonaws.s3control#S3DeleteObjectTaggingOperation": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Contains no configuration parameters because the DELETE Object tagging\n            (<code>DeleteObjectTagging</code>)\n         API\n         operation\n         accepts\n         only\n         the bucket name and key name as parameters, which are defined in the\n         job's manifest.</p>"
      }
    },
```

## Options / Props

### ReplicationStorageClass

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

### ReplicationTime

- Kind: structure
- A container that specifies S3 Replication Time Control (S3 RTC) related information, including whether S3 RTC is enabled and the time when all objects and operations on objects must be replicated.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ReplicationTimeStatus](shapes-2.md#replicationtimestatus) | yes |  | Specifies whether S3 Replication Time Control (S3 RTC) is enabled. |
| `Time` | [ReplicationTimeValue](shapes-2.md#replicationtimevalue) | yes |  | A container that specifies the time by which replication should be complete for all objects and operations on objects. |

### ReplicationTimeStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ReplicationTimeValue

- Kind: structure
- A container that specifies the time value for S3 Replication Time Control (S3 RTC). This value is also used for the replication metrics `EventThreshold` element.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Minutes` | integer | no |  | Contains an integer that specifies the time period in minutes.<br>Valid value: 15 |

### RequestedJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Cancelled` |  |
| `Ready` |  |

### S3AccessControlList

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Owner` | [S3ObjectOwner](shapes-2.md#s3objectowner) | yes |  |  |
| `Grants` | list<[S3Grant](shapes-2.md#s3grant)> | no |  |  |

### S3AccessControlPolicy

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessControlList` | [S3AccessControlList](shapes-2.md#s3accesscontrollist) | no |  |  |
| `CannedAccessControlList` | [S3CannedAccessControlList](shapes-2.md#s3cannedaccesscontrollist) | no |  |  |

### S3AnnotationDirective

- Kind: enum

| Value | Description |
|---|---|
| `COPY` |  |
| `EXCLUDE` |  |

### S3BucketDestination

- Kind: structure
- A container for the bucket where the Amazon S3 Storage Lens metrics export files are located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [Format](shapes-1.md#format) | yes |  |  |
| `OutputSchemaVersion` | [OutputSchemaVersion](shapes-1.md#outputschemaversion) | yes |  | The schema version of the export file. |
| `AccountId` | string | yes | length 0..64; pattern `^\d{12}$` | The account ID of the owner of the S3 Storage Lens metrics export bucket. |
| `Arn` | string | yes | length 1..128; pattern `^arn:[^:]+:s3:` | The Amazon Resource Name (ARN) of the bucket. This property is read-only and follows the following format: `arn:aws:s3:us-east-1:example-account-id:bucket/your-destination-bucket-name` |
| `Prefix` | string | no |  | The prefix of the destination bucket where the metrics export will be delivered. |
| `Encryption` | [StorageLensDataExportEncryption](shapes-2.md#storagelensdataexportencryption) | no |  | The container for the type encryption of the metrics exports in this bucket. |

### S3CannedAccessControlList

- Kind: enum

| Value | Description |
|---|---|
| `private` |  |
| `public-read` |  |
| `public-read-write` |  |
| `aws-exec-read` |  |
| `authenticated-read` |  |
| `bucket-owner-read` |  |
| `bucket-owner-full-control` |  |

### S3ChecksumAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `CRC32` |  |
| `CRC32C` |  |
| `SHA1` |  |
| `SHA256` |  |
| `CRC64NVME` |  |
| `SHA512` |  |
| `MD5` |  |
| `XXHASH64` |  |
| `XXHASH3` |  |
| `XXHASH128` |  |

### S3ComputeObjectChecksumOperation

- Kind: structure
- Directs the specified job to invoke the ComputeObjectChecksum operation on every object listed in the job's manifest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChecksumAlgorithm` | [ComputeObjectChecksumAlgorithm](shapes-1.md#computeobjectchecksumalgorithm) | no |  | Indicates the algorithm that you want Amazon S3 to use to create the checksum. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumType` | [ComputeObjectChecksumType](shapes-1.md#computeobjectchecksumtype) | no |  | Indicates the checksum type that you want Amazon S3 to use to calculate the object's checksum value. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |

### S3CopyObjectOperation

- Kind: structure
- Contains the configuration parameters for a PUT Copy object operation. S3 Batch Operations passes every object to the underlying `CopyObject` API operation. For more information about the parameters for this operation, see [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectCOPY.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetResource` | string | no | length 1..128; pattern `^arn:[^:]+:(s3\|s3express):` | Specifies the destination bucket Amazon Resource Name (ARN) for the batch copy operation.<br>- General purpose buckets - For example, to copy objects to a general purpose bucket named `destinationBucket`, set the `TargetResource` property to `arn:aws:s3:::destinationBucket`.<br>- Directory buckets - For example, to copy objects to a directory bucket named `destinationBucket` in the Availability Zone identified by the AZ ID `usw2-az1`, set the `TargetResource` property to `arn:aws:s3express:region:account_id:/bucket/destination_bucket_base_name--usw2-az1--x-s3`. A directory bucket as a destination bucket can be in Availability Zone or Local Zone.<br>Note:<br>Copying objects across different Amazon Web Services Regions isn't supported when the source or destination bucket is in Amazon Web Services Local Zones. The source and destination buckets must have the same parent Amazon Web Services Region. Otherwise, you get an HTTP `400 Bad Request` error with the error code `InvalidRequest`. |
| `CannedAccessControlList` | [S3CannedAccessControlList](shapes-2.md#s3cannedaccesscontrollist) | no |  | Note:<br>This functionality is not supported by directory buckets. |
| `AccessControlGrants` | list<[S3Grant](shapes-2.md#s3grant)> | no |  | Note:<br>This functionality is not supported by directory buckets. |
| `MetadataDirective` | [S3MetadataDirective](shapes-2.md#s3metadatadirective) | no |  |  |
| `AnnotationDirective` | [S3AnnotationDirective](shapes-2.md#s3annotationdirective) | no |  | Specifies whether the Batch Operations copy job copies object annotations from the source object or skips them. If this property isn't specified, `COPY` is the default behavior.<br>Valid Values: `COPY \| EXCLUDE`<br>Note:<br>This functionality is not supported by directory buckets. |
| `ModifiedSinceConstraint` | timestamp | no |  |  |
| `NewObjectMetadata` | [S3ObjectMetadata](shapes-2.md#s3objectmetadata) | no |  | If you don't provide this parameter, Amazon S3 copies all the metadata from the original objects. If you specify an empty set, the new objects will have no tags. Otherwise, Amazon S3 assigns the supplied tags to the new objects. |
| `NewObjectTagging` | list<[S3Tag](shapes-2.md#s3tag)> | no |  | Specifies a list of tags to add to the destination objects after they are copied. If `NewObjectTagging` is not specified, the tags of the source objects are copied to destination objects by default.<br>Note:<br>Directory buckets - Tags aren't supported by directory buckets. If your source objects have tags and your destination bucket is a directory bucket, specify an empty tag set in the `NewObjectTagging` field to prevent copying the source object tags to the directory bucket. |
| `RedirectLocation` | string | no | length 1..2048 | If the destination bucket is configured as a website, specifies an optional metadata property for website redirects, `x-amz-website-redirect-location`. Allows webpage redirects if the object copy is accessed through a website endpoint.<br>Note:<br>This functionality is not supported by directory buckets. |
| `RequesterPays` | boolean | no | model default `false` | Note:<br>This functionality is not supported by directory buckets. |
| `StorageClass` | [S3StorageClass](shapes-2.md#s3storageclass) | no |  | Specify the storage class for the destination objects in a `Copy` operation.<br>Note:<br>Directory buckets - This functionality is not supported by directory buckets. |
| `UnModifiedSinceConstraint` | timestamp | no |  |  |
| `SSEAwsKmsKeyId` | string | no | length 1..2000 | Specifies the KMS key ID (Key ID, Key ARN, or Key Alias) to use for object encryption. If the KMS key doesn't exist in the same account that's issuing the command, you must use the full Key ARN not the Key ID.<br>Note:<br>Directory buckets - If you specify `SSEAlgorithm` with `KMS`, you must specify the `SSEAwsKmsKeyId` parameter with the ID (Key ID or Key ARN) of the KMS symmetric encryption customer managed key to use. Otherwise, you get an HTTP `400 Bad Request` error. The key alias format of the KMS key isn't supported. To encrypt new object copies in a directory bucket with SSE-KMS, you must specify SSE-KMS as the directory bucket's default encryption configuration with a KMS key (specifically, a [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk)). The [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk) (`aws/s3`) isn't supported. Your SSE-KMS configuration can only support 1 [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) per directory bucket for the lifetime of the bucket. After you specify a customer managed key for SSE-KMS as the bucket default encryption, you can't override the customer managed key for the bucket's SSE-KMS configuration. Then, when you specify server-side encryption settings for new object copies with SSE-KMS, you must make sure the encryption key is the same customer managed key that you specified for the directory bucket's default encryption configuration. |
| `TargetKeyPrefix` | string | no | length 1..1024 | Specifies the folder prefix that you want the objects to be copied into. For example, to copy objects into a folder named `Folder1` in the destination bucket, set the `TargetKeyPrefix` property to `Folder1`. |
| `ObjectLockLegalHoldStatus` | [S3ObjectLockLegalHoldStatus](shapes-2.md#s3objectlocklegalholdstatus) | no |  | The legal hold status to be applied to all objects in the Batch Operations job.<br>Note:<br>This functionality is not supported by directory buckets. |
| `ObjectLockMode` | [S3ObjectLockMode](shapes-2.md#s3objectlockmode) | no |  | The retention mode to be applied to all objects in the Batch Operations job.<br>Note:<br>This functionality is not supported by directory buckets. |
| `ObjectLockRetainUntilDate` | timestamp | no |  | The date when the applied object retention configuration expires on all objects in the Batch Operations job.<br>Note:<br>This functionality is not supported by directory buckets. |
| `BucketKeyEnabled` | boolean | no | model default `false` | Specifies whether Amazon S3 should use an S3 Bucket Key for object encryption with server-side encryption using Amazon Web Services KMS (SSE-KMS). Setting this header to `true` causes Amazon S3 to use an S3 Bucket Key for object encryption with SSE-KMS.<br>Specifying this header with an Copy action doesn’t affect bucket-level settings for S3 Bucket Key.<br>Note:<br>Directory buckets - S3 Bucket Keys aren't supported, when you copy SSE-KMS encrypted objects from general purpose buckets to directory buckets, from directory buckets to general purpose buckets, or between directory buckets, through [the Copy operation in Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-Batch-Ops). In this case, Amazon S3 makes a call to KMS every time a copy request is made for a KMS-encrypted object. |
| `ChecksumAlgorithm` | [S3ChecksumAlgorithm](shapes-2.md#s3checksumalgorithm) | no |  | Indicates the algorithm that you want Amazon S3 to use to create the checksum. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ObjectLockEventHold` | [S3ObjectLockEventHold](shapes-2.md#s3objectlockeventhold) | no |  | The event hold status to be applied to all objects in the Batch Operations copy job. Set to `ON` to enable an event hold or `OFF` to disable it.<br>Note:<br>This functionality is not supported by directory buckets. |
| `ObjectLockEventHoldDuration` | [S3ObjectLockEventHoldDuration](shapes-2.md#s3objectlockeventholdduration) | no |  | The event hold duration to be applied to all objects in the Batch Operations copy job. The duration specifies how long the object remains protected after the event hold is released.<br>Note:<br>This functionality is not supported by directory buckets. |

### S3DeleteObjectTaggingOperation

- Kind: structure
- Contains no configuration parameters because the DELETE Object tagging (`DeleteObjectTagging`) API operation accepts only the bucket name and key name as parameters, which are defined in the job's manifest.

(no members)

### S3GeneratedManifestDescriptor

- Kind: structure
- Describes the specified job's generated manifest. Batch Operations jobs created with a ManifestGenerator populate details of this descriptor after execution of the ManifestGenerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [GeneratedManifestFormat](shapes-1.md#generatedmanifestformat) | no |  | The format of the generated manifest. |
| `Location` | [JobManifestLocation](shapes-1.md#jobmanifestlocation) | no |  |  |

### S3GlacierJobTier

- Kind: enum

| Value | Description |
|---|---|
| `BULK` |  |
| `STANDARD` |  |

### S3Grant

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Grantee` | [S3Grantee](shapes-2.md#s3grantee) | no |  |  |
| `Permission` | [S3Permission](shapes-2.md#s3permission) | no |  |  |

### S3Grantee

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeIdentifier` | [S3GranteeTypeIdentifier](shapes-2.md#s3granteetypeidentifier) | no |  |  |
| `Identifier` | string | no | length 1..1024 |  |
| `DisplayName` | string | no | length 1..1024 |  |

### S3GranteeTypeIdentifier

- Kind: enum

| Value | Description |
|---|---|
| `id` |  |
| `emailAddress` |  |
| `uri` |  |

### S3InitiateRestoreObjectOperation

- Kind: structure
- Contains the configuration parameters for a POST Object restore job. S3 Batch Operations passes every object to the underlying `RestoreObject` API operation. For more information about the parameters for this operation, see [RestoreObject](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPOSTrestore.html#RESTObjectPOSTrestore-restore-request).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpirationInDays` | integer | no | range 0.. | This argument specifies how long the S3 Glacier or S3 Glacier Deep Archive object remains available in Amazon S3. S3 Initiate Restore Object jobs that target S3 Glacier and S3 Glacier Deep Archive objects require `ExpirationInDays` set to 1 or greater.<br>Conversely, do not set `ExpirationInDays` when creating S3 Initiate Restore Object jobs that target S3 Intelligent-Tiering Archive Access and Deep Archive Access tier objects. Objects in S3 Intelligent-Tiering archive access tiers are not subject to restore expiry, so specifying `ExpirationInDays` results in restore request failure.<br>S3 Batch Operations jobs can operate either on S3 Glacier and S3 Glacier Deep Archive storage class objects or on S3 Intelligent-Tiering Archive Access and Deep Archive Access storage tier objects, but not both types in the same job. If you need to restore objects of both types you must create separate Batch Operations jobs. |
| `GlacierJobTier` | [S3GlacierJobTier](shapes-2.md#s3glacierjobtier) | no |  | S3 Batch Operations supports `STANDARD` and `BULK` retrieval tiers, but not the `EXPEDITED` retrieval tier. |

### S3JobManifestGenerator

- Kind: structure
- The container for the service that will create the S3 manifest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpectedBucketOwner` | string | no | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the source bucket specified in `SourceBucket`. If provided, the manifest source bucket owner's Amazon Web Services account ID must match this value, else the job fails. |
| `SourceBucket` | string | yes | length 1..128; pattern `^arn:[^:]+:s3:` | The ARN of the source bucket used by the ManifestGenerator.<br>Note:<br>Directory buckets - Directory buckets aren't supported as the source buckets used by `S3JobManifestGenerator` to generate the job manifest. |
| `ManifestOutputLocation` | [S3ManifestOutputLocation](shapes-2.md#s3manifestoutputlocation) | no |  | Specifies the location the generated manifest will be written to. Manifests can't be written to directory buckets. For more information, see [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html). |
| `Filter` | [JobManifestGeneratorFilter](shapes-1.md#jobmanifestgeneratorfilter) | no |  | Specifies rules the S3JobManifestGenerator should use to decide whether an object in the source bucket should or should not be included in the generated job manifest. |
| `EnableManifestOutput` | boolean | yes | model default `false` | Determines whether or not to write the job's generated manifest to a bucket. |

### S3ManifestOutputLocation

- Kind: structure
- Location details for where the generated manifest should be written.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpectedManifestBucketOwner` | string | no | length 0..64; pattern `^\d{12}$` | The Account ID that owns the bucket the generated manifest is written to. |
| `Bucket` | string | yes | length 1..128; pattern `^arn:[^:]+:s3:` | The bucket ARN the generated manifest should be written to.<br>Note:<br>Directory buckets - Directory buckets aren't supported as the buckets to store the generated manifest. |
| `ManifestPrefix` | string | no | length 1..512 | Prefix identifying one or more objects to which the manifest applies. |
| `ManifestEncryption` | [GeneratedManifestEncryption](shapes-1.md#generatedmanifestencryption) | no |  | Specifies what encryption should be used when the generated manifest objects are written. |
| `ManifestFormat` | [GeneratedManifestFormat](shapes-1.md#generatedmanifestformat) | yes |  | The format of the generated manifest. |

### S3MetadataDirective

- Kind: enum

| Value | Description |
|---|---|
| `COPY` |  |
| `REPLACE` |  |

### S3ObjectLockEventHold

- Kind: enum

| Value | Description |
|---|---|
| `ON` |  |
| `OFF` |  |

### S3ObjectLockEventHoldDuration

- Kind: structure
- Contains the duration configuration for an event hold, specified in either days or years.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Days` | integer | no | range 1..36500 | The number of days for the event hold duration. The minimum value is 1 and the maximum value is 36,500. |
| `Years` | integer | no | range 1..100 | The number of years for the event hold duration. The minimum value is 1 and the maximum value is 100. |

### S3ObjectLockLegalHold

- Kind: structure
- Whether S3 Object Lock legal hold will be applied to objects in an S3 Batch Operations job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [S3ObjectLockLegalHoldStatus](shapes-2.md#s3objectlocklegalholdstatus) | yes |  | The Object Lock legal hold status to be applied to all objects in the Batch Operations job. |

### S3ObjectLockLegalHoldStatus

- Kind: enum

| Value | Description |
|---|---|
| `OFF` |  |
| `ON` |  |

### S3ObjectLockMode

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANCE` |  |
| `GOVERNANCE` |  |

### S3ObjectLockRetentionEventHold

- Kind: enum

| Value | Description |
|---|---|
| `ON` |  |
| `OFF` |  |

### S3ObjectLockRetentionEventHoldDuration

- Kind: structure
- Contains the duration configuration for an event hold, specified in either days or years.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Days` | integer | no | range 1..36500 | The number of days for the event hold duration. The minimum value is 1 and the maximum value is 36,500. |
| `Years` | integer | no | range 1..100 | The number of years for the event hold duration. The minimum value is 1 and the maximum value is 100. |

### S3ObjectLockRetentionMode

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANCE` |  |
| `GOVERNANCE` |  |

### S3ObjectMetadata

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheControl` | string | no | length 1..1024 |  |
| `ContentDisposition` | string | no | length 1..1024 |  |
| `ContentEncoding` | string | no | length 1..1024 |  |
| `ContentLanguage` | string | no | length 1..1024 |  |
| `UserMetadata` | map<string, string> | no | length 0..8192 |  |
| `ContentLength` | long | no | range 0.. | This member has been deprecated. |
| `ContentMD5` | string | no | length 1..1024 | This member has been deprecated. |
| `ContentType` | string | no | length 1..1024 |  |
| `HttpExpiresDate` | timestamp | no |  |  |
| `RequesterCharged` | boolean | no | model default `false` | This member has been deprecated. |
| `SSEAlgorithm` | [S3SSEAlgorithm](shapes-2.md#s3ssealgorithm) | no |  | The server-side encryption algorithm used when storing objects in Amazon S3.<br>Directory buckets - For directory buckets, there are only two supported options for server-side encryption: server-side encryption with Amazon S3 managed keys (SSE-S3) (`AES256`) and server-side encryption with KMS keys (SSE-KMS) (`KMS`). For more information, see [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-serv-side-encryption.html) in the Amazon S3 User Guide. For [the Copy operation in Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-Batch-Ops), see [S3CopyObjectOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_S3CopyObjectOperation.html). |

### S3ObjectOwner

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ID` | string | no | length 1..1024 |  |
| `DisplayName` | string | no | length 1..1024 |  |

### S3Permission

- Kind: enum

| Value | Description |
|---|---|
| `FULL_CONTROL` |  |
| `READ` |  |
| `WRITE` |  |
| `READ_ACP` |  |
| `WRITE_ACP` |  |

### S3PrefixType

- Kind: enum

| Value | Description |
|---|---|
| `Object` |  |

### S3ReplicateObjectOperation

- Kind: structure
- Directs the specified job to invoke `ReplicateObject` on every object in the job's manifest.

(no members)

### S3Retention

- Kind: structure
- Contains the S3 Object Lock retention mode to be applied to all objects in the S3 Batch Operations job. If you don't provide `Mode` and `RetainUntilDate` data types in your operation, you will remove the retention from your objects. For more information, see [Using S3 Object Lock retention with S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-retention-date.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetainUntilDate` | timestamp | no |  | The date when the applied Object Lock retention will expire on all objects set by the Batch Operations job. |
| `Mode` | [S3ObjectLockRetentionMode](shapes-2.md#s3objectlockretentionmode) | no |  | The Object Lock retention mode to be applied to all objects in the Batch Operations job. |
| `EventHold` | [S3ObjectLockRetentionEventHold](shapes-2.md#s3objectlockretentioneventhold) | no |  | The event hold status to be applied to all objects in the Batch Operations job. Set to `ON` to enable an event hold or `OFF` to disable it. |
| `EventHoldDuration` | [S3ObjectLockRetentionEventHoldDuration](shapes-2.md#s3objectlockretentioneventholdduration) | no |  | The event hold duration to be applied to all objects in the Batch Operations job. The duration specifies how long the object remains protected after the event hold is released. |

### S3SSEAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `KMS` |  |

### S3SetObjectAclOperation

- Kind: structure
- Contains the configuration parameters for a PUT Object ACL operation. S3 Batch Operations passes every object to the underlying `PutObjectAcl` API operation. For more information about the parameters for this operation, see [PutObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPUTacl.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessControlPolicy` | [S3AccessControlPolicy](shapes-2.md#s3accesscontrolpolicy) | no |  |  |

### S3SetObjectLegalHoldOperation

- Kind: structure
- Contains the configuration for an S3 Object Lock legal hold operation that an S3 Batch Operations job passes to every object to the underlying `PutObjectLegalHold` API operation. For more information, see [Using S3 Object Lock legal hold with S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-legal-hold.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported by directory buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LegalHold` | [S3ObjectLockLegalHold](shapes-2.md#s3objectlocklegalhold) | yes |  | Contains the Object Lock legal hold status to be applied to all objects in the Batch Operations job. |

### S3SetObjectRetentionOperation

- Kind: structure
- Contains the configuration parameters for the Object Lock retention action for an S3 Batch Operations job. Batch Operations passes every object to the underlying `PutObjectRetention` API operation. For more information, see [Using S3 Object Lock retention with S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-retention-date.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported by directory buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BypassGovernanceRetention` | boolean | no |  | Indicates if the action should be applied to objects in the Batch Operations job even if they have Object Lock `GOVERNANCE` type in place. |
| `Retention` | [S3Retention](shapes-2.md#s3retention) | yes |  | Contains the Object Lock retention mode to be applied to all objects in the Batch Operations job. For more information, see [Using S3 Object Lock retention with S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-retention-date.html) in the Amazon S3 User Guide. |

### S3SetObjectTaggingOperation

- Kind: structure
- Contains the configuration parameters for a PUT Object Tagging operation. S3 Batch Operations passes every object to the underlying `PutObjectTagging` API operation. For more information about the parameters for this operation, see [PutObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPUTtagging.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSet` | list<[S3Tag](shapes-2.md#s3tag)> | no |  |  |

### S3StorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `STANDARD_IA` |  |
| `ONEZONE_IA` |  |
| `GLACIER` |  |
| `INTELLIGENT_TIERING` |  |
| `DEEP_ARCHIVE` |  |
| `GLACIER_IR` |  |

### S3Tag

- Kind: structure
- A container for a key-value name pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Key of the tag |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Value of the tag |

### S3UpdateObjectEncryptionOperation

- Kind: structure
- With the `UpdateObjectEncryption` operation, you can atomically update the server-side encryption type of an existing object in a general purpose bucket without any data movement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectEncryption` | [ObjectEncryption](shapes-1.md#objectencryption) | no |  | The updated server-side encryption type for this S3 object. The `UpdateObjectEncryption` operation supports the SSE-KMS encryption type. |

### S3UpdateObjectEncryptionSSEKMS

- Kind: structure
- If `SSEKMS` is specified for `UpdateObjectEncryption`, this data type specifies the Amazon Web Services KMS key Amazon Resource Name (ARN) to use and whether to use an S3 Bucket Key for server-side encryption using Key Management Service (KMS) keys (SSE-KMS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSKeyArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z0-9-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-zA-Z0-9-]+$` | Specifies the Amazon Web Services KMS key Amazon Resource Name (ARN) to use for the updated server-side encryption type. Required if `UpdateObjectEncryption` specifies `SSEKMS`. |
| `BucketKeyEnabled` | boolean | no |  | Specifies whether Amazon S3 should use an S3 Bucket Key for object encryption with server-side encryption using Key Management Service (KMS) keys (SSE-KMS). If this value isn't specified, it defaults to `false`. Setting this value to `true` causes Amazon S3 to use an S3 Bucket Key for update object encryption with SSE-KMS. |

### SSECFilter

- Kind: structure
- A filter that returns objects that are encrypted by server-side encryption with customer-provided keys (SSE-C).

(no members)

### SSEKMS

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes |  | A container for the ARN of the SSE-KMS encryption. This property is read-only and follows the following format: `arn:aws:kms:us-east-1:example-account-id:key/example-9a73-4afc-8d29-8f5900cef44e` |

### SSEKMSEncryption

- Kind: structure
- Configuration for the use of SSE-KMS to encrypt generated manifest objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2000 | Specifies the ID of the Amazon Web Services Key Management Service (Amazon Web Services KMS) symmetric encryption customer managed key to use for encrypting generated manifest objects. |

### SSEKMSFilter

- Kind: structure
- A filter that returns objects that are encrypted by server-side encryption with Amazon Web Services KMS (SSE-KMS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws[a-zA-Z0-9-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key to use for the filter to return objects that are encrypted by the specified key. For best performance, use keys in the same Region as the S3 Batch Operations job. |
| `BucketKeyEnabled` | boolean | no |  | Specifies whether Amazon S3 should use an S3 Bucket Key for object encryption with server-side encryption using Amazon Web Services Key Management Service (Amazon Web Services KMS) keys (SSE-KMS). If specified, will filter SSE-KMS encrypted objects by S3 Bucket Key status. |

### SSES3

- Kind: structure
- 

(no members)

### SSES3Encryption

- Kind: structure
- Configuration for the use of SSE-S3 to encrypt generated manifest objects.

(no members)

### SSES3Filter

- Kind: structure
- A filter that returns objects that are encrypted by server-side encryption with Amazon S3 managed keys (SSE-S3).

(no members)

### Scope

- Kind: structure
- You can use the access point scope to restrict access to specific prefixes, API operations, or a combination of both.<br>For more information, see [Manage the scope of your access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-manage-scope.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefixes` | list<string> | no |  | You can specify any amount of prefixes, but the total length of characters of all prefixes must be less than 256 bytes in size. |
| `Permissions` | list<[ScopePermission](shapes-2.md#scopepermission)> | no |  | You can include one or more API operations as permissions. |

### ScopePermission

- Kind: enum

| Value | Description |
|---|---|
| `GetObject` |  |
| `GetObjectAttributes` |  |
| `ListMultipartUploadParts` |  |
| `ListBucket` |  |
| `ListBucketMultipartUploads` |  |
| `PutObject` |  |
| `DeleteObject` |  |
| `AbortMultipartUpload` |  |

### SelectionCriteria

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Delimiter` | string | no | length 0..1 | A container for the delimiter of the selection criteria being used. |
| `MaxDepth` | integer | no | range 1..10 | The max depth of the selection criteria |
| `MinStorageBytesPercentage` | double | no | range 1..100 | The minimum percentage of total bucket storage that a prefix must hold for its metrics to be included. |

### SourceSelectionCriteria

- Kind: structure
- A container that describes additional filters for identifying the source objects that you want to replicate. You can choose to enable or disable the replication of these objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseKmsEncryptedObjects` | [SseKmsEncryptedObjects](shapes-2.md#ssekmsencryptedobjects) | no |  | A filter that you can use to select Amazon S3 objects that are encrypted with server-side encryption by using Key Management Service (KMS) keys. If you include `SourceSelectionCriteria` in the replication configuration, this element is required.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `ReplicaModifications` | [ReplicaModifications](shapes-1.md#replicamodifications) | no |  | A filter that you can use to specify whether replica modification sync is enabled. S3 on Outposts replica modification sync can help you keep object metadata synchronized between replicas and source objects. By default, S3 on Outposts replicates metadata from the source objects to the replicas only. When replica modification sync is enabled, S3 on Outposts replicates metadata changes made to the replica copies back to the source object, making the replication bidirectional.<br>To replicate object metadata modifications on replicas, you can specify this element and set the `Status` of this element to `Enabled`.<br>Note:<br>You must enable replica modification sync on the source and destination buckets to replicate replica metadata changes between the source and the replicas. |

### SseKmsEncryptedObjects

- Kind: structure
- A container for filter information that you can use to select S3 objects that are encrypted with Key Management Service (KMS).<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SseKmsEncryptedObjectsStatus](shapes-2.md#ssekmsencryptedobjectsstatus) | yes |  | Specifies whether Amazon S3 replicates objects that are created with server-side encryption by using an KMS key stored in Key Management Service. |

### SseKmsEncryptedObjectsStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### StorageLensAwsOrg

- Kind: structure
- The Amazon Web Services organization for your S3 Storage Lens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1024; pattern `^arn:[a-z\-]+:organizations::\d{12}:organization\/o-[a-z0-9]{10,32}$` | A container for the Amazon Resource Name (ARN) of the Amazon Web Services organization. This property is read-only and follows the following format: `arn:aws:organizations:us-east-1:example-account-id:organization/o-ex2l495dck` |

### StorageLensConfiguration

- Kind: structure
- A container for the Amazon S3 Storage Lens configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | A container for the Amazon S3 Storage Lens configuration ID. |
| `AccountLevel` | [AccountLevel](shapes-1.md#accountlevel) | yes |  | A container for all the account-level configurations of your S3 Storage Lens configuration. |
| `Include` | [Include](shapes-1.md#include) | no |  | A container for what is included in this configuration. This container can only be valid if there is no `Exclude` container submitted, and it's not empty. |
| `Exclude` | [Exclude](shapes-1.md#exclude) | no |  | A container for what is excluded in this configuration. This container can only be valid if there is no `Include` container submitted, and it's not empty. |
| `DataExport` | [StorageLensDataExport](shapes-2.md#storagelensdataexport) | no |  | A container to specify the properties of your S3 Storage Lens metrics export including, the destination, schema and format. |
| `ExpandedPrefixesDataExport` | [StorageLensExpandedPrefixesDataExport](shapes-2.md#storagelensexpandedprefixesdataexport) | no |  | A container that configures your S3 Storage Lens expanded prefixes metrics report. |
| `CostAndUsageReportsPublish` | [StorageLensCostAndUsageReportsPublish](shapes-2.md#storagelenscostandusagereportspublish) | no |  | A container for the configuration used to publish S3 Storage Lens cost data to Amazon Web Services Cost and Usage Reports (Amazon Web Services CUR). |
| `IsEnabled` | boolean | yes | model default `false` | A container for whether the S3 Storage Lens configuration is enabled. |
| `AwsOrg` | [StorageLensAwsOrg](shapes-2.md#storagelensawsorg) | no |  | A container for the Amazon Web Services organization for this S3 Storage Lens configuration. |
| `StorageLensArn` | string | no | length 1..1024; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:storage\-lens\/` | The Amazon Resource Name (ARN) of the S3 Storage Lens configuration. This property is read-only and follows the following format: `arn:aws:s3:us-east-1:example-account-id:storage-lens/your-dashboard-name` |
| `PrefixDelimiter` | string | no | length 0..1 | A container for all prefix delimiters that are used for object keys in this S3 Storage Lens configuration. The prefix delimiters determine how S3 Storage Lens counts prefix depth, by separating the hierarchical levels in object keys.<br>Note:<br>- If either a prefix delimiter or existing delimiter is undefined, Amazon S3 uses the delimiter that’s defined.<br>- If both the prefix delimiter and existing delimiter are undefined, S3 uses `/` as the default delimiter.<br>- When custom delimiters are used, both the prefix delimiter and existing delimiter must specify the same special character. Otherwise, your request results in an error. |
| `IntAccessTiers` | [IntAccessTiers](shapes-1.md#intaccesstiers) | no |  | A container element for S3 Storage Lens Intelligent-Tiering access tier metrics. |

### StorageLensCostAndUsageReportsPrefixLevel

- Kind: structure
- A container for the prefix-level configuration that determines the prefixes for which S3 Storage Lens publishes cost data to Amazon Web Services Cost and Usage Reports (Amazon Web Services CUR).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | yes | model default `false` | Indicates whether prefix-level cost data publishing to Amazon Web Services CUR is enabled. |
| `SelectionCriteria` | [StorageLensCostAndUsageReportsSelectionCriteria](shapes-2.md#storagelenscostandusagereportsselectioncriteria) | no |  | A container for the selection criteria that determines the prefix depths for which cost data is published to Amazon Web Services CUR. |

### StorageLensCostAndUsageReportsPublish

- Kind: structure
- A container for the configuration used to publish S3 Storage Lens cost data to Amazon Web Services Cost and Usage Reports (Amazon Web Services CUR).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixLevel` | [StorageLensCostAndUsageReportsPrefixLevel](shapes-2.md#storagelenscostandusagereportsprefixlevel) | no |  | A container for the prefix-level configuration that determines the prefixes for which S3 Storage Lens publishes cost data to Amazon Web Services CUR. |

### StorageLensCostAndUsageReportsSelectionCriteria

- Kind: structure
- A container for the selection criteria used by the S3 Storage Lens Amazon Web Services Cost and Usage Reports (Amazon Web Services CUR) publish configuration. The selection criteria specifies the minimum and maximum prefix depth (both inclusive) for which cost data is published to Amazon Web Services CUR. You must provide both `MinDepth` and `MaxDepth` together, or neither; `MinDepth` must be less than or equal to `MaxDepth`, and the difference must not exceed 4. If neither is provided, `MinDepth` defaults to `1` and `MaxDepth` defaults to `3`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinDepth` | integer | no | range 1..15 | The minimum prefix depth (inclusive) for which cost data is published to Amazon Web Services CUR. You must provide both `MinDepth` and `MaxDepth` together, or neither. If neither is provided, `MinDepth` defaults to `1`. |
| `MaxDepth` | integer | no | range 1..15 | The maximum prefix depth (inclusive) for which cost data is published to Amazon Web Services CUR. You must provide both `MinDepth` and `MaxDepth` together, or neither. If neither is provided, `MaxDepth` defaults to `3`. |

### StorageLensDataExport

- Kind: structure
- A container to specify the properties of your S3 Storage Lens metrics export, including the destination, schema, and format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketDestination` | [S3BucketDestination](shapes-2.md#s3bucketdestination) | no |  | A container for the bucket where the S3 Storage Lens metrics export will be located.<br>Note:<br>This bucket must be located in the same Region as the storage lens configuration. |
| `CloudWatchMetrics` | [CloudWatchMetrics](shapes-1.md#cloudwatchmetrics) | no |  | A container for enabling Amazon CloudWatch publishing for S3 Storage Lens metrics. |
| `StorageLensTableDestination` | [StorageLensTableDestination](shapes-2.md#storagelenstabledestination) | no |  | A container for configuring S3 Storage Lens data exports to read-only S3 table buckets. |

### StorageLensDataExportEncryption

- Kind: structure
- A container for the encryption of the S3 Storage Lens metrics exports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSES3` | [SSES3](shapes-2.md#sses3) | no |  |  |
| `SSEKMS` | [SSEKMS](shapes-2.md#ssekms) | no |  |  |

### StorageLensExpandedPrefixesDataExport

- Kind: structure
- A container for your S3 Storage Lens expanded prefix metrics report configuration. Unlike the default Storage Lens metrics report, the enhanced prefix metrics report includes all S3 Storage Lens storage and activity data related to the full list of prefixes in your Storage Lens configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketDestination` | [S3BucketDestination](shapes-2.md#s3bucketdestination) | no |  |  |
| `StorageLensTableDestination` | [StorageLensTableDestination](shapes-2.md#storagelenstabledestination) | no |  | A container for the bucket where the S3 Storage Lens metric export files are located. At least one export destination must be specified. |

### StorageLensGroup

- Kind: structure
- A custom grouping of objects that include filters for prefixes, suffixes, object tags, object size, or object age. You can create an S3 Storage Lens group that includes a single filter or multiple filter conditions. To specify multiple filter conditions, you use `AND` or `OR` logical operators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | Contains the name of the Storage Lens group. |
| `Filter` | [StorageLensGroupFilter](shapes-2.md#storagelensgroupfilter) | yes |  | Sets the criteria for the Storage Lens group data that is displayed. For multiple filter conditions, the `AND` or `OR` logical operator is used. |
| `StorageLensGroupArn` | string | no | length 4..1024; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:storage\-lens\-group\/` | Contains the Amazon Resource Name (ARN) of the Storage Lens group. This property is read-only. |

### StorageLensGroupAndOperator

- Kind: structure
- A logical operator that allows multiple filter conditions to be joined for more complex comparisons of Storage Lens group data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchAnyPrefix` | list<string> | no |  | Contains a list of prefixes. At least one prefix must be specified. Up to 10 prefixes are allowed. |
| `MatchAnySuffix` | list<string> | no |  | Contains a list of suffixes. At least one suffix must be specified. Up to 10 suffixes are allowed. |
| `MatchAnyTag` | list<[S3Tag](shapes-2.md#s3tag)> | no |  | Contains the list of object tags. At least one object tag must be specified. Up to 10 object tags are allowed. |
| `MatchObjectAge` | [MatchObjectAge](shapes-1.md#matchobjectage) | no |  | Contains `DaysGreaterThan` and `DaysLessThan` to define the object age range (minimum and maximum number of days). |
| `MatchObjectSize` | [MatchObjectSize](shapes-1.md#matchobjectsize) | no |  | Contains `BytesGreaterThan` and `BytesLessThan` to define the object size range (minimum and maximum number of Bytes). |

### StorageLensGroupFilter

- Kind: structure
- The filter element sets the criteria for the Storage Lens group data that is displayed. For multiple filter conditions, the `AND` or `OR` logical operator is used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchAnyPrefix` | list<string> | no |  | Contains a list of prefixes. At least one prefix must be specified. Up to 10 prefixes are allowed. |
| `MatchAnySuffix` | list<string> | no |  | Contains a list of suffixes. At least one suffix must be specified. Up to 10 suffixes are allowed. |
| `MatchAnyTag` | list<[S3Tag](shapes-2.md#s3tag)> | no |  | Contains the list of S3 object tags. At least one object tag must be specified. Up to 10 object tags are allowed. |
| `MatchObjectAge` | [MatchObjectAge](shapes-1.md#matchobjectage) | no |  | Contains `DaysGreaterThan` and `DaysLessThan` to define the object age range (minimum and maximum number of days). |
| `MatchObjectSize` | [MatchObjectSize](shapes-1.md#matchobjectsize) | no |  | Contains `BytesGreaterThan` and `BytesLessThan` to define the object size range (minimum and maximum number of Bytes). |
| `And` | [StorageLensGroupAndOperator](shapes-2.md#storagelensgroupandoperator) | no |  | A logical operator that allows multiple filter conditions to be joined for more complex comparisons of Storage Lens group data. Objects must match all of the listed filter conditions that are joined by the `And` logical operator. Only one of each filter condition is allowed. |
| `Or` | [StorageLensGroupOrOperator](shapes-2.md#storagelensgrouporoperator) | no |  | A single logical operator that allows multiple filter conditions to be joined. Objects can match any of the listed filter conditions, which are joined by the `Or` logical operator. Only one of each filter condition is allowed. |

### StorageLensGroupLevel

- Kind: structure
- Specifies the Storage Lens groups to include in the Storage Lens group aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectionCriteria` | [StorageLensGroupLevelSelectionCriteria](shapes-2.md#storagelensgrouplevelselectioncriteria) | no |  | Indicates which Storage Lens group ARNs to include or exclude in the Storage Lens group aggregation. If this value is left null, then all Storage Lens groups are selected. |

### StorageLensGroupLevelSelectionCriteria

- Kind: structure
- Indicates which Storage Lens group ARNs to include or exclude in the Storage Lens group aggregation. You can only attach Storage Lens groups to your Storage Lens dashboard if they're included in your Storage Lens group aggregation. If this value is left null, then all Storage Lens groups are selected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Include` | list<string> | no |  | Indicates which Storage Lens group ARNs to include in the Storage Lens group aggregation. |
| `Exclude` | list<string> | no |  | Indicates which Storage Lens group ARNs to exclude from the Storage Lens group aggregation. |

### StorageLensGroupOrOperator

- Kind: structure
- A container element for specifying `Or` rule conditions. The rule conditions determine the subset of objects to which the `Or` rule applies. Objects can match any of the listed filter conditions, which are joined by the `Or` logical operator. Only one of each filter condition is allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchAnyPrefix` | list<string> | no |  | Filters objects that match any of the specified prefixes. |
| `MatchAnySuffix` | list<string> | no |  | Filters objects that match any of the specified suffixes. |
| `MatchAnyTag` | list<[S3Tag](shapes-2.md#s3tag)> | no |  | Filters objects that match any of the specified S3 object tags. |
| `MatchObjectAge` | [MatchObjectAge](shapes-1.md#matchobjectage) | no |  | Filters objects that match the specified object age range. |
| `MatchObjectSize` | [MatchObjectSize](shapes-1.md#matchobjectsize) | no |  | Filters objects that match the specified object size range. |

### StorageLensTableDestination

- Kind: structure
- A container for configuring your S3 Storage Lens reports to export to read-only S3 table buckets. This parameter enables you to store your Storage Lens metrics in a structured, queryable table format in Apache Iceberg.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | yes | model default `false` | A container that indicates whether the export to read-only S3 table buckets is enabled for your S3 Storage Lens configuration. When set to true, Storage Lens reports are automatically exported to tables in addition to other configured destinations. |
| `Encryption` | [StorageLensDataExportEncryption](shapes-2.md#storagelensdataexportencryption) | no |  |  |

### StorageLensTag

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` |  |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` |  |

### Tag

- Kind: structure
- A key-value pair that you use to label your resources. You can add tags to new resources when you create them, or you can add tags to existing resources. Tags can help you organize, track costs for, and control access to resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key of the key-value pair of a tag added to your Amazon Web Services resource. A tag key can be up to 128 Unicode characters in length and is case-sensitive. System created tags that begin with `aws:` aren’t supported. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the key-value pair of a tag added to your Amazon Web Services resource. A tag value can be up to 256 Unicode characters in length and is case-sensitive. |

### Tagging

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSet` | list<[S3Tag](shapes-2.md#s3tag)> | yes |  | A collection for a set of tags. |

### TooManyRequestsException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### TooManyTagsException

- Kind: structure (error, client)
- Amazon S3 throws this exception if you have too many tags in your tag set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### Transition

- Kind: structure
- Specifies when an object transitions to a specified storage class. For more information about Amazon S3 Lifecycle configuration rules, see [Transitioning objects using Amazon S3 Lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/dev/lifecycle-transition-general-considerations.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | Indicates when objects are transitioned to the specified storage class. The date value must be in ISO 8601 format. The time is always midnight UTC. |
| `Days` | integer | no | model default `0` | Indicates the number of days after creation when objects are transitioned to the specified storage class. The value must be a positive integer. |
| `StorageClass` | [TransitionStorageClass](shapes-2.md#transitionstorageclass) | no |  | The storage class to which you want the object to transition. |

### TransitionStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `GLACIER` |  |
| `STANDARD_IA` |  |
| `ONEZONE_IA` |  |
| `INTELLIGENT_TIERING` |  |
| `DEEP_ARCHIVE` |  |

### VersioningConfiguration

- Kind: structure
- Describes the versioning state of an Amazon S3 on Outposts bucket. For more information, see [PutBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketVersioning.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MFADelete` | [MFADelete](shapes-1.md#mfadelete) | no |  | Specifies whether MFA delete is enabled or disabled in the bucket versioning configuration for the S3 on Outposts bucket. |
| `Status` | [BucketVersioningStatus](shapes-1.md#bucketversioningstatus) | no |  | Sets the versioning state of the S3 on Outposts bucket. |

### VpcConfiguration

- Kind: structure
- The virtual private cloud (VPC) configuration for an access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes | length 1..1024 | If this field is specified, this access point will only allow connections from the specified VPC ID. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `S3ObjectMetadata`: the model description of `ContentLength` says "This member has been deprecated."; the model description of `ContentMD5` says "This member has been deprecated."; the model description of `RequesterCharged` says "This member has been deprecated.".
- Source inconsistency: the model documentation of `S3BucketDestination.Arn` says `arn:aws:s3:us-east-1:example-account-id:bucket/your-destination-bucket-name`; the Service Authorization Reference (Amazon S3, resource type `bucket`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01) states "arn:${Partition}:s3:::${BucketName}"; S3 bucket ARNs have no Region or account ID; the Storage Lens helper files (https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html, retrieved 2026-12-02) also write the export destination as `arn:aws:s3:::` followed by the bucket name. Only the Storage Lens configuration ARN itself (`StorageLensConfiguration.StorageLensArn`) is Regional. The table keeps the model text.
- Source inconsistency: the model documentation of `S3CopyObjectOperation.TargetResource` says `arn:aws:s3express:region:account_id:/bucket/destination_bucket_base_name--usw2-az1--x-s3`; the Amazon S3 User Guide (Authorizing Regional endpoint API operations with IAM) (https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html, retrieved 2026-12-02) states "Amazon Resource Names (ARNs) for directory buckets contain the `s3express` namespace, the AWS Region, the AWS account ID, and the directory bucket name, which includes the AWS Zone ID."; the documented format has no `/` before `bucket`: the Service Authorization Reference (Amazon S3 Express, resource type `bucket`, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, retrieved 2026-12-01) gives `arn:${Partition}:s3express:${Region}:${Account}:bucket/${BucketName}`. The table keeps the model text.
- Corrected from the official docs: the model documentation of `S3CopyObjectOperation.NewObjectMetadata` says "If you specify an empty set, the new objects will have no tags. Otherwise, Amazon S3 assigns the supplied tags to the new objects."; that is a description of tags, while the member's type `S3ObjectMetadata` holds object metadata (`CacheControl`, `ContentType`, `UserMetadata` and so on) and tags are set by the sibling member `NewObjectTagging`. The API Reference page repeats the model text under `NewObjectMetadata`. The Amazon S3 API Reference (S3CopyObjectOperation, `NewObjectTagging`) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_S3CopyObjectOperation.html, retrieved 2026-12-02) states "Specifies a list of tags to add to the destination objects after they are copied. If `NewObjectTagging` is not specified, the tags of the source objects are copied to destination objects by default.". The table keeps the model text.
- Source inconsistency: the model documentation of `StorageLensAwsOrg.Arn` says `arn:aws:organizations:us-east-1:example-account-id:organization/o-ex2l495dck`; the AWS Organizations API Reference (Organization data type, `Arn`) (https://docs.aws.amazon.com/organizations/latest/APIReference/API_Organization.html, retrieved 2026-12-02) states "Pattern: `^arn:aws:organizations::\d{12}:organization\/o-[a-z0-9]{10,32}`"; organization ARNs have no Region, as the member's own pattern (`^arn:[a-z\-]+:organizations::\d{12}:organization\/o-[a-z0-9]{10,32}$`) and the Storage Lens helper files (https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html, retrieved 2026-12-02: `"Arn": "arn:aws:organizations::123456789012:organization/o-abcdefgh"`, placeholders shown as plain text) also show. The table keeps the model text.

## Related

- [README](README.md)
