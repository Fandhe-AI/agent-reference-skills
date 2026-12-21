---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json
---

# AWS S3 Control data types (s3-control) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `s3-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json#L20075-L20081 (shape `NotSSEFilter`, lines 20075-20081 of the model file, verbatim):

```json
    "com.amazonaws.s3control#NotSSEFilter": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>A filter that returns objects that aren't server-side encrypted.</p>"
      }
    },
```

## Options / Props

### AbortIncompleteMultipartUpload

- Kind: structure
- The container for abort incomplete multipart upload

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DaysAfterInitiation` | integer | no | model default `0` | Specifies the number of days after which Amazon S3 aborts an incomplete multipart upload to the Outposts bucket. |

### AccessControlTranslation

- Kind: structure
- A container for information about access control for replicas.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Owner` | [OwnerOverride](shapes-1.md#owneroverride) | yes |  | Specifies the replica ownership. |

### AccessGrantsLocationConfiguration

- Kind: structure
- The configuration options of the S3 Access Grants location. It contains the `S3SubPrefix` field. The grant scope, the data to which you are granting access, is the result of appending the `Subprefix` field to the scope of the registered location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3SubPrefix` | string | no | length 1..2000; pattern `^.+$` | The `S3SubPrefix` is appended to the location scope creating the grant scope. Use this field to narrow the scope of the grant to a subset of the location scope. This field is required if the location scope is the default location `s3://` because you cannot create a grant for all of your S3 data in the Region and must narrow the scope. For example, if the location scope is the default location `s3://`, the `S3SubPrefx` can be a \<bucket-name>/\*, so the full grant scope path would be `s3://<bucket-name>/*`. Or the `S3SubPrefx` can be `<bucket-name>/<prefix-name>*`, so the full grant scope path would be or `s3://<bucket-name>/<prefix-name>*`.<br>If the `S3SubPrefix` includes a prefix, append the wildcard character `*` after the prefix to indicate that you want to include all object key names in the bucket that start with that prefix. |

### AccessPoint

- Kind: structure
- An access point used to access a bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 3..255 | The name of this access point. |
| `NetworkOrigin` | [NetworkOrigin](shapes-1.md#networkorigin) | yes |  | Indicates whether this access point allows access from the public internet. If `VpcConfiguration` is specified for this access point, then `NetworkOrigin` is `VPC`, and the access point doesn't allow access from the public internet. Otherwise, `NetworkOrigin` is `Internet`, and the access point allows access from the public internet, subject to the access point and bucket access policies. |
| `VpcConfiguration` | [VpcConfiguration](shapes-2.md#vpcconfiguration) | no |  | The virtual private cloud (VPC) configuration for this access point, if one exists.<br>Note:<br>This element is empty if this access point is an Amazon S3 on Outposts access point that is used by other Amazon Web Services services. |
| `Bucket` | string | yes | length 0..255 | The name of the bucket associated with this access point. |
| `AccessPointArn` | string | no | length 4..128 | The ARN for the access point. |
| `Alias` | string | no | length 0..63; pattern `^[0-9a-z\\-]{63}$` | The name or alias of the access point. |
| `BucketAccountId` | string | no | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 bucket associated with this access point. |
| `DataSourceId` | string | no | length 0..191 | A unique identifier for the data source of the access point. |
| `DataSourceType` | string | no |  | The type of the data source that the access point is attached to. |

### AccountLevel

- Kind: structure
- A container element for the account-level Amazon S3 Storage Lens configuration.<br>Note:<br>You must enable Storage Lens metrics consistently at both the account level and bucket level, or your request will fail.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivityMetrics` | [ActivityMetrics](shapes-1.md#activitymetrics) | no |  | A container element for S3 Storage Lens activity metrics. |
| `BucketLevel` | [BucketLevel](shapes-1.md#bucketlevel) | yes |  | A container element for the S3 Storage Lens bucket-level configuration. |
| `AdvancedCostOptimizationMetrics` | [AdvancedCostOptimizationMetrics](shapes-1.md#advancedcostoptimizationmetrics) | no |  | A container element for S3 Storage Lens advanced cost-optimization metrics. |
| `AdvancedDataProtectionMetrics` | [AdvancedDataProtectionMetrics](shapes-1.md#advanceddataprotectionmetrics) | no |  | A container element for S3 Storage Lens advanced data-protection metrics. |
| `DetailedStatusCodesMetrics` | [DetailedStatusCodesMetrics](shapes-1.md#detailedstatuscodesmetrics) | no |  | A container element for detailed status code metrics. |
| `AdvancedPerformanceMetrics` | [AdvancedPerformanceMetrics](shapes-1.md#advancedperformancemetrics) | no |  | A container element for S3 Storage Lens advanced performance metrics. |
| `StorageLensGroupLevel` | [StorageLensGroupLevel](shapes-2.md#storagelensgrouplevel) | no |  | A container element for S3 Storage Lens groups metrics. |

### ActivityMetrics

- Kind: structure
- The container element for Amazon S3 Storage Lens activity metrics. Activity metrics show details about how your storage is requested, such as requests (for example, All requests, Get requests, Put requests), bytes uploaded or downloaded, and errors.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | A container that indicates whether activity metrics are enabled. |

### AdvancedCostOptimizationMetrics

- Kind: structure
- The container element for Amazon S3 Storage Lens advanced cost-optimization metrics. Advanced cost-optimization metrics provide insights that you can use to manage and optimize your storage costs, for example, lifecycle rule counts for transitions, expirations, and incomplete multipart uploads.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | A container that indicates whether advanced cost-optimization metrics are enabled. |

### AdvancedDataProtectionMetrics

- Kind: structure
- The container element for Amazon S3 Storage Lens advanced data-protection metrics. Advanced data-protection metrics provide insights that you can use to perform audits and protect your data, for example replication rule counts within and across Regions.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | A container that indicates whether advanced data-protection metrics are enabled. |

### AdvancedPerformanceMetrics

- Kind: structure
- The container element for S3 Storage Lens advanced performance metrics. Advanced performance metrics provide insights into application performance, such as request efficiency and access patterns. These metrics help you optimize your S3 storage for both cost and performance by providing detailed analytics on how your applications interact with S3 resources.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | A container that indicates whether S3 Storage Lens advanced performance metrics are enabled. |

### AsyncErrorDetails

- Kind: structure
- Error details for the failed asynchronous operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no | length 0..1024 | A string that uniquely identifies the error condition. |
| `Message` | string | no | length 0..1024 | A generic description of the error condition in English. |
| `Resource` | string | no | length 0..1024 | The identifier of the resource associated with the error. |
| `RequestId` | string | no | length 0..1024 | The ID of the request associated with the error. |

### AsyncOperation

- Kind: structure
- A container for the information about an asynchronous operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | no |  | The time that the request was sent to the service. |
| `Operation` | [AsyncOperationName](shapes-1.md#asyncoperationname) | no |  | The specific operation for the asynchronous request. |
| `RequestTokenARN` | string | no | length 1..1024; pattern `^arn:.+$` | The request token associated with the request. |
| `RequestParameters` | [AsyncRequestParameters](shapes-1.md#asyncrequestparameters) | no |  | The parameters associated with the request. |
| `RequestStatus` | string | no |  | The current status of the request. |
| `ResponseDetails` | [AsyncResponseDetails](shapes-1.md#asyncresponsedetails) | no |  | The details of the response. |

### AsyncOperationName

- Kind: enum

| Value | Description |
|---|---|
| `CreateMultiRegionAccessPoint` |  |
| `DeleteMultiRegionAccessPoint` |  |
| `PutMultiRegionAccessPointPolicy` |  |

### AsyncRequestParameters

- Kind: structure
- A container for the request parameters associated with an asynchronous request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateMultiRegionAccessPointRequest` | [CreateMultiRegionAccessPointInput](shapes-1.md#createmultiregionaccesspointinput) | no |  | A container of the parameters for a [CreateMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateMultiRegionAccessPoint.html) request. |
| `DeleteMultiRegionAccessPointRequest` | [DeleteMultiRegionAccessPointInput](shapes-1.md#deletemultiregionaccesspointinput) | no |  | A container of the parameters for a [DeleteMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteMultiRegionAccessPoint.html) request. |
| `PutMultiRegionAccessPointPolicyRequest` | [PutMultiRegionAccessPointPolicyInput](shapes-1.md#putmultiregionaccesspointpolicyinput) | no |  | A container of the parameters for a [PutMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPoint.html) request. |

### AsyncResponseDetails

- Kind: structure
- A container for the response details that are returned when querying about an asynchronous request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionAccessPointDetails` | [MultiRegionAccessPointsAsyncResponse](shapes-1.md#multiregionaccesspointsasyncresponse) | no |  | The details for the Multi-Region Access Point. |
| `ErrorDetails` | [AsyncErrorDetails](shapes-1.md#asyncerrordetails) | no |  | Error details for an asynchronous request. |

### AwsLambdaTransformation

- Kind: structure
- Lambda function used to transform objects through an Object Lambda Access Point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | yes | length 1..1024; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?([a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) of the Lambda function. |
| `FunctionPayload` | string | no |  | Additional JSON that provides supplemental data to the Lambda function used to transform objects. |

### BadRequestException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### BucketAlreadyExists

- Kind: structure (error, client)
- The requested Outposts bucket name is not available. The bucket namespace is shared by all users of the Outposts in this Region. Select a different name and try again.

(no members)

### BucketAlreadyOwnedByYou

- Kind: structure (error, client)
- The Outposts bucket you tried to create already exists, and you own it.

(no members)

### BucketCannedACL

- Kind: enum

| Value | Description |
|---|---|
| `private` |  |
| `public-read` |  |
| `public-read-write` |  |
| `authenticated-read` |  |

### BucketLevel

- Kind: structure
- A container for the bucket-level configuration for Amazon S3 Storage Lens.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivityMetrics` | [ActivityMetrics](shapes-1.md#activitymetrics) | no |  | A container for the bucket-level activity metrics for S3 Storage Lens. |
| `PrefixLevel` | [PrefixLevel](shapes-1.md#prefixlevel) | no |  | A container for the prefix-level metrics for S3 Storage Lens. |
| `AdvancedCostOptimizationMetrics` | [AdvancedCostOptimizationMetrics](shapes-1.md#advancedcostoptimizationmetrics) | no |  | A container for bucket-level advanced cost-optimization metrics for S3 Storage Lens. |
| `AdvancedDataProtectionMetrics` | [AdvancedDataProtectionMetrics](shapes-1.md#advanceddataprotectionmetrics) | no |  | A container for bucket-level advanced data-protection metrics for S3 Storage Lens. |
| `DetailedStatusCodesMetrics` | [DetailedStatusCodesMetrics](shapes-1.md#detailedstatuscodesmetrics) | no |  | A container for bucket-level detailed status code metrics for S3 Storage Lens. |
| `AdvancedPerformanceMetrics` | [AdvancedPerformanceMetrics](shapes-1.md#advancedperformancemetrics) | no |  | A container for bucket-level advanced performance metrics for S3 Storage Lens. |

### BucketLocationConstraint

- Kind: enum

| Value | Description |
|---|---|
| `EU` |  |
| `eu-west-1` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `ap-south-1` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-northeast-1` |  |
| `sa-east-1` |  |
| `cn-north-1` |  |
| `eu-central-1` |  |

### BucketVersioningStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Suspended` |  |

### CloudWatchMetrics

- Kind: structure
- A container for enabling Amazon CloudWatch publishing for S3 Storage Lens metrics.<br>For more information about publishing S3 Storage Lens metrics to CloudWatch, see [Monitor S3 Storage Lens metrics in CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_view_metrics_cloudwatch.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | yes | model default `false` | A container that indicates whether CloudWatch publishing for S3 Storage Lens metrics is enabled. A value of `true` indicates that CloudWatch publishing for S3 Storage Lens metrics is enabled. |

### ComputeObjectChecksumAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `CRC32` |  |
| `CRC32C` |  |
| `CRC64NVME` |  |
| `MD5` |  |
| `SHA1` |  |
| `SHA256` |  |
| `SHA512` |  |
| `XXHASH64` |  |
| `XXHASH3` |  |
| `XXHASH128` |  |

### ComputeObjectChecksumType

- Kind: enum

| Value | Description |
|---|---|
| `FULL_OBJECT` |  |
| `COMPOSITE` |  |

### CreateBucketConfiguration

- Kind: structure
- The container for the bucket configuration.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationConstraint` | [BucketLocationConstraint](shapes-1.md#bucketlocationconstraint) | no |  | Specifies the Region where the bucket will be created. If you are creating a bucket on the US East (N. Virginia) Region (us-east-1), you do not need to specify the location.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |

### CreateMultiRegionAccessPointInput

- Kind: structure
- A container for the information associated with a [CreateMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateMultiRegionAccessPoint.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..50; pattern `^[a-z0-9][-a-z0-9]{1,48}[a-z0-9]$` | The name of the Multi-Region Access Point associated with this request. |
| `PublicAccessBlock` | [PublicAccessBlockConfiguration](shapes-1.md#publicaccessblockconfiguration) | no |  |  |
| `Regions` | list<[Region](shapes-1.md#region)> | yes |  | The buckets in different Regions that are associated with the Multi-Region Access Point. |

### Credentials

- Kind: structure
- The Amazon Web Services Security Token Service temporary credential that S3 Access Grants vends to grantees and client applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | no | sensitive | The unique access key ID of the Amazon Web Services STS temporary credential that S3 Access Grants vends to grantees and client applications. |
| `SecretAccessKey` | string | no | sensitive | The secret access key of the Amazon Web Services STS temporary credential that S3 Access Grants vends to grantees and client applications. |
| `SessionToken` | string | no | sensitive | The Amazon Web Services STS temporary credential that S3 Access Grants vends to grantees and client applications. |
| `Expiration` | timestamp | no |  | The expiration date and time of the temporary credential that S3 Access Grants vends to grantees and client applications. |

### DSSEKMSFilter

- Kind: structure
- A filter that returns objects that are encrypted by dual-layer server-side encryption with Amazon Web Services Key Management Service (KMS) keys (DSSE-KMS). You can further refine your filtering by optionally providing a KMS Key ARN to filter objects encrypted by a specific key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws[a-zA-Z0-9-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key to use for the filter to return objects that are encrypted by the specified key. For best performance, use keys in the same Region as the S3 Batch Operations job. |

### DeleteMarkerReplication

- Kind: structure
- Specifies whether S3 on Outposts replicates delete markers. If you specify a `Filter` element in your replication configuration, you must also include a `DeleteMarkerReplication` element. If your `Filter` includes a `Tag` element, the `DeleteMarkerReplication` element's `Status` child element must be set to `Disabled`, because S3 on Outposts does not support replicating delete markers for tag-based rules.<br>For more information about delete marker replication, see [How delete operations affect replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsReplication.html#outposts-replication-what-is-replicated) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DeleteMarkerReplicationStatus](shapes-1.md#deletemarkerreplicationstatus) | yes |  | Indicates whether to replicate delete markers. |

### DeleteMarkerReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### DeleteMultiRegionAccessPointInput

- Kind: structure
- A container for the information associated with a [DeleteMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteMultiRegionAccessPoint.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..50; pattern `^[a-z0-9][-a-z0-9]{1,48}[a-z0-9]$` | The name of the Multi-Region Access Point associated with this request. |

### Destination

- Kind: structure
- Specifies information about the replication destination bucket and its settings for an S3 on Outposts replication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Account` | string | no | length 0..64; pattern `^\d{12}$` | The destination bucket owner's account ID. |
| `Bucket` | string | yes |  | The Amazon Resource Name (ARN) of the access point for the destination bucket where you want S3 on Outposts to store the replication results. |
| `ReplicationTime` | [ReplicationTime](shapes-2.md#replicationtime) | no |  | A container that specifies S3 Replication Time Control (S3 RTC) settings, including whether S3 RTC is enabled and the time when all objects and operations on objects must be replicated. Must be specified together with a `Metrics` block.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `AccessControlTranslation` | [AccessControlTranslation](shapes-1.md#accesscontroltranslation) | no |  | Specify this property only in a cross-account scenario (where the source and destination bucket owners are not the same), and you want to change replica ownership to the Amazon Web Services account that owns the destination bucket. If this property is not specified in the replication configuration, the replicas are owned by same Amazon Web Services account that owns the source object.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A container that provides information about encryption. If `SourceSelectionCriteria` is specified, you must specify this element.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `Metrics` | [Metrics](shapes-1.md#metrics) | no |  | A container that specifies replication metrics-related settings. |
| `StorageClass` | [ReplicationStorageClass](shapes-2.md#replicationstorageclass) | no |  | The storage class to use when replicating objects. All objects stored on S3 on Outposts are stored in the `OUTPOSTS` storage class. S3 on Outposts uses the `OUTPOSTS` storage class to create the object replicas.<br>Note:<br>Values other than `OUTPOSTS` aren't supported by Amazon S3 on Outposts. |

### DetailedStatusCodesMetrics

- Kind: structure
- The container element for Amazon S3 Storage Lens detailed status code metrics. Detailed status code metrics generate metrics for HTTP status codes, such as `200 OK`, `403 Forbidden`, `503 Service Unavailable` and others.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | A container that indicates whether detailed status code metrics are enabled. |

### EncryptionConfiguration

- Kind: structure
- Specifies encryption-related information for an Amazon S3 bucket that is a destination for replicated objects. If you're specifying a customer managed KMS key, we recommend using a fully qualified KMS key ARN. If you use a KMS key alias instead, then KMS resolves the key within the requester’s account. This behavior can result in data that's encrypted with a KMS key that belongs to the requester, and not the bucket owner.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicaKmsKeyID` | string | no |  | Specifies the ID of the customer managed KMS key that's stored in Key Management Service (KMS) for the destination bucket. This ID is either the Amazon Resource Name (ARN) for the KMS key or the alias ARN for the KMS key. Amazon S3 uses this KMS key to encrypt replica objects. Amazon S3 supports only symmetric encryption KMS keys. For more information, see [Symmetric encryption KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#symmetric-cmks) in the Amazon Web Services Key Management Service Developer Guide. |

### EstablishedMultiRegionAccessPointPolicy

- Kind: structure
- The last established access control policy for a Multi-Region Access Point.<br>When you update the policy, the update is first listed as the proposed policy. After the update is finished and all Regions have been updated, the proposed policy is listed as the established policy. If both policies have the same version number, the proposed policy is the established policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | no |  | The details of the last established policy. |

### Exclude

- Kind: structure
- A container for what Amazon S3 Storage Lens will exclude.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Buckets` | list<string> | no |  | A container for the S3 Storage Lens bucket excludes. |
| `Regions` | list<string> | no |  | A container for the S3 Storage Lens Region excludes. |

### ExistingObjectReplication

- Kind: structure
- An optional configuration to replicate existing source bucket objects.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ExistingObjectReplicationStatus](shapes-1.md#existingobjectreplicationstatus) | yes |  | Specifies whether Amazon S3 replicates existing source bucket objects. |

### ExistingObjectReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ExpirationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### Format

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `Parquet` |  |

### GeneratedManifestEncryption

- Kind: structure
- The encryption configuration to use when storing the generated manifest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSES3` | [SSES3Encryption](shapes-2.md#sses3encryption) | no |  | Specifies the use of SSE-S3 to encrypt generated manifest objects. |
| `SSEKMS` | [SSEKMSEncryption](shapes-2.md#ssekmsencryption) | no |  | Configuration details on how SSE-KMS is used to encrypt generated manifest objects. |

### GeneratedManifestFormat

- Kind: enum

| Value | Description |
|---|---|
| `S3InventoryReport_CSV_20211130` |  |

### Grantee

- Kind: structure
- The user, group, role, or attribute to which you are granting access. The grantee can be an IAM user or role, a directory user or group, or an attribute. A directory user or group comes from your corporate directory. Your users can sign in through IAM Identity Center or through [IAM federation with trusted identity propagation (TIP)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html). IAM Identity Center instances use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). If your instance uses the legacy experience, associate it with your S3 Access Grants instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GranteeType` | [GranteeType](shapes-1.md#granteetype) | no |  | The type of the grantee to which access has been granted. It can be one of the following values:<br>- `IAM` - An IAM user or role.<br>- `DIRECTORY_USER` - A user from your corporate directory. The user can sign in through IAM Identity Center or through IAM federation with your external identity provider.<br>- `DIRECTORY_GROUP` - A group from your corporate directory. Group grants match users who sign in through IAM Identity Center. They also match users who sign in through IAM federation when the IAM identity provider is configured for [group-based access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html).<br>- `ATTRIBUTE` - A runtime claim that you map on your IAM identity provider, such as a department. The grant matches every user who signs in through IAM federation with this runtime claim and value. |
| `GranteeIdentifier` | string | no |  | The unique identifier of the `Grantee`. The format depends on the grantee type:<br>- `IAM` - The IAM Amazon Resource Name (ARN) of the user or role.<br>- `DIRECTORY_USER` - The user's name, or the ID that IAM Identity Center uses for the user, for example, `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. For IAM federation, the name is the subject that IAM sets from your identity provider token, for example, the user ID `00u1a2b3c4EXAMPLE`. For IAM Identity Center, the name is the user's username.<br>- `DIRECTORY_GROUP` - The group's display name in IAM Identity Center, for example, `finance-analysts`, or the group's IAM Identity Center ID.<br>- `ATTRIBUTE` - One runtime claim and its value, in the form `aws:TransactionContext/IdentityProvider/key=value`, for example, `aws:TransactionContext/IdentityProvider/department=Finance`. Each attribute grant contains one key and one value.<br>S3 Access Grants stores the identifier exactly as you enter it. It compares identifiers exactly, and the comparison is case sensitive. S3 Access Grants doesn't check that the user, group, or attribute exists when you create the grant.<br>User names can be up to 128 characters long. They can contain letters, numbers, spaces, and the characters `_ . : / = + - @`. Group names can be up to 128 characters long. They can contain any character that IAM Identity Center allows in a group display name, such as `R&D` or `Finance (EU)`. Attribute keys and values can each be up to 128 characters long. Both can contain letters, numbers, and the characters `_ . : / + - @`. Values can also contain spaces and `=`. As a best practice, use an immutable user ID from your identity provider instead of an email address. |

### GranteeType

- Kind: enum

| Value | Description |
|---|---|
| `DIRECTORY_USER` |  |
| `DIRECTORY_GROUP` |  |
| `IAM` |  |
| `ATTRIBUTE` |  |

### IdempotencyException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### Include

- Kind: structure
- A container for what Amazon S3 Storage Lens configuration includes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Buckets` | list<string> | no |  | A container for the S3 Storage Lens bucket includes. |
| `Regions` | list<string> | no |  | A container for the S3 Storage Lens Region includes. |

### InstanceScope

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `ALL` |  |

### IntAccessTiers

- Kind: structure
- The container for S3 Storage Lens Intelligent-Tiering access tier metrics. When enabled, S3 Storage Lens produces metrics for each individual S3 Intelligent-Tiering access tier instead of reporting a single aggregate value for the INTELLIGENT_TIERING storage class.<br>For more information about S3 Storage Lens, see [Assessing your storage activity and usage with S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | A container that indicates whether S3 Storage Lens Intelligent-Tiering access tier metrics are enabled. |

### InternalServiceException

- Kind: structure (error, server)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### InvalidNextTokenException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### InvalidRequestException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### JobDescriptor

- Kind: structure
- A container element for the job configuration and status information returned by a `Describe Job` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the specified job. |
| `ConfirmationRequired` | boolean | no |  | Indicates whether confirmation is required before Amazon S3 begins running the specified job. Confirmation is required only for jobs created through the Amazon S3 console. |
| `Description` | string | no | length 1..256 | The description for this job, if one was provided in this job's `Create Job` request. |
| `JobArn` | string | no | length 1..1024; pattern `^arn:[^:]+:s3:[a-zA-Z0-9\-]+:\d{12}:job\/` | The Amazon Resource Name (ARN) for this job. |
| `Status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the specified job. |
| `Manifest` | [JobManifest](shapes-1.md#jobmanifest) | no |  | The configuration information for the specified job's manifest object. |
| `Operation` | [JobOperation](shapes-1.md#joboperation) | no |  | The operation that the specified job is configured to run on the objects listed in the manifest. |
| `Priority` | integer | no | range 0..2147483647; model default `0` | The priority of the specified job. |
| `ProgressSummary` | [JobProgressSummary](shapes-1.md#jobprogresssummary) | no |  | Describes the total number of tasks that the specified job has run, the number of tasks that succeeded, and the number of tasks that failed. |
| `StatusUpdateReason` | string | no | length 1..256 | The reason for updating the job. |
| `FailureReasons` | list<[JobFailure](shapes-1.md#jobfailure)> | no |  | If the specified job failed, this field contains information describing the failure. |
| `Report` | [JobReport](shapes-1.md#jobreport) | no |  | Contains the configuration information for the job-completion report if you requested one in the `Create Job` request. |
| `CreationTime` | timestamp | no |  | A timestamp indicating when this job was created. |
| `TerminationDate` | timestamp | no |  | A timestamp indicating when this job terminated. A job's termination date is the date and time when it succeeded, failed, or was canceled. |
| `RoleArn` | string | no | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) for the Identity and Access Management (IAM) role assigned to run the tasks for this job. |
| `SuspendedDate` | timestamp | no |  | The timestamp when this job was suspended, if it has been suspended. |
| `SuspendedCause` | string | no | length 1..1024 | The reason why the specified job was suspended. A job is only suspended if you create it through the Amazon S3 console. When you create the job, it enters the `Suspended` state to await confirmation before running. After you confirm the job, it automatically exits the `Suspended` state. |
| `ManifestGenerator` | [JobManifestGenerator](shapes-1.md#jobmanifestgenerator) | no |  | The manifest generator that was used to generate a job manifest for this job. |
| `GeneratedManifestDescriptor` | [S3GeneratedManifestDescriptor](shapes-2.md#s3generatedmanifestdescriptor) | no |  | The attribute of the JobDescriptor containing details about the job's generated manifest. |

### JobFailure

- Kind: structure
- If this job failed, this element indicates why the job failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureCode` | string | no | length 1..64 | The failure code, if any, for the specified job. |
| `FailureReason` | string | no | length 1..256 | The failure reason, if any, for the specified job. |

### JobListDescriptor

- Kind: structure
- Contains the configuration and status information for a single job retrieved as part of a job list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the specified job. |
| `Description` | string | no | length 1..256 | The user-specified description that was included in the specified job's `Create Job` request. |
| `Operation` | [OperationName](shapes-1.md#operationname) | no |  | The operation that the specified job is configured to run on every object listed in the manifest. |
| `Priority` | integer | no | range 0..2147483647; model default `0` | The current priority for the specified job. |
| `Status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The specified job's current status. |
| `CreationTime` | timestamp | no |  | A timestamp indicating when the specified job was created. |
| `TerminationDate` | timestamp | no |  | A timestamp indicating when the specified job terminated. A job's termination date is the date and time when it succeeded, failed, or was canceled. |
| `ProgressSummary` | [JobProgressSummary](shapes-1.md#jobprogresssummary) | no |  | Describes the total number of tasks that the specified job has run, the number of tasks that succeeded, and the number of tasks that failed. |

### JobManifest

- Kind: structure
- Contains the configuration information for a job's manifest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Spec` | [JobManifestSpec](shapes-1.md#jobmanifestspec) | yes |  | Describes the format of the specified job's manifest. If the manifest is in CSV format, also describes the columns contained within the manifest. |
| `Location` | [JobManifestLocation](shapes-1.md#jobmanifestlocation) | yes |  | Contains the information required to locate the specified job's manifest. Manifests can't be imported from directory buckets. For more information, see [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html). |

### JobManifestFieldName

- Kind: enum

| Value | Description |
|---|---|
| `Ignore` |  |
| `Bucket` |  |
| `Key` |  |
| `VersionId` |  |

### JobManifestFormat

- Kind: enum

| Value | Description |
|---|---|
| `S3BatchOperations_CSV_20180820` |  |
| `S3InventoryReport_CSV_20161130` |  |

### JobManifestGenerator

- Kind: union
- Configures the type of the job's ManifestGenerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3JobManifestGenerator` | [S3JobManifestGenerator](shapes-2.md#s3jobmanifestgenerator) | no |  | The S3 job ManifestGenerator's configuration details. |

### JobManifestGeneratorFilter

- Kind: structure
- The filter used to describe a set of objects for the job's manifest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EligibleForReplication` | boolean | no |  | Include objects in the generated manifest only if they are eligible for replication according to the Replication configuration on the source bucket. |
| `CreatedAfter` | timestamp | no |  | If provided, the generated manifest includes only source bucket objects that were created after this time. |
| `CreatedBefore` | timestamp | no |  | If provided, the generated manifest includes only source bucket objects that were created before this time. |
| `ObjectReplicationStatuses` | list<[ReplicationStatus](shapes-1.md#replicationstatus)> | no |  | If provided, the generated manifest includes only source bucket objects that have one of the specified Replication statuses. |
| `KeyNameConstraint` | [KeyNameConstraint](shapes-1.md#keynameconstraint) | no |  | If provided, the generated manifest includes only source bucket objects whose object keys match the string constraints specified for `MatchAnyPrefix`, `MatchAnySuffix`, and `MatchAnySubstring`. |
| `ObjectSizeGreaterThanBytes` | long | no |  | If provided, the generated manifest includes only source bucket objects whose file size is greater than the specified number of bytes. |
| `ObjectSizeLessThanBytes` | long | no |  | If provided, the generated manifest includes only source bucket objects whose file size is less than the specified number of bytes. |
| `MatchAnyStorageClass` | list<[S3StorageClass](shapes-2.md#s3storageclass)> | no |  | If provided, the generated manifest includes only source bucket objects that are stored with the specified storage class. |
| `MatchAnyObjectEncryption` | list<[ObjectEncryptionFilter](shapes-1.md#objectencryptionfilter)> | no | length 1..1 | If provided, the generated object list includes only source bucket objects with the indicated server-side encryption type (SSE-S3, SSE-KMS, DSSE-KMS, SSE-C, or NOT-SSE). |

### JobManifestLocation

- Kind: structure
- Contains the information required to locate a manifest object. Manifests can't be imported from directory buckets. For more information, see [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectArn` | string | yes | length 1..2000; pattern `^arn:[^:]+:s3:` | The Amazon Resource Name (ARN) for a manifest object.<br>Important:<br>When you're using XML requests, you must replace special characters (such as carriage returns) in object keys with their equivalent XML entity codes. For more information, see [XML-related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints) in the Amazon S3 User Guide. |
| `ObjectVersionId` | string | no | length 1..2000 | The optional version ID to identify a specific version of the manifest object. |
| `ETag` | string | yes | length 1..1024 | The ETag for the specified manifest object. |

### JobManifestSpec

- Kind: structure
- Describes the format of a manifest. If the manifest is in CSV format, also describes the columns contained within the manifest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [JobManifestFormat](shapes-1.md#jobmanifestformat) | yes |  | Indicates which of the available formats the specified manifest uses. |
| `Fields` | list<[JobManifestFieldName](shapes-1.md#jobmanifestfieldname)> | no |  | If the specified manifest object is in the `S3BatchOperations_CSV_20180820` format, this element describes which columns contain the required data. |

### JobOperation

- Kind: structure
- The operation that you want this job to perform on every object listed in the manifest. For more information about the available operations, see [Operations](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-operations.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaInvoke` | [LambdaInvokeOperation](shapes-1.md#lambdainvokeoperation) | no |  | Directs the specified job to invoke an Lambda function on every object in the manifest. |
| `S3PutObjectCopy` | [S3CopyObjectOperation](shapes-2.md#s3copyobjectoperation) | no |  | Directs the specified job to run a PUT Copy object call on every object in the manifest. |
| `S3PutObjectAcl` | [S3SetObjectAclOperation](shapes-2.md#s3setobjectacloperation) | no |  | Directs the specified job to run a `PutObjectAcl` call on every object in the manifest.<br>Note:<br>This functionality is not supported by directory buckets. |
| `S3PutObjectTagging` | [S3SetObjectTaggingOperation](shapes-2.md#s3setobjecttaggingoperation) | no |  | Directs the specified job to run a PUT Object tagging call on every object in the manifest.<br>Note:<br>This functionality is not supported by directory buckets. |
| `S3DeleteObjectTagging` | [S3DeleteObjectTaggingOperation](shapes-2.md#s3deleteobjecttaggingoperation) | no |  | Directs the specified job to execute a DELETE Object tagging call on every object in the manifest.<br>Note:<br>This functionality is not supported by directory buckets. |
| `S3InitiateRestoreObject` | [S3InitiateRestoreObjectOperation](shapes-2.md#s3initiaterestoreobjectoperation) | no |  | Directs the specified job to initiate restore requests for every archived object in the manifest.<br>Note:<br>This functionality is not supported by directory buckets. |
| `S3PutObjectLegalHold` | [S3SetObjectLegalHoldOperation](shapes-2.md#s3setobjectlegalholdoperation) | no |  |  |
| `S3PutObjectRetention` | [S3SetObjectRetentionOperation](shapes-2.md#s3setobjectretentionoperation) | no |  |  |
| `S3ReplicateObject` | [S3ReplicateObjectOperation](shapes-2.md#s3replicateobjectoperation) | no |  | Directs the specified job to invoke `ReplicateObject` on every object in the job's manifest.<br>Note:<br>This functionality is not supported by directory buckets. |
| `S3ComputeObjectChecksum` | [S3ComputeObjectChecksumOperation](shapes-2.md#s3computeobjectchecksumoperation) | no |  | Directs the specified job to compute checksum values for every object in the manifest. |
| `S3UpdateObjectEncryption` | [S3UpdateObjectEncryptionOperation](shapes-2.md#s3updateobjectencryptionoperation) | no |  | Updates the server-side encryption type of an existing encrypted object in a general purpose bucket. You can use the `UpdateObjectEncryption` operation to change encrypted objects from server-side encryption with Amazon S3 managed keys (SSE-S3) to server-side encryption with Key Management Service (KMS) keys (SSE-KMS), or to apply S3 Bucket Keys. You can also use the `UpdateObjectEncryption` operation to change the customer-managed KMS key used to encrypt your data so that you can comply with custom key-rotation standards. |

### JobProgressSummary

- Kind: structure
- Describes the total number of tasks that the specified job has started, the number of tasks that succeeded, and the number of tasks that failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalNumberOfTasks` | long | no | range 0.. |  |
| `NumberOfTasksSucceeded` | long | no | range 0.. |  |
| `NumberOfTasksFailed` | long | no | range 0.. |  |
| `Timers` | [JobTimers](shapes-1.md#jobtimers) | no |  | The JobTimers attribute of a job's progress summary. |

### JobReport

- Kind: structure
- Contains the configuration parameters for a job-completion report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 1..128; pattern `^arn:[^:]+:s3:` | The Amazon Resource Name (ARN) for the bucket where specified job-completion report will be stored.<br>Note:<br>Directory buckets - Directory buckets aren't supported as a location for Batch Operations to store job completion reports. |
| `Format` | [JobReportFormat](shapes-1.md#jobreportformat) | no |  | The format of the specified job-completion report. |
| `Enabled` | boolean | yes | model default `false` | Indicates whether the specified job will generate a job-completion report. |
| `Prefix` | string | no | length 1..512 | An optional prefix to describe where in the specified bucket the job-completion report will be stored. Amazon S3 stores the job-completion report at `<prefix>/job-<job-id>/report.json`. |
| `ReportScope` | [JobReportScope](shapes-1.md#jobreportscope) | no |  | Indicates whether the job-completion report will include details of all tasks or only failed tasks. |
| `ExpectedBucketOwner` | string | no | length 0..64; pattern `^\d{12}$` | Lists the Amazon Web Services account ID that owns the target bucket, where the completion report is received. |

### JobReportFormat

- Kind: enum

| Value | Description |
|---|---|
| `Report_CSV_20180820` |  |

### JobReportScope

- Kind: enum

| Value | Description |
|---|---|
| `AllTasks` |  |
| `FailedTasksOnly` |  |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Cancelled` |  |
| `Cancelling` |  |
| `Complete` |  |
| `Completing` |  |
| `Failed` |  |
| `Failing` |  |
| `New` |  |
| `Paused` |  |
| `Pausing` |  |
| `Preparing` |  |
| `Ready` |  |
| `Suspended` |  |

### JobStatusException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### JobTimers

- Kind: structure
- Provides timing details for the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElapsedTimeInActiveSeconds` | long | no | range 0.. | Indicates the elapsed time in seconds the job has been in the Active job state. |

### KeyNameConstraint

- Kind: structure
- If provided, the generated manifest includes only source bucket objects whose object keys match the string constraints specified for `MatchAnyPrefix`, `MatchAnySuffix`, and `MatchAnySubstring`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchAnyPrefix` | list<string> | no |  | If provided, the generated manifest includes objects where the specified string appears at the start of the object key string. Each KeyNameConstraint filter accepts an array of strings with a length of 1 string. |
| `MatchAnySuffix` | list<string> | no |  | If provided, the generated manifest includes objects where the specified string appears at the end of the object key string. Each KeyNameConstraint filter accepts an array of strings with a length of 1 string. |
| `MatchAnySubstring` | list<string> | no |  | If provided, the generated manifest includes objects where the specified string appears anywhere within the object key string. Each KeyNameConstraint filter accepts an array of strings with a length of 1 string. |

### LambdaInvokeOperation

- Kind: structure
- Contains the configuration parameters for a `Lambda Invoke` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | no | length 1..1024; pattern `^(arn:(aws[a-zA-Z-]*)?:lambda:)?([a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_]+)(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The Amazon Resource Name (ARN) for the Lambda function that the specified job will invoke on every object in the manifest. |
| `InvocationSchemaVersion` | string | no | length 1..64 | Specifies the schema version for the payload that Batch Operations sends when invoking an Lambda function. Version `1.0` is the default. Version `2.0` is required when you use Batch Operations to invoke Lambda functions that act on directory buckets, or if you need to specify `UserArguments`. For more information, see [Automate object processing in Amazon S3 directory buckets with S3 Batch Operations and Lambda](https://aws.amazon.com/blogs/storage/automate-object-processing-in-amazon-s3-directory-buckets-with-s3-batch-operations-and-aws-lambda/) in the Amazon Web Services Storage Blog.<br>Important:<br>Ensure that your Lambda function code expects `InvocationSchemaVersion` 2.0 and uses bucket name rather than bucket ARN. If the `InvocationSchemaVersion` does not match what your Lambda function expects, your function might not work as expected.<br>Note:<br>Directory buckets - To initiate Amazon Web Services Lambda function to perform custom actions on objects in directory buckets, you must specify `2.0`. |
| `UserArguments` | map<string, string> | no | length 1..10 | Key-value pairs that are passed in the payload that Batch Operations sends when invoking an Lambda function. You must specify `InvocationSchemaVersion` 2.0 for `LambdaInvoke` operations that include `UserArguments`. For more information, see [Automate object processing in Amazon S3 directory buckets with S3 Batch Operations and Lambda](https://aws.amazon.com/blogs/storage/automate-object-processing-in-amazon-s3-directory-buckets-with-s3-batch-operations-and-aws-lambda/) in the Amazon Web Services Storage Blog. |

### LifecycleConfiguration

- Kind: structure
- The container for the Outposts bucket lifecycle configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[LifecycleRule](shapes-1.md#lifecyclerule)> | no |  | A lifecycle rule for individual objects in an Outposts bucket. |

### LifecycleExpiration

- Kind: structure
- The container of the Outposts bucket lifecycle expiration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | Indicates at what date the object is to be deleted. Should be in GMT ISO 8601 format. |
| `Days` | integer | no | model default `0` | Indicates the lifetime, in days, of the objects that are subject to the rule. The value must be a non-zero positive integer. |
| `ExpiredObjectDeleteMarker` | boolean | no | model default `false` | Indicates whether Amazon S3 will remove a delete marker with no noncurrent versions. If set to true, the delete marker will be expired. If set to false, the policy takes no action. This cannot be specified with Days or Date in a Lifecycle Expiration Policy. To learn more about delete markers, see [Working with delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeleteMarker.html). |

### LifecycleRule

- Kind: structure
- The container for the Outposts bucket lifecycle rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expiration` | [LifecycleExpiration](shapes-1.md#lifecycleexpiration) | no |  | Specifies the expiration for the lifecycle of the object in the form of date, days and, whether the object has a delete marker. |
| `ID` | string | no |  | Unique identifier for the rule. The value cannot be longer than 255 characters. |
| `Filter` | [LifecycleRuleFilter](shapes-1.md#lifecyclerulefilter) | no |  | The container for the filter of lifecycle rule. |
| `Status` | [ExpirationStatus](shapes-1.md#expirationstatus) | yes |  | If 'Enabled', the rule is currently being applied. If 'Disabled', the rule is not currently being applied. |
| `Transitions` | list<[Transition](shapes-2.md#transition)> | no |  | Specifies when an Amazon S3 object transitions to a specified storage class.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `NoncurrentVersionTransitions` | list<[NoncurrentVersionTransition](shapes-1.md#noncurrentversiontransition)> | no |  | Specifies the transition rule for the lifecycle rule that describes when noncurrent objects transition to a specific storage class. If your bucket is versioning-enabled (or versioning is suspended), you can set this action to request that Amazon S3 transition noncurrent object versions to a specific storage class at a set period in the object's lifetime.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `NoncurrentVersionExpiration` | [NoncurrentVersionExpiration](shapes-1.md#noncurrentversionexpiration) | no |  | The noncurrent version expiration of the lifecycle rule. |
| `AbortIncompleteMultipartUpload` | [AbortIncompleteMultipartUpload](shapes-1.md#abortincompletemultipartupload) | no |  | Specifies the days since the initiation of an incomplete multipart upload that Amazon S3 waits before permanently removing all parts of the upload. For more information, see [Aborting Incomplete Multipart Uploads Using a Bucket Lifecycle Configuration](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuoverview.html#mpu-abort-incomplete-mpu-lifecycle-config) in the Amazon S3 User Guide. |

### LifecycleRuleAndOperator

- Kind: structure
- The container for the Outposts bucket lifecycle rule and operator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | Prefix identifying one or more objects to which the rule applies. |
| `Tags` | list<[S3Tag](shapes-2.md#s3tag)> | no |  | All of these tags must exist in the object's tag set in order for the rule to apply. |
| `ObjectSizeGreaterThan` | long | no |  | The non-inclusive minimum object size for the lifecycle rule. Setting this property to 7 means the rule applies to objects with a size that is greater than 7. |
| `ObjectSizeLessThan` | long | no |  | The non-inclusive maximum object size for the lifecycle rule. Setting this property to 77 means the rule applies to objects with a size that is less than 77. |

### LifecycleRuleFilter

- Kind: structure
- The container for the filter of the lifecycle rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | Prefix identifying one or more objects to which the rule applies.<br>Important:<br>When you're using XML requests, you must replace special characters (such as carriage returns) in object keys with their equivalent XML entity codes. For more information, see [XML-related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints) in the Amazon S3 User Guide. |
| `Tag` | [S3Tag](shapes-2.md#s3tag) | no |  |  |
| `And` | [LifecycleRuleAndOperator](shapes-1.md#lifecycleruleandoperator) | no |  | The container for the `AND` condition for the lifecycle rule. |
| `ObjectSizeGreaterThan` | long | no |  | Minimum object size to which the rule applies. |
| `ObjectSizeLessThan` | long | no |  | Maximum object size to which the rule applies. |

### ListAccessGrantEntry

- Kind: structure
- Information about the access grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | no |  | The date and time when you created the S3 Access Grants instance. |
| `AccessGrantId` | string | no | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the access grant. S3 Access Grants auto-generates this ID when you create the access grant. |
| `AccessGrantArn` | string | no | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/grant/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the access grant. |
| `Grantee` | [Grantee](shapes-1.md#grantee) | no |  | The user, group, role, or attribute to which you are granting access. The grantee can be an IAM user or role, a directory user or group, or an attribute. A directory user or group comes from your corporate directory. Your users can sign in through IAM Identity Center or through [IAM federation with trusted identity propagation (TIP)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html). IAM Identity Center instances use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). If your instance uses the legacy experience, associate it with your S3 Access Grants instance. |
| `Permission` | [Permission](shapes-1.md#permission) | no |  | The type of access granted to your S3 data, which can be set to one of the following values:<br>- `READ` – Grant read-only access to the S3 data.<br>- `WRITE` – Grant write-only access to the S3 data.<br>- `READWRITE` – Grant both read and write access to the S3 data. |
| `AccessGrantsLocationId` | string | no | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |
| `AccessGrantsLocationConfiguration` | [AccessGrantsLocationConfiguration](shapes-1.md#accessgrantslocationconfiguration) | no |  | The configuration options of the grant location. The grant location is the S3 path to the data to which you are granting access. |
| `GrantScope` | string | no | length 1..2000; pattern `^.+$` | The S3 path of the data to which you are granting access. It is the result of appending the `Subprefix` to the location scope. |
| `ApplicationArn` | string | no | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | The Amazon Resource Name (ARN) of an Amazon Web Services IAM Identity Center application associated with your Identity Center instance. If the grant includes an application ARN, the grantee can only access the S3 data through this application.<br>Grants with an application ARN match only users who sign in through an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation. |

### ListAccessGrantsInstanceEntry

- Kind: structure
- Information about the S3 Access Grants instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessGrantsInstanceId` | string | no | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the S3 Access Grants instance. The ID is `default`. You can have one S3 Access Grants instance per Region per account. |
| `AccessGrantsInstanceArn` | string | no | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the S3 Access Grants instance. |
| `CreatedAt` | timestamp | no |  | The date and time when you created the S3 Access Grants instance. |
| `IdentityCenterArn` | string | no | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$`; deprecated: IdentityCenterArn has been deprecated. Use IdentityCenterInstanceArn or IdentityCenterApplicationArn. | If you associated your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance, this field returns the Amazon Resource Name (ARN) of the IAM Identity Center instance application; a subresource of the original Identity Center instance. S3 Access Grants creates this Identity Center application for the specific S3 Access Grants instance. |
| `IdentityCenterInstanceArn` | string | no | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$` | The Amazon Resource Name (ARN) of the Amazon Web Services IAM Identity Center instance that you are associating with your S3 Access Grants instance. An IAM Identity Center instance is your corporate identity directory that you added to the IAM Identity Center. You can use the [ListInstances](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListInstances.html) API operation to retrieve a list of your Identity Center instances and their ARNs. |
| `IdentityCenterApplicationArn` | string | no | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | If you associated your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance, this field returns the Amazon Resource Name (ARN) of the IAM Identity Center instance application; a subresource of the original Identity Center instance. S3 Access Grants creates this Identity Center application for the specific S3 Access Grants instance. |

### ListAccessGrantsLocationsEntry

- Kind: structure
- A container for information about the registered location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | no |  | The date and time when you registered the location. |
| `AccessGrantsLocationId` | string | no | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |
| `AccessGrantsLocationArn` | string | no | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/location/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the registered location. |
| `LocationScope` | string | no | length 1..2000; pattern `^.+$` | The S3 path to the location that you are registering. The location scope can be the default S3 location `s3://`, the S3 path to a bucket `s3://<bucket>`, or the S3 path to a bucket and prefix `s3://<bucket>/<prefix>`. A prefix in S3 is a string of characters at the beginning of an object key name used to organize the objects that you store in your S3 buckets. For example, object key names that start with the `engineering/` prefix or object key names that start with the `marketing/campaigns/` prefix. |
| `IAMRoleArn` | string | no | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the IAM role for the registered location. S3 Access Grants assumes this role to manage access to the registered location. |

### ListCallerAccessGrantsEntry

- Kind: structure
- Part of `ListCallerAccessGrantsResult`. Each entry includes the permission level (READ, WRITE, or READWRITE) and the grant scope of the access grant. Each entry also includes the ARN of the S3 Access Grants instance in which the grant was created. If the grant also includes an application ARN, the grantee can only access the S3 data through this application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Permission` | [Permission](shapes-1.md#permission) | no |  | The type of permission granted, which can be one of the following values:<br>- `READ` - Grants read-only access to the S3 data.<br>- `WRITE` - Grants write-only access to the S3 data.<br>- `READWRITE` - Grants both read and write access to the S3 data. |
| `GrantScope` | string | no | length 1..2000; pattern `^.+$` | The S3 path of the data to which you have been granted access. |
| `ApplicationArn` | string | no | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | The Amazon Resource Name (ARN) of an Amazon Web Services IAM Identity Center application associated with your Identity Center instance. If the grant includes an application ARN, the grantee can only access the S3 data through this application.<br>Grants with an application ARN match only users who sign in through an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation. |
| `AccessGrantsInstanceArn` | string | no | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the S3 Access Grants instance in which the grant was created. |

### ListStorageLensConfigurationEntry

- Kind: structure
- Part of `ListStorageLensConfigurationResult`. Each entry includes the description of the S3 Storage Lens configuration, its home Region, whether it is enabled, its Amazon Resource Name (ARN), and config ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | A container for the S3 Storage Lens configuration ID. |
| `StorageLensArn` | string | yes | length 1..1024; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:storage\-lens\/` | The ARN of the S3 Storage Lens configuration. This property is read-only. |
| `HomeRegion` | string | yes | length 5..30; pattern `^[a-z0-9\-]+$` | A container for the S3 Storage Lens home Region. Your metrics data is stored and retained in your designated S3 Storage Lens home Region. |
| `IsEnabled` | boolean | no | model default `false` | A container for whether the S3 Storage Lens configuration is enabled. This property is required. |

### ListStorageLensGroupEntry

- Kind: structure
- Each entry contains a Storage Lens group that exists in the specified home Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | Contains the name of the Storage Lens group that exists in the specified home Region. |
| `StorageLensGroupArn` | string | yes | length 4..1024; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:storage\-lens\-group\/` | Contains the Amazon Resource Name (ARN) of the Storage Lens group. This property is read-only. |
| `HomeRegion` | string | yes | length 5..30; pattern `^[a-z0-9\-]+$` | Contains the Amazon Web Services Region where the Storage Lens group was created. |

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

### MatchObjectAge

- Kind: structure
- A filter condition that specifies the object age range of included objects in days. Only integers are supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DaysGreaterThan` | integer | no | model default `0` | Specifies the maximum object age in days. Must be a positive whole number, greater than the minimum object age and less than or equal to 2,147,483,647. |
| `DaysLessThan` | integer | no | model default `0` | Specifies the minimum object age in days. The value must be a positive whole number, greater than 0 and less than or equal to 2,147,483,647. |

### MatchObjectSize

- Kind: structure
- A filter condition that specifies the object size range of included objects in bytes. Only integers are supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BytesGreaterThan` | long | no | model default `0` | Specifies the minimum object size in Bytes. The value must be a positive number, greater than 0 and less than 50 TB. |
| `BytesLessThan` | long | no | model default `0` | Specifies the maximum object size in Bytes. The value must be a positive number, greater than the minimum object size and less than 50 TB. |

### Metrics

- Kind: structure
- A container that specifies replication metrics-related settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MetricsStatus](shapes-1.md#metricsstatus) | yes |  | Specifies whether replication metrics are enabled. |
| `EventThreshold` | [ReplicationTimeValue](shapes-2.md#replicationtimevalue) | no |  | A container that specifies the time threshold for emitting the `s3:Replication:OperationMissedThreshold` event.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |

### MetricsStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### MultiRegionAccessPointPolicyDocument

- Kind: structure
- The Multi-Region Access Point access control policy.<br>When you update the policy, the update is first listed as the proposed policy. After the update is finished and all Regions have been updated, the proposed policy is listed as the established policy. If both policies have the same version number, the proposed policy is the established policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Established` | [EstablishedMultiRegionAccessPointPolicy](shapes-1.md#establishedmultiregionaccesspointpolicy) | no |  | The last established policy for the Multi-Region Access Point. |
| `Proposed` | [ProposedMultiRegionAccessPointPolicy](shapes-1.md#proposedmultiregionaccesspointpolicy) | no |  | The proposed policy for the Multi-Region Access Point. |

### MultiRegionAccessPointRegionalResponse

- Kind: structure
- Status information for a single Multi-Region Access Point Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64 | The name of the Region in the Multi-Region Access Point. |
| `RequestStatus` | string | no |  | The current status of the Multi-Region Access Point in this Region. |

### MultiRegionAccessPointReport

- Kind: structure
- A collection of statuses for a Multi-Region Access Point in the various Regions it supports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..50; pattern `^[a-z0-9][-a-z0-9]{1,48}[a-z0-9]$` | The name of the Multi-Region Access Point. |
| `Alias` | string | no | length 0..63; pattern `^[a-z][a-z0-9]*[.]mrap$` | The alias for the Multi-Region Access Point. For more information about the distinction between the name and the alias of an Multi-Region Access Point, see [Rules for naming Amazon S3 Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CreatingMultiRegionAccessPoints.html#multi-region-access-point-naming). |
| `CreatedAt` | timestamp | no |  | When the Multi-Region Access Point create request was received. |
| `PublicAccessBlock` | [PublicAccessBlockConfiguration](shapes-1.md#publicaccessblockconfiguration) | no |  |  |
| `Status` | [MultiRegionAccessPointStatus](shapes-1.md#multiregionaccesspointstatus) | no |  | The current status of the Multi-Region Access Point.<br>`CREATING` and `DELETING` are temporary states that exist while the request is propagating and being completed. If a Multi-Region Access Point has a status of `PARTIALLY_CREATED`, you can retry creation or send a request to delete the Multi-Region Access Point. If a Multi-Region Access Point has a status of `PARTIALLY_DELETED`, you can retry a delete request to finish the deletion of the Multi-Region Access Point. |
| `Regions` | list<[RegionReport](shapes-1.md#regionreport)> | no |  | A collection of the Regions and buckets associated with the Multi-Region Access Point. |

### MultiRegionAccessPointRoute

- Kind: structure
- A structure for a Multi-Region Access Point that indicates where Amazon S3 traffic can be routed. Routes can be either active or passive. Active routes can process Amazon S3 requests through the Multi-Region Access Point, but passive routes are not eligible to process Amazon S3 requests.<br>Each route contains the Amazon S3 bucket name and the Amazon Web Services Region that the bucket is located in. The route also includes the `TrafficDialPercentage` value, which shows whether the bucket and Region are active (indicated by a value of `100`) or passive (indicated by a value of `0`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 3..255 | The name of the Amazon S3 bucket for which you'll submit a routing configuration change. Either the `Bucket` or the `Region` value must be provided. If both are provided, the bucket must be in the specified Region. |
| `Region` | string | no | length 1..64 | The Amazon Web Services Region to which you'll be submitting a routing configuration change. Either the `Bucket` or the `Region` value must be provided. If both are provided, the bucket must be in the specified Region. |
| `TrafficDialPercentage` | integer | yes | range 0..100 | The traffic state for the specified bucket or Amazon Web Services Region.<br>A value of `0` indicates a passive state, which means that no new traffic will be routed to the Region.<br>A value of `100` indicates an active state, which means that traffic will be routed to the specified Region.<br>When the routing configuration for a Region is changed from active to passive, any in-progress operations (uploads, copies, deletes, and so on) to the formerly active Region will continue to run to until a final success or failure status is reached.<br>If all Regions in the routing configuration are designated as passive, you'll receive an `InvalidRequest` error. |

### MultiRegionAccessPointStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `INCONSISTENT_ACROSS_REGIONS` |  |
| `CREATING` |  |
| `PARTIALLY_CREATED` |  |
| `PARTIALLY_DELETED` |  |
| `DELETING` |  |

### MultiRegionAccessPointsAsyncResponse

- Kind: structure
- The Multi-Region Access Point details that are returned when querying about an asynchronous request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Regions` | list<[MultiRegionAccessPointRegionalResponse](shapes-1.md#multiregionaccesspointregionalresponse)> | no |  | A collection of status information for the different Regions that a Multi-Region Access Point supports. |

### NetworkOrigin

- Kind: enum

| Value | Description |
|---|---|
| `Internet` |  |
| `VPC` |  |

### NoSuchPublicAccessBlockConfiguration

- Kind: structure (error, client, HTTP 404)
- Amazon S3 throws this exception if you make a `GetPublicAccessBlock` request against an account that doesn't have a `PublicAccessBlockConfiguration` set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoncurrentVersionExpiration

- Kind: structure
- The container of the noncurrent version expiration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoncurrentDays` | integer | no | model default `0` | Specifies the number of days an object is noncurrent before Amazon S3 can perform the associated action. For information about the noncurrent days calculations, see [How Amazon S3 Calculates When an Object Became Noncurrent](https://docs.aws.amazon.com/AmazonS3/latest/dev/intro-lifecycle-rules.html#non-current-days-calculations) in the Amazon S3 User Guide. |
| `NewerNoncurrentVersions` | integer | no |  | Specifies how many noncurrent versions S3 on Outposts will retain. If there are this many more recent noncurrent versions, S3 on Outposts will take the associated action. For more information about noncurrent versions, see [Lifecycle configuration elements](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html) in the Amazon S3 User Guide. |

### NoncurrentVersionTransition

- Kind: structure
- The container for the noncurrent version transition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoncurrentDays` | integer | no | model default `0` | Specifies the number of days an object is noncurrent before Amazon S3 can perform the associated action. For information about the noncurrent days calculations, see [How Amazon S3 Calculates How Long an Object Has Been Noncurrent](https://docs.aws.amazon.com/AmazonS3/latest/dev/intro-lifecycle-rules.html#non-current-days-calculations) in the Amazon S3 User Guide. |
| `StorageClass` | [TransitionStorageClass](shapes-2.md#transitionstorageclass) | no |  | The class of storage used to store the object. |

### NotFoundException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### NotSSEFilter

- Kind: structure
- A filter that returns objects that aren't server-side encrypted.

(no members)

### ObjectEncryption

- Kind: structure
- The updated server-side encryption type for this object. The `UpdateObjectEncryption` operation supports the SSE-KMS encryption type.<br>Valid Values: `SSEKMS`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSEKMS` | [S3UpdateObjectEncryptionSSEKMS](shapes-2.md#s3updateobjectencryptionssekms) | no |  | Specifies to update the object encryption type to server-side encryption with Key Management Service (KMS) keys (SSE-KMS). |

### ObjectEncryptionFilter

- Kind: union
- An optional filter for the S3JobManifestGenerator that identifies the subset of objects by encryption type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSES3` | [SSES3Filter](shapes-2.md#sses3filter) | no |  | Filters for objects that are encrypted by server-side encryption with Amazon S3 managed keys (SSE-S3). |
| `SSEKMS` | [SSEKMSFilter](shapes-2.md#ssekmsfilter) | no |  | Filters for objects that are encrypted by server-side encryption with Amazon Web Services Key Management Service (KMS) keys (SSE-KMS). |
| `DSSEKMS` | [DSSEKMSFilter](shapes-1.md#dssekmsfilter) | no |  | Filters for objects that are encrypted by dual-layer server-side encryption with Amazon Web Services Key Management Service (KMS) keys (DSSE-KMS). |
| `SSEC` | [SSECFilter](shapes-2.md#ssecfilter) | no |  | Filters for objects that are encrypted by server-side encryption with customer-provided keys (SSE-C). |
| `NOTSSE` | [NotSSEFilter](shapes-1.md#notssefilter) | no |  | Filters for objects that are not encrypted by server-side encryption. |

### ObjectLambdaAccessPoint

- Kind: structure
- An access point with an attached Lambda function used to access transformed data from an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point. |
| `ObjectLambdaAccessPointArn` | string | no | length 1..2048; pattern `^arn:[^:]+:s3-object-lambda:[^:]*:\d{12}:accesspoint/` | Specifies the ARN for the Object Lambda Access Point. |
| `Alias` | [ObjectLambdaAccessPointAlias](shapes-1.md#objectlambdaaccesspointalias) | no |  | The alias of the Object Lambda Access Point. |

### ObjectLambdaAccessPointAlias

- Kind: structure
- The alias of an Object Lambda Access Point. For more information, see [How to use a bucket-style alias for your S3 bucket Object Lambda Access Point](https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-use.html#ol-access-points-alias).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | length 3..63; pattern `^[0-9a-z\\-]{3,63}$` | The alias value of the Object Lambda Access Point. |
| `Status` | [ObjectLambdaAccessPointAliasStatus](shapes-1.md#objectlambdaaccesspointaliasstatus) | no | length 2..16 | The status of the Object Lambda Access Point alias. If the status is `PROVISIONING`, the Object Lambda Access Point is provisioning the alias and the alias is not ready for use yet. If the status is `READY`, the Object Lambda Access Point alias is successfully provisioned and ready for use. |

### ObjectLambdaAccessPointAliasStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `READY` |  |

### ObjectLambdaAllowedFeature

- Kind: enum

| Value | Description |
|---|---|
| `GetObject-Range` |  |
| `GetObject-PartNumber` |  |
| `HeadObject-Range` |  |
| `HeadObject-PartNumber` |  |

### ObjectLambdaConfiguration

- Kind: structure
- A configuration used when creating an Object Lambda Access Point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportingAccessPoint` | string | yes | length 1..2048; pattern `^arn:[^:]+:s3:[^:]*:\d{12}:accesspoint/` | Standard access point associated with the Object Lambda Access Point. |
| `CloudWatchMetricsEnabled` | boolean | no | model default `false` | A container for whether the CloudWatch metrics configuration is enabled. |
| `AllowedFeatures` | list<[ObjectLambdaAllowedFeature](shapes-1.md#objectlambdaallowedfeature)> | no |  | A container for allowed features. Valid inputs are `GetObject-Range`, `GetObject-PartNumber`, `HeadObject-Range`, and `HeadObject-PartNumber`. |
| `TransformationConfigurations` | list<[ObjectLambdaTransformationConfiguration](shapes-1.md#objectlambdatransformationconfiguration)> | yes |  | A container for transformation configurations for an Object Lambda Access Point. |

### ObjectLambdaContentTransformation

- Kind: union
- A container for AwsLambdaTransformation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsLambda` | [AwsLambdaTransformation](shapes-1.md#awslambdatransformation) | no |  | A container for an Lambda function. |

### ObjectLambdaTransformationConfiguration

- Kind: structure
- A configuration used when creating an Object Lambda Access Point transformation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<[ObjectLambdaTransformationConfigurationAction](shapes-1.md#objectlambdatransformationconfigurationaction)> | yes |  | A container for the action of an Object Lambda Access Point configuration. Valid inputs are `GetObject`, `ListObjects`, `HeadObject`, and `ListObjectsV2`. |
| `ContentTransformation` | [ObjectLambdaContentTransformation](shapes-1.md#objectlambdacontenttransformation) | yes |  | A container for the content transformation of an Object Lambda Access Point configuration. |

### ObjectLambdaTransformationConfigurationAction

- Kind: enum

| Value | Description |
|---|---|
| `GetObject` |  |
| `HeadObject` |  |
| `ListObjects` |  |
| `ListObjectsV2` |  |

### OperationName

- Kind: enum

| Value | Description |
|---|---|
| `LambdaInvoke` |  |
| `S3PutObjectCopy` |  |
| `S3PutObjectAcl` |  |
| `S3PutObjectTagging` |  |
| `S3DeleteObjectTagging` |  |
| `S3InitiateRestoreObject` |  |
| `S3PutObjectLegalHold` |  |
| `S3PutObjectRetention` |  |
| `S3ReplicateObject` |  |
| `S3ComputeObjectChecksum` |  |
| `S3UpdateObjectEncryption` |  |

### OutputSchemaVersion

- Kind: enum

| Value | Description |
|---|---|
| `V_1` |  |

### OwnerOverride

- Kind: enum

| Value | Description |
|---|---|
| `Destination` |  |

### Permission

- Kind: enum

| Value | Description |
|---|---|
| `READ` |  |
| `WRITE` |  |
| `READWRITE` |  |

### PolicyStatus

- Kind: structure
- Indicates whether this access point policy is public. For more information about how Amazon S3 evaluates policies to determine whether they are public, see [The Meaning of "Public"](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html#access-control-block-public-access-policy-status) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsPublic` | boolean | no | model default `false` |  |

### PrefixLevel

- Kind: structure
- A container for the prefix-level configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageMetrics` | [PrefixLevelStorageMetrics](shapes-1.md#prefixlevelstoragemetrics) | yes |  | A container for the prefix-level storage metrics for S3 Storage Lens. |

### PrefixLevelStorageMetrics

- Kind: structure
- A container for the prefix-level storage metrics for S3 Storage Lens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | no | model default `false` | A container for whether prefix-level storage metrics are enabled. |
| `SelectionCriteria` | [SelectionCriteria](shapes-2.md#selectioncriteria) | no |  |  |

### Privilege

- Kind: enum

| Value | Description |
|---|---|
| `Minimal` |  |
| `Default` |  |

### ProposedMultiRegionAccessPointPolicy

- Kind: structure
- The proposed access control policy for the Multi-Region Access Point.<br>When you update the policy, the update is first listed as the proposed policy. After the update is finished and all Regions have been updated, the proposed policy is listed as the established policy. If both policies have the same version number, the proposed policy is the established policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | no |  | The details of the proposed policy. |

### PublicAccessBlockConfiguration

- Kind: structure
- The `PublicAccessBlock` configuration that you want to apply to this Amazon S3 account. You can enable the configuration options in any combination. For more information about when Amazon S3 considers a bucket or object public, see [The Meaning of "Public"](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html#access-control-block-public-access-policy-status) in the Amazon S3 User Guide.<br>This data type is not supported for Amazon S3 on Outposts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockPublicAcls` | boolean | no | model default `false` | Specifies whether Amazon S3 should block public access control lists (ACLs) for buckets in this account. Setting this element to `TRUE` causes the following behavior:<br>- `PutBucketAcl` and `PutObjectAcl` calls fail if the specified ACL is public.<br>- PUT Object calls fail if the request includes a public ACL.<br>- PUT Bucket calls fail if the request includes a public ACL.<br>Enabling this setting doesn't affect existing policies or ACLs.<br>This property is not supported for Amazon S3 on Outposts. |
| `IgnorePublicAcls` | boolean | no | model default `false` | Specifies whether Amazon S3 should ignore public ACLs for buckets in this account. Setting this element to `TRUE` causes Amazon S3 to ignore all public ACLs on buckets in this account and any objects that they contain.<br>Enabling this setting doesn't affect the persistence of any existing ACLs and doesn't prevent new public ACLs from being set.<br>This property is not supported for Amazon S3 on Outposts. |
| `BlockPublicPolicy` | boolean | no | model default `false` | Specifies whether Amazon S3 should block public bucket policies for buckets in this account. Setting this element to `TRUE` causes Amazon S3 to reject calls to PUT Bucket policy if the specified bucket policy allows public access.<br>Enabling this setting doesn't affect existing bucket policies.<br>This property is not supported for Amazon S3 on Outposts. |
| `RestrictPublicBuckets` | boolean | no | model default `false` | Specifies whether Amazon S3 should restrict public bucket policies for buckets in this account. Setting this element to `TRUE` restricts access to buckets with public policies to only Amazon Web Services service principals and authorized users within this account.<br>Enabling this setting doesn't affect previously stored bucket policies, except that public and cross-account access within any public bucket policy, including non-public delegation to specific accounts, is blocked.<br>This property is not supported for Amazon S3 on Outposts. |

### PutMultiRegionAccessPointPolicyInput

- Kind: structure
- A container for the information associated with a [PutMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPoint.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..50; pattern `^[a-z0-9][-a-z0-9]{1,48}[a-z0-9]$` | The name of the Multi-Region Access Point associated with the request. |
| `Policy` | string | yes |  | The policy details for the `PutMultiRegionAccessPoint` request. |

### Region

- Kind: structure
- A Region that supports a Multi-Region Access Point as well as the associated bucket for the Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..255 | The name of the associated bucket for the Region. |
| `BucketAccountId` | string | no | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the Amazon S3 bucket that's associated with this Multi-Region Access Point. |

### RegionReport

- Kind: structure
- A combination of a bucket and Region that's part of a Multi-Region Access Point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 3..255 | The name of the bucket. |
| `Region` | string | no | length 1..64 | The name of the Region. |
| `BucketAccountId` | string | no | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the Amazon S3 bucket that's associated with this Multi-Region Access Point. |

### RegionalBucket

- Kind: structure
- The container for the regional bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..255 |  |
| `BucketArn` | string | no | length 4..128 | The Amazon Resource Name (ARN) for the regional bucket. |
| `PublicAccessBlockEnabled` | boolean | yes | model default `false` |  |
| `CreationDate` | timestamp | yes |  | The creation date of the regional bucket |
| `OutpostId` | string | no | length 1..64 | The Outposts ID of the regional bucket. |

### ReplicaModifications

- Kind: structure
- A filter that you can use to specify whether replica modification sync is enabled. S3 on Outposts replica modification sync can help you keep object metadata synchronized between replicas and source objects. By default, S3 on Outposts replicates metadata from the source objects to the replicas only. When replica modification sync is enabled, S3 on Outposts replicates metadata changes made to the replica copies back to the source object, making the replication bidirectional.<br>To replicate object metadata modifications on replicas, you can specify this element and set the `Status` of this element to `Enabled`.<br>Note:<br>You must enable replica modification sync on the source and destination buckets to replicate replica metadata changes between the source and the replicas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ReplicaModificationsStatus](shapes-1.md#replicamodificationsstatus) | yes |  | Specifies whether S3 on Outposts replicates modifications to object metadata on replicas. |

### ReplicaModificationsStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ReplicationConfiguration

- Kind: structure
- A container for one or more replication rules. A replication configuration must have at least one rule and you can add up to 100 rules. The maximum size of a replication configuration is 128 KB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Role` | string | yes |  | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that S3 on Outposts assumes when replicating objects. For information about S3 replication on Outposts configuration, see [Setting up replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/outposts-replication-how-setup.html) in the Amazon S3 User Guide. |
| `Rules` | list<[ReplicationRule](shapes-1.md#replicationrule)> | yes |  | A container for one or more replication rules. A replication configuration must have at least one rule and can contain an array of 100 rules at the most. |

### ReplicationRule

- Kind: structure
- Specifies which S3 on Outposts objects to replicate and where to store the replicas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ID` | string | no |  | A unique identifier for the rule. The maximum value is 255 characters. |
| `Priority` | integer | no |  | The priority indicates which rule has precedence whenever two or more replication rules conflict. S3 on Outposts attempts to replicate objects according to all replication rules. However, if there are two or more rules with the same destination Outposts bucket, then objects will be replicated according to the rule with the highest priority. The higher the number, the higher the priority.<br>For more information, see [Creating replication rules on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-between-outposts.html) in the Amazon S3 User Guide. |
| `Prefix` | string | no | deprecated: Prefix has been deprecated | An object key name prefix that identifies the object or objects to which the rule applies. The maximum prefix length is 1,024 characters. To include all objects in an Outposts bucket, specify an empty string.<br>Important:<br>When you're using XML requests, you must replace special characters (such as carriage returns) in object keys with their equivalent XML entity codes. For more information, see [XML-related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints) in the Amazon S3 User Guide. |
| `Filter` | [ReplicationRuleFilter](shapes-1.md#replicationrulefilter) | no |  | A filter that identifies the subset of objects to which the replication rule applies. A `Filter` element must specify exactly one `Prefix`, `Tag`, or `And` child element. |
| `Status` | [ReplicationRuleStatus](shapes-1.md#replicationrulestatus) | yes |  | Specifies whether the rule is enabled. |
| `SourceSelectionCriteria` | [SourceSelectionCriteria](shapes-2.md#sourceselectioncriteria) | no |  | A container that describes additional filters for identifying the source Outposts objects that you want to replicate. You can choose to enable or disable the replication of these objects. |
| `ExistingObjectReplication` | [ExistingObjectReplication](shapes-1.md#existingobjectreplication) | no |  | An optional configuration to replicate existing source bucket objects.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `Destination` | [Destination](shapes-1.md#destination) | yes |  | A container for information about the replication destination and its configurations. |
| `DeleteMarkerReplication` | [DeleteMarkerReplication](shapes-1.md#deletemarkerreplication) | no |  | Specifies whether S3 on Outposts replicates delete markers. If you specify a `Filter` element in your replication configuration, you must also include a `DeleteMarkerReplication` element. If your `Filter` includes a `Tag` element, the `DeleteMarkerReplication` element's `Status` child element must be set to `Disabled`, because S3 on Outposts doesn't support replicating delete markers for tag-based rules.<br>For more information about delete marker replication, see [How delete operations affect replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsReplication.html#outposts-replication-what-is-replicated) in the Amazon S3 User Guide. |
| `Bucket` | string | yes |  | The Amazon Resource Name (ARN) of the access point for the source Outposts bucket that you want S3 on Outposts to replicate the objects from. |

### ReplicationRuleAndOperator

- Kind: structure
- A container for specifying rule filters. The filters determine the subset of objects to which the rule applies. This element is required only if you specify more than one filter.<br>For example:<br>- If you specify both a `Prefix` and a `Tag` filter, wrap these filters in an `And` element.<br>- If you specify a filter based on multiple tags, wrap the `Tag` elements in an `And` element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | An object key name prefix that identifies the subset of objects that the rule applies to. |
| `Tags` | list<[S3Tag](shapes-2.md#s3tag)> | no |  | An array of tags that contain key and value pairs. |

### ReplicationRuleFilter

- Kind: structure
- A filter that identifies the subset of objects to which the replication rule applies. A `Filter` element must specify exactly one `Prefix`, `Tag`, or `And` child element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | An object key name prefix that identifies the subset of objects that the rule applies to.<br>Important:<br>When you're using XML requests, you must replace special characters (such as carriage returns) in object keys with their equivalent XML entity codes. For more information, see [XML-related object key constraints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-xml-related-constraints) in the Amazon S3 User Guide. |
| `Tag` | [S3Tag](shapes-2.md#s3tag) | no |  |  |
| `And` | [ReplicationRuleAndOperator](shapes-1.md#replicationruleandoperator) | no |  | A container for specifying rule filters. The filters determine the subset of objects that the rule applies to. This element is required only if you specify more than one filter. For example:<br>- If you specify both a `Prefix` and a `Tag` filter, wrap these filters in an `And` element.<br>- If you specify a filter based on multiple tags, wrap the `Tag` elements in an `And` element. |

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
| `COMPLETED` |  |
| `FAILED` |  |
| `REPLICA` |  |
| `NONE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `ListAccessGrantsInstanceEntry`: `IdentityCenterArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IdentityCenterArn has been deprecated. Use IdentityCenterInstanceArn or IdentityCenterApplicationArn.").
- Deprecated: members of the data type `ReplicationRule`: `Prefix` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Prefix has been deprecated").
- Corrected from the official docs: the model documentation of `AsyncRequestParameters.PutMultiRegionAccessPointPolicyRequest` says "A container of the parameters for a PutMultiRegionAccessPoint request."; the operation is `PutMultiRegionAccessPointPolicy` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html), whose request body carries this structure as `Details`; the model has no operation `PutMultiRegionAccessPoint`, and the linked page https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPoint.html returns 404 (checked 2026-12-02). The API Reference repeats the model text. The Amazon S3 API Reference (PutMultiRegionAccessPointPolicy) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html, retrieved 2026-12-02) states "Associates an access control policy with the specified Multi-Region Access Point.". The table keeps the model text.
- Source inconsistency: the model documentation of `MatchObjectAge.DaysGreaterThan` says "Specifies the maximum object age in days."; the Amazon S3 User Guide (Creating a Storage Lens group) (https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-create.html, retrieved 2026-12-02) states "This group has an object age filter that specifies the age range as `30` to `90` days."; the same example sets `.daysGreaterThan(30)` and `.daysLessThan(90)` in the Java code, so `DaysGreaterThan` is the minimum age and `DaysLessThan` the maximum, as the model's own `StorageLensGroupFilter.MatchObjectAge` says ("object age range (minimum and maximum number of days)"). The API Reference page for `MatchObjectAge` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_MatchObjectAge.html) repeats the model text. The table keeps the model text.
- Source inconsistency: the model documentation of `MatchObjectAge.DaysLessThan` says "Specifies the minimum object age in days."; the Amazon S3 User Guide (Creating a Storage Lens group) (https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-create.html, retrieved 2026-12-02) states "This group has an object age filter that specifies the age range as `30` to `90` days."; the same example sets `.daysGreaterThan(30)` and `.daysLessThan(90)` in the Java code, so `DaysGreaterThan` is the minimum age and `DaysLessThan` the maximum, as the model's own `StorageLensGroupFilter.MatchObjectAge` says ("object age range (minimum and maximum number of days)"). The API Reference page for `MatchObjectAge` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_MatchObjectAge.html) repeats the model text. The table keeps the model text.
- Corrected from the official docs: the model documentation of `PutMultiRegionAccessPointPolicyInput` says "A container for the information associated with a PutMultiRegionAccessPoint request."; the operation is `PutMultiRegionAccessPointPolicy` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html), whose request body carries this structure as `Details`; the model has no operation `PutMultiRegionAccessPoint`, and the linked page https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPoint.html returns 404 (checked 2026-12-02). The API Reference repeats the model text. The Amazon S3 API Reference (PutMultiRegionAccessPointPolicy) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html, retrieved 2026-12-02) states "Associates an access control policy with the specified Multi-Region Access Point.". The table keeps the model text.
- Corrected from the official docs: the model documentation of `PutMultiRegionAccessPointPolicyInput.Policy` says "The policy details for the PutMultiRegionAccessPoint request."; the operation is `PutMultiRegionAccessPointPolicy` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html), whose request body carries this structure as `Details`; the model has no operation `PutMultiRegionAccessPoint`, and the linked page https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPoint.html returns 404 (checked 2026-12-02). The API Reference repeats the model text. The Amazon S3 API Reference (PutMultiRegionAccessPointPolicy) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html, retrieved 2026-12-02) states "Associates an access control policy with the specified Multi-Region Access Point.". The table keeps the model text.

## Related

- [README](README.md)
