# Amazon Simple Storage Service API (s3)

| Name | Description | Path |
|---|---|---|
| `AbortMultipartUpload` | This operation aborts a multipart upload. | [operations-1.md](operations-1.md#abortmultipartupload) |
| `CompleteMultipartUpload` | Completes a multipart upload by assembling previously uploaded parts. | [operations-1.md](operations-1.md#completemultipartupload) |
| `CopyObject` | Creates a copy of an object that is already stored in Amazon S3. | [operations-1.md](operations-1.md#copyobject) |
| `CreateBucket` | Creates a new S3 bucket. | [operations-1.md](operations-1.md#createbucket) |
| `CreateBucketMetadataConfiguration` | Creates an S3 Metadata V2 metadata configuration for a general purpose bucket. | [operations-1.md](operations-1.md#createbucketmetadataconfiguration) |
| `CreateBucketMetadataTableConfiguration` | If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your ... | [operations-1.md](operations-1.md#createbucketmetadatatableconfiguration) |
| `CreateMultipartUpload` | This change affects the following Amazon Web Services Regions: US East (N. | [operations-1.md](operations-1.md#createmultipartupload) |
| `CreateSession` | Creates a session that establishes temporary security credentials to support fast authentication and authorization for ... | [operations-1.md](operations-1.md#createsession) |
| `DeleteBucket` | Deletes the S3 bucket. | [operations-1.md](operations-1.md#deletebucket) |
| `DeleteBucketAnalyticsConfiguration` | Deletes an analytics configuration for the bucket (specified by the analytics configuration ID). | [operations-1.md](operations-1.md#deletebucketanalyticsconfiguration) |
| `DeleteBucketCors` | Deletes the `cors` configuration information set for the bucket. | [operations-1.md](operations-1.md#deletebucketcors) |
| `DeleteBucketEncryption` | This implementation of the DELETE action resets the default encryption for the bucket as server-side encryption with ... | [operations-1.md](operations-1.md#deletebucketencryption) |
| `DeleteBucketIntelligentTieringConfiguration` | Deletes the S3 Intelligent-Tiering configuration from the specified bucket. | [operations-1.md](operations-1.md#deletebucketintelligenttieringconfiguration) |
| `DeleteBucketInventoryConfiguration` | Deletes an S3 Inventory configuration (identified by the inventory ID) from the bucket. | [operations-1.md](operations-1.md#deletebucketinventoryconfiguration) |
| `DeleteBucketLifecycle` | Deletes the lifecycle configuration from the specified bucket. | [operations-1.md](operations-1.md#deletebucketlifecycle) |
| `DeleteBucketMetadataConfiguration` | Deletes an S3 Metadata configuration from a general purpose bucket. | [operations-1.md](operations-1.md#deletebucketmetadataconfiguration) |
| `DeleteBucketMetadataTableConfiguration` | If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your ... | [operations-1.md](operations-1.md#deletebucketmetadatatableconfiguration) |
| `DeleteBucketMetricsConfiguration` | Deletes a metrics configuration for the Amazon CloudWatch request metrics (specified by the metrics configuration ID) ... | [operations-1.md](operations-1.md#deletebucketmetricsconfiguration) |
| `DeleteBucketOwnershipControls` | Removes `OwnershipControls` for an Amazon S3 bucket. | [operations-1.md](operations-1.md#deletebucketownershipcontrols) |
| `DeleteBucketPolicy` | Deletes the policy of a specified bucket. | [operations-1.md](operations-1.md#deletebucketpolicy) |
| `DeleteBucketReplication` | Deletes the replication configuration from the bucket. | [operations-1.md](operations-1.md#deletebucketreplication) |
| `DeleteBucketTagging` | Deletes tags from the general purpose bucket if attribute based access control (ABAC) is not enabled for the bucket. | [operations-1.md](operations-1.md#deletebuckettagging) |
| `DeleteBucketWebsite` | This action removes the website configuration for a bucket. | [operations-1.md](operations-1.md#deletebucketwebsite) |
| `DeleteObject` | Removes an object from a bucket. | [operations-1.md](operations-1.md#deleteobject) |
| `DeleteObjectAnnotation` | Deletes a specific annotation from an Amazon S3 object. | [operations-1.md](operations-1.md#deleteobjectannotation) |
| `DeleteObjectTagging` | Removes the entire tag set from the specified object. | [operations-1.md](operations-1.md#deleteobjecttagging) |
| `DeleteObjects` | This operation enables you to delete multiple objects from a bucket using a single HTTP request. | [operations-1.md](operations-1.md#deleteobjects) |
| `DeletePublicAccessBlock` | Removes the `PublicAccessBlock` configuration for an Amazon S3 bucket. | [operations-1.md](operations-1.md#deletepublicaccessblock) |
| `GetBucketAbac` | Returns the attribute-based access control (ABAC) property of the general purpose bucket. | [operations-1.md](operations-1.md#getbucketabac) |
| `GetBucketAccelerateConfiguration` | This implementation of the GET action uses the `accelerate` subresource to return the Transfer Acceleration state of a ... | [operations-1.md](operations-1.md#getbucketaccelerateconfiguration) |
| `GetBucketAcl` | This implementation of the `GET` action uses the `acl` subresource to return the access control list (ACL) of a bucket. | [operations-1.md](operations-1.md#getbucketacl) |
| `GetBucketAnalyticsConfiguration` | This implementation of the GET action returns an analytics configuration (identified by the analytics configuration ID) ... | [operations-1.md](operations-1.md#getbucketanalyticsconfiguration) |
| `GetBucketCors` | Returns the Cross-Origin Resource Sharing (CORS) configuration information set for the bucket. | [operations-1.md](operations-1.md#getbucketcors) |
| `GetBucketDefaultStorageClass` | Returns the default storage class of the general purpose bucket. | [operations-1.md](operations-1.md#getbucketdefaultstorageclass) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `s3`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `s3`. | [shapes-2.md](shapes-2.md) |
