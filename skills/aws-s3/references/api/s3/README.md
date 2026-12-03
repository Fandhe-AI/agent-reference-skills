# Amazon Simple Storage Service API (s3)

| Name | Description | Path |
|---|---|---|
| `AbortMultipartUpload` | This operation aborts a multipart upload. | [operations-1.md](operations-1.md#abortmultipartupload) |
| `CompleteMultipartUpload` | Completes a multipart upload by assembling previously uploaded parts. | [operations-1.md](operations-1.md#completemultipartupload) |
| `CopyObject` | Creates a copy of an object that is already stored in Amazon S3. | [operations-1.md](operations-1.md#copyobject) |
| `CreateBucket` | Creates a new S3 bucket. | [operations-1.md](operations-1.md#createbucket) |
| `CreateBucketMetadataConfiguration` | Creates an S3 Metadata V2 metadata configuration for a general purpose bucket. | [operations-1.md](operations-1.md#createbucketmetadataconfiguration) |
| `CreateBucketMetadataTableConfiguration` | If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your ... | [operations-1.md](operations-1.md#createbucketmetadatatableconfiguration) |
| `CreateMultipartUpload` | This action initiates a multipart upload and returns an upload ID. | [operations-1.md](operations-1.md#createmultipartupload) |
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
| `GetBucketEncryption` | Returns the default encryption configuration for an Amazon S3 bucket. | [operations-2.md](operations-2.md#getbucketencryption) |
| `GetBucketIntelligentTieringConfiguration` | Gets the S3 Intelligent-Tiering configuration from the specified bucket. | [operations-2.md](operations-2.md#getbucketintelligenttieringconfiguration) |
| `GetBucketInventoryConfiguration` | Returns an S3 Inventory configuration (identified by the inventory configuration ID) from the bucket. | [operations-2.md](operations-2.md#getbucketinventoryconfiguration) |
| `GetBucketLifecycleConfiguration` | Returns the lifecycle configuration information set on the bucket. | [operations-2.md](operations-2.md#getbucketlifecycleconfiguration) |
| `GetBucketLocation` | Returns the Region the bucket resides in. | [operations-2.md](operations-2.md#getbucketlocation) |
| `GetBucketLogging` | Returns the logging status of a bucket and the permissions users have to view and modify that status. | [operations-2.md](operations-2.md#getbucketlogging) |
| `GetBucketMetadataConfiguration` | Retrieves the S3 Metadata configuration for a general purpose bucket. | [operations-2.md](operations-2.md#getbucketmetadataconfiguration) |
| `GetBucketMetadataTableConfiguration` | If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your ... | [operations-2.md](operations-2.md#getbucketmetadatatableconfiguration) |
| `GetBucketMetricsConfiguration` | Gets a metrics configuration (specified by the metrics configuration ID) from the bucket. | [operations-2.md](operations-2.md#getbucketmetricsconfiguration) |
| `GetBucketNotificationConfiguration` | Returns the notification configuration of a bucket. | [operations-2.md](operations-2.md#getbucketnotificationconfiguration) |
| `GetBucketOwnershipControls` | Retrieves `OwnershipControls` for an Amazon S3 bucket. | [operations-2.md](operations-2.md#getbucketownershipcontrols) |
| `GetBucketPolicy` | Returns the policy of a specified bucket. | [operations-2.md](operations-2.md#getbucketpolicy) |
| `GetBucketPolicyStatus` | Retrieves the policy status for an Amazon S3 bucket, indicating whether the bucket is public. | [operations-2.md](operations-2.md#getbucketpolicystatus) |
| `GetBucketReplication` | Returns the replication configuration of a bucket. | [operations-2.md](operations-2.md#getbucketreplication) |
| `GetBucketRequestPayment` | Returns the request payment configuration of a bucket. | [operations-2.md](operations-2.md#getbucketrequestpayment) |
| `GetBucketTagging` | Returns the tag set associated with the general purpose bucket. | [operations-2.md](operations-2.md#getbuckettagging) |
| `GetBucketVersioning` | Returns the versioning state of a bucket. | [operations-2.md](operations-2.md#getbucketversioning) |
| `GetBucketWebsite` | Returns the website configuration for a bucket. | [operations-2.md](operations-2.md#getbucketwebsite) |
| `GetObject` | Retrieves an object from Amazon S3. | [operations-2.md](operations-2.md#getobject) |
| `GetObjectAcl` | Returns the access control list (ACL) of an object. | [operations-2.md](operations-2.md#getobjectacl) |
| `GetObjectAnnotation` | Retrieves an annotation from an Amazon S3 object. | [operations-2.md](operations-2.md#getobjectannotation) |
| `GetObjectAttributes` | Retrieves all of the metadata from an object without returning the object itself. | [operations-2.md](operations-2.md#getobjectattributes) |
| `GetObjectLegalHold` | Gets an object's current legal hold status. | [operations-2.md](operations-2.md#getobjectlegalhold) |
| `GetObjectLockConfiguration` | Gets the Object Lock configuration for a bucket. | [operations-2.md](operations-2.md#getobjectlockconfiguration) |
| `GetObjectRetention` | Retrieves an object's retention settings. | [operations-2.md](operations-2.md#getobjectretention) |
| `GetObjectTagging` | Returns the tag-set of an object. | [operations-2.md](operations-2.md#getobjecttagging) |
| `GetObjectTorrent` | Returns torrent files from a bucket. | [operations-2.md](operations-2.md#getobjecttorrent) |
| `GetPart` | Retrieves a single part of an in-progress or completed multipart upload. | [operations-2.md](operations-2.md#getpart) |
| `GetPublicAccessBlock` | Retrieves the `PublicAccessBlock` configuration for an Amazon S3 bucket. | [operations-2.md](operations-2.md#getpublicaccessblock) |
| `HeadBucket` | You can use this operation to determine if a bucket exists and if you have permission to access it. | [operations-2.md](operations-2.md#headbucket) |
| `HeadObject` | The `HEAD` operation retrieves metadata from an object without returning the object itself. | [operations-2.md](operations-2.md#headobject) |
| `ListBucketAnalyticsConfigurations` | Lists the analytics configurations for the bucket. | [operations-2.md](operations-2.md#listbucketanalyticsconfigurations) |
| `ListBucketIntelligentTieringConfigurations` | Lists the S3 Intelligent-Tiering configuration from the specified bucket. | [operations-2.md](operations-2.md#listbucketintelligenttieringconfigurations) |
| `ListBucketInventoryConfigurations` | Returns a list of S3 Inventory configurations for the bucket. | [operations-2.md](operations-2.md#listbucketinventoryconfigurations) |
| `ListBucketMetricsConfigurations` | Lists the metrics configurations for the bucket. | [operations-2.md](operations-2.md#listbucketmetricsconfigurations) |
| `ListBuckets` | Returns a list of all buckets owned by the authenticated sender of the request. | [operations-2.md](operations-2.md#listbuckets) |
| `ListDirectoryBuckets` | Returns a list of all Amazon S3 directory buckets owned by the authenticated sender of the request. | [operations-2.md](operations-2.md#listdirectorybuckets) |
| `ListMultipartUploads` | This operation lists in-progress multipart uploads in a bucket. | [operations-3.md](operations-3.md#listmultipartuploads) |
| `ListObjectAnnotations` | Lists the annotations attached to an Amazon S3 object. | [operations-3.md](operations-3.md#listobjectannotations) |
| `ListObjectVersions` | Returns metadata about all versions of the objects in a bucket. | [operations-3.md](operations-3.md#listobjectversions) |
| `ListObjects` | Returns some or all (up to 1,000) of the objects in a bucket. | [operations-3.md](operations-3.md#listobjects) |
| `ListObjectsV2` | Returns some or all (up to 1,000) of the objects in a bucket with each request. | [operations-3.md](operations-3.md#listobjectsv2) |
| `ListParts` | Lists the parts that have been uploaded for a specific multipart upload. | [operations-3.md](operations-3.md#listparts) |
| `PutBucketAbac` | Sets the attribute-based access control (ABAC) property of the general purpose bucket. | [operations-3.md](operations-3.md#putbucketabac) |
| `PutBucketAccelerateConfiguration` | Sets the accelerate configuration of an existing bucket. | [operations-3.md](operations-3.md#putbucketaccelerateconfiguration) |
| `PutBucketAcl` | Sets the permissions on an existing bucket using access control lists (ACL). | [operations-3.md](operations-3.md#putbucketacl) |
| `PutBucketAnalyticsConfiguration` | Sets an analytics configuration for the bucket (specified by the analytics configuration ID). | [operations-3.md](operations-3.md#putbucketanalyticsconfiguration) |
| `PutBucketCors` | Sets the `cors` configuration for your bucket. | [operations-3.md](operations-3.md#putbucketcors) |
| `PutBucketDefaultStorageClass` | Sets the default storage class of the general purpose bucket. | [operations-3.md](operations-3.md#putbucketdefaultstorageclass) |
| `PutBucketEncryption` | This operation configures default encryption and Amazon S3 Bucket Keys for an existing bucket. | [operations-3.md](operations-3.md#putbucketencryption) |
| `PutBucketIntelligentTieringConfiguration` | Puts a S3 Intelligent-Tiering configuration to the specified bucket. | [operations-3.md](operations-3.md#putbucketintelligenttieringconfiguration) |
| `PutBucketInventoryConfiguration` | This implementation of the `PUT` action adds an S3 Inventory configuration (identified by the inventory ID) to the ... | [operations-3.md](operations-3.md#putbucketinventoryconfiguration) |
| `PutBucketLifecycleConfiguration` | Creates a new lifecycle configuration for the bucket or replaces an existing lifecycle configuration. | [operations-3.md](operations-3.md#putbucketlifecycleconfiguration) |
| `PutBucketLogging` | Set the logging parameters for a bucket and to specify permissions for who can view and modify the logging parameters. | [operations-3.md](operations-3.md#putbucketlogging) |
| `PutBucketMetricsConfiguration` | Sets a metrics configuration (specified by the metrics configuration ID) for the bucket. | [operations-3.md](operations-3.md#putbucketmetricsconfiguration) |
| `PutBucketNotificationConfiguration` | Enables notifications of specified events for a bucket. | [operations-3.md](operations-3.md#putbucketnotificationconfiguration) |
| `PutBucketOwnershipControls` | Creates or modifies `OwnershipControls` for an Amazon S3 bucket. | [operations-3.md](operations-3.md#putbucketownershipcontrols) |
| `PutBucketPolicy` | Applies an Amazon S3 bucket policy to an Amazon S3 bucket. | [operations-3.md](operations-3.md#putbucketpolicy) |
| `PutBucketReplication` | Creates a replication configuration or replaces an existing one. | [operations-3.md](operations-3.md#putbucketreplication) |
| `PutBucketRequestPayment` | Sets the request payment configuration for a bucket. | [operations-3.md](operations-3.md#putbucketrequestpayment) |
| `PutBucketTagging` | Sets the tags for a general purpose bucket if attribute based access control (ABAC) is not enabled for the bucket. | [operations-3.md](operations-3.md#putbuckettagging) |
| `PutBucketVersioning` | Sets the versioning state of an existing bucket. | [operations-3.md](operations-3.md#putbucketversioning) |
| `PutBucketWebsite` | Sets the configuration of the website that is specified in the `website` subresource. | [operations-3.md](operations-3.md#putbucketwebsite) |
| `PutObject` | Adds an object to a bucket. | [operations-3.md](operations-3.md#putobject) |
| `PutObjectAcl` | Uses the acl subresource to set the access control list (ACL) permissions for a new or existing object in an S3 bucket. | [operations-3.md](operations-3.md#putobjectacl) |
| `PutObjectAnnotation` | Attaches an annotation to an Amazon S3 object. | [operations-4.md](operations-4.md#putobjectannotation) |
| `PutObjectLegalHold` | Applies a legal hold configuration to the specified object. | [operations-4.md](operations-4.md#putobjectlegalhold) |
| `PutObjectLockConfiguration` | Places an Object Lock configuration on the specified bucket. | [operations-4.md](operations-4.md#putobjectlockconfiguration) |
| `PutObjectRetention` | Places an Object Retention configuration on an object. | [operations-4.md](operations-4.md#putobjectretention) |
| `PutObjectTagging` | Sets the supplied tag-set to an object that already exists in a bucket. | [operations-4.md](operations-4.md#putobjecttagging) |
| `PutPublicAccessBlock` | Creates or modifies the `PublicAccessBlock` configuration for an Amazon S3 bucket. | [operations-4.md](operations-4.md#putpublicaccessblock) |
| `RenameObject` | Renames an existing object in a directory bucket that uses the S3 Express One Zone storage class. | [operations-4.md](operations-4.md#renameobject) |
| `RestoreObject` | Restores an archived copy of an object back into Amazon S3 (not supported for Amazon S3 on Outposts). | [operations-4.md](operations-4.md#restoreobject) |
| `SelectObjectContent` | This action filters the contents of an Amazon S3 object based on a simple structured query language (SQL) statement. | [operations-4.md](operations-4.md#selectobjectcontent) |
| `UpdateBucketMetadataAnnotationTableConfiguration` | Updates the annotation table configuration for an Amazon S3 bucket's metadata configuration. | [operations-4.md](operations-4.md#updatebucketmetadataannotationtableconfiguration) |
| `UpdateBucketMetadataInventoryTableConfiguration` | Enables or disables a live inventory table for an S3 Metadata configuration on a general purpose bucket. | [operations-4.md](operations-4.md#updatebucketmetadatainventorytableconfiguration) |
| `UpdateBucketMetadataJournalTableConfiguration` | Enables or disables journal table record expiration for an S3 Metadata configuration on a general purpose bucket. | [operations-4.md](operations-4.md#updatebucketmetadatajournaltableconfiguration) |
| `UpdateObjectEncryption` | Updates the server-side encryption type of an existing encrypted object in a general purpose bucket. | [operations-4.md](operations-4.md#updateobjectencryption) |
| `UploadPart` | Uploads a part in a multipart upload. | [operations-4.md](operations-4.md#uploadpart) |
| `UploadPartCopy` | Uploads a part by copying data from an existing object as data source. | [operations-4.md](operations-4.md#uploadpartcopy) |
| `WriteGetObjectResponse` | Passes transformed objects to a `GetObject` operation when using Object Lambda access points. | [operations-4.md](operations-4.md#writegetobjectresponse) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `s3`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `s3`. | [shapes-2.md](shapes-2.md) |
