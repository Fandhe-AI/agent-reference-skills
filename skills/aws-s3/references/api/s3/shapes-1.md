---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json
---

# Amazon Simple Storage Service data types (s3) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `s3`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json#L28985-L28991 (shape `ContinuationEvent`, lines 28985-28991 of the model file, verbatim):

```json
    "com.amazonaws.s3#ContinuationEvent": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p></p>"
      }
    },
```

## Options / Props

### AbacStatus

- Kind: structure
- The ABAC status of the general purpose bucket. When ABAC is enabled for the general purpose bucket, you can use tags to manage access to the general purpose buckets as well as for cost tracking purposes. When ABAC is disabled for the general purpose buckets, you can only use tags for cost tracking purposes. For more information, see [Using tags with S3 general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [BucketAbacStatus](shapes-1.md#bucketabacstatus) | no |  | The ABAC status of the general purpose bucket. |

### AbortIncompleteMultipartUpload

- Kind: structure
- Specifies the days since the initiation of an incomplete multipart upload that Amazon S3 will wait before permanently removing all parts of the upload. For more information, see [Aborting Incomplete Multipart Uploads Using a Bucket Lifecycle Configuration](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuoverview.html#mpu-abort-incomplete-mpu-lifecycle-config) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DaysAfterInitiation` | integer | no |  | Specifies the number of days after which Amazon S3 aborts an incomplete multipart upload. |

### AccelerateConfiguration

- Kind: structure
- Configures the transfer acceleration state for an Amazon S3 bucket. For more information, see [Amazon S3 Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/dev/transfer-acceleration.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [BucketAccelerateStatus](shapes-1.md#bucketacceleratestatus) | no |  | Specifies the transfer acceleration status of the bucket. |

### AccessControlPolicy

- Kind: structure
- Contains the elements that set the ACL permissions for an object per grantee.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Grants` | list<[Grant](shapes-1.md#grant)> | no |  | A list of grants. |
| `Owner` | [Owner](shapes-2.md#owner) | no |  | Container for the bucket owner's display name and ID. |

### AccessControlTranslation

- Kind: structure
- A container for information about access control for replicas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Owner` | [OwnerOverride](shapes-2.md#owneroverride) | yes |  | Specifies the replica ownership. For default and valid values, see [PUT bucket replication](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTreplication.html) in the Amazon S3 API Reference. |

### AccessDenied

- Kind: structure (error, client, HTTP 403)
- You might receive this error for several reasons. For details, see the description of this API operation.

(no members)

### AnalyticsAndOperator

- Kind: structure
- A conjunction (logical AND) of predicates, which is used in evaluating a metrics filter. The operator must have at least two predicates in any combination, and an object must match all of the predicates for the filter to apply.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | The prefix to use when evaluating an AND predicate: The prefix that an object must have to be included in the metrics results. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags to use when evaluating an AND predicate. |

### AnalyticsConfiguration

- Kind: structure
- Specifies the configuration and any analyses for the analytics filter of an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID that identifies the analytics configuration. |
| `Filter` | [AnalyticsFilter](shapes-1.md#analyticsfilter) | no |  | The filter used to describe a set of objects for analyses. A filter must have exactly one prefix, one tag, or one conjunction (AnalyticsAndOperator). If no filter is provided, all objects will be considered in any analysis. |
| `StorageClassAnalysis` | [StorageClassAnalysis](shapes-2.md#storageclassanalysis) | yes |  | Contains data related to access patterns to be collected and made available to analyze the tradeoffs between different storage classes. |

### AnalyticsExportDestination

- Kind: structure
- Where to publish the analytics results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketDestination` | [AnalyticsS3BucketDestination](shapes-1.md#analyticss3bucketdestination) | yes |  | A destination signifying output to an S3 bucket. |

### AnalyticsFilter

- Kind: union
- The filter used to describe a set of objects for analyses. A filter must have exactly one prefix, one tag, or one conjunction (AnalyticsAndOperator). If no filter is provided, all objects will be considered in any analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | The prefix to use when evaluating an analytics filter. |
| `Tag` | [Tag](shapes-2.md#tag) | no |  | The tag to use when evaluating an analytics filter. |
| `And` | [AnalyticsAndOperator](shapes-1.md#analyticsandoperator) | no |  | A conjunction (logical AND) of predicates, which is used in evaluating an analytics filter. The operator must have at least two predicates. |

### AnalyticsS3BucketDestination

- Kind: structure
- Contains information about where to publish the analytics results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [AnalyticsS3ExportFileFormat](shapes-1.md#analyticss3exportfileformat) | yes |  | Specifies the file format used when exporting data to Amazon S3. |
| `BucketAccountId` | string | no |  | The account ID that owns the destination S3 bucket. If no account ID is provided, the owner is not validated before exporting data.<br>Note:<br>Although this value is optional, we strongly recommend that you set it to help prevent problems if the destination bucket ownership changes. |
| `Bucket` | string | yes |  | The Amazon Resource Name (ARN) of the bucket to which data is exported. |
| `Prefix` | string | no |  | The prefix to use when exporting data. The prefix is prepended to all results. |

### AnalyticsS3ExportFileFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |

### AnnotationConfigurationState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AnnotationDirective

- Kind: enum

| Value | Description |
|---|---|
| `COPY` |  |
| `EXCLUDE` |  |

### AnnotationEntry

- Kind: structure
- Describes a single annotation attached to an object, including its name, last modified time, size, ETag, checksum algorithm, and replication status. Returned in the response from `ListObjectAnnotations`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnnotationName` | string | yes |  | The name of the annotation. |
| `LastModified` | timestamp | yes |  | The date and time the annotation was last modified. |
| `ETag` | string | no |  | The entity tag of the annotation. |
| `ChecksumAlgorithm` | list<[ChecksumAlgorithm](shapes-1.md#checksumalgorithm)> | no |  | The checksum algorithm used for the annotation. |
| `Size` | long | yes |  | The size of the annotation payload, in bytes. |
| `ReplicationStatus` | [ReplicationStatus](shapes-2.md#replicationstatus) | no |  | The replication status of the annotation. |

### AnnotationLimitExceeded

- Kind: structure (error, client, HTTP 400)
- The request would exceed the maximum number of annotations allowed per object.

(no members)

### AnnotationNameTooLong

- Kind: structure (error, client, HTTP 400)
- The annotation name exceeds 512 bytes.

(no members)

### AnnotationTableConfiguration

- Kind: structure
- Specifies the configuration for the annotation table associated with a bucket's Amazon S3 Metadata configuration. The annotation table is an Iceberg table that records annotation events for objects in the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationState` | [AnnotationConfigurationState](shapes-1.md#annotationconfigurationstate) | yes |  | The state of the annotation table. Valid values are `ENABLED` and `DISABLED`. |
| `EncryptionConfiguration` | [MetadataTableEncryptionConfiguration](shapes-2.md#metadatatableencryptionconfiguration) | no |  |  |
| `Role` | string | no |  | The ARN of the IAM role used to manage the annotation table. |

### AnnotationTableConfigurationResult

- Kind: structure
- Contains the current state of the annotation table associated with a bucket's Amazon S3 Metadata configuration, including its provisioning status and identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationState` | [AnnotationConfigurationState](shapes-1.md#annotationconfigurationstate) | yes |  | The current configuration state of the annotation table. |
| `TableStatus` | string | no |  | The provisioning status of the annotation table. Possible values: `CREATING`, `BACKFILLING`, `ACTIVE`, `FAILED`. |
| `Error` | [ErrorDetails](shapes-1.md#errordetails) | no |  |  |
| `TableName` | string | no |  | The name of the annotation table. |
| `TableArn` | string | no |  | The ARN of the annotation table. |
| `Role` | string | no |  | The ARN of the IAM role associated with the annotation table. |

### AnnotationTableConfigurationUpdates

- Kind: structure
- Specifies updates to apply to the annotation table configuration. Used as the request body for `UpdateBucketMetadataAnnotationTableConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationState` | [AnnotationConfigurationState](shapes-1.md#annotationconfigurationstate) | yes |  | The new configuration state to apply. |
| `EncryptionConfiguration` | [MetadataTableEncryptionConfiguration](shapes-2.md#metadatatableencryptionconfiguration) | no |  |  |
| `Role` | string | no |  | The new IAM role ARN to apply. |

### ArchiveStatus

- Kind: enum

| Value | Description |
|---|---|
| `ARCHIVE_ACCESS` |  |
| `DEEP_ARCHIVE_ACCESS` |  |

### BlockedEncryptionTypes

- Kind: structure
- A bucket-level setting for Amazon S3 general purpose buckets used to prevent the upload of new objects encrypted with the specified server-side encryption type. For example, blocking an encryption type will block `PutObject`, `CopyObject`, `PostObject`, multipart upload, and replication requests to the bucket for objects with the specified encryption type. However, you can continue to read and list any pre-existing objects already encrypted with the specified encryption type. For more information, see [Blocking or unblocking SSE-C for a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/blocking-unblocking-s3-c-encryption-gpb.html).<br>This data type is used with the following actions:<br>- [PutBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketEncryption.html)<br>- [GetBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketEncryption.html)<br>- [DeleteBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketEncryption.html)<br>Permissions<br>You must have the `s3:PutEncryptionConfiguration` permission to block or unblock an encryption type for a bucket.<br>You must have the `s3:GetEncryptionConfiguration` permission to view a bucket's encryption type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | list<[EncryptionType](shapes-1.md#encryptiontype)> | no |  | The object encryption type that you want to block or unblock for an Amazon S3 general purpose bucket.<br>Note:<br>Currently, this parameter only supports blocking or unblocking server side encryption with customer-provided keys (SSE-C). For more information about SSE-C, see [Using server-side encryption with customer-provided keys (SSE-C)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html). |

### Bucket

- Kind: structure
- In terms of implementation, a Bucket is a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the bucket. |
| `CreationDate` | timestamp | no |  | Date the bucket was created. This date can change when making changes to your bucket, such as editing its bucket policy. |
| `BucketRegion` | string | no |  | `BucketRegion` indicates the Amazon Web Services region where the bucket is located. If the request contains at least one valid parameter, it is included in the response. |
| `BucketArn` | string | no | length 1..128; pattern `^arn:[^:]+:(s3\|s3express):` | The Amazon Resource Name (ARN) of the S3 bucket. ARNs uniquely identify Amazon Web Services resources across all of Amazon Web Services.<br>Note:<br>This parameter is only supported for S3 directory buckets. For more information, see [Using tags with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html). |

### BucketAbacStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### BucketAccelerateStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Suspended` |  |

### BucketAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The requested bucket name is not available. The bucket namespace is shared by all users of the system. Select a different name and try again.

(no members)

### BucketAlreadyOwnedByYou

- Kind: structure (error, client, HTTP 409)
- The bucket you tried to create already exists, and you own it. Amazon S3 returns this error in all Amazon Web Services Regions except in the North Virginia Region. For legacy compatibility, if you re-create an existing bucket that you already own in the North Virginia Region, Amazon S3 returns 200 OK and resets the bucket access control lists (ACLs).

(no members)

### BucketCannedACL

- Kind: enum

| Value | Description |
|---|---|
| `private` |  |
| `public-read` |  |
| `public-read-write` |  |
| `authenticated-read` |  |

### BucketDefaultStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `INTELLIGENT_TIERING` |  |

### BucketInfo

- Kind: structure
- Specifies the information about the bucket that will be created. For more information about directory buckets, see [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is only supported by directory buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataRedundancy` | [DataRedundancy](shapes-1.md#dataredundancy) | no |  | The number of Zone (Availability Zone or Local Zone) that's used for redundancy for the bucket. |
| `Type` | [BucketType](shapes-1.md#buckettype) | no |  | The type of bucket. |

### BucketLifecycleConfiguration

- Kind: structure
- Specifies the lifecycle configuration for objects in an Amazon S3 bucket. For more information, see [Object Lifecycle Management](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lifecycle-mgmt.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[LifecycleRule](shapes-1.md#lifecyclerule)> | yes |  | A lifecycle rule for individual objects in an Amazon S3 bucket. |

### BucketLocationConstraint

- Kind: enum

| Value | Description |
|---|---|
| `af-south-1` |  |
| `ap-east-1` |  |
| `ap-east-2` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-northeast-3` |  |
| `ap-south-1` |  |
| `ap-south-2` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-southeast-3` |  |
| `ap-southeast-4` |  |
| `ap-southeast-5` |  |
| `ap-southeast-6` |  |
| `ap-southeast-7` |  |
| `ca-central-1` |  |
| `ca-west-1` |  |
| `cn-north-1` |  |
| `cn-northwest-1` |  |
| `EU` |  |
| `eu-central-1` |  |
| `eu-central-2` |  |
| `eu-north-1` |  |
| `eu-south-1` |  |
| `eu-south-2` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `il-central-1` |  |
| `me-central-1` |  |
| `me-south-1` |  |
| `mx-central-1` |  |
| `sa-east-1` |  |
| `us-east-2` |  |
| `us-gov-east-1` |  |
| `us-gov-west-1` |  |
| `us-west-1` |  |
| `us-west-2` |  |

### BucketLoggingStatus

- Kind: structure
- Container for logging status information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoggingEnabled` | [LoggingEnabled](shapes-2.md#loggingenabled) | no |  |  |

### BucketLogsPermission

- Kind: enum

| Value | Description |
|---|---|
| `FULL_CONTROL` |  |
| `READ` |  |
| `WRITE` |  |

### BucketNamespace

- Kind: enum

| Value | Description |
|---|---|
| `account-regional` |  |
| `global` |  |

### BucketType

- Kind: enum

| Value | Description |
|---|---|
| `Directory` |  |

### BucketVersioningStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Suspended` |  |

### CORSConfiguration

- Kind: structure
- Describes the cross-origin access configuration for objects in an Amazon S3 bucket. For more information, see [Enabling Cross-Origin Resource Sharing](https://docs.aws.amazon.com/AmazonS3/latest/dev/cors.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CORSRules` | list<[CORSRule](shapes-1.md#corsrule)> | yes |  | A set of origins and methods (cross-origin access that you want to allow). You can add up to 100 rules to the configuration. |

### CORSRule

- Kind: structure
- Specifies a cross-origin access rule for an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ID` | string | no |  | Unique identifier for the rule. The value cannot be longer than 255 characters. |
| `AllowedHeaders` | list<string> | no |  | Headers that are specified in the `Access-Control-Request-Headers` header. These headers are allowed in a preflight OPTIONS request. In response to any preflight OPTIONS request, Amazon S3 returns any requested headers that are allowed. |
| `AllowedMethods` | list<string> | yes |  | An HTTP method that you allow the origin to execute. Valid values are `GET`, `PUT`, `HEAD`, `POST`, and `DELETE`. |
| `AllowedOrigins` | list<string> | yes |  | One or more origins you want customers to be able to access the bucket from. |
| `ExposeHeaders` | list<string> | no |  | One or more headers in the response that you want customers to be able to access from their applications (for example, from a JavaScript `XMLHttpRequest` object). |
| `MaxAgeSeconds` | integer | no |  | The time in seconds that your browser is to cache the preflight response for the specified resource. |

### CSVInput

- Kind: structure
- Describes how an uncompressed comma-separated values (CSV)-formatted input object is formatted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileHeaderInfo` | [FileHeaderInfo](shapes-1.md#fileheaderinfo) | no |  | Describes the first line of input. Valid values are:<br>- `NONE`: First line is not a header.<br>- `IGNORE`: First line is a header, but you can't use the header values to indicate the column in an expression. You can use column position (such as \_1, \_2, …) to indicate the column (`SELECT s._1 FROM OBJECT s`).<br>- `Use`: First line is a header, and you can use the header value to identify a column in an expression (`SELECT "name" FROM OBJECT`). |
| `Comments` | string | no |  | A single character used to indicate that a row should be ignored when the character is present at the start of that row. You can specify any character to indicate a comment line. The default character is `#`.<br>Default: `#` |
| `QuoteEscapeCharacter` | string | no |  | A single character used for escaping the quotation mark character inside an already escaped value. For example, the value `""" a , b """` is parsed as `" a , b "`. |
| `RecordDelimiter` | string | no |  | A single character used to separate individual records in the input. Instead of the default value, you can specify an arbitrary delimiter. |
| `FieldDelimiter` | string | no |  | A single character used to separate individual fields in a record. You can specify an arbitrary delimiter. |
| `QuoteCharacter` | string | no |  | A single character used for escaping when the field delimiter is part of the value. For example, if the value is `a, b`, Amazon S3 wraps this field value in quotation marks, as follows: `" a , b "`.<br>Type: String<br>Default: `"`<br>Ancestors: `CSV` |
| `AllowQuotedRecordDelimiter` | boolean | no |  | Specifies that CSV field values may contain quoted record delimiters and such records should be allowed. Default value is FALSE. Setting this value to TRUE may lower performance. |

### CSVOutput

- Kind: structure
- Describes how uncompressed comma-separated values (CSV)-formatted results are formatted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuoteFields` | [QuoteFields](shapes-2.md#quotefields) | no |  | Indicates whether to use quotation marks around output fields.<br>- `ALWAYS`: Always use quotation marks for output fields.<br>- `ASNEEDED`: Use quotation marks for output fields when needed. |
| `QuoteEscapeCharacter` | string | no |  | The single character used for escaping the quote character inside an already escaped value. |
| `RecordDelimiter` | string | no |  | A single character used to separate individual records in the output. Instead of the default value, you can specify an arbitrary delimiter. |
| `FieldDelimiter` | string | no |  | The value used to separate individual fields in a record. You can specify an arbitrary delimiter. |
| `QuoteCharacter` | string | no |  | A single character used for escaping when the field delimiter is part of the value. For example, if the value is `a, b`, Amazon S3 wraps this field value in quotation marks, as follows: `" a , b "`. |

### Checksum

- Kind: structure
- Contains all the possible checksum or digest values for an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChecksumCRC32` | string | no |  | The Base64 encoded, 32-bit `CRC32 checksum` of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | no |  | The Base64 encoded, 32-bit `CRC32C` checksum of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | no |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the object. This checksum is present if the object was uploaded with the `CRC64NVME` checksum algorithm, or if the object was uploaded without a checksum (and Amazon S3 added the default checksum, `CRC64NVME`, to the uploaded object). For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA1` | string | no |  | The Base64 encoded, 160-bit `SHA1` digest of the object. This checksum is only present if the checksum was uploaded with the object. When you use the API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | no |  | The Base64 encoded, 256-bit `SHA256` digest of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | no |  | The Base64 encoded, 512-bit `SHA512` digest of the object. This checksum is present if the object was uploaded with the `SHA512` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumMD5` | string | no |  | The Base64 encoded, 128-bit `MD5` digest of the object. This checksum is present if the object was uploaded with the `MD5` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH64` | string | no |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the object. This checksum is present if the object was uploaded with the `XXHASH64` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH3` | string | no |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the object. This checksum is present if the object was uploaded with the `XXHASH3` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH128` | string | no |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the object. This checksum is present if the object was uploaded with the `XXHASH128` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | no |  | The checksum type that is used to calculate the object’s checksum value. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |

### ChecksumAlgorithm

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

### ChecksumMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |

### ChecksumType

- Kind: enum

| Value | Description |
|---|---|
| `COMPOSITE` |  |
| `FULL_OBJECT` |  |

### CommonPrefix

- Kind: structure
- Container for all (if there are any) keys between Prefix and the next occurrence of the string specified by a delimiter. CommonPrefixes lists keys that act like subdirectories in the directory specified by Prefix. For example, if the prefix is notes/ and the delimiter is a slash (/) as in notes/summer/july, the common prefix is notes/summer/.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | Container for the specified common prefix. |

### CompletedMultipartUpload

- Kind: structure
- The container for the completed multipart upload details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Parts` | list<[CompletedPart](shapes-1.md#completedpart)> | no |  | Array of CompletedPart data types.<br>If you do not supply a valid `Part` with your request, the service sends back an HTTP 400 response. |

### CompletedPart

- Kind: structure
- Details of the parts that were uploaded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ETag` | string | no |  | Entity tag returned when the part was uploaded. |
| `ChecksumCRC32` | string | no |  | The Base64 encoded, 32-bit `CRC32` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC32` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | no |  | The Base64 encoded, 32-bit `CRC32C` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC32C` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | no |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC64NVME` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA1` | string | no |  | The Base64 encoded, 160-bit `SHA1` checksum of the part. This checksum is present if the multipart upload request was created with the `SHA1` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | no |  | The Base64 encoded, 256-bit `SHA256` checksum of the part. This checksum is present if the multipart upload request was created with the `SHA256` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | no |  | The Base64 encoded, 512-bit `SHA512` digest of the part. This checksum is present if the multipart upload request was created with the `SHA512` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumMD5` | string | no |  | The Base64 encoded, 128-bit `MD5` digest of the part. This checksum is present if the multipart upload request was created with the `MD5` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH64` | string | no |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH64` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH3` | string | no |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH3` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH128` | string | no |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH128` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `PartNumber` | integer | no |  | Part number that identifies the part. This is a positive integer between 1 and 10,000.<br>Note:<br>- General purpose buckets - In `CompleteMultipartUpload`, when a additional checksum (including `x-amz-checksum-crc32`, `x-amz-checksum-crc32c`, `x-amz-checksum-sha1`, or `x-amz-checksum-sha256`) is applied to each part, the `PartNumber` must start at 1 and the part numbers must be consecutive. Otherwise, Amazon S3 generates an HTTP `400 Bad Request` status code and an `InvalidPartOrder` error code.<br>- Directory buckets - In `CompleteMultipartUpload`, the `PartNumber` must start at 1 and the part numbers must be consecutive. |

### CompressionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `GZIP` |  |
| `BZIP2` |  |

### Condition

- Kind: structure
- A container for describing a condition that must be met for the specified redirect to apply. For example, 1. If request is for pages in the `/docs` folder, redirect to the `/documents` folder. 2. If request results in HTTP error 4xx, redirect request to another host where you might process the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpErrorCodeReturnedEquals` | string | no |  | The HTTP error code when the redirect is applied. In the event of an error, if the error code equals this value, then the specified redirect is applied. Required when parent element `Condition` is specified and sibling `KeyPrefixEquals` is not specified. If both are specified, then both must be true for the redirect to be applied. |
| `KeyPrefixEquals` | string | no |  | The object key name prefix when the redirect is applied. For example, to redirect requests for `ExamplePage.html`, the key prefix will be `ExamplePage.html`. To redirect request for all pages with the prefix `docs/`, the key prefix will be `/docs`, which identifies all objects in the `docs/` folder. Required when the parent element `Condition` is specified and sibling `HttpErrorCodeReturnedEquals` is not specified. If both conditions are specified, both must be true for the redirect to be applied.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |

### ContinuationEvent

- Kind: structure
- 

(no members)

### CopyObjectResult

- Kind: structure
- Container for all response elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ETag` | string | no |  | Returns the ETag of the new object. The ETag reflects only changes to the contents of an object, not its metadata. |
| `LastModified` | timestamp | no |  | Creation date of the object. |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | no |  | The checksum type that is used to calculate the object’s checksum value. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32` | string | no |  | The Base64 encoded, 32-bit `CRC32` checksum of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | no |  | The Base64 encoded, 32-bit `CRC32C` checksum of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | no |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the object. This checksum is present if the object being copied was uploaded with the `CRC64NVME` checksum algorithm, or if the object was uploaded without a checksum (and Amazon S3 added the default checksum, `CRC64NVME`, to the uploaded object). For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA1` | string | no |  | The Base64 encoded, 160-bit `SHA1` digest of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | no |  | The Base64 encoded, 256-bit `SHA256` digest of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | no |  | The Base64 encoded, 512-bit `SHA512` digest of the object. This checksum is only present if the object was uploaded with the `SHA512` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumMD5` | string | no |  | The Base64 encoded, 128-bit `MD5` digest of the object. This checksum is only present if the object was uploaded with the `MD5` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH64` | string | no |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the object. This checksum is only present if the object was uploaded with the `XXHASH64` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH3` | string | no |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the object. This checksum is only present if the object was uploaded with the `XXHASH3` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH128` | string | no |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the object. This checksum is only present if the object was uploaded with the `XXHASH128` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |

### CopyPartResult

- Kind: structure
- Container for all response elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ETag` | string | no |  | Entity tag of the object. |
| `LastModified` | timestamp | no |  | Date and time at which the object was uploaded. |
| `ChecksumCRC32` | string | no |  | The Base64 encoded, 32-bit `CRC32` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC32` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | no |  | The Base64 encoded, 32-bit `CRC32C` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC32C` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | no |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the part. This checksum is present if the multipart upload request was created with the `CRC64NVME` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA1` | string | no |  | The Base64 encoded, 160-bit `SHA1` digest of the part. This checksum is present if the multipart upload request was created with the `SHA1` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | no |  | The Base64 encoded, 256-bit `SHA256` digest of the part. This checksum is present if the multipart upload request was created with the `SHA256` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | no |  | The Base64 encoded, 512-bit `SHA512` digest of the part. This checksum is present if the multipart upload request was created with the `SHA512` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumMD5` | string | no |  | The Base64 encoded, 128-bit `MD5` digest of the part. This checksum is present if the multipart upload request was created with the `MD5` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH64` | string | no |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH64` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH3` | string | no |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH3` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumXXHASH128` | string | no |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the part. This checksum is present if the multipart upload request was created with the `XXHASH128` checksum algorithm. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |

### CreateBucketConfiguration

- Kind: structure
- The configuration information for the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationConstraint` | [BucketLocationConstraint](shapes-1.md#bucketlocationconstraint) | no |  | Specifies the Region where the bucket will be created. You might choose a Region to optimize latency, minimize costs, or address regulatory requirements. For example, if you reside in Europe, you will probably find it advantageous to create buckets in the Europe (Ireland) Region.<br>If you don't specify a Region, the bucket is created in the US East (N. Virginia) Region (us-east-1) by default. Configurations using the value `EU` will create a bucket in `eu-west-1`.<br>For a list of the valid values for all of the Amazon Web Services Regions, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region).<br>Note:<br>This functionality is not supported for directory buckets. |
| `Location` | [LocationInfo](shapes-1.md#locationinfo) | no |  | Specifies the location where the bucket will be created.<br>Directory buckets - The location type is Availability Zone or Local Zone. To use the Local Zone location type, your account must be enabled for Local Zones. Otherwise, you get an HTTP `403 Forbidden` error with the error code `AccessDenied`. To learn more, see [Enable accounts for Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/opt-in-directory-bucket-lz.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is only supported by directory buckets. |
| `Bucket` | [BucketInfo](shapes-1.md#bucketinfo) | no |  | Specifies the information about the bucket that will be created.<br>Note:<br>This functionality is only supported by directory buckets. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | An array of tags that you can apply to the bucket that you're creating. Tags are key-value pairs of metadata used to categorize and organize your buckets, track costs, and control access.<br>You must have the `s3:TagResource` permission to create a general purpose bucket with tags or the `s3express:TagResource` permission to create a directory bucket with tags.<br>When creating buckets with tags, note that tag-based conditions using `aws:ResourceTag` and `s3:BucketTag` condition keys are applicable only after ABAC is enabled on the bucket. To learn more, see [Enabling ABAC in general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging-enable-abac.html). |

### DataRedundancy

- Kind: enum

| Value | Description |
|---|---|
| `SingleAvailabilityZone` |  |
| `SingleLocalZone` |  |

### DefaultRetention

- Kind: structure
- The container element for optionally specifying the default Object Lock retention settings for new objects placed in the specified bucket.<br>Note:<br>- The `DefaultRetention` settings require both a mode and a period.<br>- The `DefaultRetention` period can be either `Days` or `Years` but you must select one. You cannot specify `Days` and `Years` at the same time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ObjectLockRetentionMode](shapes-2.md#objectlockretentionmode) | no |  | The default Object Lock retention mode you want to apply to new objects placed in the specified bucket. Must be used with either `Days` or `Years`. |
| `Days` | integer | no |  | The number of days that you want to specify for the default retention period. Must be used with `Mode`. |
| `Years` | integer | no |  | The number of years that you want to specify for the default retention period. Must be used with `Mode`. |
| `DefaultEventHold` | [EventHoldDuration](shapes-1.md#eventholdduration) | no |  | The default event hold duration to be applied to new objects placed in the specified bucket. When configured, new objects will automatically have an event hold enabled with this duration. |

### DefaultStorageClassConfiguration

- Kind: structure
- The configuration that specifies the default storage class of the general purpose bucket. Amazon S3 applies the default storage class to new objects that you write to the bucket without the `x-amz-storage-class` request header. For more information, see [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultStorageClass` | [BucketDefaultStorageClass](shapes-1.md#bucketdefaultstorageclass) | yes |  | The default storage class of the general purpose bucket. Valid values are `STANDARD` and `INTELLIGENT_TIERING`. |

### Delete

- Kind: structure
- Container for the objects to delete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Objects` | list<[ObjectIdentifier](shapes-2.md#objectidentifier)> | yes |  | The object to delete.<br>Note:<br>Directory buckets - For directory buckets, an object that's composed entirely of whitespace characters is not supported by the `DeleteObjects` API operation. The request will receive a `400 Bad Request` error and none of the objects in the request will be deleted. |
| `Quiet` | boolean | no |  | Element to enable quiet mode for the request. When you add this element, you must set its value to `true`. |

### DeleteMarkerEntry

- Kind: structure
- Information about the delete marker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Owner` | [Owner](shapes-2.md#owner) | no |  | The account that created the delete marker. |
| `Key` | string | no | length 1.. | The object key. |
| `VersionId` | string | no |  | Version ID of an object. |
| `IsLatest` | boolean | no |  | Specifies whether the object is (true) or is not (false) the latest version of an object. |
| `LastModified` | timestamp | no |  | Date and time when the object was last modified. |

### DeleteMarkerReplication

- Kind: structure
- Specifies whether Amazon S3 replicates delete markers. If you specify a `Filter` in your replication configuration, you must also include a `DeleteMarkerReplication` element. If your `Filter` includes a `Tag` element, including within a `Not` or `Or` element, the `DeleteMarkerReplication` `Status` must be set to Disabled, because Amazon S3 does not support replicating delete markers for tag-based rules. For an example configuration, see [Basic Rule Configuration](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication-add-config.html#replication-config-min-rule-config).<br>For more information about delete marker replication, see [Basic Rule Configuration](https://docs.aws.amazon.com/AmazonS3/latest/dev/delete-marker-replication.html).<br>Note:<br>If you are using an earlier version of the replication configuration, Amazon S3 handles replication of delete markers differently. For more information, see [Backward Compatibility](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication-add-config.html#replication-backward-compat-considerations).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DeleteMarkerReplicationStatus](shapes-1.md#deletemarkerreplicationstatus) | no |  | Indicates whether to replicate delete markers.<br>Note:<br>Indicates whether to replicate delete markers. |

### DeleteMarkerReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### DeletedObject

- Kind: structure
- Information about the deleted object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1.. | The name of the deleted object. |
| `VersionId` | string | no |  | The version ID of the deleted object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `DeleteMarker` | boolean | no |  | Indicates whether the specified object version that was permanently deleted was (true) or was not (false) a delete marker before deletion. In a simple DELETE, this header indicates whether (true) or not (false) the current version of the object is a delete marker. To learn more about delete markers, see [Working with delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeleteMarker.html).<br>Note:<br>This functionality is not supported for directory buckets. |
| `DeleteMarkerVersionId` | string | no |  | The version ID of the delete marker created as a result of the DELETE operation. If you delete a specific object version, the value returned by this header is the version ID of the object version deleted.<br>Note:<br>This functionality is not supported for directory buckets. |

### Destination

- Kind: structure
- Specifies information about where to publish analysis or configuration results for an Amazon S3 bucket and S3 Replication Time Control (S3 RTC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The Amazon Resource Name (ARN) of the bucket where you want Amazon S3 to store the results. |
| `Account` | string | no |  | Destination bucket owner account ID. In a cross-account scenario, if you direct Amazon S3 to change replica ownership to the Amazon Web Services account that owns the destination bucket by specifying the `AccessControlTranslation` property, this is the account ID of the destination bucket owner. For more information, see [Replication Additional Configuration: Changing the Replica Owner](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication-change-owner.html) in the Amazon S3 User Guide. |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | no |  | The storage class to use when replicating objects, such as S3 Standard or reduced redundancy. By default, Amazon S3 uses the storage class of the source object to create the object replica.<br>For valid values, see the `StorageClass` element of the [PUT Bucket replication](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTreplication.html) action in the Amazon S3 API Reference.<br>`FSX_OPENZFS` is not an accepted value when replicating objects. |
| `AccessControlTranslation` | [AccessControlTranslation](shapes-1.md#accesscontroltranslation) | no |  | Specify this only in a cross-account scenario (where source and destination bucket owners are not the same), and you want to change replica ownership to the Amazon Web Services account that owns the destination bucket. If this is not specified in the replication configuration, the replicas are owned by same Amazon Web Services account that owns the source object. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A container that provides information about encryption. If `SourceSelectionCriteria` is specified, you must specify this element. |
| `ReplicationTime` | [ReplicationTime](shapes-2.md#replicationtime) | no |  | A container specifying S3 Replication Time Control (S3 RTC), including whether S3 RTC is enabled and the time when all objects and operations on objects must be replicated. Must be specified together with a `Metrics` block. |
| `Metrics` | [Metrics](shapes-2.md#metrics) | no |  | A container specifying replication metrics-related settings enabling replication metrics and events. |

### DestinationResult

- Kind: structure
- The destination information for the S3 Metadata configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableBucketType` | [S3TablesBucketType](shapes-2.md#s3tablesbuckettype) | no |  | The type of the table bucket where the metadata configuration is stored. The `aws` value indicates an Amazon Web Services managed table bucket, and the `customer` value indicates a customer-managed table bucket. V2 metadata configurations are stored in Amazon Web Services managed table buckets, and V1 metadata configurations are stored in customer-managed table buckets. |
| `TableBucketArn` | string | no |  | The Amazon Resource Name (ARN) of the table bucket where the metadata configuration is stored. |
| `TableNamespace` | string | no |  | The namespace in the table bucket where the metadata tables for a metadata configuration are stored. |

### EncodingType

- Kind: enum
- Encoding type used by Amazon S3 to encode the [object keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html) in the response. Responses are encoded only in UTF-8. An object key can contain any Unicode character. However, the XML 1.0 parser can't parse certain characters, such as characters with an ASCII value from 0 to 10. For characters that aren't supported in XML 1.0, you can add this parameter to request that Amazon S3 encode the keys in the response. For more information about characters to avoid in object key names, see [Object key naming guidelines](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-guidelines).<br>Note:<br>When using the URL encoding type, non-ASCII characters that are used in an object's key name will be percent-encoded according to UTF-8 code values. For example, the object `test_file(3).png` will appear as `test_file%283%29.png`.

| Value | Description |
|---|---|
| `url` |  |

### Encryption

- Kind: structure
- Contains the type of server-side encryption used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | [ServerSideEncryption](shapes-2.md#serversideencryption) | yes |  | The server-side encryption algorithm used when storing job results in Amazon S3 (for example, AES256, `aws:kms`). |
| `KMSKeyId` | string | no | sensitive | If the encryption type is `aws:kms`, this optional value specifies the ID of the symmetric encryption customer managed key to use for encryption of job results. Amazon S3 only supports symmetric encryption KMS keys. For more information, see [Asymmetric keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Amazon Web Services Key Management Service Developer Guide. |
| `KMSContext` | string | no |  | If the encryption type is `aws:kms`, this optional value can be used to specify the encryption context for the restore results. |

### EncryptionConfiguration

- Kind: structure
- Specifies encryption-related information for an Amazon S3 bucket that is a destination for replicated objects.<br>Note:<br>If you're specifying a customer managed KMS key, we recommend using a fully qualified KMS key ARN. If you use a KMS key alias instead, then KMS resolves the key within the requester’s account. This behavior can result in data that's encrypted with a KMS key that belongs to the requester, and not the bucket owner.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicaKmsKeyID` | string | no |  | Specifies the ID (Key ARN or Alias ARN) of the customer managed Amazon Web Services KMS key stored in Amazon Web Services Key Management Service (KMS) for the destination bucket. Amazon S3 uses this key to encrypt replica objects. Amazon S3 only supports symmetric encryption KMS keys. For more information, see [Asymmetric keys in Amazon Web Services KMS](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Amazon Web Services Key Management Service Developer Guide. |
| `UseSourceMultiRegionKey` | [UseSourceMultiRegionKey](shapes-2.md#usesourcemultiregionkey) | no |  | Specifies whether Amazon S3 uses the related multi-Region KMS key in the destination Amazon Web Services Region to encrypt the replica. |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `SSE-C` |  |

### EncryptionTypeMismatch

- Kind: structure (error, client, HTTP 400)
- The existing object was created with a different encryption type. Subsequent write requests must include the appropriate encryption parameters in the request or while creating the session.

(no members)

### EndEvent

- Kind: structure
- A message that indicates the request is complete and no more messages will be sent. You should not assume that the request is complete until the client receives an `EndEvent`.

(no members)

### Error

- Kind: structure
- Note:<br>For information about using the Amazon S3 API—including error handling—see the [Amazon S3 Developer Guide](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/Welcome.html).<br>Container for all error elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1.. | The error key. |
| `VersionId` | string | no |  | The version ID of the error.<br>Note:<br>This functionality is not supported for directory buckets. |
| `Code` | string | no |  | The error code is a string that uniquely identifies an error condition. It is meant to be read and understood by programs that detect and handle errors by type. The following is a list of Amazon S3 error codes. For more information, see [Error responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html).<br>- Code: AccessDenied<br>- Description: Access Denied<br>- HTTP Status Code: 403 Forbidden<br>- Code: AccountProblem<br>- Description: There is a problem with your Amazon Web Services account that prevents the action from completing successfully. Contact Amazon Web Services Support for further assistance.<br>- HTTP Status Code: 403 Forbidden<br>- Code: AllAccessDisabled<br>- Description: All access to this Amazon S3 resource has been disabled. Contact Amazon Web Services Support for further assistance.<br>- HTTP Status Code: 403 Forbidden<br>- Code: AmbiguousGrantByEmailAddress<br>- Description: The email address you provided is associated with more than one account.<br>- HTTP Status Code: 400 Bad Request<br>- Code: AuthorizationHeaderMalformed<br>- Description: The authorization header you provided is invalid.<br>- HTTP Status Code: 400 Bad Request<br>- HTTP Status Code: N/A<br>- Code: BadDigest<br>- Description: The Content-MD5 you specified did not match what we received.<br>- HTTP Status Code: 400 Bad Request<br>- Code: BucketAlreadyExists<br>- Description: The requested bucket name is not available. The bucket namespace is shared by all users of the system. Please select a different name and try again.<br>- HTTP Status Code: 409 Conflict<br>- Code: BucketAlreadyOwnedByYou<br>- Description: The bucket you tried to create already exists, and you own it. Amazon S3 returns this error in all Amazon Web Services Regions except in the North Virginia Region. For legacy compatibility, if you re-create an existing bucket that you already own in the North Virginia Region, Amazon S3 returns 200 OK and resets the bucket access control lists (ACLs).<br>- Code: 409 Conflict (in all Regions except the North Virginia Region)<br>- Code: BucketNotEmpty<br>- Description: The bucket you tried to delete is not empty.<br>- HTTP Status Code: 409 Conflict<br>- Code: CredentialsNotSupported<br>- Description: This request does not support credentials.<br>- HTTP Status Code: 400 Bad Request<br>- Code: CrossLocationLoggingProhibited<br>- Description: Cross-location logging not allowed. Buckets in one geographic location cannot log information to a bucket in another location.<br>- HTTP Status Code: 403 Forbidden<br>- Code: EntityTooSmall<br>- Description: Your proposed upload is smaller than the minimum allowed object size.<br>- HTTP Status Code: 400 Bad Request<br>- Code: EntityTooLarge<br>- Description: Your proposed upload exceeds the maximum allowed object size.<br>- HTTP Status Code: 400 Bad Request<br>- Code: ExpiredToken<br>- Description: The provided token has expired.<br>- HTTP Status Code: 400 Bad Request<br>- Code: IllegalVersioningConfigurationException<br>- Description: Indicates that the versioning configuration specified in the request is invalid.<br>- HTTP Status Code: 400 Bad Request<br>- Code: IncompleteBody<br>- Description: You did not provide the number of bytes specified by the Content-Length HTTP header<br>- HTTP Status Code: 400 Bad Request<br>- Code: IncorrectNumberOfFilesInPostRequest<br>- Description: POST requires exactly one file upload per request.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InlineDataTooLarge<br>- Description: Inline data exceeds the maximum allowed size.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InternalError<br>- Description: We encountered an internal error. Please try again.<br>- HTTP Status Code: 500 Internal Server Error<br>- Code: InvalidAccessKeyId<br>- Description: The Amazon Web Services access key ID you provided does not exist in our records.<br>- HTTP Status Code: 403 Forbidden<br>- Code: InvalidAddressingHeader<br>- Description: You must specify the Anonymous role.<br>- HTTP Status Code: N/A<br>- Code: InvalidArgument<br>- Description: Invalid Argument<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidBucketName<br>- Description: The specified bucket is not valid.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidBucketState<br>- Description: The request is not valid with the current state of the bucket.<br>- HTTP Status Code: 409 Conflict<br>- Code: InvalidDigest<br>- Description: The Content-MD5 you specified is not valid.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidEncryptionAlgorithmError<br>- Description: The encryption request you specified is not valid. The valid value is AES256.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidLocationConstraint<br>- Description: The specified location constraint is not valid. For more information about Regions, see [How to Select a Region for Your Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingBucket.html#access-bucket-intro).<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidObjectState<br>- Description: The action is not valid for the current state of the object.<br>- HTTP Status Code: 403 Forbidden<br>- Code: InvalidPart<br>- Description: One or more of the specified parts could not be found. The part might not have been uploaded, or the specified entity tag might not have matched the part's entity tag.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidPartOrder<br>- Description: The list of parts was not in ascending order. Parts list must be specified in order by part number.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidPayer<br>- Description: All access to this object has been disabled. Please contact Amazon Web Services Support for further assistance.<br>- HTTP Status Code: 403 Forbidden<br>- Code: InvalidPolicyDocument<br>- Description: The content of the form does not meet the conditions specified in the policy document.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidRange<br>- Description: The requested range cannot be satisfied.<br>- HTTP Status Code: 416 Requested Range Not Satisfiable<br>- Code: InvalidRequest<br>- Description: Please use `AWS4-HMAC-SHA256`.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidRequest<br>- Description: Amazon S3 Transfer Acceleration is not supported for buckets with non-DNS compliant names.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidRequest<br>- Description: Amazon S3 Transfer Acceleration is not supported for buckets with periods (.) in their names.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidRequest<br>- Description: Amazon S3 Transfer Accelerate endpoint only supports virtual style requests.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidRequest<br>- Description: Amazon S3 Transfer Accelerate is not configured on this bucket.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidRequest<br>- Description: Amazon S3 Transfer Accelerate is disabled on this bucket.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidRequest<br>- Description: Amazon S3 Transfer Acceleration is not supported on this bucket. Contact Amazon Web Services Support for more information.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidRequest<br>- Description: Amazon S3 Transfer Acceleration cannot be enabled on this bucket. Contact Amazon Web Services Support for more information.<br>- HTTP Status Code: 400 Bad Request<br>- Code: N/A<br>- Code: InvalidSecurity<br>- Description: The provided security credentials are not valid.<br>- HTTP Status Code: 403 Forbidden<br>- Code: InvalidStorageClass<br>- Description: The storage class you specified is not valid.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidTargetBucketForLogging<br>- Description: The target bucket for logging does not exist, is not owned by you, or does not have the appropriate grants for the log-delivery group.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidToken<br>- Description: The provided token is malformed or otherwise invalid.<br>- HTTP Status Code: 400 Bad Request<br>- Code: InvalidURI<br>- Description: Couldn't parse the specified URI.<br>- HTTP Status Code: 400 Bad Request<br>- Code: KeyTooLongError<br>- Description: Your key is too long.<br>- HTTP Status Code: 400 Bad Request<br>- Code: MalformedACLError<br>- Description: The XML you provided was not well-formed or did not validate against our published schema.<br>- HTTP Status Code: 400 Bad Request<br>- Code: MalformedPOSTRequest<br>- Description: The body of your POST request is not well-formed multipart/form-data.<br>- HTTP Status Code: 400 Bad Request<br>- Code: MalformedXML<br>- Description: This happens when the user sends malformed XML (XML that doesn't conform to the published XSD) for the configuration. The error message is, "The XML you provided was not well-formed or did not validate against our published schema."<br>- HTTP Status Code: 400 Bad Request<br>- Code: MaxMessageLengthExceeded<br>- Description: Your request was too big.<br>- HTTP Status Code: 400 Bad Request<br>- Code: MaxPostPreDataLengthExceededError<br>- Description: Your POST request fields preceding the upload file were too large.<br>- HTTP Status Code: 400 Bad Request<br>- Code: MetadataTooLarge<br>- Description: Your metadata headers exceed the maximum allowed metadata size.<br>- HTTP Status Code: 400 Bad Request<br>- Code: MethodNotAllowed<br>- Description: The specified method is not allowed against this resource.<br>- HTTP Status Code: 405 Method Not Allowed<br>- Code: MissingContentLength<br>- Description: You must provide the Content-Length HTTP header.<br>- HTTP Status Code: 411 Length Required<br>- Code: MissingRequestBodyError<br>- Description: This happens when the user sends an empty XML document as a request. The error message is, "Request body is empty."<br>- HTTP Status Code: 400 Bad Request<br>- Code: MissingSecurityHeader<br>- Description: Your request is missing a required header.<br>- HTTP Status Code: 400 Bad Request<br>- Code: NoLoggingStatusForKey<br>- Description: There is no such thing as a logging status subresource for a key.<br>- HTTP Status Code: 400 Bad Request<br>- Code: NoSuchBucket<br>- Description: The specified bucket does not exist.<br>- HTTP Status Code: 404 Not Found<br>- Code: NoSuchBucketPolicy<br>- Description: The specified bucket does not have a bucket policy.<br>- HTTP Status Code: 404 Not Found<br>- Code: NoSuchKey<br>- Description: The specified key does not exist.<br>- HTTP Status Code: 404 Not Found<br>- Code: NoSuchLifecycleConfiguration<br>- Description: The lifecycle configuration does not exist.<br>- HTTP Status Code: 404 Not Found<br>- Code: NoSuchUpload<br>- Description: The specified multipart upload does not exist. The upload ID might be invalid, or the multipart upload might have been aborted or completed.<br>- HTTP Status Code: 404 Not Found<br>- Code: NoSuchVersion<br>- Description: Indicates that the version ID specified in the request does not match an existing version.<br>- HTTP Status Code: 404 Not Found<br>- Code: NotImplemented<br>- Description: A header you provided implies functionality that is not implemented.<br>- HTTP Status Code: 501 Not Implemented<br>- Code: NotSignedUp<br>- Description: Your account is not signed up for the Amazon S3 service. You must sign up before you can use Amazon S3. You can sign up at the following URL: [Amazon S3](http://aws.amazon.com/s3)<br>- HTTP Status Code: 403 Forbidden<br>- Code: OperationAborted<br>- Description: A conflicting conditional action is currently in progress against this resource. Try again.<br>- HTTP Status Code: 409 Conflict<br>- Code: PermanentRedirect<br>- Description: The bucket you are attempting to access must be addressed using the specified endpoint. Send all future requests to this endpoint.<br>- HTTP Status Code: 301 Moved Permanently<br>- Code: PreconditionFailed<br>- Description: At least one of the preconditions you specified did not hold.<br>- HTTP Status Code: 412 Precondition Failed<br>- Code: Redirect<br>- Description: Temporary redirect.<br>- HTTP Status Code: 307 Moved Temporarily<br>- Code: RestoreAlreadyInProgress<br>- Description: Object restore is already in progress.<br>- HTTP Status Code: 409 Conflict<br>- Code: RequestIsNotMultiPartContent<br>- Description: Bucket POST must be of the enclosure-type multipart/form-data.<br>- HTTP Status Code: 400 Bad Request<br>- Code: RequestTimeout<br>- Description: Your socket connection to the server was not read from or written to within the timeout period.<br>- HTTP Status Code: 400 Bad Request<br>- Code: RequestTimeTooSkewed<br>- Description: The difference between the request time and the server's time is too large.<br>- HTTP Status Code: 403 Forbidden<br>- Code: RequestTorrentOfBucketError<br>- Description: Requesting the torrent file of a bucket is not permitted.<br>- HTTP Status Code: 400 Bad Request<br>- Code: SignatureDoesNotMatch<br>- Description: The request signature we calculated does not match the signature you provided. Check your Amazon Web Services secret access key and signing method. For more information, see [REST Authentication](https://docs.aws.amazon.com/AmazonS3/latest/dev/RESTAuthentication.html) for details.<br>- HTTP Status Code: 403 Forbidden<br>- Code: ServiceUnavailable<br>- Description: Service is unable to handle request.<br>- HTTP Status Code: 503 Service Unavailable<br>- Code: SlowDown<br>- Description: Reduce your request rate.<br>- HTTP Status Code: 503 Slow Down<br>- Code: TemporaryRedirect<br>- Description: You are being redirected to the bucket while DNS updates.<br>- HTTP Status Code: 307 Moved Temporarily<br>- Code: TokenRefreshRequired<br>- Description: The provided token must be refreshed.<br>- HTTP Status Code: 400 Bad Request<br>- Code: TooManyBuckets<br>- Description: You have attempted to create more buckets than allowed.<br>- HTTP Status Code: 400 Bad Request<br>- Code: UnexpectedContent<br>- Description: This request does not support content.<br>- HTTP Status Code: 400 Bad Request<br>- Code: UnresolvableGrantByEmailAddress<br>- Description: The email address you provided does not match any account on record.<br>- HTTP Status Code: 400 Bad Request<br>- Code: UserKeyMustBeSpecified<br>- Description: The bucket POST must contain the specified field name. If it is specified, check the order of the fields.<br>- HTTP Status Code: 400 Bad Request |
| `Message` | string | no |  | The error message contains a generic description of the error condition in English. It is intended for a human audience. Simple programs display the message directly to the end user if they encounter an error condition they don't know how or don't care to handle. Sophisticated programs with more exhaustive error handling and proper internationalization are more likely to ignore the error message. |

### ErrorDetails

- Kind: structure
- If an S3 Metadata V1 `CreateBucketMetadataTableConfiguration` or V2 `CreateBucketMetadataConfiguration` request succeeds, but S3 Metadata was unable to create the table, this structure contains the error code and error message.<br>Note:<br>If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your configuration by using [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html) so that you can expire journal table records and create a live inventory table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | If the V1 `CreateBucketMetadataTableConfiguration` request succeeds, but S3 Metadata was unable to create the table, this structure contains the error code. The possible error codes and error messages are as follows:<br>- `AccessDeniedCreatingResources` - You don't have sufficient permissions to create the required resources. Make sure that you have `s3tables:CreateNamespace`, `s3tables:CreateTable`, `s3tables:GetTable` and `s3tables:PutTablePolicy` permissions, and then try again. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `AccessDeniedWritingToTable` - Unable to write to the metadata table because of missing resource permissions. To fix the resource policy, Amazon S3 needs to create a new metadata table. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `DestinationTableNotFound` - The destination table doesn't exist. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `ServerInternalError` - An internal error has occurred. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `TableAlreadyExists` - The table that you specified already exists in the table bucket's namespace. Specify a different table name. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `TableBucketNotFound` - The table bucket that you specified doesn't exist in this Amazon Web Services Region and account. Create or choose a different table bucket. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>If the V2 `CreateBucketMetadataConfiguration` request succeeds, but S3 Metadata was unable to create the table, this structure contains the error code. The possible error codes and error messages are as follows:<br>- `AccessDeniedCreatingResources` - You don't have sufficient permissions to create the required resources. Make sure that you have `s3tables:CreateTableBucket`, `s3tables:CreateNamespace`, `s3tables:CreateTable`, `s3tables:GetTable`, `s3tables:PutTablePolicy`, `kms:DescribeKey`, and `s3tables:PutTableEncryption` permissions. Additionally, ensure that the KMS key used to encrypt the table still exists, is active and has a resource policy granting access to the S3 service principals '`maintenance.s3tables.amazonaws.com`' and '`metadata.s3.amazonaws.com`'. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `AccessDeniedWritingToTable` - Unable to write to the metadata table because of missing resource permissions. To fix the resource policy, Amazon S3 needs to create a new metadata table. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `DestinationTableNotFound` - The destination table doesn't exist. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `ServerInternalError` - An internal error has occurred. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `JournalTableAlreadyExists` - A journal table already exists in the Amazon Web Services managed table bucket's namespace. Delete the journal table, and then try again. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `InventoryTableAlreadyExists` - An inventory table already exists in the Amazon Web Services managed table bucket's namespace. Delete the inventory table, and then try again. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `JournalTableNotAvailable` - The journal table that the inventory table relies on has a `FAILED` status. An inventory table requires a journal table with an `ACTIVE` status. To create a new journal or inventory table, you must delete the metadata configuration for this bucket, along with any journal or inventory tables, and then create a new metadata configuration.<br>- `NoSuchBucket` - The specified general purpose bucket does not exist. |
| `ErrorMessage` | string | no |  | If the V1 `CreateBucketMetadataTableConfiguration` request succeeds, but S3 Metadata was unable to create the table, this structure contains the error message. The possible error codes and error messages are as follows:<br>- `AccessDeniedCreatingResources` - You don't have sufficient permissions to create the required resources. Make sure that you have `s3tables:CreateNamespace`, `s3tables:CreateTable`, `s3tables:GetTable` and `s3tables:PutTablePolicy` permissions, and then try again. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `AccessDeniedWritingToTable` - Unable to write to the metadata table because of missing resource permissions. To fix the resource policy, Amazon S3 needs to create a new metadata table. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `DestinationTableNotFound` - The destination table doesn't exist. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `ServerInternalError` - An internal error has occurred. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `TableAlreadyExists` - The table that you specified already exists in the table bucket's namespace. Specify a different table name. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `TableBucketNotFound` - The table bucket that you specified doesn't exist in this Amazon Web Services Region and account. Create or choose a different table bucket. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>If the V2 `CreateBucketMetadataConfiguration` request succeeds, but S3 Metadata was unable to create the table, this structure contains the error code. The possible error codes and error messages are as follows:<br>- `AccessDeniedCreatingResources` - You don't have sufficient permissions to create the required resources. Make sure that you have `s3tables:CreateTableBucket`, `s3tables:CreateNamespace`, `s3tables:CreateTable`, `s3tables:GetTable`, `s3tables:PutTablePolicy`, `kms:DescribeKey`, and `s3tables:PutTableEncryption` permissions. Additionally, ensure that the KMS key used to encrypt the table still exists, is active and has a resource policy granting access to the S3 service principals '`maintenance.s3tables.amazonaws.com`' and '`metadata.s3.amazonaws.com`'. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `AccessDeniedWritingToTable` - Unable to write to the metadata table because of missing resource permissions. To fix the resource policy, Amazon S3 needs to create a new metadata table. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `DestinationTableNotFound` - The destination table doesn't exist. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `ServerInternalError` - An internal error has occurred. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `JournalTableAlreadyExists` - A journal table already exists in the Amazon Web Services managed table bucket's namespace. Delete the journal table, and then try again. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `InventoryTableAlreadyExists` - An inventory table already exists in the Amazon Web Services managed table bucket's namespace. Delete the inventory table, and then try again. To create a new metadata table, you must delete the metadata configuration for this bucket, and then create a new metadata configuration.<br>- `JournalTableNotAvailable` - The journal table that the inventory table relies on has a `FAILED` status. An inventory table requires a journal table with an `ACTIVE` status. To create a new journal or inventory table, you must delete the metadata configuration for this bucket, along with any journal or inventory tables, and then create a new metadata configuration.<br>- `NoSuchBucket` - The specified general purpose bucket does not exist. |

### ErrorDocument

- Kind: structure
- The error information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1.. | The object key name to use when a 4XX class error occurs.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |

### Event

- Kind: enum
- The bucket event for which to send notifications.

| Value | Description |
|---|---|
| `s3:ReducedRedundancyLostObject` |  |
| `s3:ObjectCreated:*` |  |
| `s3:ObjectCreated:Put` |  |
| `s3:ObjectCreated:Post` |  |
| `s3:ObjectCreated:Copy` |  |
| `s3:ObjectCreated:CompleteMultipartUpload` |  |
| `s3:ObjectRemoved:*` |  |
| `s3:ObjectRemoved:Delete` |  |
| `s3:ObjectRemoved:DeleteMarkerCreated` |  |
| `s3:ObjectRestore:*` |  |
| `s3:ObjectRestore:Post` |  |
| `s3:ObjectRestore:Completed` |  |
| `s3:Replication:*` |  |
| `s3:Replication:OperationFailedReplication` |  |
| `s3:Replication:OperationNotTracked` |  |
| `s3:Replication:OperationMissedThreshold` |  |
| `s3:Replication:OperationReplicatedAfterThreshold` |  |
| `s3:ObjectRestore:Delete` |  |
| `s3:LifecycleTransition` |  |
| `s3:IntelligentTiering` |  |
| `s3:ObjectAcl:Put` |  |
| `s3:LifecycleExpiration:*` |  |
| `s3:LifecycleExpiration:Delete` |  |
| `s3:LifecycleExpiration:DeleteMarkerCreated` |  |
| `s3:ObjectTagging:*` |  |
| `s3:ObjectTagging:Put` |  |
| `s3:ObjectTagging:Delete` |  |
| `s3:ObjectAnnotation:*` |  |
| `s3:ObjectAnnotation:Put` |  |
| `s3:ObjectAnnotation:Delete` |  |
| `s3:ObjectRetention:Put` |  |
| `s3:MultipartUpload:*` |  |
| `s3:MultipartUpload:PartUploaded` |  |
| `s3:MultipartUpload:PartCopied` |  |
| `s3:MultipartUpload:Aborted` |  |

### EventBridgeConfiguration

- Kind: structure
- A container for specifying the configuration for Amazon EventBridge.

(no members)

### EventHoldDuration

- Kind: structure
- Contains the event hold duration configuration, specified in either days or years.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Days` | integer | no |  | The number of days for the event hold duration. The minimum value is 1 and the maximum value is 36,500. |
| `Years` | integer | no |  | The number of years for the event hold duration. The minimum value is 1 and the maximum value is 100. |

### ExistingObjectReplication

- Kind: structure
- Optional configuration to replicate existing source bucket objects.<br>Note:<br>This parameter is no longer supported. To replicate existing objects, see [Replicating existing objects with S3 Batch Replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-batch-replication-batch.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ExistingObjectReplicationStatus](shapes-1.md#existingobjectreplicationstatus) | yes |  | Specifies whether Amazon S3 replicates existing source bucket objects. |

### ExistingObjectReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ExpirationState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ExpirationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ExpressionType

- Kind: enum

| Value | Description |
|---|---|
| `SQL` |  |

### FileHeaderInfo

- Kind: enum

| Value | Description |
|---|---|
| `USE` |  |
| `IGNORE` |  |
| `NONE` |  |

### FilterRule

- Kind: structure
- Specifies the Amazon S3 object key name to filter on. An object key name is the name assigned to an object in your Amazon S3 bucket. You specify whether to filter on the suffix or prefix of the object key name. A prefix is a specific string of characters at the beginning of an object key name, which you can use to organize objects. For example, you can start the key names of related objects with a prefix, such as `2023-` or `engineering/`. Then, you can use `FilterRule` to find objects in a bucket with key names that have the same prefix. A suffix is similar to a prefix, but it is at the end of the object key name instead of at the beginning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FilterRuleName](shapes-1.md#filterrulename) | no |  | The object key name prefix or suffix identifying one or more objects to which the filtering rule applies. The maximum length is 1,024 characters. Overlapping prefixes and suffixes are not supported. For more information, see [Configuring Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html) in the Amazon S3 User Guide. |
| `Value` | string | no |  | The value that the filter searches for in object key names. |

### FilterRuleName

- Kind: enum

| Value | Description |
|---|---|
| `prefix` |  |
| `suffix` |  |

### GetBucketMetadataConfigurationResult

- Kind: structure
- The S3 Metadata configuration for a general purpose bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataConfigurationResult` | [MetadataConfigurationResult](shapes-2.md#metadataconfigurationresult) | yes |  | The metadata configuration for a general purpose bucket. |

### GetBucketMetadataTableConfigurationResult

- Kind: structure
- The V1 S3 Metadata configuration for a general purpose bucket.<br>Note:<br>If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your configuration by using [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html) so that you can expire journal table records and create a live inventory table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataTableConfigurationResult` | [MetadataTableConfigurationResult](shapes-2.md#metadatatableconfigurationresult) | yes |  | The V1 S3 Metadata configuration for a general purpose bucket. |
| `Status` | string | yes |  | The status of the metadata table. The status values are:<br>- `CREATING` - The metadata table is in the process of being created in the specified table bucket.<br>- `ACTIVE` - The metadata table has been created successfully, and records are being delivered to the table.<br>- `FAILED` - Amazon S3 is unable to create the metadata table, or Amazon S3 is unable to deliver records. See `ErrorDetails` for details. |
| `Error` | [ErrorDetails](shapes-1.md#errordetails) | no |  | If the `CreateBucketMetadataTableConfiguration` request succeeds, but S3 Metadata was unable to create the table, this structure contains the error code and error message. |

### GetObjectAttributesParts

- Kind: structure
- A collection of parts associated with a multipart upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalPartsCount` | integer | no |  | The total number of parts. |
| `PartNumberMarker` | string | no |  | The marker for the current part. |
| `NextPartNumberMarker` | string | no |  | When a list is truncated, this element specifies the last part in the list, as well as the value to use for the `PartNumberMarker` request parameter in a subsequent request. |
| `MaxParts` | integer | no |  | The maximum number of parts allowed in the response. |
| `IsTruncated` | boolean | no |  | Indicates whether the returned list of parts is truncated. A value of `true` indicates that the list was truncated. A list can be truncated if the number of parts exceeds the limit returned in the `MaxParts` element. |
| `Parts` | list<[ObjectPart](shapes-2.md#objectpart)> | no |  | A container for elements related to a particular part. A response can contain zero or more `Parts` elements.<br>Note:<br>- General purpose buckets - For `GetObjectAttributes`, if an additional checksum (including `x-amz-checksum-crc32`, `x-amz-checksum-crc32c`, `x-amz-checksum-sha1`, or `x-amz-checksum-sha256`) isn't applied to the object specified in the request, the response doesn't return the `Part` element.<br>- Directory buckets - For `GetObjectAttributes`, regardless of whether an additional checksum is applied to the object specified in the request, the response returns the `Part` element. |

### GlacierJobParameters

- Kind: structure
- Container for S3 Glacier job parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tier` | [Tier](shapes-2.md#tier) | yes |  | Retrieval tier at which the restore will be processed. |

### Grant

- Kind: structure
- Container for grant information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Grantee` | [Grantee](shapes-1.md#grantee) | no |  | The person being granted permissions. |
| `Permission` | [Permission](shapes-2.md#permission) | no |  | Specifies the permission given to the grantee. |

### Grantee

- Kind: structure
- Container for the person being granted permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayName` | string | no |  |  |
| `EmailAddress` | string | no |  |  |
| `ID` | string | no |  | The canonical user ID of the grantee. |
| `URI` | string | no |  | URI of the grantee group. |
| `Type` | [Type](shapes-2.md#type) | yes |  | Type of grantee |

### IdempotencyParameterMismatch

- Kind: structure (error, client, HTTP 400)
- Parameters on this idempotent request are inconsistent with parameters used in previous request(s).<br>For a list of error codes and more information on Amazon S3 errors, see [Error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList).<br>Note:<br>Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions.

(no members)

### IndexDocument

- Kind: structure
- Container for the `Suffix` element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Suffix` | string | yes |  | A suffix that is appended to a request that is for a directory on the website endpoint. (For example, if the suffix is `index.html` and you make a request to `samplebucket/images/`, the data that is returned will be for the object with the key name `images/index.html`.) The suffix must not be empty and must not include a slash character.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |

### Initiator

- Kind: structure
- Container element that identifies who initiated the multipart upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ID` | string | no |  | If the principal is an Amazon Web Services account, it provides the Canonical User ID. If the principal is an IAM User, it provides a user ARN value.<br>Note:<br>Directory buckets - If the principal is an Amazon Web Services account, it provides the Amazon Web Services account ID. If the principal is an IAM User, it provides a user ARN value. |
| `DisplayName` | string | no |  | Note:<br>This functionality is not supported for directory buckets. |

### InputSerialization

- Kind: structure
- Describes the serialization format of the object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CSV` | [CSVInput](shapes-1.md#csvinput) | no |  | Describes the serialization of a CSV-encoded object. |
| `CompressionType` | [CompressionType](shapes-1.md#compressiontype) | no |  | Specifies object's compression format. Valid values: NONE, GZIP, BZIP2. Default Value: NONE. |
| `JSON` | [JSONInput](shapes-1.md#jsoninput) | no |  | Specifies JSON as object's input serialization format. |
| `Parquet` | [ParquetInput](shapes-2.md#parquetinput) | no |  | Specifies Parquet as object's input serialization format. |

### IntelligentTieringAccessTier

- Kind: enum

| Value | Description |
|---|---|
| `ARCHIVE_ACCESS` |  |
| `DEEP_ARCHIVE_ACCESS` |  |

### IntelligentTieringAndOperator

- Kind: structure
- A container for specifying S3 Intelligent-Tiering filters. The filters determine the subset of objects to which the rule applies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | An object key name prefix that identifies the subset of objects to which the configuration applies. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | All of these tags must exist in the object's tag set in order for the configuration to apply. |

### IntelligentTieringConfiguration

- Kind: structure
- Specifies the S3 Intelligent-Tiering configuration for an Amazon S3 bucket.<br>For information about the S3 Intelligent-Tiering storage class, see [Storage class for automatically optimizing frequently and infrequently accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html#sc-dynamic-data-access).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID used to identify the S3 Intelligent-Tiering configuration. |
| `Filter` | [IntelligentTieringFilter](shapes-1.md#intelligenttieringfilter) | no |  | Specifies a bucket filter. The configuration only includes objects that meet the filter's criteria. |
| `Status` | [IntelligentTieringStatus](shapes-1.md#intelligenttieringstatus) | yes |  | Specifies the status of the configuration. |
| `Tierings` | list<[Tiering](shapes-2.md#tiering)> | yes |  | Specifies the S3 Intelligent-Tiering storage class tier of the configuration. |

### IntelligentTieringFilter

- Kind: structure
- The `Filter` is used to identify objects that the S3 Intelligent-Tiering configuration applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | An object key name prefix that identifies the subset of objects to which the rule applies.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |
| `Tag` | [Tag](shapes-2.md#tag) | no |  |  |
| `And` | [IntelligentTieringAndOperator](shapes-1.md#intelligenttieringandoperator) | no |  | A conjunction (logical AND) of predicates, which is used in evaluating a metrics filter. The operator must have at least two predicates, and an object must match all of the predicates in order for the filter to apply. |

### IntelligentTieringStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### InvalidAnnotationName

- Kind: structure (error, client, HTTP 400)
- The annotation name you provided is invalid.

(no members)

### InvalidObjectState

- Kind: structure (error, client, HTTP 403)
- Object is archived and inaccessible until restored. Use `GetObject` to retrieve once restored.<br>If the object you are retrieving is stored in the S3 Glacier Flexible Retrieval storage class, the S3 Glacier Deep Archive storage class, the S3 Intelligent-Tiering Archive Access tier, or the S3 Intelligent-Tiering Deep Archive Access tier, before you can retrieve the object you must first restore a copy using [RestoreObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_RestoreObject.html). Otherwise, this operation returns an `InvalidObjectState` error. For information about restoring archived objects, see [Restoring Archived Objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/restoring-objects.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | no |  |  |
| `AccessTier` | [IntelligentTieringAccessTier](shapes-1.md#intelligenttieringaccesstier) | no |  |  |

### InvalidPrefix

- Kind: structure (error, client, HTTP 400)
- The annotation prefix you provided is invalid.

(no members)

### InvalidRequest

- Kind: structure (error, client, HTTP 400)
- A parameter or header in your request isn't valid. For details, see the description of this API operation.

(no members)

### InvalidWriteOffset

- Kind: structure (error, client, HTTP 400)
- The write offset value that you specified does not match the current object size.

(no members)

### InventoryConfiguration

- Kind: structure
- Specifies the S3 Inventory configuration for an Amazon S3 bucket. For more information, see [GET Bucket inventory](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketGETInventoryConfig.html) in the Amazon S3 API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | [InventoryDestination](shapes-1.md#inventorydestination) | yes |  | Contains information about where to publish the inventory results. |
| `IsEnabled` | boolean | yes |  | Specifies whether the inventory is enabled or disabled. If set to `True`, an inventory list is generated. If set to `False`, no inventory list is generated. |
| `Filter` | [InventoryFilter](shapes-1.md#inventoryfilter) | no |  | Specifies an inventory filter. The inventory only includes objects that meet the filter's criteria. |
| `Id` | string | yes |  | The ID used to identify the inventory configuration. |
| `IncludedObjectVersions` | [InventoryIncludedObjectVersions](shapes-1.md#inventoryincludedobjectversions) | yes |  | Object versions to include in the inventory list. If set to `All`, the list includes all the object versions, which adds the version-related fields `VersionId`, `IsLatest`, and `DeleteMarker` to the list. If set to `Current`, the list does not contain these version-related fields. |
| `OptionalFields` | list<[InventoryOptionalField](shapes-1.md#inventoryoptionalfield)> | no |  | Contains the optional fields that are included in the inventory results.<br>Note:<br>The following optional fields are supported for directory buckets `Size \| LastModifiedDate \| StorageClass \| ETag \| IsMultipartUploaded \| EncryptionStatus \| BucketKeyStatus \| ChecksumAlgorithm \| LifecycleExpirationDate.` Throws MalformedXML error if unsupported optional field is provided. |
| `Schedule` | [InventorySchedule](shapes-1.md#inventoryschedule) | yes |  | Specifies the schedule for generating inventory results. |

### InventoryConfigurationState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### InventoryDestination

- Kind: structure
- Specifies the S3 Inventory configuration for an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketDestination` | [InventoryS3BucketDestination](shapes-1.md#inventorys3bucketdestination) | yes |  | Contains the bucket name, file format, bucket owner (optional), and prefix (optional) where inventory results are published. |

### InventoryEncryption

- Kind: structure
- Contains the type of server-side encryption used to encrypt the S3 Inventory results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSES3` | [SSES3](shapes-2.md#sses3) | no |  | Specifies the use of SSE-S3 to encrypt delivered inventory reports. |
| `SSEKMS` | [SSEKMS](shapes-2.md#ssekms) | no |  | Specifies the use of SSE-KMS to encrypt delivered inventory reports. |

### InventoryFilter

- Kind: structure
- Specifies an S3 Inventory filter. The inventory only includes objects that meet the filter's criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | yes |  | The prefix that an object must have to be included in the inventory results. |

### InventoryFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `ORC` |  |
| `Parquet` |  |

### InventoryFrequency

- Kind: enum

| Value | Description |
|---|---|
| `Daily` |  |
| `Weekly` |  |

### InventoryIncludedObjectVersions

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `Current` |  |

### InventoryOptionalField

- Kind: enum

| Value | Description |
|---|---|
| `Size` |  |
| `LastModifiedDate` |  |
| `StorageClass` |  |
| `ETag` |  |
| `IsMultipartUploaded` |  |
| `ReplicationStatus` |  |
| `EncryptionStatus` |  |
| `ObjectLockRetainUntilDate` |  |
| `ObjectLockMode` |  |
| `ObjectLockLegalHoldStatus` |  |
| `ObjectLockEventHoldStatus` |  |
| `ObjectLockEventHoldDuration` |  |
| `IntelligentTieringAccessTier` |  |
| `BucketKeyStatus` |  |
| `ChecksumAlgorithm` |  |
| `ObjectAccessControlList` |  |
| `ObjectOwner` |  |
| `LifecycleExpirationDate` |  |
| `IntelligentTieringReferenceDate` |  |

### InventoryS3BucketDestination

- Kind: structure
- Contains the bucket name, file format, bucket owner (optional), and prefix (optional) where S3 Inventory results are published.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The account ID that owns the destination S3 bucket. If no account ID is provided, the owner is not validated before exporting data.<br>Note:<br>Although this value is optional, we strongly recommend that you set it to help prevent problems if the destination bucket ownership changes. |
| `Bucket` | string | yes |  | The Amazon Resource Name (ARN) of the bucket where inventory results will be published. |
| `Format` | [InventoryFormat](shapes-1.md#inventoryformat) | yes |  | Specifies the output format of the inventory results. |
| `Prefix` | string | no |  | The prefix that is prepended to all inventory results. |
| `Encryption` | [InventoryEncryption](shapes-1.md#inventoryencryption) | no |  | Contains the type of server-side encryption used to encrypt the inventory results. |

### InventorySchedule

- Kind: structure
- Specifies the schedule for generating S3 Inventory results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Frequency` | [InventoryFrequency](shapes-1.md#inventoryfrequency) | yes |  | Specifies how frequently inventory results are produced. |

### InventoryTableConfiguration

- Kind: structure
- The inventory table configuration for an S3 Metadata configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationState` | [InventoryConfigurationState](shapes-1.md#inventoryconfigurationstate) | yes |  | The configuration state of the inventory table, indicating whether the inventory table is enabled or disabled. |
| `EncryptionConfiguration` | [MetadataTableEncryptionConfiguration](shapes-2.md#metadatatableencryptionconfiguration) | no |  | The encryption configuration for the inventory table. |

### InventoryTableConfigurationResult

- Kind: structure
- The inventory table configuration for an S3 Metadata configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationState` | [InventoryConfigurationState](shapes-1.md#inventoryconfigurationstate) | yes |  | The configuration state of the inventory table, indicating whether the inventory table is enabled or disabled. |
| `TableStatus` | string | no |  | The status of the inventory table. The status values are:<br>- `CREATING` - The inventory table is in the process of being created in the specified Amazon Web Services managed table bucket.<br>- `BACKFILLING` - The inventory table is in the process of being backfilled. When you enable the inventory table for your metadata configuration, the table goes through a process known as backfilling, during which Amazon S3 scans your general purpose bucket to retrieve the initial metadata for all objects in the bucket. Depending on the number of objects in your bucket, this process can take several hours. When the backfilling process is finished, the status of your inventory table changes from `BACKFILLING` to `ACTIVE`. After backfilling is completed, updates to your objects are reflected in the inventory table within one hour.<br>- `ACTIVE` - The inventory table has been created successfully, and records are being delivered to the table.<br>- `FAILED` - Amazon S3 is unable to create the inventory table, or Amazon S3 is unable to deliver records. |
| `Error` | [ErrorDetails](shapes-1.md#errordetails) | no |  |  |
| `TableName` | string | no |  | The name of the inventory table. |
| `TableArn` | string | no |  | The Amazon Resource Name (ARN) for the inventory table. |

### InventoryTableConfigurationUpdates

- Kind: structure
- The specified updates to the S3 Metadata inventory table configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationState` | [InventoryConfigurationState](shapes-1.md#inventoryconfigurationstate) | yes |  | The configuration state of the inventory table, indicating whether the inventory table is enabled or disabled. |
| `EncryptionConfiguration` | [MetadataTableEncryptionConfiguration](shapes-2.md#metadatatableencryptionconfiguration) | no |  | The encryption configuration for the inventory table. |

### JSONInput

- Kind: structure
- Specifies JSON as object's input serialization format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [JSONType](shapes-1.md#jsontype) | no |  | The type of JSON. Valid values: Document, Lines. |

### JSONOutput

- Kind: structure
- Specifies JSON as request's output serialization format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordDelimiter` | string | no |  | The value used to separate individual records in the output. If no value is specified, Amazon S3 uses a newline character ('\n'). |

### JSONType

- Kind: enum

| Value | Description |
|---|---|
| `DOCUMENT` |  |
| `LINES` |  |

### JournalTableConfiguration

- Kind: structure
- The journal table configuration for an S3 Metadata configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordExpiration` | [RecordExpiration](shapes-2.md#recordexpiration) | yes |  | The journal table record expiration settings for the journal table. |
| `EncryptionConfiguration` | [MetadataTableEncryptionConfiguration](shapes-2.md#metadatatableencryptionconfiguration) | no |  | The encryption configuration for the journal table. |

### JournalTableConfigurationResult

- Kind: structure
- The journal table configuration for the S3 Metadata configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableStatus` | string | yes |  | The status of the journal table. The status values are:<br>- `CREATING` - The journal table is in the process of being created in the specified table bucket.<br>- `ACTIVE` - The journal table has been created successfully, and records are being delivered to the table.<br>- `FAILED` - Amazon S3 is unable to create the journal table, or Amazon S3 is unable to deliver records. |
| `Error` | [ErrorDetails](shapes-1.md#errordetails) | no |  |  |
| `TableName` | string | yes |  | The name of the journal table. |
| `TableArn` | string | no |  | The Amazon Resource Name (ARN) for the journal table. |
| `RecordExpiration` | [RecordExpiration](shapes-2.md#recordexpiration) | yes |  | The journal table record expiration settings for the journal table. |

### JournalTableConfigurationUpdates

- Kind: structure
- The specified updates to the S3 Metadata journal table configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordExpiration` | [RecordExpiration](shapes-2.md#recordexpiration) | yes |  | The journal table record expiration settings for the journal table. |

### LambdaFunctionConfiguration

- Kind: structure
- A container for specifying the configuration for Lambda notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  |  |
| `LambdaFunctionArn` | string | yes |  | The Amazon Resource Name (ARN) of the Lambda function that Amazon S3 invokes when the specified event type occurs. |
| `Events` | list<[Event](shapes-1.md#event)> | yes |  | The Amazon S3 bucket event for which to invoke the Lambda function. For more information, see [Supported Event Types](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html) in the Amazon S3 User Guide. |
| `Filter` | [NotificationConfigurationFilter](shapes-2.md#notificationconfigurationfilter) | no |  |  |

### LifecycleExpiration

- Kind: structure
- Container for the expiration for the lifecycle of the object.<br>For more information see, [Managing your storage lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | Indicates at what date the object is to be moved or deleted. The date value must conform to the ISO 8601 format. The time is always midnight UTC.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |
| `Days` | integer | no |  | Indicates the lifetime, in days, of the objects that are subject to the rule. The value must be a non-zero positive integer. |
| `ExpiredObjectDeleteMarker` | boolean | no |  | Indicates whether Amazon S3 will remove a delete marker with no noncurrent versions. If set to true, the delete marker will be expired; if set to false the policy takes no action. This cannot be specified with Days or Date in a Lifecycle Expiration Policy.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |

### LifecycleRule

- Kind: structure
- A lifecycle rule for individual objects in an Amazon S3 bucket.<br>For more information see, [Managing your storage lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expiration` | [LifecycleExpiration](shapes-1.md#lifecycleexpiration) | no |  | Specifies the expiration for the lifecycle of the object in the form of date, days and, whether the object has a delete marker. |
| `ID` | string | no |  | Unique identifier for the rule. The value cannot be longer than 255 characters. |
| `Prefix` | string | no | deprecated | The general purpose bucket prefix that identifies one or more objects to which the rule applies. We recommend using `Filter` instead of `Prefix` for new PUTs. Previous configurations where a prefix is defined will continue to operate as before.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |
| `Filter` | [LifecycleRuleFilter](shapes-1.md#lifecyclerulefilter) | no |  | The `Filter` is used to identify objects that a Lifecycle Rule applies to. A `Filter` must have exactly one of `Prefix`, `Tag`, `ObjectSizeGreaterThan`, `ObjectSizeLessThan`, or `And` specified. `Filter` is required if the `LifecycleRule` does not contain a `Prefix` element.<br>For more information about `Tag` filters, see [Adding filters to Lifecycle rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-filters.html) in the Amazon S3 User Guide.<br>Note:<br>`Tag` filters are not supported for directory buckets. |
| `Status` | [ExpirationStatus](shapes-1.md#expirationstatus) | yes |  | If 'Enabled', the rule is currently being applied. If 'Disabled', the rule is not currently being applied. |
| `Transitions` | list<[Transition](shapes-2.md#transition)> | no |  | Specifies when an Amazon S3 object transitions to a specified storage class.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |
| `NoncurrentVersionTransitions` | list<[NoncurrentVersionTransition](shapes-2.md#noncurrentversiontransition)> | no |  | Specifies the transition rule for the lifecycle rule that describes when noncurrent objects transition to a specific storage class. If your bucket is versioning-enabled (or versioning is suspended), you can set this action to request that Amazon S3 transition noncurrent object versions to a specific storage class at a set period in the object's lifetime.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |
| `NoncurrentVersionExpiration` | [NoncurrentVersionExpiration](shapes-2.md#noncurrentversionexpiration) | no |  |  |
| `AbortIncompleteMultipartUpload` | [AbortIncompleteMultipartUpload](shapes-1.md#abortincompletemultipartupload) | no |  |  |

### LifecycleRuleAndOperator

- Kind: structure
- This is used in a Lifecycle Rule Filter to apply a logical AND to two or more predicates. The Lifecycle Rule will apply to any object matching all of the predicates configured inside the And operator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | Prefix identifying one or more objects to which the rule applies. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | All of these tags must exist in the object's tag set in order for the rule to apply. |
| `ObjectSizeGreaterThan` | long | no |  | Minimum object size to which the rule applies. |
| `ObjectSizeLessThan` | long | no |  | Maximum object size to which the rule applies. |

### LifecycleRuleFilter

- Kind: structure
- The `Filter` is used to identify objects that a Lifecycle Rule applies to. A `Filter` can have exactly one of `Prefix`, `Tag`, `ObjectSizeGreaterThan`, `ObjectSizeLessThan`, or `And` specified. If the `Filter` element is left empty, the Lifecycle Rule applies to all objects in the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | Prefix identifying one or more objects to which the rule applies.<br>Important:<br>Replacement must be made for object keys containing special characters (such as carriage returns) when using XML requests. For more information, see [XML related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints). |
| `Tag` | [Tag](shapes-2.md#tag) | no |  | This tag must exist in the object's tag set in order for the rule to apply.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |
| `ObjectSizeGreaterThan` | long | no |  | Minimum object size to which the rule applies. |
| `ObjectSizeLessThan` | long | no |  | Maximum object size to which the rule applies. |
| `And` | [LifecycleRuleAndOperator](shapes-1.md#lifecycleruleandoperator) | no |  |  |

### LocationInfo

- Kind: structure
- Specifies the location where the bucket will be created.<br>For directory buckets, the location type is Availability Zone or Local Zone. For more information about directory buckets, see [Working with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is only supported by directory buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [LocationType](shapes-1.md#locationtype) | no |  | The type of location where the bucket will be created. |
| `Name` | string | no |  | The name of the location where the bucket will be created.<br>For directory buckets, the name of the location is the Zone ID of the Availability Zone (AZ) or Local Zone (LZ) where the bucket will be created. An example AZ ID value is `usw2-az1`. |

### LocationType

- Kind: enum

| Value | Description |
|---|---|
| `AvailabilityZone` |  |
| `LocalZone` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `ExistingObjectReplication` says "This parameter is no longer supported. To replicate existing objects, see Replicating existing objects with S3 Batch Replication in the Amazon S3 User Guide.".
- Deprecated: members of the data type `LifecycleRule`: `Prefix` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).

## Related

- [README](README.md)
