---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json
---

# Amazon Simple Storage Service operations (s3) (part 2/4)

## Signature / Usage

Operations of `s3` (sdkId `S3`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetBucketEncryption`

- Returns the default encryption configuration for an Amazon S3 bucket. By default, all buckets have a default encryption configuration that uses server-side encryption with Amazon S3 managed keys (SSE-S3). This operation also returns the [BucketKeyEnabled](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ServerSideEncryptionRule.html#AmazonS3-Type-ServerSideEncryptionRule-BucketKeyEnabled) and [BlockedEncryptionTypes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ServerSideEncryptionRule.html#AmazonS3-Type-ServerSideEncryptionRule-BlockedEncryptionTypes) statuses.<br>Note:<br>- General purpose buckets - For information about the bucket default encryption feature, see [Amazon S3 Bucket Default Encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html) in the Amazon S3 User Guide.<br>- Directory buckets - For directory buckets, there are only two supported options for server-side encryption: SSE-S3 and SSE-KMS. For information about the default encryption configuration in directory buckets, see [Setting default server-side encryption behavior for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-bucket-encryption.html).<br>Permissions<br>- General purpose bucket permissions - The `s3:GetEncryptionConfiguration` permission is required in a policy. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:GetEncryptionConfiguration` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>The following operations are related to `GetBucketEncryption`:<br>- [PutBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketEncryption.html)<br>- [DeleteBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketEncryption.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?encryption` (success 200)
- CLI: `aws s3api get-bucket-encryption`
- boto3: `get_bucket_encryption` (client `s3`)
- IAM actions: `s3:GetEncryptionConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:GetEncryptionConfiguration`

Request (`GetBucketEncryptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket from which the server-side encryption configuration is retrieved.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response (`GetBucketEncryptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServerSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) | payload |  |  |

### `GetBucketIntelligentTieringConfiguration`

- Note:<br>This operation is not supported for directory buckets.<br>Gets the S3 Intelligent-Tiering configuration from the specified bucket.<br>The S3 Intelligent-Tiering storage class is designed to optimize storage costs by automatically moving data to the most cost-effective storage access tier, without performance impact or operational overhead. S3 Intelligent-Tiering delivers automatic cost savings in three low latency and high throughput access tiers. To get the lowest storage cost on data that can be accessed in minutes to hours, you can choose to activate additional archiving capabilities.<br>The S3 Intelligent-Tiering storage class is the ideal storage class for data with unknown, changing, or unpredictable access patterns, independent of object size or retention period. If the size of an object is less than 128 KB, it is not monitored and not eligible for auto-tiering. Smaller objects can be stored, but they are always charged at the Frequent Access tier rates in the S3 Intelligent-Tiering storage class.<br>For more information, see [Storage class for automatically optimizing frequently and infrequently accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html#sc-dynamic-data-access).<br>Operations related to `GetBucketIntelligentTieringConfiguration` include:<br>- [DeleteBucketIntelligentTieringConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketIntelligentTieringConfiguration.html)<br>- [PutBucketIntelligentTieringConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketIntelligentTieringConfiguration.html)<br>- [ListBucketIntelligentTieringConfigurations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBucketIntelligentTieringConfigurations.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?intelligent-tiering&x-id=GetBucketIntelligentTieringConfiguration` (success 200)
- CLI: `aws s3api get-bucket-intelligent-tiering-configuration`
- boto3: `get_bucket_intelligent_tiering_configuration` (client `s3`)
- IAM actions: `s3:GetIntelligentTieringConfiguration`

Request (`GetBucketIntelligentTieringConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the Amazon S3 bucket whose configuration you want to modify or retrieve. |
| `Id` | string | query `id` | yes |  | The ID used to identify the S3 Intelligent-Tiering configuration. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketIntelligentTieringConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IntelligentTieringConfiguration` | [IntelligentTieringConfiguration](shapes-1.md#intelligenttieringconfiguration) | payload |  | Container for S3 Intelligent-Tiering configuration. |

### `GetBucketInventoryConfiguration`

- Returns an S3 Inventory configuration (identified by the inventory configuration ID) from the bucket.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>To use this operation, you must have permissions to perform the `s3:GetInventoryConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- General purpose bucket permissions - The `s3:GetInventoryConfiguration` permission is required in a policy. For more information about general purpose buckets permissions, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:GetInventoryConfiguration` permission in an IAM identity-based policy instead of a bucket policy. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>For information about the Amazon S3 inventory feature, see [Amazon S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-inventory.html).<br>The following operations are related to `GetBucketInventoryConfiguration`:<br>- [DeleteBucketInventoryConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketInventoryConfiguration.html)<br>- [ListBucketInventoryConfigurations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBucketInventoryConfigurations.html)<br>- [PutBucketInventoryConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketInventoryConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?inventory&x-id=GetBucketInventoryConfiguration` (success 200)
- CLI: `aws s3api get-bucket-inventory-configuration`
- boto3: `get_bucket_inventory_configuration` (client `s3`)
- IAM actions: `s3:GetInventoryConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:GetInventoryConfiguration`

Request (`GetBucketInventoryConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket containing the inventory configuration to retrieve.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `Id` | string | query `id` | yes |  | The ID used to identify the inventory configuration. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response (`GetBucketInventoryConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InventoryConfiguration` | [InventoryConfiguration](shapes-1.md#inventoryconfiguration) | payload |  | Specifies the inventory configuration. |

### `GetBucketLifecycleConfiguration`

- Returns the lifecycle configuration information set on the bucket. For information about lifecycle configuration, see [Object Lifecycle Management](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lifecycle-mgmt.html).<br>Bucket lifecycle configuration now supports specifying a lifecycle rule using an object key name prefix, one or more object tags, object size, or any combination of these. Accordingly, this section describes the latest API, which is compatible with the new functionality. The previous version of the API supported filtering based only on an object key name prefix, which is supported for general purpose buckets for backward compatibility. For the related API description, see [GetBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycle.html).<br>Note:<br>Lifecyle configurations for directory buckets only support expiring objects and cancelling multipart uploads. Expiring of versioned objects, transitions and tag filters are not supported.<br>Permissions<br>- General purpose bucket permissions - By default, all Amazon S3 resources are private, including buckets, objects, and related subresources (for example, lifecycle configuration and website configuration). Only the resource owner (that is, the Amazon Web Services account that created it) can access the resource. The resource owner can optionally grant access permissions to others by writing an access policy. For this operation, a user must have the `s3:GetLifecycleConfiguration` permission.<br>For more information about permissions, see [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- Directory bucket permissions - You must have the `s3express:GetLifecycleConfiguration` permission in an IAM identity-based policy to use this operation. Cross-account access to this API operation isn't supported. The resource owner can optionally grant access permissions to others by creating a role or user for them as long as they are within the same account as the owner and resource.<br>For more information about directory bucket policies and permissions, see [Authorizing Regional endpoint APIs with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region.amazonaws.com`.<br>`GetBucketLifecycleConfiguration` has the following special error:<br>- Error code: `NoSuchLifecycleConfiguration`<br>- Description: The lifecycle configuration does not exist.<br>- HTTP Status Code: 404 Not Found<br>The following operations are related to `GetBucketLifecycleConfiguration`:<br>- [GetBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycle.html)<br>- [PutBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycle.html)<br>- [DeleteBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketLifecycle.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?lifecycle` (success 200)
- CLI: `aws s3api get-bucket-lifecycle-configuration`
- boto3: `get_bucket_lifecycle_configuration` (client `s3`)
- IAM actions: `s3:GetLifecycleConfiguration`, `s3express:GetLifecycleConfiguration`

Request (`GetBucketLifecycleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to get the lifecycle information. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |

Response (`GetBucketLifecycleConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[LifecycleRule](shapes-1.md#lifecyclerule)> | body |  | Container for a lifecycle rule. |
| `TransitionDefaultMinimumObjectSize` | [TransitionDefaultMinimumObjectSize](shapes-2.md#transitiondefaultminimumobjectsize) | header `x-amz-transition-default-minimum-object-size` |  | Indicates which default minimum object size behavior is applied to the lifecycle configuration.<br>Note:<br>This parameter applies to general purpose buckets only. It isn't supported for directory bucket lifecycle configurations.<br>- `all_storage_classes_128K` - Objects smaller than 128 KB will not transition to any storage class by default.<br>- `varies_by_storage_class` - Objects smaller than 128 KB will transition to Glacier Flexible Retrieval or Glacier Deep Archive storage classes. By default, all other storage classes will prevent transitions smaller than 128 KB.<br>To customize the minimum object size for any transition you can add a filter that specifies a custom `ObjectSizeGreaterThan` or `ObjectSizeLessThan` in the body of your transition rule. Custom filters always take precedence over the default transition behavior. |

Example from the model (`smithy.api#examples` of `GetBucketLifecycleConfiguration`, lines 33520-33541 of the model file, verbatim): To get lifecycle configuration on a bucket

```json
          {
            "title": "To get lifecycle configuration on a bucket",
            "documentation": "The following example retrieves lifecycle configuration on set on a bucket. ",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "Rules": [
                {
                  "Prefix": "TaxDocs",
                  "Status": "Enabled",
                  "Transitions": [
                    {
                      "Days": 365,
                      "StorageClass": "STANDARD_IA"
                    }
                  ],
                  "ID": "Rule for TaxDocs/"
                }
              ]
            }
          }
```

### `GetBucketLocation`

- Important:<br>Using the `GetBucketLocation` operation is no longer a best practice. To return the Region that a bucket resides in, we recommend that you use the [HeadBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html) operation instead. For backward compatibility, Amazon S3 continues to support the `GetBucketLocation` operation.<br>Returns the Region the bucket resides in. You set the bucket's Region using the `LocationConstraint` request parameter in a `CreateBucket` request. For more information, see [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html).<br>Note:<br>In a bucket's home Region, calls to the `GetBucketLocation` operation are governed by the bucket's policy. In other Regions, the bucket policy doesn't apply, which means that cross-account access won't be authorized. However, calls to the `HeadBucket` operation always return the bucket’s location through an HTTP response header, whether access to the bucket is authorized or not. Therefore, we recommend using the `HeadBucket` operation for bucket Region discovery and to avoid using the `GetBucketLocation` operation.<br>When you use this API operation with an access point, provide the alias of the access point in place of the bucket name.<br>When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError`, see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList).<br>Note:<br>This operation is not supported for directory buckets.<br>The following operations are related to `GetBucketLocation`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?location` (success 200)
- CLI: `aws s3api get-bucket-location`
- boto3: `get_bucket_location` (client `s3`)
- IAM actions: `s3:GetBucketLocation`

Request (`GetBucketLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to get the location.<br>When you use this API operation with an access point, provide the alias of the access point in place of the bucket name.<br>When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError`, see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList). |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketLocationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LocationConstraint` | [BucketLocationConstraint](shapes-1.md#bucketlocationconstraint) | body |  | Specifies the Region where the bucket resides. For a list of all the Amazon S3 supported location constraints by Region, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region).<br>Buckets in Region `us-east-1` have a LocationConstraint of `null`. Buckets with a LocationConstraint of `EU` reside in `eu-west-1`. |

Example from the model (`smithy.api#examples` of `GetBucketLocation`, lines 33617-33626 of the model file, verbatim): To get bucket location

```json
          {
            "title": "To get bucket location",
            "documentation": "The following example returns bucket location.",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "LocationConstraint": "us-west-2"
            }
          }
```

### `GetBucketLogging`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the logging status of a bucket and the permissions users have to view and modify that status.<br>The following operations are related to `GetBucketLogging`:<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>- [PutBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLogging.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?logging` (success 200)
- CLI: `aws s3api get-bucket-logging`
- boto3: `get_bucket_logging` (client `s3`)
- IAM actions: `s3:GetBucketLogging`

Request (`GetBucketLoggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name for which to get the logging information. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketLoggingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LoggingEnabled` | [LoggingEnabled](shapes-2.md#loggingenabled) | body |  |  |

### `GetBucketMetadataConfiguration`

- Retrieves the S3 Metadata configuration for a general purpose bucket. For more information, see [Accelerating data discovery with S3 Metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-overview.html) in the Amazon S3 User Guide.<br>Note:<br>You can use the V2 `GetBucketMetadataConfiguration` API operation with V1 or V2 metadata configurations. However, if you try to use the V1 `GetBucketMetadataTableConfiguration` API operation with V2 configurations, you will receive an HTTP `405 Method Not Allowed` error.<br>Permissions<br>To use this operation, you must have the `s3:GetBucketMetadataTableConfiguration` permission. For more information, see [Setting up permissions for configuring metadata tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-permissions.html) in the Amazon S3 User Guide.<br>Note:<br>The IAM policy action name is the same for the V1 and V2 API operations.<br>The following operations are related to `GetBucketMetadataConfiguration`:<br>- [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html)<br>- [DeleteBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetadataConfiguration.html)<br>- [UpdateBucketMetadataInventoryTableConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UpdateBucketMetadataInventoryTableConfiguration.html)<br>- [UpdateBucketMetadataJournalTableConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UpdateBucketMetadataJournalTableConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?metadataConfiguration` (success 200)
- CLI: `aws s3api get-bucket-metadata-configuration`
- boto3: `get_bucket_metadata_configuration` (client `s3`)
- IAM actions: `s3:GetBucketMetadataTableConfiguration`

Request (`GetBucketMetadataConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The general purpose bucket that corresponds to the metadata configuration that you want to retrieve. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The expected owner of the general purpose bucket that you want to retrieve the metadata table configuration for. |

Response (`GetBucketMetadataConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GetBucketMetadataConfigurationResult` | [GetBucketMetadataConfigurationResult](shapes-1.md#getbucketmetadataconfigurationresult) | payload |  | The metadata configuration for the general purpose bucket. |

### `GetBucketMetadataTableConfiguration`

- Important:<br>We recommend that you retrieve your S3 Metadata configurations by using the V2 [GetBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketMetadataConfiguration.html) API operation. We no longer recommend using the V1 `GetBucketMetadataTableConfiguration` API operation.<br>If you created your S3 Metadata configuration before July 15, 2025, we recommend that you delete and re-create your configuration by using [CreateBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataConfiguration.html) so that you can expire journal table records and create a live inventory table.<br>Retrieves the V1 S3 Metadata configuration for a general purpose bucket. For more information, see [Accelerating data discovery with S3 Metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-overview.html) in the Amazon S3 User Guide.<br>Note:<br>You can use the V2 `GetBucketMetadataConfiguration` API operation with V1 or V2 metadata table configurations. However, if you try to use the V1 `GetBucketMetadataTableConfiguration` API operation with V2 configurations, you will receive an HTTP `405 Method Not Allowed` error.<br>Make sure that you update your processes to use the new V2 API operations (`CreateBucketMetadataConfiguration`, `GetBucketMetadataConfiguration`, and `DeleteBucketMetadataConfiguration`) instead of the V1 API operations.<br>Permissions<br>To use this operation, you must have the `s3:GetBucketMetadataTableConfiguration` permission. For more information, see [Setting up permissions for configuring metadata tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-permissions.html) in the Amazon S3 User Guide.<br>The following operations are related to `GetBucketMetadataTableConfiguration`:<br>- [CreateBucketMetadataTableConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketMetadataTableConfiguration.html)<br>- [DeleteBucketMetadataTableConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetadataTableConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?metadataTable` (success 200)
- CLI: `aws s3api get-bucket-metadata-table-configuration`
- boto3: `get_bucket_metadata_table_configuration` (client `s3`)
- IAM actions: `s3:GetBucketMetadataTableConfiguration`

Request (`GetBucketMetadataTableConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The general purpose bucket that corresponds to the metadata table configuration that you want to retrieve. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The expected owner of the general purpose bucket that you want to retrieve the metadata table configuration for. |

Response (`GetBucketMetadataTableConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GetBucketMetadataTableConfigurationResult` | [GetBucketMetadataTableConfigurationResult](shapes-1.md#getbucketmetadatatableconfigurationresult) | payload |  | The metadata table configuration for the general purpose bucket. |

### `GetBucketMetricsConfiguration`

- Gets a metrics configuration (specified by the metrics configuration ID) from the bucket. Note that this doesn't include the daily storage metrics.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>To use this operation, you must have permissions to perform the `s3:GetMetricsConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- General purpose bucket permissions - The `s3:GetMetricsConfiguration` permission is required in a policy. For more information about general purpose buckets permissions, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:GetMetricsConfiguration` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>For information about CloudWatch request metrics for Amazon S3, see [Monitoring Metrics with Amazon CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/dev/cloudwatch-monitoring.html).<br>The following operations are related to `GetBucketMetricsConfiguration`:<br>- [PutBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketMetricsConfiguration.html)<br>- [DeleteBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetricsConfiguration.html)<br>- [ListBucketMetricsConfigurations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBucketMetricsConfigurations.html)<br>- [Monitoring Metrics with Amazon CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/dev/cloudwatch-monitoring.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?metrics&x-id=GetBucketMetricsConfiguration` (success 200)
- CLI: `aws s3api get-bucket-metrics-configuration`
- boto3: `get_bucket_metrics_configuration` (client `s3`)
- IAM actions: `s3:GetMetricsConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:GetMetricsConfiguration`

Request (`GetBucketMetricsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket containing the metrics configuration to retrieve.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `Id` | string | query `id` | yes |  | The ID used to identify the metrics configuration. The ID has a 64 character limit and can only contain letters, numbers, periods, dashes, and underscores. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response (`GetBucketMetricsConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MetricsConfiguration` | [MetricsConfiguration](shapes-2.md#metricsconfiguration) | payload |  | Specifies the metrics configuration. |

### `GetBucketNotificationConfiguration`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the notification configuration of a bucket.<br>If notifications are not enabled on the bucket, the action returns an empty `NotificationConfiguration` element.<br>By default, you must be the bucket owner to read the notification configuration of a bucket. However, the bucket owner can use a bucket policy to grant permission to other users to read this configuration with the `s3:GetBucketNotification` permission.<br>When you use this API operation with an access point, provide the alias of the access point in place of the bucket name.<br>When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError`, see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList).<br>For more information about setting and reading the notification configuration on a bucket, see [Setting Up Notification of Bucket Events](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html). For more information about bucket policies, see [Using Bucket Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html).<br>The following action is related to `GetBucketNotification`:<br>- [PutBucketNotification](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketNotification.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?notification` (success 200)
- CLI: `aws s3api get-bucket-notification-configuration`
- boto3: `get_bucket_notification_configuration` (client `s3`)
- IAM actions: `s3:GetBucketNotification`

Request (`GetBucketNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to get the notification configuration.<br>When you use this API operation with an access point, provide the alias of the access point in place of the bucket name.<br>When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError`, see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList). |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`NotificationConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicConfigurations` | list<[TopicConfiguration](shapes-2.md#topicconfiguration)> | body |  | The topic to which notifications are sent and the events for which notifications are generated. |
| `QueueConfigurations` | list<[QueueConfiguration](shapes-2.md#queueconfiguration)> | body |  | The Amazon Simple Queue Service queues to publish messages to and the events for which to publish messages. |
| `LambdaFunctionConfigurations` | list<[LambdaFunctionConfiguration](shapes-1.md#lambdafunctionconfiguration)> | body |  | Describes the Lambda functions to invoke and the events for which to invoke them. |
| `EventBridgeConfiguration` | [EventBridgeConfiguration](shapes-1.md#eventbridgeconfiguration) | body |  | Enables delivery of events to Amazon EventBridge. |

### `GetBucketOwnershipControls`

- Note:<br>This operation is not supported for directory buckets.<br>Retrieves `OwnershipControls` for an Amazon S3 bucket. To use this operation, you must have the `s3:GetBucketOwnershipControls` permission. For more information about Amazon S3 permissions, see [Specifying permissions in a policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html).<br>Note:<br>A bucket doesn't have `OwnershipControls` settings in the following cases:<br>- The bucket was created before the `BucketOwnerEnforced` ownership setting was introduced and you've never explicitly applied this value<br>- You've manually deleted the bucket ownership control value using the `DeleteBucketOwnershipControls` API operation.<br>By default, Amazon S3 sets `OwnershipControls` for all newly created buckets.<br>For information about Amazon S3 Object Ownership, see [Using Object Ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html).<br>The following operations are related to `GetBucketOwnershipControls`:<br>- PutBucketOwnershipControls<br>- DeleteBucketOwnershipControls<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?ownershipControls` (success 200)
- CLI: `aws s3api get-bucket-ownership-controls`
- boto3: `get_bucket_ownership_controls` (client `s3`)
- IAM actions: `s3:GetBucketOwnershipControls`

Request (`GetBucketOwnershipControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the Amazon S3 bucket whose `OwnershipControls` you want to retrieve. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketOwnershipControlsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OwnershipControls` | [OwnershipControls](shapes-2.md#ownershipcontrols) | payload |  | The `OwnershipControls` (BucketOwnerEnforced, BucketOwnerPreferred, or ObjectWriter) currently in effect for this Amazon S3 bucket. |

### `GetBucketPolicy`

- Returns the policy of a specified bucket.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>If you are using an identity other than the root user of the Amazon Web Services account that owns the bucket, the calling identity must both have the `GetBucketPolicy` permissions on the specified bucket and belong to the bucket owner's account in order to use this operation.<br>If you don't have `GetBucketPolicy` permissions, Amazon S3 returns a `403 Access Denied` error. If you have the correct permissions, but you're not using an identity that belongs to the bucket owner's account, Amazon S3 returns a `405 Method Not Allowed` error.<br>Important:<br>To ensure that bucket owners don't inadvertently lock themselves out of their own buckets, the root principal in a bucket owner's Amazon Web Services account can perform the `GetBucketPolicy`, `PutBucketPolicy`, and `DeleteBucketPolicy` API actions, even if their bucket policy explicitly denies the root principal's access. Bucket owner root principals can only be blocked from performing these API actions by VPC endpoint policies and Amazon Web Services Organizations policies.<br>- General purpose bucket permissions - The `s3:GetBucketPolicy` permission is required in a policy. For more information about general purpose buckets bucket policies, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:GetBucketPolicy` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>Example bucket policies<br>General purpose buckets example bucket policies - See [Bucket policy examples](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html) in the Amazon S3 User Guide.<br>Directory bucket example bucket policies - See [Example bucket policies for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>The following action is related to `GetBucketPolicy`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?policy` (success 200)
- CLI: `aws s3api get-bucket-policy`
- boto3: `get_bucket_policy` (client `s3`)
- IAM actions: `s3:GetBucketPolicy`, `s3express:GetBucketPolicy`

Request (`GetBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name to get the bucket policy for.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide<br>Access points - When you use this API operation with an access point, provide the alias of the access point in place of the bucket name.<br>Object Lambda access points - When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError`, see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList).<br>Note:<br>Object Lambda access points are not supported by directory buckets. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response (`GetBucketPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | payload |  | The bucket policy as a JSON document. |

Example from the model (`smithy.api#examples` of `GetBucketPolicy`, lines 34103-34112 of the model file): To get bucket policy

Adapted (not in the official docs): the model file has a stray entity-like token (TCX5-2025-waiver) between `Version` and `Id` in the `Policy` string, which is removed here so the string is valid JSON.

```json
          {
            "title": "To get bucket policy",
            "documentation": "The following example returns bucket policy associated with a bucket.",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "Policy": "{\"Version\":\"2008-10-17\",\"Id\":\"LogPolicy\",\"Statement\":[{\"Sid\":\"Enables the log delivery group to publish logs to your bucket \",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"111122223333\"},\"Action\":[\"s3:GetBucketAcl\",\"s3:GetObjectAcl\",\"s3:PutObject\"],\"Resource\":[\"arn:aws:s3:::policytest1/*\",\"arn:aws:s3:::policytest1\"]}]}"
            }
          }
```

### `GetBucketPolicyStatus`

- Note:<br>This operation is not supported for directory buckets.<br>Retrieves the policy status for an Amazon S3 bucket, indicating whether the bucket is public. In order to use this operation, you must have the `s3:GetBucketPolicyStatus` permission. For more information about Amazon S3 permissions, see [Specifying Permissions in a Policy](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-with-s3-actions.html).<br>For more information about when Amazon S3 considers a bucket public, see [The Meaning of "Public"](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html#access-control-block-public-access-policy-status).<br>The following operations are related to `GetBucketPolicyStatus`:<br>- [Using Amazon S3 Block Public Access](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html)<br>- [GetPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPublicAccessBlock.html)<br>- [PutPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutPublicAccessBlock.html)<br>- [DeletePublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeletePublicAccessBlock.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?policyStatus` (success 200)
- CLI: `aws s3api get-bucket-policy-status`
- boto3: `get_bucket_policy_status` (client `s3`)
- IAM actions: `s3:GetBucketPolicyStatus`

Request (`GetBucketPolicyStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the Amazon S3 bucket whose policy status you want to retrieve. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketPolicyStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyStatus` | [PolicyStatus](shapes-2.md#policystatus) | payload |  | The policy status for the specified bucket. |

### `GetBucketReplication`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the replication configuration of a bucket.<br>Note:<br>It can take a while to propagate the put or delete a replication configuration to all Amazon S3 systems. Therefore, a get request soon after put or delete can return a wrong result.<br>For information about replication configuration, see [Replication](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication.html) in the Amazon S3 User Guide.<br>This action requires permissions for the `s3:GetReplicationConfiguration` action. For more information about permissions, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html).<br>If you include the `Filter` element in a replication configuration, you must also include the `DeleteMarkerReplication` and `Priority` elements. The response also returns those elements.<br>For information about `GetBucketReplication` errors, see [List of replication-related error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ReplicationErrorCodeList)<br>The following operations are related to `GetBucketReplication`:<br>- [PutBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketReplication.html)<br>- [DeleteBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketReplication.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?replication` (success 200)
- CLI: `aws s3api get-bucket-replication`
- boto3: `get_bucket_replication` (client `s3`)
- IAM actions: `s3:GetReplicationConfiguration`

Request (`GetBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name for which to get the replication information. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketReplicationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfiguration` | [ReplicationConfiguration](shapes-2.md#replicationconfiguration) | payload |  |  |

Example from the model (`smithy.api#examples` of `GetBucketReplication`, lines 34241-34262 of the model file, verbatim): To get replication configuration set on a bucket

```json
          {
            "title": "To get replication configuration set on a bucket",
            "documentation": "The following example returns replication configuration set on a bucket.",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "ReplicationConfiguration": {
                "Rules": [
                  {
                    "Status": "Enabled",
                    "Prefix": "Tax",
                    "Destination": {
                      "Bucket": "arn:aws:s3:::destination-bucket"
                    },
                    "ID": "MWIwNTkwZmItMTE3MS00ZTc3LWJkZDEtNzRmODQwYzc1OTQy"
                  }
                ],
                "Role": "arn:aws:iam::acct-id:role/example-role"
              }
            }
          }
```

### `GetBucketRequestPayment`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the request payment configuration of a bucket. To use this version of the operation, you must be the bucket owner. For more information, see [Requester Pays Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/RequesterPaysBuckets.html).<br>The following operations are related to `GetBucketRequestPayment`:<br>- [ListObjects](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?requestPayment` (success 200)
- CLI: `aws s3api get-bucket-request-payment`
- boto3: `get_bucket_request_payment` (client `s3`)
- IAM actions: `s3:GetBucketRequestPayment`

Request (`GetBucketRequestPaymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to get the payment request configuration |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketRequestPaymentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Payer` | [Payer](shapes-2.md#payer) | body |  | Specifies who pays for the download and request fees. |

Example from the model (`smithy.api#examples` of `GetBucketRequestPayment`, lines 34327-34336 of the model file, verbatim): To get bucket versioning configuration

```json
          {
            "title": "To get bucket versioning configuration",
            "documentation": "The following example retrieves bucket versioning configuration.",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "Payer": "BucketOwner"
            }
          }
```

### `GetBucketTagging`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the tag set associated with the general purpose bucket.<br>To use this operation, you must have permission to perform the `s3:GetBucketTagging` action. By default, the bucket owner has this permission and can grant this permission to others.<br>`GetBucketTagging` has the following special error:<br>- Error code: `NoSuchTagSet`<br>- Description: There is no tag set associated with the bucket.<br>The following operations are related to `GetBucketTagging`:<br>- [PutBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketTagging.html)<br>- [DeleteBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketTagging.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?tagging` (success 200)
- CLI: `aws s3api get-bucket-tagging`
- boto3: `get_bucket_tagging` (client `s3`)
- IAM actions: `s3:GetBucketTagging`

Request (`GetBucketTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to get the tagging information. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketTaggingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TagSet` | list<[Tag](shapes-2.md#tag)> | body |  | Contains the tag set. |

Example from the model (`smithy.api#examples` of `GetBucketTagging`, lines 34402-34420 of the model file, verbatim): To get tag set associated with a bucket

```json
          {
            "title": "To get tag set associated with a bucket",
            "documentation": "The following example returns tag set associated with a bucket",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "TagSet": [
                {
                  "Value": "value1",
                  "Key": "key1"
                },
                {
                  "Value": "value2",
                  "Key": "key2"
                }
              ]
            }
          }
```

### `GetBucketVersioning`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the versioning state of a bucket.<br>To retrieve the versioning state of a bucket, you must be the bucket owner.<br>This implementation also returns the MFA Delete status of the versioning state. If the MFA Delete status is `enabled`, the bucket owner must use an authentication device to change the versioning state of the bucket.<br>The following operations are related to `GetBucketVersioning`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [DeleteObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?versioning` (success 200)
- CLI: `aws s3api get-bucket-versioning`
- boto3: `get_bucket_versioning` (client `s3`)
- IAM actions: `s3:GetBucketVersioning`, `s3-outposts:GetBucketVersioning`

Request (`GetBucketVersioningRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to get the versioning information. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketVersioningOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [BucketVersioningStatus](shapes-1.md#bucketversioningstatus) | body |  | The versioning state of the bucket. |
| `MFADelete` | [MFADeleteStatus](shapes-2.md#mfadeletestatus) | body |  | Specifies whether MFA delete is enabled in the bucket versioning configuration. This element is only returned if the bucket has been configured with MFA delete. If the bucket has never been so configured, this element is not returned. |

Example from the model (`smithy.api#examples` of `GetBucketVersioning`, lines 34487-34497 of the model file, verbatim): To get bucket versioning configuration

```json
          {
            "title": "To get bucket versioning configuration",
            "documentation": "The following example retrieves bucket versioning configuration.",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "Status": "Enabled",
              "MFADelete": "Disabled"
            }
          }
```

### `GetBucketWebsite`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the website configuration for a bucket. To host website on Amazon S3, you can configure a bucket as website by adding a website configuration. For more information about hosting websites, see [Hosting Websites on Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/dev/WebsiteHosting.html).<br>This GET action requires the `S3:GetBucketWebsite` permission. By default, only the bucket owner can read the bucket website configuration. However, bucket owners can allow other users to read the website configuration by writing a bucket policy granting them the `S3:GetBucketWebsite` permission.<br>The following operations are related to `GetBucketWebsite`:<br>- [DeleteBucketWebsite](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketWebsite.html)<br>- [PutBucketWebsite](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketWebsite.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?website` (success 200)
- CLI: `aws s3api get-bucket-website`
- boto3: `get_bucket_website` (client `s3`)
- IAM actions: `s3:GetBucketWebsite`

Request (`GetBucketWebsiteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name for which to get the website configuration. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetBucketWebsiteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RedirectAllRequestsTo` | [RedirectAllRequestsTo](shapes-2.md#redirectallrequeststo) | body |  | Specifies the redirect behavior of all requests to a website endpoint of an Amazon S3 bucket. |
| `IndexDocument` | [IndexDocument](shapes-1.md#indexdocument) | body |  | The name of the index document for the website (for example `index.html`). |
| `ErrorDocument` | [ErrorDocument](shapes-1.md#errordocument) | body |  | The object key name of the website error document to use for 4XX class errors. |
| `RoutingRules` | list<[RoutingRule](shapes-2.md#routingrule)> | body |  | Rules that define when a redirect is applied and the redirect behavior. |

Example from the model (`smithy.api#examples` of `GetBucketWebsite`, lines 34570-34584 of the model file, verbatim): To get bucket website configuration

```json
          {
            "title": "To get bucket website configuration",
            "documentation": "The following example retrieves website configuration of a bucket.",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "IndexDocument": {
                "Suffix": "index.html"
              },
              "ErrorDocument": {
                "Key": "error.html"
              }
            }
          }
```

### `GetObject`

- Retrieves an object from Amazon S3.<br>In the `GetObject` request, specify the full key name for the object.<br>General purpose buckets - Both the virtual-hosted-style requests and the path-style requests are supported. For a virtual hosted-style request example, if you have the object `photos/2006/February/sample.jpg`, specify the object key name as `/photos/2006/February/sample.jpg`. For a path-style request example, if you have the object `photos/2006/February/sample.jpg` in the bucket named `examplebucket`, specify the object key name as `/examplebucket/photos/2006/February/sample.jpg`. For more information about request types, see [HTTP Host Header Bucket Specification](https://docs.aws.amazon.com/AmazonS3/latest/dev/VirtualHosting.html#VirtualHostingSpecifyBucket) in the Amazon S3 User Guide.<br>Directory buckets - Only virtual-hosted-style requests are supported. For a virtual hosted-style request example, if you have the object `photos/2006/February/sample.jpg` in the bucket named `amzn-s3-demo-bucket--usw2-az1--x-s3`, specify the object key name as `/photos/2006/February/sample.jpg`. Also, when you make requests to this API operation, your requests are sent to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://bucket-name.s3express-zone-id.region-code.amazonaws.com/key-name`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>- General purpose bucket permissions - You must have the required permissions in a policy. To use `GetObject`, you must have the `READ` access to the object (or version). If you grant `READ` access to the anonymous user, the `GetObject` operation returns the object without using an authorization header. For more information, see [Specifying permissions in a policy](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-with-s3-actions.html) in the Amazon S3 User Guide.<br>If you include a `versionId` in your request header, you must have the `s3:GetObjectVersion` permission to access a specific version of an object. The `s3:GetObject` permission is not required in this scenario.<br>If you request the current version of an object without a specific `versionId` in the request header, only the `s3:GetObject` permission is required. The `s3:GetObjectVersion` permission is not required in this scenario.<br>If the object that you request doesn’t exist, the error that Amazon S3 returns depends on whether you also have the `s3:ListBucket` permission.<br>- If you have the `s3:ListBucket` permission on the bucket, Amazon S3 returns an HTTP status code `404 Not Found` error.<br>- If you don’t have the `s3:ListBucket` permission, Amazon S3 returns an HTTP status code `403 Access Denied` error.<br>- Directory bucket permissions - To grant access to this API operation on a directory bucket, we recommend that you use the [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) API operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an IAM identity-based policy. Then, you make the `CreateSession` API call on the bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. Amazon Web Services CLI or SDKs create session and refresh the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html).<br>If the object is encrypted using SSE-KMS, you must also have the `kms:GenerateDataKey` and `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the KMS key.<br>Storage classes<br>If the object you are retrieving is stored in the S3 Glacier Flexible Retrieval storage class, the S3 Glacier Deep Archive storage class, the S3 Intelligent-Tiering Archive Access tier, or the S3 Intelligent-Tiering Deep Archive Access tier, before you can retrieve the object you must first restore a copy using [RestoreObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_RestoreObject.html). Otherwise, this operation returns an `InvalidObjectState` error. For information about restoring archived objects, see [Restoring Archived Objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/restoring-objects.html) in the Amazon S3 User Guide.<br>Directory buckets - Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. Unsupported storage class values won't write a destination object and will respond with the HTTP status code `400 Bad Request`.<br>Encryption<br>Encryption request headers, like `x-amz-server-side-encryption`, should not be sent for the `GetObject` requests, if your object uses server-side encryption with Amazon S3 managed encryption keys (SSE-S3), server-side encryption with Key Management Service (KMS) keys (SSE-KMS), or dual-layer server-side encryption with Amazon Web Services KMS keys (DSSE-KMS). If you include the header in your `GetObject` requests for the object that uses these types of keys, you’ll get an HTTP `400 Bad Request` error.<br>Directory buckets - For directory buckets, there are only two supported options for server-side encryption: SSE-S3 and SSE-KMS. SSE-C isn't supported. For more information, see [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-serv-side-encryption.html) in the Amazon S3 User Guide.<br>Overriding response header values through the request<br>There are times when you want to override certain response header values of a `GetObject` response. For example, you might override the `Content-Disposition` response header value through your `GetObject` request.<br>You can override values for a set of response headers. These modified response header values are included only in a successful response, that is, when the HTTP status code `200 OK` is returned. The headers you can override using the following query parameters in the request are a subset of the headers that Amazon S3 accepts when you create an object.<br>The response headers that you can override for the `GetObject` response are `Cache-Control`, `Content-Disposition`, `Content-Encoding`, `Content-Language`, `Content-Type`, and `Expires`.<br>To override values for a set of response headers in the `GetObject` response, you can use the following query parameters in the request.<br>- `response-cache-control`<br>- `response-content-disposition`<br>- `response-content-encoding`<br>- `response-content-language`<br>- `response-content-type`<br>- `response-expires`<br>Note:<br>When you use these parameters, you must sign the request by using either an Authorization header or a presigned URL. These parameters cannot be used with an unsigned (anonymous) request.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>The following operations are related to `GetObject`:<br>- [ListBuckets](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBuckets.html)<br>- [GetObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAcl.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?x-id=GetObject` (success 200)
- CLI: `aws s3api get-object`
- boto3: `get_object` (client `s3`)
- IAM actions: `s3:GetObject`, `s3:GetObjectLegalHold`, `s3:GetObjectRetention`, `s3:GetObjectTagging`, `s3:GetObjectVersion`, `s3-object-lambda:GetObject`, `s3-outposts:GetObject`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:ListBucket`, `s3express:CreateSession`, `kms:GenerateDataKey`, `kms:Decrypt`

Request (`GetObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name containing the object.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Object Lambda access points - When you use this action with an Object Lambda access point, you must direct requests to the Object Lambda access point hostname. The Object Lambda access point hostname takes the form AccessPointName-AccountId.s3-object-lambda.Region.amazonaws.com.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `IfMatch` | string | header `If-Match` | no |  | Return the object only if its entity tag (ETag) is the same as the one specified in this header; otherwise, return a `412 Precondition Failed` error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows: `If-Match` condition evaluates to `true`, and; `If-Unmodified-Since` condition evaluates to `false`; then, S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `IfModifiedSince` | timestamp | header `If-Modified-Since` | no |  | Return the object only if it has been modified since the specified time; otherwise, return a `304 Not Modified` error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:`If-None-Match` condition evaluates to `false`, and; `If-Modified-Since` condition evaluates to `true`; then, S3 returns `304 Not Modified` status code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `IfNoneMatch` | string | header `If-None-Match` | no |  | Return the object only if its entity tag (ETag) is different from the one specified in this header; otherwise, return a `304 Not Modified` error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:`If-None-Match` condition evaluates to `false`, and; `If-Modified-Since` condition evaluates to `true`; then, S3 returns `304 Not Modified` HTTP status code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `IfUnmodifiedSince` | timestamp | header `If-Unmodified-Since` | no |  | Return the object only if it has not been modified since the specified time; otherwise, return a `412 Precondition Failed` error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows: `If-Match` condition evaluates to `true`, and; `If-Unmodified-Since` condition evaluates to `false`; then, S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `Key` | string | uri | yes | length 1.. | Key of the object to get. |
| `Range` | string | header `Range` | no |  | Downloads the specified byte range of an object. For more information about the HTTP Range header, see [https://www.rfc-editor.org/rfc/rfc9110.html#name-range](https://www.rfc-editor.org/rfc/rfc9110.html#name-range).<br>Note:<br>Amazon S3 doesn't support retrieving multiple ranges of data per `GET` request. |
| `ResponseCacheControl` | string | query `response-cache-control` | no |  | Sets the `Cache-Control` header of the response. |
| `ResponseContentDisposition` | string | query `response-content-disposition` | no |  | Sets the `Content-Disposition` header of the response. |
| `ResponseContentEncoding` | string | query `response-content-encoding` | no |  | Sets the `Content-Encoding` header of the response. |
| `ResponseContentLanguage` | string | query `response-content-language` | no |  | Sets the `Content-Language` header of the response. |
| `ResponseContentType` | string | query `response-content-type` | no |  | Sets the `Content-Type` header of the response. |
| `ResponseExpires` | timestamp | query `response-expires` | no |  | Sets the `Expires` header of the response. |
| `VersionId` | string | query `versionId` | no |  | Version ID used to reference a specific version of the object.<br>By default, the `GetObject` operation returns the current version of an object. To return a different version, use the `versionId` subresource.<br>Note:<br>- If you include a `versionId` in your request header, you must have the `s3:GetObjectVersion` permission to access a specific version of an object. The `s3:GetObject` permission is not required in this scenario.<br>- If you request the current version of an object without a specific `versionId` in the request header, only the `s3:GetObject` permission is required. The `s3:GetObjectVersion` permission is not required in this scenario.<br>- Directory buckets - S3 Versioning isn't enabled and supported for directory buckets. For this API operation, only the `null` value of the version ID is supported by directory buckets. You can only specify `null` to the `versionId` query parameter in the request.<br>For more information about versioning, see [PutBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketVersioning.html). |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` | no |  | Specifies the algorithm to use when decrypting the object (for example, `AES256`).<br>If you encrypt an object by using server-side encryption with customer-provided encryption keys (SSE-C) when you store the object in Amazon S3, then when you GET the object, you must use the following headers:<br>- `x-amz-server-side-encryption-customer-algorithm`<br>- `x-amz-server-side-encryption-customer-key`<br>- `x-amz-server-side-encryption-customer-key-MD5`<br>For more information about SSE-C, see [Server-Side Encryption (Using Customer-Provided Encryption Keys)](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKey` | string | header `x-amz-server-side-encryption-customer-key` | no | sensitive | Specifies the customer-provided encryption key that you originally provided for Amazon S3 to encrypt the data before storing it. This value is used to decrypt the object when recovering it and must match the one used when storing the data. The key must be appropriate for use with the algorithm specified in the `x-amz-server-side-encryption-customer-algorithm` header.<br>If you encrypt an object by using server-side encryption with customer-provided encryption keys (SSE-C) when you store the object in Amazon S3, then when you GET the object, you must use the following headers:<br>- `x-amz-server-side-encryption-customer-algorithm`<br>- `x-amz-server-side-encryption-customer-key`<br>- `x-amz-server-side-encryption-customer-key-MD5`<br>For more information about SSE-C, see [Server-Side Encryption (Using Customer-Provided Encryption Keys)](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` | no |  | Specifies the 128-bit MD5 digest of the customer-provided encryption key according to RFC 1321. Amazon S3 uses this header for a message integrity check to ensure that the encryption key was transmitted without error.<br>If you encrypt an object by using server-side encryption with customer-provided encryption keys (SSE-C) when you store the object in Amazon S3, then when you GET the object, you must use the following headers:<br>- `x-amz-server-side-encryption-customer-algorithm`<br>- `x-amz-server-side-encryption-customer-key`<br>- `x-amz-server-side-encryption-customer-key-MD5`<br>For more information about SSE-C, see [Server-Side Encryption (Using Customer-Provided Encryption Keys)](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `PartNumber` | integer | query `partNumber` | no |  | Part number of the object being read. This is a positive integer between 1 and 10,000. Effectively performs a 'ranged' GET request for the part specified. Useful for downloading just a part of an object. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `ChecksumMode` | [ChecksumMode](shapes-1.md#checksummode) | header `x-amz-checksum-mode` | no |  | To retrieve the checksum, this mode must be enabled. |

Response (`GetObjectOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | blob | payload | model default `""` | Object data. |
| `DeleteMarker` | boolean | header `x-amz-delete-marker` |  | Indicates whether the object retrieved was (true) or was not (false) a Delete Marker. If false, this response header does not appear in the response.<br>Note:<br>- If the current version of the object is a delete marker, Amazon S3 behaves as if the object was deleted and includes `x-amz-delete-marker: true` in the response.<br>- If the specified version in the request is a delete marker, the response returns a `405 Method Not Allowed` error and the `Last-Modified: timestamp` response header. |
| `AcceptRanges` | string | header `accept-ranges` |  | Indicates that a range of bytes was specified in the request. |
| `Expiration` | string | header `x-amz-expiration` |  | If the object expiration is configured (see [`PutBucketLifecycleConfiguration`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html)), the response includes this header. It includes the `expiry-date` and `rule-id` key-value pairs providing object expiration information. The value of the `rule-id` is URL-encoded.<br>Note:<br>Object expiration information is not returned in directory buckets and this header returns the value "`NotImplemented`" in all responses for directory buckets. |
| `Restore` | string | header `x-amz-restore` |  | Provides information about object restoration action and expiration time of the restored object copy.<br>Note:<br>This functionality is not supported for directory buckets. Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `LastModified` | timestamp | header `Last-Modified` |  | Date and time when the object was last modified.<br>General purpose buckets - When you specify a `versionId` of the object in your request, if the specified version in the request is a delete marker, the response returns a `405 Method Not Allowed` error and the `Last-Modified: timestamp` response header. |
| `ContentLength` | long | header `Content-Length` |  | Size of the body in bytes. |
| `ETag` | string | header `ETag` |  | An entity tag (ETag) is an opaque identifier assigned by a web server to a specific version of a resource found at a URL. |
| `ChecksumCRC32` | string | header `x-amz-checksum-crc32` |  | The Base64 encoded, 32-bit `CRC32` checksum of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | header `x-amz-checksum-crc32c` |  | The Base64 encoded, 32-bit `CRC32C` checksum of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | header `x-amz-checksum-crc64nvme` |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumSHA1` | string | header `x-amz-checksum-sha1` |  | The Base64 encoded, 160-bit `SHA1` digest of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | header `x-amz-checksum-sha256` |  | The Base64 encoded, 256-bit `SHA256` digest of the object. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | header `x-amz-checksum-sha512` |  | The Base64 encoded, 512-bit `SHA512` digest of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumMD5` | string | header `x-amz-checksum-md5` |  | The Base64 encoded, 128-bit `MD5` digest of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH64` | string | header `x-amz-checksum-xxhash64` |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH3` | string | header `x-amz-checksum-xxhash3` |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH128` | string | header `x-amz-checksum-xxhash128` |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | header `x-amz-checksum-type` |  | The checksum type, which determines how part-level checksums are combined to create an object-level checksum for multipart objects. You can use this header response to verify that the checksum type that is received is the same checksum type that was specified in the `CreateMultipartUpload` request. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `MissingMeta` | integer | header `x-amz-missing-meta` |  | This is set to the number of metadata entries not returned in the headers that are prefixed with `x-amz-meta-`. This can happen if you create metadata using an API like SOAP that supports more flexible metadata than the REST API. For example, using SOAP, you can create metadata whose values are not legal HTTP headers.<br>Note:<br>This functionality is not supported for directory buckets. |
| `VersionId` | string | header `x-amz-version-id` |  | Version ID of the object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `CacheControl` | string | header `Cache-Control` |  | Specifies caching behavior along the request/reply chain. |
| `ContentDisposition` | string | header `Content-Disposition` |  | Specifies presentational information for the object. |
| `ContentEncoding` | string | header `Content-Encoding` |  | Indicates what content encodings have been applied to the object and thus what decoding mechanisms must be applied to obtain the media-type referenced by the Content-Type header field. |
| `ContentLanguage` | string | header `Content-Language` |  | The language the content is in. |
| `ContentRange` | string | header `Content-Range` |  | The portion of the object returned in the response. |
| `ContentType` | string | header `Content-Type` |  | A standard MIME type describing the format of the object data. |
| `Expires` | string | header `Expires` |  | The date and time at which the object is no longer cacheable. |
| `WebsiteRedirectLocation` | string | header `x-amz-website-redirect-location` |  | If the bucket is configured as a website, redirects requests for this object to another object in the same bucket or to an external URL. Amazon S3 stores the value of this header in the object metadata.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ServerSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | header `x-amz-server-side-encryption` |  | The server-side encryption algorithm used when you store this object in Amazon S3 or Amazon FSx.<br>Note:<br>When accessing data stored in Amazon FSx file systems using S3 access points, the only valid server side encryption option is `aws:fsx`. |
| `Metadata` | map<string, string> | headers `x-amz-meta-*` |  | A map of metadata to store with the object in S3. |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` |  | If server-side encryption with a customer-provided encryption key was requested, the response will include this header to confirm the encryption algorithm that's used.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` |  | If server-side encryption with a customer-provided encryption key was requested, the response will include this header to provide the round-trip message integrity verification of the customer-provided encryption key.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSEKMSKeyId` | string | header `x-amz-server-side-encryption-aws-kms-key-id` | sensitive | If present, indicates the ID of the KMS key that was used for object encryption. |
| `BucketKeyEnabled` | boolean | header `x-amz-server-side-encryption-bucket-key-enabled` |  | Indicates whether the object uses an S3 Bucket Key for server-side encryption with Key Management Service (KMS) keys (SSE-KMS). |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | header `x-amz-storage-class` |  | Provides storage class information of the object. Amazon S3 returns this header for all objects except for S3 Standard storage class objects.<br>Note:<br>Directory buckets - Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |
| `ReplicationStatus` | [ReplicationStatus](shapes-2.md#replicationstatus) | header `x-amz-replication-status` |  | Amazon S3 can return this if your request involves a bucket that is either a source or destination in a replication rule.<br>Note:<br>This functionality is not supported for directory buckets. |
| `PartsCount` | integer | header `x-amz-mp-parts-count` |  | The count of parts this object has. This value is only returned if you specify `partNumber` in your request and the object was uploaded as a multipart upload. |
| `TagCount` | integer | header `x-amz-tagging-count` |  | The number of tags, if any, on the object, when you have the relevant permission to read object tags.<br>You can use [GetObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTagging.html) to retrieve the tag set associated with an object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockMode` | [ObjectLockMode](shapes-2.md#objectlockmode) | header `x-amz-object-lock-mode` |  | The Object Lock mode that's currently in place for this object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockRetainUntilDate` | timestamp | header `x-amz-object-lock-retain-until-date` |  | The date and time when this object's Object Lock will expire.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockLegalHoldStatus` | [ObjectLockLegalHoldStatus](shapes-2.md#objectlocklegalholdstatus) | header `x-amz-object-lock-legal-hold` |  | Indicates whether this object has an active legal hold. This field is only returned if you have permission to view an object's legal hold status.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHold` | [ObjectLockEventHold](shapes-2.md#objectlockeventhold) | header `x-amz-object-lock-event-hold` |  | The event hold status for this object. This header is only returned if the requester has the `s3:GetObjectRetention` permission.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHoldDurationDays` | integer | header `x-amz-object-lock-event-hold-duration-days` |  | The event hold duration in days for this object. Only returned when the event hold is enabled.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHoldDurationYears` | integer | header `x-amz-object-lock-event-hold-duration-years` |  | The event hold duration in years for this object. Only returned when the event hold is enabled.<br>Note:<br>This functionality is not supported for directory buckets. |

Errors: [`InvalidObjectState`](shapes-1.md#invalidobjectstate), [`NoSuchKey`](shapes-2.md#nosuchkey)

Example from the model (`smithy.api#examples` of `GetObject`, lines 34691-34709 of the model file, verbatim): To retrieve a byte range of an object 

```json
          {
            "title": "To retrieve a byte range of an object ",
            "documentation": "The following example retrieves an object for an S3 bucket. The request specifies the range header to retrieve a specific byte range.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "SampleFile.txt",
              "Range": "bytes=0-9"
            },
            "output": {
              "AcceptRanges": "bytes",
              "ContentType": "text/plain",
              "LastModified": "2014-10-09T22:57:28.000Z",
              "ContentLength": 10,
              "VersionId": "null",
              "ETag": "\"0d94420ffd0bc68cd3d152506b97a9cc\"",
              "ContentRange": "bytes 0-9/43",
              "Metadata": {}
            }
          },
```

Example from the model (`smithy.api#examples` of `GetObject`, lines 34710-34727 of the model file, verbatim): To retrieve an object

```json
          {
            "title": "To retrieve an object",
            "documentation": "The following example retrieves an object for an S3 bucket.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg"
            },
            "output": {
              "AcceptRanges": "bytes",
              "ContentType": "image/jpeg",
              "LastModified": "2016-12-15T01:19:41.000Z",
              "ContentLength": 3191,
              "VersionId": "null",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\"",
              "TagCount": 2,
              "Metadata": {}
            }
          }
```

### `GetObjectAcl`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the access control list (ACL) of an object. To use this operation, you must have `s3:GetObjectAcl` permissions or `READ_ACP` access to the object. For more information, see [Mapping of ACL permissions and access policy permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html#acl-access-policy-permission-mapping) in the Amazon S3 User Guide<br>This functionality is not supported for Amazon S3 on Outposts.<br>By default, GET returns ACL information about the current version of an object. To return ACL information about a different version, use the versionId subresource.<br>Note:<br>If your bucket uses the bucket owner enforced setting for S3 Object Ownership, requests to read ACLs are still supported and return the `bucket-owner-full-control` ACL with the owner being the account that created the bucket. For more information, see [Controlling object ownership and disabling ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html) in the Amazon S3 User Guide.<br>The following operations are related to `GetObjectAcl`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [GetObjectAttributes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html)<br>- [DeleteObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html)<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?acl` (success 200)
- CLI: `aws s3api get-object-acl`
- boto3: `get_object_acl` (client `s3`)
- IAM actions: `s3:GetObjectAcl`, `s3:GetObjectVersionAcl`, `s3-object-lambda:GetObjectAcl`

Request (`GetObjectAclRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name that contains the object for which to get the ACL information.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide. |
| `Key` | string | uri | yes | length 1.. | The key of the object for which to get the ACL information. |
| `VersionId` | string | query `versionId` | no |  | Version ID used to reference a specific version of the object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetObjectAclOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Owner` | [Owner](shapes-2.md#owner) | body |  | Container for the bucket owner's ID. |
| `Grants` | list<[Grant](shapes-1.md#grant)> | body |  | A list of grants. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Errors: [`NoSuchKey`](shapes-2.md#nosuchkey)

Example from the model (`smithy.api#examples` of `GetObjectAcl`, lines 34752-34799 of the model file, verbatim): To retrieve object ACL

```json
          {
            "title": "To retrieve object ACL",
            "documentation": "The following example retrieves access control list (ACL) of an object.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg"
            },
            "output": {
              "Owner": {
                "DisplayName": "owner-display-name",
                "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
              },
              "Grants": [
                {
                  "Grantee": {
                    "Type": "CanonicalUser",
                    "DisplayName": "owner-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Permission": "WRITE"
                },
                {
                  "Grantee": {
                    "Type": "CanonicalUser",
                    "DisplayName": "owner-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Permission": "WRITE_ACP"
                },
                {
                  "Grantee": {
                    "Type": "CanonicalUser",
                    "DisplayName": "owner-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Permission": "READ"
                },
                {
                  "Grantee": {
                    "Type": "CanonicalUser",
                    "DisplayName": "owner-display-name",
                    "ID": "852b113eexamplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Permission": "READ_ACP"
                }
              ]
            }
          }
```

### `GetObjectAnnotation`

- Retrieves an annotation from an Amazon S3 object. To use this operation, you must have the `s3:GetObjectAnnotation` permission.<br>If checksum mode is enabled via the `x-amz-checksum-mode` header, Amazon S3 returns the stored checksum in the response headers for client-side validation.<br>Note:<br>Annotations are not supported by the following features: S3 Inventory Reports, API Gateway, S3 Storage Lens, Amazon S3 File Gateway, Amazon FSx, S3 on Outposts, and S3 Express One Zone (directory buckets).<br>The following operations are related to `GetObjectAnnotation`:<br>- [PutObjectAnnotation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAnnotation.html)<br>- [ListObjectAnnotations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectAnnotations.html)<br>- [DeleteObjectAnnotation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjectAnnotation.html)
- HTTP: `GET /{Bucket}/{Key+}?annotation&x-id=GetObjectAnnotation` (success 200)
- CLI: `aws s3api get-object-annotation`
- boto3: `get_object_annotation` (client `s3`)
- IAM actions: `s3:GetObjectAnnotation`

Request (`GetObjectAnnotationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket that contains the object. |
| `Key` | string | uri | yes | length 1.. | The object key. |
| `AnnotationName` | string | query `annotationName` | yes |  | The name of the annotation to retrieve.<br>Length Constraints: Minimum length of 1. Maximum length of 512 bytes. |
| `VersionId` | string | query `versionId` | no |  | The version ID of the object. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the bucket is owned by a different account, the request fails with an HTTP 403 (Access Denied) error. |
| `ChecksumMode` | [ChecksumMode](shapes-1.md#checksummode) | header `x-amz-checksum-mode` | no |  | Set to `ENABLED` to validate the checksum of the annotation payload on retrieval. |

Response (`GetObjectAnnotationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnnotationPayload` | blob | payload | model default `""` | The annotation payload. |
| `ObjectVersionId` | string | header `x-amz-object-version-id` |  | The version ID of the object that the annotation is attached to. |
| `LastModified` | timestamp | header `Last-Modified` |  | The date and time the annotation was last modified. |
| `ContentLength` | long | header `Content-Length` |  | The size of the annotation payload, in bytes. |
| `ETag` | string | header `ETag` |  | The entity tag of the annotation. |
| `ChecksumCRC32` | string | header `x-amz-checksum-crc32` |  | The CRC32 checksum of the annotation payload. |
| `ChecksumCRC32C` | string | header `x-amz-checksum-crc32c` |  | The CRC32C checksum of the annotation payload. |
| `ChecksumCRC64NVME` | string | header `x-amz-checksum-crc64nvme` |  | The CRC64NVME checksum of the annotation payload. |
| `ChecksumSHA1` | string | header `x-amz-checksum-sha1` |  | The SHA1 checksum of the annotation payload. |
| `ChecksumSHA256` | string | header `x-amz-checksum-sha256` |  | The SHA256 checksum of the annotation payload. |
| `ChecksumSHA512` | string | header `x-amz-checksum-sha512` |  | The SHA512 checksum of the annotation payload. |
| `ChecksumMD5` | string | header `x-amz-checksum-md5` |  | The MD5 checksum of the annotation payload. |
| `ChecksumXXHASH64` | string | header `x-amz-checksum-xxhash64` |  | The XXHASH64 checksum of the annotation payload. |
| `ChecksumXXHASH3` | string | header `x-amz-checksum-xxhash3` |  | The XXHASH3 checksum of the annotation payload. |
| `ChecksumXXHASH128` | string | header `x-amz-checksum-xxhash128` |  | The XXHASH128 checksum of the annotation payload. |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | header `x-amz-checksum-type` |  | The type of checksum used. |
| `ServerSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | header `x-amz-server-side-encryption` |  | The server-side encryption algorithm used. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |
| `ReplicationStatus` | [ReplicationStatus](shapes-2.md#replicationstatus) | header `x-amz-replication-status` |  | The replication status of the annotation. Possible values include `PENDING`, `COMPLETED`, `FAILED`, and `REPLICA`. |

Errors: [`NoSuchAnnotation`](shapes-2.md#nosuchannotation), [`NoSuchBucket`](shapes-2.md#nosuchbucket), [`NoSuchKey`](shapes-2.md#nosuchkey)

### `GetObjectAttributes`

- Retrieves all of the metadata from an object without returning the object itself. This operation is useful if you're interested only in an object's metadata.<br>`GetObjectAttributes` combines the functionality of `HeadObject` and `ListParts`. All of the data returned with both of those individual calls can be returned with a single call to `GetObjectAttributes`.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://amzn-s3-demo-bucket.s3express-zone-id.region-code.amazonaws.com/key-name`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>- General purpose bucket permissions - To use `GetObjectAttributes`, you must have READ access to the object.<br>The other permissions that you need to use this operation depend on whether the bucket is versioned and if a version ID is passed in the `GetObjectAttributes` request.<br>- If you pass a version ID in your request, you need both the `s3:GetObjectVersion` and `s3:GetObjectVersionAttributes` permissions.<br>- If you do not pass a version ID in your request, you need the `s3:GetObject` and `s3:GetObjectAttributes` permissions.<br>For more information, see [Specifying Permissions in a Policy](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-with-s3-actions.html) in the Amazon S3 User Guide.<br>If the object that you request does not exist, the error Amazon S3 returns depends on whether you also have the `s3:ListBucket` permission.<br>- If you have the `s3:ListBucket` permission on the bucket, Amazon S3 returns an HTTP status code `404 Not Found` ("no such key") error.<br>- If you don't have the `s3:ListBucket` permission, Amazon S3 returns an HTTP status code `403 Forbidden` ("access denied") error.<br>- Directory bucket permissions - To grant access to this API operation on a directory bucket, we recommend that you use the [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) API operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an IAM identity-based policy. Then, you make the `CreateSession` API call on the bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. Amazon Web Services CLI or SDKs create session and refresh the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html).<br>If the object is encrypted with SSE-KMS, you must also have the `kms:GenerateDataKey` and `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the KMS key.<br>Encryption<br>Note:<br>Encryption request headers, like `x-amz-server-side-encryption`, should not be sent for `HEAD` requests if your object uses server-side encryption with Key Management Service (KMS) keys (SSE-KMS), dual-layer server-side encryption with Amazon Web Services KMS keys (DSSE-KMS), or server-side encryption with Amazon S3 managed encryption keys (SSE-S3). The `x-amz-server-side-encryption` header is used when you `PUT` an object to S3 and want to specify the encryption method. If you include this header in a `GET` request for an object that uses these types of keys, you’ll get an HTTP `400 Bad Request` error. It's because the encryption method can't be changed when you retrieve the object.<br>If you encrypted an object when you stored the object in Amazon S3 by using server-side encryption with customer-provided encryption keys (SSE-C), then when you retrieve the metadata from the object, you must use the following headers. These headers provide the server with the encryption key required to retrieve the object's metadata. The headers are:<br>- `x-amz-server-side-encryption-customer-algorithm`<br>- `x-amz-server-side-encryption-customer-key`<br>- `x-amz-server-side-encryption-customer-key-MD5`<br>For more information about SSE-C, see [Server-Side Encryption (Using Customer-Provided Encryption Keys)](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>Directory bucket permissions - For directory buckets, there are only two supported options for server-side encryption: server-side encryption with Amazon S3 managed keys (SSE-S3) (`AES256`) and server-side encryption with KMS keys (SSE-KMS) (`aws:kms`). We recommend that the bucket's default encryption uses the desired encryption configuration and you don't override the bucket default encryption in your `CreateSession` requests or `PUT` object requests. Then, new objects are automatically encrypted with the desired encryption settings. For more information, see [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-serv-side-encryption.html) in the Amazon S3 User Guide. For more information about the encryption overriding behaviors in directory buckets, see [Specifying server-side encryption with KMS for new object uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-specifying-kms-encryption.html).<br>Versioning<br>Directory buckets - S3 Versioning isn't enabled and supported for directory buckets. For this API operation, only the `null` value of the version ID is supported by directory buckets. You can only specify `null` to the `versionId` query parameter in the request.<br>Conditional request headers<br>Consider the following when using request headers:<br>- If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows, then Amazon S3 returns the HTTP status code `200 OK` and the data requested:<br>- `If-Match` condition evaluates to `true`.<br>- `If-Unmodified-Since` condition evaluates to `false`.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232).<br>- If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows, then Amazon S3 returns the HTTP status code `304 Not Modified`:<br>- `If-None-Match` condition evaluates to `false`.<br>- `If-Modified-Since` condition evaluates to `true`.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232).<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>The following actions are related to `GetObjectAttributes`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [GetObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAcl.html)<br>- [GetObjectLegalHold](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectLegalHold.html)<br>- [GetObjectLockConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectLockConfiguration.html)<br>- [GetObjectRetention](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectRetention.html)<br>- [GetObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTagging.html)<br>- [HeadObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadObject.html)<br>- [ListParts](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListParts.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?attributes` (success 200)
- CLI: `aws s3api get-object-attributes`
- boto3: `get_object_attributes` (client `s3`)
- IAM actions: `s3:GetObject`, `s3:GetObjectVersion`, `s3:GetObjectAttributes`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:GetObjectVersionAttributes`, `s3:ListBucket`, `s3express:CreateSession`, `kms:GenerateDataKey`, `kms:Decrypt`

Request (`GetObjectAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket that contains the object.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `Key` | string | uri | yes | length 1.. | The object key. |
| `VersionId` | string | query `versionId` | no |  | The version ID used to reference a specific version of the object.<br>Note:<br>S3 Versioning isn't enabled and supported for directory buckets. For this API operation, only the `null` value of the version ID is supported by directory buckets. You can only specify `null` to the `versionId` query parameter in the request. |
| `MaxParts` | integer | header `x-amz-max-parts` | no |  | Sets the maximum number of parts to return. For more information, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) in the Amazon Simple Storage Service user guide. |
| `PartNumberMarker` | string | header `x-amz-part-number-marker` | no |  | Specifies the part after which listing should begin. Only parts with higher part numbers will be listed. For more information, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) in the Amazon Simple Storage Service user guide. |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` | no |  | Specifies the algorithm to use when encrypting the object (for example, AES256).<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKey` | string | header `x-amz-server-side-encryption-customer-key` | no | sensitive | Specifies the customer-provided encryption key for Amazon S3 to use in encrypting data. This value is used to store the object and then it is discarded; Amazon S3 does not store the encryption key. The key must be appropriate for use with the algorithm specified in the `x-amz-server-side-encryption-customer-algorithm` header.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` | no |  | Specifies the 128-bit MD5 digest of the encryption key according to RFC 1321. Amazon S3 uses this header for a message integrity check to ensure that the encryption key was transmitted without error.<br>Note:<br>This functionality is not supported for directory buckets. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `ObjectAttributes` | list<[ObjectAttributes](shapes-2.md#objectattributes)> | header `x-amz-object-attributes` | yes |  | Specifies the fields at the root level that you want returned in the response. Fields that you do not specify are not returned. |

Response (`GetObjectAttributesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeleteMarker` | boolean | header `x-amz-delete-marker` |  | Specifies whether the object retrieved was (`true`) or was not (`false`) a delete marker. If `false`, this response header does not appear in the response. To learn more about delete markers, see [Working with delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeleteMarker.html).<br>Note:<br>This functionality is not supported for directory buckets. |
| `LastModified` | timestamp | header `Last-Modified` |  | Date and time when the object was last modified. |
| `VersionId` | string | header `x-amz-version-id` |  | The version ID of the object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |
| `ETag` | string | body |  | An ETag is an opaque identifier assigned by a web server to a specific version of a resource found at a URL. |
| `Checksum` | [Checksum](shapes-1.md#checksum) | body |  | The checksum or digest of the object. |
| `ObjectParts` | [GetObjectAttributesParts](shapes-1.md#getobjectattributesparts) | body |  | A collection of parts associated with a multipart upload. |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | body |  | Provides the storage class information of the object. Amazon S3 returns this header for all objects except for S3 Standard storage class objects.<br>For more information, see [Storage Classes](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html).<br>Note:<br>Directory buckets - Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `ObjectSize` | long | body |  | The size of the object in bytes. |

Errors: [`NoSuchKey`](shapes-2.md#nosuchkey)

### `GetObjectLegalHold`

- Note:<br>This operation is not supported for directory buckets.<br>Gets an object's current legal hold status. For more information, see [Locking Objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock.html).<br>This functionality is not supported for Amazon S3 on Outposts.<br>The following action is related to `GetObjectLegalHold`:<br>- [GetObjectAttributes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?legal-hold` (success 200)
- CLI: `aws s3api get-object-legal-hold`
- boto3: `get_object_legal_hold` (client `s3`)
- IAM actions: `s3:GetObjectLegalHold`, `s3-object-lambda:GetObjectLegalHold`

Request (`GetObjectLegalHoldRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name containing the object whose legal hold status you want to retrieve.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide. |
| `Key` | string | uri | yes | length 1.. | The key name for the object whose legal hold status you want to retrieve. |
| `VersionId` | string | query `versionId` | no |  | The version ID of the object whose legal hold status you want to retrieve. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetObjectLegalHoldOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LegalHold` | [ObjectLockLegalHold](shapes-2.md#objectlocklegalhold) | payload |  | The current legal hold status for the specified object. |

### `GetObjectLockConfiguration`

- Note:<br>This operation is not supported for directory buckets.<br>Gets the Object Lock configuration for a bucket. The rule specified in the Object Lock configuration will be applied by default to every new object placed in the specified bucket. For more information, see [Locking Objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock.html).<br>The following action is related to `GetObjectLockConfiguration`:<br>- [GetObjectAttributes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?object-lock` (success 200)
- CLI: `aws s3api get-object-lock-configuration`
- boto3: `get_object_lock_configuration` (client `s3`)
- IAM actions: `s3:GetBucketObjectLockConfiguration`

Request (`GetObjectLockConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket whose Object Lock configuration you want to retrieve.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetObjectLockConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ObjectLockConfiguration` | [ObjectLockConfiguration](shapes-2.md#objectlockconfiguration) | payload |  | The specified bucket's Object Lock configuration. |

### `GetObjectRetention`

- Note:<br>This operation is not supported for directory buckets.<br>Retrieves an object's retention settings. For more information, see [Locking Objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock.html).<br>This functionality is not supported for Amazon S3 on Outposts.<br>The following action is related to `GetObjectRetention`:<br>- [GetObjectAttributes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?retention` (success 200)
- CLI: `aws s3api get-object-retention`
- boto3: `get_object_retention` (client `s3`)
- IAM actions: `s3:GetObjectRetention`, `s3-object-lambda:GetObjectRetention`

Request (`GetObjectRetentionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name containing the object whose retention settings you want to retrieve.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide. |
| `Key` | string | uri | yes | length 1.. | The key name for the object whose retention settings you want to retrieve. |
| `VersionId` | string | query `versionId` | no |  | The version ID for the object whose retention settings you want to retrieve. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetObjectRetentionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Retention` | [ObjectLockRetention](shapes-2.md#objectlockretention) | payload |  | The container element for an object's retention settings. |

### `GetObjectTagging`

- Note:<br>This operation is not supported for directory buckets.<br>Returns the tag-set of an object. You send the GET request against the tagging subresource associated with the object.<br>To use this operation, you must have permission to perform the `s3:GetObjectTagging` action. By default, the GET action returns information about current version of an object. For a versioned bucket, you can have multiple versions of an object in your bucket. To retrieve tags of any other version, use the versionId query parameter. You also need permission for the `s3:GetObjectVersionTagging` action.<br>By default, the bucket owner has this permission and can grant this permission to others.<br>For information about the Amazon S3 object tagging feature, see [Object Tagging](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-tagging.html).<br>The following actions are related to `GetObjectTagging`:<br>- [DeleteObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjectTagging.html)<br>- [GetObjectAttributes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html)<br>- [PutObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectTagging.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?tagging` (success 200)
- CLI: `aws s3api get-object-tagging`
- boto3: `get_object_tagging` (client `s3`)
- IAM actions: `s3:GetObjectTagging`, `s3:GetObjectVersionTagging`, `s3-object-lambda:GetObjectTagging`, `s3-outposts:GetObjectTagging`

Request (`GetObjectTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name containing the object for which to get the tagging information.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `Key` | string | uri | yes | length 1.. | Object key for which to get the tagging information. |
| `VersionId` | string | query `versionId` | no |  | The versionId of the object for which to get the tagging information. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |

Response (`GetObjectTaggingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VersionId` | string | header `x-amz-version-id` |  | The versionId of the object for which you got the tagging information. |
| `TagSet` | list<[Tag](shapes-2.md#tag)> | body |  | Contains the tag set. |

Example from the model (`smithy.api#examples` of `GetObjectTagging`, lines 36084-36101 of the model file, verbatim): To retrieve tag set of a specific object version

```json
          {
            "title": "To retrieve tag set of a specific object version",
            "documentation": "The following example retrieves tag set of an object. The request specifies object version.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "exampleobject",
              "VersionId": "ydlaNkwWm0SfKJR.T1b1fIdPRbldTYRI"
            },
            "output": {
              "VersionId": "ydlaNkwWm0SfKJR.T1b1fIdPRbldTYRI",
              "TagSet": [
                {
                  "Value": "Value1",
                  "Key": "Key1"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `GetObjectTagging`, lines 36102-36122 of the model file, verbatim): To retrieve tag set of an object

```json
          {
            "title": "To retrieve tag set of an object",
            "documentation": "The following example retrieves tag set of an object.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg"
            },
            "output": {
              "VersionId": "null",
              "TagSet": [
                {
                  "Value": "Value4",
                  "Key": "Key4"
                },
                {
                  "Value": "Value3",
                  "Key": "Key3"
                }
              ]
            }
          }
```

### `GetObjectTorrent`

- Note:<br>This operation is not supported for directory buckets.<br>Returns torrent files from a bucket. BitTorrent can save you bandwidth when you're distributing large files.<br>Note:<br>You can get torrent only for objects that are less than 5 GB in size, and that are not encrypted using server-side encryption with a customer-provided encryption key.<br>To use GET, you must have READ access to the object.<br>This functionality is not supported for Amazon S3 on Outposts.<br>The following action is related to `GetObjectTorrent`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?torrent` (success 200)
- CLI: `aws s3api get-object-torrent`
- boto3: `get_object_torrent` (client `s3`)
- IAM actions: `s3:GetObject`, `s3:GetObjectTorrent`

Request (`GetObjectTorrentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket containing the object for which to get the torrent files. |
| `Key` | string | uri | yes | length 1.. | The object key for which to get the information. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetObjectTorrentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | blob | payload | model default `""` | A Bencoded dictionary as defined by the BitTorrent specification |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Example from the model (`smithy.api#examples` of `GetObjectTorrent`, lines 36212-36220 of the model file, verbatim): To retrieve torrent files for an object

```json
          {
            "title": "To retrieve torrent files for an object",
            "documentation": "The following example retrieves torrent files of an object.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg"
            },
            "output": {}
          }
```

### `GetPart`

- Retrieves a single part of an in-progress or completed multipart upload.<br>Before retrieving any part corresponding to an upload ID, a multipart upload must be initiated (see [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html)). In response to the initiate request, S3 returns an upload ID, a unique identifier that must be included in the `GetPart` request.<br>Part numbers can be any number from 1 to 10,000, inclusive. A part number uniquely identifies a part and also defines its position within the object being created.<br>The `GetPart` request must specify the full key name for the object. To retrieve a specific range of bytes from a part, use the `Range` header to specify the byte range (for example, `bytes=0-9`).<br>Both the virtual-hosted-style requests and the path-style requests are supported. For a virtual hosted-style request example, the object `photos/2006/February/sample.jpg` is specified as `/photos/2006/February/sample.jpg`. For a path-style request example, the object `photos/2006/February/sample.jpg` in the bucket named `examplebucket` is specified as `/examplebucket/photos/2006/February/sample.jpg`. For more information about request types, see [HTTP Host Header Bucket Specification](https://docs.aws.amazon.com/AmazonS3/latest/dev/VirtualHosting.html#VirtualHostingSpecifyBucket) in the Amazon S3 User Guide.<br>Permissions<br>General purpose bucket permissions - The `s3:GetObject` permission is required to use `GetPart` for unversioned objects or uploads. For versioned objects or uploads, the `s3:GetObjectVersion` permission is required instead. For all requests to in-progress multipart uploads, the `s3:GetIncompleteUpload` permission is also required. For more information, see [Specifying permissions in a policy](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-with-s3-actions.html) in the Amazon S3 User Guide.<br>Storage classes<br>For completed multipart uploads, `GetPart` does not support retrieving a part from an object that is stored in the S3 Glacier Flexible Retrieval storage class, the S3 Glacier Deep Archive storage class, or objects in the Archive Access tier or Deep Archive Access tier of the S3 Intelligent-Tiering storage class. Such requests will return an `InvalidObjectState` error. Restoring is not supported for `GetPart`. For more information about storage classes, see [Using Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) in the Amazon S3 User Guide.<br>Encryption<br>Encryption request headers, like `x-amz-server-side-encryption`, should not be sent for the `GetPart` requests, if your object uses server-side encryption with Amazon S3 managed encryption keys (SSE-S3), server-side encryption with Key Management Service (KMS) keys (SSE-KMS), or dual-layer server-side encryption with Amazon Web Services KMS keys (DSSE-KMS). If you include the header in your `GetPart` requests for the object that uses these types of keys, you’ll get an HTTP `400 Bad Request` error.<br>Server-side encryption with customer-provided keys (SSE-C) is not supported for `GetPart`.<br>Note:<br>`GetPart` is only supported for Amazon S3 general purpose buckets. It is not supported for [Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html), [S3 directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html), and [S3 Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html).<br>`GetPart` is only supported for multipart uploads that were initiated after November 29, 2026, 00:00 UTC. `GetPart` is also not supported for multipart uploads completed with non-consecutive part numbers. Use [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) instead.<br>The following operations are related to `GetPart`:<br>- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html)<br>- [UploadPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html)<br>- [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html)<br>- [AbortMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_AbortMultipartUpload.html)<br>- [ListParts](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListParts.html)<br>- [ListMultipartUploads](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListMultipartUploads.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?part` (success 200)
- CLI: `aws s3api get-part`
- boto3: `get_part` (client `s3`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:GetObject`, `s3:GetObjectVersion`, `s3:GetIncompleteUpload`

Request (`GetPartRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket containing the part to retrieve. |
| `Key` | string | uri | yes | length 1.. | Object key for which the multipart upload was initiated. |
| `Range` | string | header `Range` | no |  | Downloads the specified byte range of a part. For more information about the HTTP Range header, see [https://www.rfc-editor.org/rfc/rfc9110.html#name-range](https://www.rfc-editor.org/rfc/rfc9110.html#name-range).<br>Note:<br>Amazon S3 doesn't support retrieving multiple ranges of data per `GetPart` request. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `UploadId` | string | query `uploadId` | yes |  | Upload ID identifying the multipart upload to retrieve the specified part from. |
| `PartNumber` | integer | query `partNumber` | yes |  | Part number of the part to retrieve. This is a positive integer between 1 and 10,000. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `ChecksumMode` | [ChecksumMode](shapes-1.md#checksummode) | header `x-amz-checksum-mode` | no |  | To retrieve the checksum, this mode must be enabled. |

Response (`GetPartOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | blob | payload | model default `""` | Part data. |
| `AcceptRanges` | string | header `accept-ranges` |  | Indicates that a range of bytes was specified in the request. |
| `ContentLength` | long | header `Content-Length` |  | The size of the retrieved part in bytes. |
| `ETag` | string | header `ETag` |  | The entity tag of the part. |
| `MultipartUploadStatus` | [MultipartUploadStatus](shapes-2.md#multipartuploadstatus) | header `x-amz-multipart-upload-status` |  | The status of the multipart upload. Possible values are:<br>- `IN_PROGRESS` - `CompleteMultipartUpload` has not been called. The part data exists, and can be overwritten by a subsequent `UploadPart` call with the same part number.<br>- `COMPLETED` - `CompleteMultipartUpload` has been called. The part data is immutable, and the full object exists. |
| `ChecksumCRC32` | string | header `x-amz-checksum-crc32` |  | The Base64 encoded, 32-bit `CRC32` checksum of the part. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | header `x-amz-checksum-crc32c` |  | The Base64 encoded, 32-bit `CRC32C` checksum of the part. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | header `x-amz-checksum-crc64nvme` |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the part. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumSHA1` | string | header `x-amz-checksum-sha1` |  | The Base64 encoded, 160-bit `SHA1` digest of the part. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | header `x-amz-checksum-sha256` |  | The Base64 encoded, 256-bit `SHA256` digest of the part. This checksum is only present if the checksum was uploaded with the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | header `x-amz-checksum-sha512` |  | The Base64 encoded, 512-bit `SHA512` digest of the part. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumMD5` | string | header `x-amz-checksum-md5` |  | The Base64 encoded, 128-bit `MD5` digest of the part. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH64` | string | header `x-amz-checksum-xxhash64` |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the part. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH3` | string | header `x-amz-checksum-xxhash3` |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the part. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH128` | string | header `x-amz-checksum-xxhash128` |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the part. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `VersionId` | string | header `x-amz-version-id` |  | Version ID of the object. |
| `ContentRange` | string | header `Content-Range` |  | The portion of the part that was returned in the response. |
| `ServerSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | header `x-amz-server-side-encryption` |  | The server-side encryption algorithm used when storing this multipart upload in Amazon S3. |
| `SSEKMSKeyId` | string | header `x-amz-server-side-encryption-aws-kms-key-id` | sensitive | If present, indicates the ID of the KMS key that was used for object encryption. |
| `BucketKeyEnabled` | boolean | header `x-amz-server-side-encryption-bucket-key-enabled` |  | Indicates whether the multipart upload uses an S3 Bucket Key for server-side encryption with Key Management Service (KMS) keys (SSE-KMS). |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | header `x-amz-storage-class` |  | Provides storage class information about where this part is stored.<br>For in-progress multipart uploads, this header can return any of the valid values listed for this header.<br>Note:<br>For completed multipart uploads, `GetPart` doesn't support the `GLACIER`, `DEEP_ARCHIVE`, or objects in the Archive Access tier or Deep Archive Access tier of the `INTELLIGENT_TIERING` storage classes. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Errors: [`InvalidObjectState`](shapes-1.md#invalidobjectstate), [`NoSuchBucket`](shapes-2.md#nosuchbucket), [`NoSuchPart`](shapes-2.md#nosuchpart), [`NoSuchUpload`](shapes-2.md#nosuchupload)

### `GetPublicAccessBlock`

- Note:<br>This operation is not supported for directory buckets.<br>Retrieves the `PublicAccessBlock` configuration for an Amazon S3 bucket. This operation returns the bucket-level configuration only. To understand the effective public access behavior, you must also consider account-level settings (which may inherit from organization-level policies). To use this operation, you must have the `s3:GetBucketPublicAccessBlock` permission. For more information about Amazon S3 permissions, see [Specifying Permissions in a Policy](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-with-s3-actions.html).<br>Important:<br>When Amazon S3 evaluates the `PublicAccessBlock` configuration for a bucket or an object, it checks the `PublicAccessBlock` configuration for both the bucket (or the bucket that contains the object) and the bucket owner's account. Account-level settings automatically inherit from organization-level policies when present. If the `PublicAccessBlock` settings are different between the bucket and the account, Amazon S3 uses the most restrictive combination of the bucket-level and account-level settings.<br>For more information about when Amazon S3 considers a bucket or an object public, see [The Meaning of "Public"](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html#access-control-block-public-access-policy-status).<br>The following operations are related to `GetPublicAccessBlock`:<br>- [Using Amazon S3 Block Public Access](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html)<br>- [PutPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutPublicAccessBlock.html)<br>- [GetPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPublicAccessBlock.html)<br>- [DeletePublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeletePublicAccessBlock.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?publicAccessBlock` (success 200)
- CLI: `aws s3api get-public-access-block`
- boto3: `get_public_access_block` (client `s3`)
- IAM actions: `s3:GetBucketPublicAccessBlock`

Request (`GetPublicAccessBlockRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the Amazon S3 bucket whose `PublicAccessBlock` configuration you want to retrieve. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`GetPublicAccessBlockOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublicAccessBlockConfiguration` | [PublicAccessBlockConfiguration](shapes-2.md#publicaccessblockconfiguration) | payload |  | The `PublicAccessBlock` configuration currently in effect for this Amazon S3 bucket. |

### `HeadBucket`

- You can use this operation to determine if a bucket exists and if you have permission to access it. The action returns a `200 OK` HTTP status code if the bucket exists and you have permission to access it. You can make a `HeadBucket` call on any bucket name to any Region in the partition, and regardless of the permissions on the bucket, you will receive a response header with the correct bucket location so that you can then make a proper, signed request to the appropriate Regional endpoint.<br>Note:<br>If the bucket doesn't exist or you don't have permission to access it, the `HEAD` request returns a generic `400 Bad Request`, `403 Forbidden`, or `404 Not Found` HTTP status code. A message body isn't included, so you can't determine the exception beyond these HTTP response codes.<br>Authentication and authorization<br>General purpose buckets - Request to public buckets that grant the s3:ListBucket permission publicly do not need to be signed. All other `HeadBucket` requests must be authenticated and signed by using IAM credentials (access key ID and secret access key for the IAM identities). All headers with the `x-amz-` prefix, including `x-amz-copy-source`, must be signed. For more information, see [REST Authentication](https://docs.aws.amazon.com/AmazonS3/latest/dev/RESTAuthentication.html).<br>Directory buckets - You must use IAM credentials to authenticate and authorize your access to the `HeadBucket` API operation, instead of using the temporary security credentials through the `CreateSession` API operation.<br>Amazon Web Services CLI or SDKs handles authentication and authorization on your behalf.<br>Permissions<br>- General purpose bucket permissions - To use this operation, you must have permissions to perform the `s3:ListBucket` action. The bucket owner has this permission by default and can grant this permission to others. For more information about permissions, see [Managing access permissions to your Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - You must have the `s3express:CreateSession` permission in the `Action` element of a policy. If no session mode is specified, the session will be created with the maximum allowable privilege, attempting `ReadWrite` first, then `ReadOnly` if `ReadWrite` is not permitted. If you want to explicitly restrict the access to be read-only, you can set the `s3express:SessionMode` condition key to `ReadOnly` on the bucket.<br>For more information about example bucket policies, see [Example bucket policies for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html) and [Amazon Web Services Identity and Access Management (IAM) identity-based policies for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-identity-policies.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>Note:<br>You must make requests for this API operation to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `HEAD /{Bucket}` (success 200)
- CLI: `aws s3api head-bucket`
- boto3: `head_bucket` (client `s3`)
- IAM actions: `s3:ListBucket`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:CreateSession`

Request (`HeadBucketRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Object Lambda access points - When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError`, see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList).<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`HeadBucketOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BucketArn` | string | header `x-amz-bucket-arn` | length 1..128; pattern `^arn:[^:]+:(s3\|s3express):` | The Amazon Resource Name (ARN) of the S3 bucket. ARNs uniquely identify Amazon Web Services resources across all of Amazon Web Services.<br>Note:<br>This parameter is only supported for S3 directory buckets. For more information, see [Using tags with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html). |
| `BucketLocationType` | [LocationType](shapes-1.md#locationtype) | header `x-amz-bucket-location-type` |  | The type of location where the bucket is created.<br>Note:<br>This functionality is only supported by directory buckets. |
| `BucketLocationName` | string | header `x-amz-bucket-location-name` |  | The name of the location where the bucket will be created.<br>For directory buckets, the Zone ID of the Availability Zone or the Local Zone where the bucket is created. An example Zone ID value for an Availability Zone is `usw2-az1`.<br>Note:<br>This functionality is only supported by directory buckets. |
| `BucketRegion` | string | header `x-amz-bucket-region` | length 0..20 | The Region that the bucket is located. |
| `AccessPointAlias` | boolean | header `x-amz-access-point-alias` |  | Indicates whether the bucket name used in the request is an access point alias.<br>Note:<br>For directory buckets, the value of this field is `false`. |

Errors: [`NotFound`](shapes-2.md#notfound)

Example from the model (`smithy.api#examples` of `HeadBucket`, lines 36755-36761 of the model file, verbatim): To determine if bucket exists

```json
          {
            "title": "To determine if bucket exists",
            "documentation": "This operation checks to see if a bucket exists.",
            "input": {
              "Bucket": "acl1"
            }
          }
```

### `HeadObject`

- The `HEAD` operation retrieves metadata from an object without returning the object itself. This operation is useful if you're interested only in an object's metadata.<br>Note:<br>A `HEAD` request has the same options as a `GET` operation on an object. The response is identical to the `GET` response except that there is no response body. Because of this, if the `HEAD` request generates an error, it returns a generic code, such as `400 Bad Request`, `403 Forbidden`, `404 Not Found`, `405 Method Not Allowed`, `412 Precondition Failed`, or `304 Not Modified`. It's not possible to retrieve the exact exception of these error codes.<br>Request headers are limited to 8 KB in size. For more information, see [Common Request Headers](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTCommonRequestHeaders.html).<br>Permissions<br>- General purpose bucket permissions - To use `HEAD`, you must have the `s3:GetObject` permission. You need the relevant read object (or version) permission for this operation. For more information, see [Actions, resources, and condition keys for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/dev/list_amazons3.html) in the Amazon S3 User Guide. For more information about the permissions to S3 API operations by S3 resource types, see Required permissions for Amazon S3 API operations in the Amazon S3 User Guide.<br>If the object you request doesn't exist, the error that Amazon S3 returns depends on whether you also have the `s3:ListBucket` permission.<br>- If you have the `s3:ListBucket` permission on the bucket, Amazon S3 returns an HTTP status code `404 Not Found` error.<br>- If you don’t have the `s3:ListBucket` permission, Amazon S3 returns an HTTP status code `403 Forbidden` error.<br>- Directory bucket permissions - To grant access to this API operation on a directory bucket, we recommend that you use the [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) API operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an IAM identity-based policy. Then, you make the `CreateSession` API call on the bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. Amazon Web Services CLI or SDKs create session and refresh the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html).<br>If you enable `x-amz-checksum-mode` in the request and the object is encrypted with Amazon Web Services Key Management Service (Amazon Web Services KMS), you must also have the `kms:GenerateDataKey` and `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the KMS key to retrieve the checksum of the object.<br>Encryption<br>Note:<br>Encryption request headers, like `x-amz-server-side-encryption`, should not be sent for `HEAD` requests if your object uses server-side encryption with Key Management Service (KMS) keys (SSE-KMS), dual-layer server-side encryption with Amazon Web Services KMS keys (DSSE-KMS), or server-side encryption with Amazon S3 managed encryption keys (SSE-S3). The `x-amz-server-side-encryption` header is used when you `PUT` an object to S3 and want to specify the encryption method. If you include this header in a `HEAD` request for an object that uses these types of keys, you’ll get an HTTP `400 Bad Request` error. It's because the encryption method can't be changed when you retrieve the object.<br>If you encrypt an object by using server-side encryption with customer-provided encryption keys (SSE-C) when you store the object in Amazon S3, then when you retrieve the metadata from the object, you must use the following headers to provide the encryption key for the server to be able to retrieve the object's metadata. The headers are:<br>- `x-amz-server-side-encryption-customer-algorithm`<br>- `x-amz-server-side-encryption-customer-key`<br>- `x-amz-server-side-encryption-customer-key-MD5`<br>For more information about SSE-C, see [Server-Side Encryption (Using Customer-Provided Encryption Keys)](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>Directory bucket - For directory buckets, there are only two supported options for server-side encryption: SSE-S3 and SSE-KMS. SSE-C isn't supported. For more information, see [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-serv-side-encryption.html) in the Amazon S3 User Guide.<br>Versioning<br>- If the current version of the object is a delete marker, Amazon S3 behaves as if the object was deleted and includes `x-amz-delete-marker: true` in the response.<br>- If the specified version is a delete marker, the response returns a `405 Method Not Allowed` error and the `Last-Modified: timestamp` response header.<br>Note:<br>- Directory buckets - Delete marker is not supported for directory buckets.<br>- Directory buckets - S3 Versioning isn't enabled and supported for directory buckets. For this API operation, only the `null` value of the version ID is supported by directory buckets. You can only specify `null` to the `versionId` query parameter in the request.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>Note:<br>For directory buckets, you must make requests for this API operation to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://amzn-s3-demo-bucket.s3express-zone-id.region-code.amazonaws.com/key-name`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>The following actions are related to `HeadObject`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [GetObjectAttributes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `HEAD /{Bucket}/{Key+}` (success 200)
- CLI: `aws s3api head-object`
- boto3: `head_object` (client `s3`)
- IAM actions: `s3:GetObject`, `s3:GetObjectLegalHold`, `s3:GetObjectRetention`, `s3-object-lambda:GetObject`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:ListBucket`, `s3express:CreateSession`, `kms:GenerateDataKey`, `kms:Decrypt`

Request (`HeadObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket that contains the object.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `IfMatch` | string | header `If-Match` | no |  | Return the object only if its entity tag (ETag) is the same as the one specified; otherwise, return a 412 (precondition failed) error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows:<br>- `If-Match` condition evaluates to `true`, and;<br>- `If-Unmodified-Since` condition evaluates to `false`;<br>Then Amazon S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `IfModifiedSince` | timestamp | header `If-Modified-Since` | no |  | Return the object only if it has been modified since the specified time; otherwise, return a 304 (not modified) error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:<br>- `If-None-Match` condition evaluates to `false`, and;<br>- `If-Modified-Since` condition evaluates to `true`;<br>Then Amazon S3 returns the `304 Not Modified` response code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `IfNoneMatch` | string | header `If-None-Match` | no |  | Return the object only if its entity tag (ETag) is different from the one specified; otherwise, return a 304 (not modified) error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:<br>- `If-None-Match` condition evaluates to `false`, and;<br>- `If-Modified-Since` condition evaluates to `true`;<br>Then Amazon S3 returns the `304 Not Modified` response code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `IfUnmodifiedSince` | timestamp | header `If-Unmodified-Since` | no |  | Return the object only if it has not been modified since the specified time; otherwise, return a 412 (precondition failed) error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows:<br>- `If-Match` condition evaluates to `true`, and;<br>- `If-Unmodified-Since` condition evaluates to `false`;<br>Then Amazon S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232). |
| `Key` | string | uri | yes | length 1.. | The object key. |
| `Range` | string | header `Range` | no |  | HeadObject returns only the metadata for an object. If the Range is satisfiable, only the `ContentLength` is affected in the response. If the Range is not satisfiable, S3 returns a `416 - Requested Range Not Satisfiable` error. |
| `ResponseCacheControl` | string | query `response-cache-control` | no |  | Sets the `Cache-Control` header of the response. |
| `ResponseContentDisposition` | string | query `response-content-disposition` | no |  | Sets the `Content-Disposition` header of the response. |
| `ResponseContentEncoding` | string | query `response-content-encoding` | no |  | Sets the `Content-Encoding` header of the response. |
| `ResponseContentLanguage` | string | query `response-content-language` | no |  | Sets the `Content-Language` header of the response. |
| `ResponseContentType` | string | query `response-content-type` | no |  | Sets the `Content-Type` header of the response. |
| `ResponseExpires` | timestamp | query `response-expires` | no |  | Sets the `Expires` header of the response. |
| `VersionId` | string | query `versionId` | no |  | Version ID used to reference a specific version of the object.<br>Note:<br>For directory buckets in this API operation, only the `null` value of the version ID is supported. |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` | no |  | Specifies the algorithm to use when encrypting the object (for example, AES256).<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKey` | string | header `x-amz-server-side-encryption-customer-key` | no | sensitive | Specifies the customer-provided encryption key for Amazon S3 to use in encrypting data. This value is used to store the object and then it is discarded; Amazon S3 does not store the encryption key. The key must be appropriate for use with the algorithm specified in the `x-amz-server-side-encryption-customer-algorithm` header.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` | no |  | Specifies the 128-bit MD5 digest of the encryption key according to RFC 1321. Amazon S3 uses this header for a message integrity check to ensure that the encryption key was transmitted without error.<br>Note:<br>This functionality is not supported for directory buckets. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `PartNumber` | integer | query `partNumber` | no |  | Part number of the object being read. This is a positive integer between 1 and 10,000. Effectively performs a 'ranged' HEAD request for the part specified. Useful querying about the size of the part and the number of parts in this object. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `ChecksumMode` | [ChecksumMode](shapes-1.md#checksummode) | header `x-amz-checksum-mode` | no |  | To retrieve the checksum, this parameter must be enabled.<br>General purpose buckets - If you enable checksum mode and the object is uploaded with a [checksum](https://docs.aws.amazon.com/AmazonS3/latest/API/API_Checksum.html) and encrypted with an Key Management Service (KMS) key, you must have permission to use the `kms:Decrypt` action to retrieve the checksum.<br>Directory buckets - If you enable `ChecksumMode` and the object is encrypted with Amazon Web Services Key Management Service (Amazon Web Services KMS), you must also have the `kms:GenerateDataKey` and `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the KMS key to retrieve the checksum of the object. |

Response (`HeadObjectOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeleteMarker` | boolean | header `x-amz-delete-marker` |  | Specifies whether the object retrieved was (true) or was not (false) a Delete Marker. If false, this response header does not appear in the response.<br>Note:<br>This functionality is not supported for directory buckets. |
| `AcceptRanges` | string | header `accept-ranges` |  | Indicates that a range of bytes was specified. |
| `Expiration` | string | header `x-amz-expiration` |  | If the object expiration is configured (see [`PutBucketLifecycleConfiguration`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html)), the response includes this header. It includes the `expiry-date` and `rule-id` key-value pairs providing object expiration information. The value of the `rule-id` is URL-encoded.<br>Note:<br>Object expiration information is not returned in directory buckets and this header returns the value "`NotImplemented`" in all responses for directory buckets. |
| `Restore` | string | header `x-amz-restore` |  | If the object is an archived object (an object whose storage class is GLACIER), the response includes this header if either the archive restoration is in progress (see [RestoreObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_RestoreObject.html) or an archive copy is already restored.<br>If an archive copy is already restored, the header value indicates when Amazon S3 is scheduled to delete the object copy. For example:<br>`x-amz-restore: ongoing-request="false", expiry-date="Fri, 21 Dec 2012 00:00:00 GMT"`<br>If the object restoration is in progress, the header returns the value `ongoing-request="true"`.<br>For more information about archiving objects, see [Transitioning Objects: General Considerations](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lifecycle-mgmt.html#lifecycle-transition-general-considerations).<br>Note:<br>This functionality is not supported for directory buckets. Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `ArchiveStatus` | [ArchiveStatus](shapes-1.md#archivestatus) | header `x-amz-archive-status` |  | The archive state of the head object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `LastModified` | timestamp | header `Last-Modified` |  | Date and time when the object was last modified. |
| `ContentLength` | long | header `Content-Length` |  | Size of the body in bytes. |
| `ChecksumCRC32` | string | header `x-amz-checksum-crc32` |  | The Base64 encoded, 32-bit `CRC32 checksum` of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | header `x-amz-checksum-crc32c` |  | The Base64 encoded, 32-bit `CRC32C` checksum of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | header `x-amz-checksum-crc64nvme` |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumSHA1` | string | header `x-amz-checksum-sha1` |  | The Base64 encoded, 160-bit `SHA1` digest of the object. This checksum is only present if the checksum was uploaded with the object. When you use the API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | header `x-amz-checksum-sha256` |  | The Base64 encoded, 256-bit `SHA256` digest of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | header `x-amz-checksum-sha512` |  | The Base64 encoded, 512-bit `SHA512` digest of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumMD5` | string | header `x-amz-checksum-md5` |  | The Base64 encoded, 128-bit `MD5` digest of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH64` | string | header `x-amz-checksum-xxhash64` |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH3` | string | header `x-amz-checksum-xxhash3` |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH128` | string | header `x-amz-checksum-xxhash128` |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | header `x-amz-checksum-type` |  | The checksum type, which determines how part-level checksums are combined to create an object-level checksum for multipart objects. You can use this header response to verify that the checksum type that is received is the same checksum type that was specified in `CreateMultipartUpload` request. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ETag` | string | header `ETag` |  | An entity tag (ETag) is an opaque identifier assigned by a web server to a specific version of a resource found at a URL. |
| `MissingMeta` | integer | header `x-amz-missing-meta` |  | This is set to the number of metadata entries not returned in `x-amz-meta` headers. This can happen if you create metadata using an API like SOAP that supports more flexible metadata than the REST API. For example, using SOAP, you can create metadata whose values are not legal HTTP headers.<br>Note:<br>This functionality is not supported for directory buckets. |
| `VersionId` | string | header `x-amz-version-id` |  | Version ID of the object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `CacheControl` | string | header `Cache-Control` |  | Specifies caching behavior along the request/reply chain. |
| `ContentDisposition` | string | header `Content-Disposition` |  | Specifies presentational information for the object. |
| `ContentEncoding` | string | header `Content-Encoding` |  | Indicates what content encodings have been applied to the object and thus what decoding mechanisms must be applied to obtain the media-type referenced by the Content-Type header field. |
| `ContentLanguage` | string | header `Content-Language` |  | The language the content is in. |
| `ContentType` | string | header `Content-Type` |  | A standard MIME type describing the format of the object data. |
| `ContentRange` | string | header `Content-Range` |  | The portion of the object returned in the response for a `GET` request. |
| `Expires` | string | header `Expires` |  | The date and time at which the object is no longer cacheable. |
| `WebsiteRedirectLocation` | string | header `x-amz-website-redirect-location` |  | If the bucket is configured as a website, redirects requests for this object to another object in the same bucket or to an external URL. Amazon S3 stores the value of this header in the object metadata.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ServerSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | header `x-amz-server-side-encryption` |  | The server-side encryption algorithm used when you store this object in Amazon S3 or Amazon FSx.<br>Note:<br>When accessing data stored in Amazon FSx file systems using S3 access points, the only valid server side encryption option is `aws:fsx`. |
| `Metadata` | map<string, string> | headers `x-amz-meta-*` |  | A map of metadata to store with the object in S3. |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` |  | If server-side encryption with a customer-provided encryption key was requested, the response will include this header to confirm the encryption algorithm that's used.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` |  | If server-side encryption with a customer-provided encryption key was requested, the response will include this header to provide the round-trip message integrity verification of the customer-provided encryption key.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSEKMSKeyId` | string | header `x-amz-server-side-encryption-aws-kms-key-id` | sensitive | If present, indicates the ID of the KMS key that was used for object encryption. |
| `BucketKeyEnabled` | boolean | header `x-amz-server-side-encryption-bucket-key-enabled` |  | Indicates whether the object uses an S3 Bucket Key for server-side encryption with Key Management Service (KMS) keys (SSE-KMS). |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | header `x-amz-storage-class` |  | Provides storage class information of the object. Amazon S3 returns this header for all objects except for S3 Standard storage class objects.<br>For more information, see [Storage Classes](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html).<br>Note:<br>Directory buckets - Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |
| `ReplicationStatus` | [ReplicationStatus](shapes-2.md#replicationstatus) | header `x-amz-replication-status` |  | Amazon S3 can return this header if your request involves a bucket that is either a source or a destination in a replication rule.<br>In replication, you have a source bucket on which you configure replication and destination bucket or buckets where Amazon S3 stores object replicas. When you request an object (`GetObject`) or object metadata (`HeadObject`) from these buckets, Amazon S3 will return the `x-amz-replication-status` header in the response as follows:<br>- If requesting an object from the source bucket, Amazon S3 will return the `x-amz-replication-status` header if the object in your request is eligible for replication.<br>For example, suppose that in your replication configuration, you specify object prefix `TaxDocs` requesting Amazon S3 to replicate objects with key prefix `TaxDocs`. Any objects you upload with this key name prefix, for example `TaxDocs/document1.pdf`, are eligible for replication. For any object request with this key name prefix, Amazon S3 will return the `x-amz-replication-status` header with value PENDING, COMPLETED or FAILED indicating object replication status.<br>- If requesting an object from a destination bucket, Amazon S3 will return the `x-amz-replication-status` header with value REPLICA if the object in your request is a replica that Amazon S3 created and there is no replica modification replication in progress.<br>- When replicating objects to multiple destination buckets, the `x-amz-replication-status` header acts differently. The header of the source object will only return a value of COMPLETED when replication is successful to all destinations. The header will remain at value PENDING until replication has completed for all destinations. If one or more destinations fails replication the header will return FAILED.<br>For more information, see [Replication](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html).<br>Note:<br>This functionality is not supported for directory buckets. |
| `PartsCount` | integer | header `x-amz-mp-parts-count` |  | The count of parts this object has. This value is only returned if you specify `partNumber` in your request and the object was uploaded as a multipart upload. |
| `TagCount` | integer | header `x-amz-tagging-count` |  | The number of tags, if any, on the object, when you have the relevant permission to read object tags.<br>You can use [GetObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTagging.html) to retrieve the tag set associated with an object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockMode` | [ObjectLockMode](shapes-2.md#objectlockmode) | header `x-amz-object-lock-mode` |  | The Object Lock mode, if any, that's in effect for this object. This header is only returned if the requester has the `s3:GetObjectRetention` permission. For more information about S3 Object Lock, see [Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock.html).<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockRetainUntilDate` | timestamp | header `x-amz-object-lock-retain-until-date` |  | The date and time when the Object Lock retention period expires. This header is only returned if the requester has the `s3:GetObjectRetention` permission.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockLegalHoldStatus` | [ObjectLockLegalHoldStatus](shapes-2.md#objectlocklegalholdstatus) | header `x-amz-object-lock-legal-hold` |  | Specifies whether a legal hold is in effect for this object. This header is only returned if the requester has the `s3:GetObjectLegalHold` permission. This header is not returned if the specified version of this object has never had a legal hold applied. For more information about S3 Object Lock, see [Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock.html).<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHold` | [ObjectLockEventHold](shapes-2.md#objectlockeventhold) | header `x-amz-object-lock-event-hold` |  | The event hold status for this object. This header is only returned if the requester has the `s3:GetObjectRetention` permission.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHoldDurationDays` | integer | header `x-amz-object-lock-event-hold-duration-days` |  | The event hold duration in days for this object. Only returned when the event hold is enabled.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHoldDurationYears` | integer | header `x-amz-object-lock-event-hold-duration-years` |  | The event hold duration in years for this object. Only returned when the event hold is enabled.<br>Note:<br>This functionality is not supported for directory buckets. |

Errors: [`NotFound`](shapes-2.md#notfound)

Example from the model (`smithy.api#examples` of `HeadObject`, lines 36885-36901 of the model file, verbatim): To retrieve metadata of an object without returning the object itself

```json
          {
            "title": "To retrieve metadata of an object without returning the object itself",
            "documentation": "The following example retrieves an object metadata.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg"
            },
            "output": {
              "AcceptRanges": "bytes",
              "ContentType": "image/jpeg",
              "LastModified": "2016-12-15T01:19:41.000Z",
              "ContentLength": 3191,
              "VersionId": "null",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\"",
              "Metadata": {}
            }
          }
```

### `ListBucketAnalyticsConfigurations`

- Note:<br>This operation is not supported for directory buckets.<br>Lists the analytics configurations for the bucket. You can have up to 1,000 analytics configurations per bucket.<br>This action supports list pagination and does not return more than 100 configurations at a time. You should always check the `IsTruncated` element in the response. If there are no more configurations to list, `IsTruncated` is set to false. If there are more configurations to list, `IsTruncated` is set to true, and there will be a value in `NextContinuationToken`. You use the `NextContinuationToken` value to continue the pagination of the list by passing the value in continuation-token in the request to `GET` the next page.<br>To use this operation, you must have permissions to perform the `s3:GetAnalyticsConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>For information about Amazon S3 analytics feature, see [Amazon S3 Analytics – Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/dev/analytics-storage-class.html).<br>The following operations are related to `ListBucketAnalyticsConfigurations`:<br>- [GetBucketAnalyticsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketAnalyticsConfiguration.html)<br>- [DeleteBucketAnalyticsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketAnalyticsConfiguration.html)<br>- [PutBucketAnalyticsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketAnalyticsConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?analytics&x-id=ListBucketAnalyticsConfigurations` (success 200)
- CLI: `aws s3api list-bucket-analytics-configurations`
- boto3: `list_bucket_analytics_configurations` (client `s3`)
- IAM actions: `s3:GetAnalyticsConfiguration`

Request (`ListBucketAnalyticsConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket from which analytics configurations are retrieved. |
| `ContinuationToken` | string | query `continuation-token` | no |  | The `ContinuationToken` that represents a placeholder from where this request should begin. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`ListBucketAnalyticsConfigurationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IsTruncated` | boolean | body |  | Indicates whether the returned list of analytics configurations is complete. A value of true indicates that the list is not complete and the NextContinuationToken will be provided for a subsequent request. |
| `ContinuationToken` | string | body |  | The marker that is used as a starting point for this analytics configuration list response. This value is present if it was sent in the request. |
| `NextContinuationToken` | string | body |  | `NextContinuationToken` is sent when `isTruncated` is true, which indicates that there are more analytics configurations to list. The next request must include this `NextContinuationToken`. The token is obfuscated and is not a usable value. |
| `AnalyticsConfigurationList` | list<[AnalyticsConfiguration](shapes-1.md#analyticsconfiguration)> | body |  | The list of analytics configurations for a bucket. |

### `ListBucketIntelligentTieringConfigurations`

- Note:<br>This operation is not supported for directory buckets.<br>Lists the S3 Intelligent-Tiering configuration from the specified bucket.<br>The S3 Intelligent-Tiering storage class is designed to optimize storage costs by automatically moving data to the most cost-effective storage access tier, without performance impact or operational overhead. S3 Intelligent-Tiering delivers automatic cost savings in three low latency and high throughput access tiers. To get the lowest storage cost on data that can be accessed in minutes to hours, you can choose to activate additional archiving capabilities.<br>The S3 Intelligent-Tiering storage class is the ideal storage class for data with unknown, changing, or unpredictable access patterns, independent of object size or retention period. If the size of an object is less than 128 KB, it is not monitored and not eligible for auto-tiering. Smaller objects can be stored, but they are always charged at the Frequent Access tier rates in the S3 Intelligent-Tiering storage class.<br>For more information, see [Storage class for automatically optimizing frequently and infrequently accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html#sc-dynamic-data-access).<br>Operations related to `ListBucketIntelligentTieringConfigurations` include:<br>- [DeleteBucketIntelligentTieringConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketIntelligentTieringConfiguration.html)<br>- [PutBucketIntelligentTieringConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketIntelligentTieringConfiguration.html)<br>- [GetBucketIntelligentTieringConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketIntelligentTieringConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?intelligent-tiering&x-id=ListBucketIntelligentTieringConfigurations` (success 200)
- CLI: `aws s3api list-bucket-intelligent-tiering-configurations`
- boto3: `list_bucket_intelligent_tiering_configurations` (client `s3`)
- IAM actions: `s3:GetIntelligentTieringConfiguration`

Request (`ListBucketIntelligentTieringConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the Amazon S3 bucket whose configuration you want to modify or retrieve. |
| `ContinuationToken` | string | query `continuation-token` | no |  | The `ContinuationToken` that represents a placeholder from where this request should begin. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`ListBucketIntelligentTieringConfigurationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IsTruncated` | boolean | body |  | Indicates whether the returned list of analytics configurations is complete. A value of `true` indicates that the list is not complete and the `NextContinuationToken` will be provided for a subsequent request. |
| `ContinuationToken` | string | body |  | The `ContinuationToken` that represents a placeholder from where this request should begin. |
| `NextContinuationToken` | string | body |  | The marker used to continue this inventory configuration listing. Use the `NextContinuationToken` from this response to continue the listing in a subsequent request. The continuation token is an opaque value that Amazon S3 understands. |
| `IntelligentTieringConfigurationList` | list<[IntelligentTieringConfiguration](shapes-1.md#intelligenttieringconfiguration)> | body |  | The list of S3 Intelligent-Tiering configurations for a bucket. |

### `ListBucketInventoryConfigurations`

- Returns a list of S3 Inventory configurations for the bucket. You can have up to 1,000 inventory configurations per bucket.<br>This action supports list pagination and does not return more than 100 configurations at a time. Always check the `IsTruncated` element in the response. If there are no more configurations to list, `IsTruncated` is set to false. If there are more configurations to list, `IsTruncated` is set to true, and there is a value in `NextContinuationToken`. You use the `NextContinuationToken` value to continue the pagination of the list by passing the value in continuation-token in the request to `GET` the next page.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>To use this operation, you must have permissions to perform the `s3:GetInventoryConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- General purpose bucket permissions - The `s3:GetInventoryConfiguration` permission is required in a policy. For more information about general purpose buckets permissions, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:GetInventoryConfiguration` permission in an IAM identity-based policy instead of a bucket policy. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>For information about the Amazon S3 inventory feature, see [Amazon S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-inventory.html)<br>The following operations are related to `ListBucketInventoryConfigurations`:<br>- [GetBucketInventoryConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketInventoryConfiguration.html)<br>- [DeleteBucketInventoryConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketInventoryConfiguration.html)<br>- [PutBucketInventoryConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketInventoryConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?inventory&x-id=ListBucketInventoryConfigurations` (success 200)
- CLI: `aws s3api list-bucket-inventory-configurations`
- boto3: `list_bucket_inventory_configurations` (client `s3`)
- IAM actions: `s3:GetInventoryConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:GetInventoryConfiguration`

Request (`ListBucketInventoryConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket containing the inventory configurations to retrieve.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `ContinuationToken` | string | query `continuation-token` | no |  | The marker used to continue an inventory configuration listing that has been truncated. Use the `NextContinuationToken` from a previously truncated list response to continue the listing. The continuation token is an opaque value that Amazon S3 understands. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response (`ListBucketInventoryConfigurationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContinuationToken` | string | body |  | If sent in the request, the marker that is used as a starting point for this inventory configuration list response. |
| `InventoryConfigurationList` | list<[InventoryConfiguration](shapes-1.md#inventoryconfiguration)> | body |  | The list of inventory configurations for a bucket. |
| `IsTruncated` | boolean | body |  | Tells whether the returned list of inventory configurations is complete. A value of true indicates that the list is not complete and the NextContinuationToken is provided for a subsequent request. |
| `NextContinuationToken` | string | body |  | The marker used to continue this inventory configuration listing. Use the `NextContinuationToken` from this response to continue the listing in a subsequent request. The continuation token is an opaque value that Amazon S3 understands. |

### `ListBucketMetricsConfigurations`

- Lists the metrics configurations for the bucket. The metrics configurations are only for the request metrics of the bucket and do not provide information on daily storage metrics. You can have up to 1,000 configurations per bucket.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>This action supports list pagination and does not return more than 100 configurations at a time. Always check the `IsTruncated` element in the response. If there are no more configurations to list, `IsTruncated` is set to false. If there are more configurations to list, `IsTruncated` is set to true, and there is a value in `NextContinuationToken`. You use the `NextContinuationToken` value to continue the pagination of the list by passing the value in `continuation-token` in the request to `GET` the next page.<br>Permissions<br>To use this operation, you must have permissions to perform the `s3:GetMetricsConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- General purpose bucket permissions - The `s3:GetMetricsConfiguration` permission is required in a policy. For more information about general purpose buckets permissions, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:GetMetricsConfiguration` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>For more information about metrics configurations and CloudWatch request metrics, see [Monitoring Metrics with Amazon CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/dev/cloudwatch-monitoring.html).<br>The following operations are related to `ListBucketMetricsConfigurations`:<br>- [PutBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketMetricsConfiguration.html)<br>- [GetBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketMetricsConfiguration.html)<br>- [DeleteBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetricsConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?metrics&x-id=ListBucketMetricsConfigurations` (success 200)
- CLI: `aws s3api list-bucket-metrics-configurations`
- boto3: `list_bucket_metrics_configurations` (client `s3`)
- IAM actions: `s3:GetMetricsConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:GetMetricsConfiguration`

Request (`ListBucketMetricsConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket containing the metrics configurations to retrieve.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `ContinuationToken` | string | query `continuation-token` | no |  | The marker that is used to continue a metrics configuration listing that has been truncated. Use the `NextContinuationToken` from a previously truncated list response to continue the listing. The continuation token is an opaque value that Amazon S3 understands. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response (`ListBucketMetricsConfigurationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IsTruncated` | boolean | body |  | Indicates whether the returned list of metrics configurations is complete. A value of true indicates that the list is not complete and the NextContinuationToken will be provided for a subsequent request. |
| `ContinuationToken` | string | body |  | The marker that is used as a starting point for this metrics configuration list response. This value is present if it was sent in the request. |
| `NextContinuationToken` | string | body |  | The marker used to continue a metrics configuration listing that has been truncated. Use the `NextContinuationToken` from a previously truncated list response to continue the listing. The continuation token is an opaque value that Amazon S3 understands. |
| `MetricsConfigurationList` | list<[MetricsConfiguration](shapes-2.md#metricsconfiguration)> | body |  | The list of metrics configurations for a bucket. |

### `ListBuckets`

- Note:<br>This operation is not supported for directory buckets.<br>Returns a list of all buckets owned by the authenticated sender of the request. To grant IAM permission to use this operation, you must add the `s3:ListAllMyBuckets` policy action.<br>For information about Amazon S3 buckets, see [Creating, configuring, and working with Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-buckets-s3.html).<br>Important:<br>We strongly recommend using only paginated `ListBuckets` requests. Unpaginated `ListBuckets` requests are only supported for Amazon Web Services accounts set to the default general purpose bucket quota of 10,000. If you have an approved general purpose bucket quota above 10,000, you must send paginated `ListBuckets` requests to list your account’s buckets. All unpaginated `ListBuckets` requests will be rejected for Amazon Web Services accounts with a general purpose bucket quota greater than 10,000.<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /?x-id=ListBuckets` (success 200)
- CLI: `aws s3api list-buckets`
- boto3: `list_buckets` (client `s3`)
- IAM actions: `s3:ListAllMyBuckets`
- Paginated: inputToken `ContinuationToken`, outputToken `ContinuationToken`, items `Buckets`, pageSize `MaxBuckets`

Request (`ListBucketsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxBuckets` | integer | query `max-buckets` | no | range 1..10000 | Maximum number of buckets to be returned in response. When the number is more than the count of buckets that are owned by an Amazon Web Services account, return all the buckets in response. |
| `ContinuationToken` | string | query `continuation-token` | no |  | `ContinuationToken` indicates to Amazon S3 that the list is being continued on this bucket with a token. `ContinuationToken` is obfuscated and is not a real key. You can use this `ContinuationToken` for pagination of the list results.<br>Length Constraints: Minimum length of 0. Maximum length of 1024.<br>Required: No.<br>Note:<br>If you specify the `bucket-region`, `prefix`, or `continuation-token` query parameters without using `max-buckets` to set the maximum number of buckets returned in the response, Amazon S3 applies a default page size of 10,000 and provides a continuation token if there are more buckets. |
| `Prefix` | string | query `prefix` | no |  | Limits the response to bucket names that begin with the specified bucket name prefix. |
| `BucketRegion` | string | query `bucket-region` | no |  | Limits the response to buckets that are located in the specified Amazon Web Services Region. The Amazon Web Services Region must be expressed according to the Amazon Web Services Region code, such as `us-west-2` for the US West (Oregon) Region. For a list of the valid values for all of the Amazon Web Services Regions, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region).<br>Note:<br>Requests made to a Regional endpoint that is different from the `bucket-region` parameter are not supported. For example, if you want to limit the response to your buckets in Region `us-west-2`, the request must be made to an endpoint in Region `us-west-2`. |

Response (`ListBucketsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Buckets` | list<[Bucket](shapes-1.md#bucket)> | body |  | The list of buckets owned by the requester. |
| `Owner` | [Owner](shapes-2.md#owner) | body |  | The owner of the buckets listed. |
| `ContinuationToken` | string | body |  | `ContinuationToken` is included in the response when there are more buckets that can be listed with pagination. The next `ListBuckets` request to Amazon S3 can be continued with this `ContinuationToken`. `ContinuationToken` is obfuscated and is not a real bucket. |
| `Prefix` | string | body |  | If `Prefix` was sent with the request, it is included in the response.<br>All bucket names in the response begin with the specified bucket name prefix. |

Example from the model (`smithy.api#examples` of `ListBuckets`, lines 38911-38934 of the model file, verbatim): To list all buckets

```json
          {
            "title": "To list all buckets",
            "documentation": "The following example returns all the buckets owned by the sender of this request.",
            "output": {
              "Owner": {
                "DisplayName": "own-display-name",
                "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31"
              },
              "Buckets": [
                {
                  "CreationDate": "2012-02-15T21:03:02.000Z",
                  "Name": "examplebucket"
                },
                {
                  "CreationDate": "2011-07-24T19:33:50.000Z",
                  "Name": "examplebucket2"
                },
                {
                  "CreationDate": "2010-12-17T00:56:49.000Z",
                  "Name": "examplebucket3"
                }
              ]
            }
          }
```

### `ListDirectoryBuckets`

- Returns a list of all Amazon S3 directory buckets owned by the authenticated sender of the request. For more information about directory buckets, see [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html) in the Amazon S3 User Guide.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>You must have the `s3express:ListAllMyDirectoryBuckets` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region.amazonaws.com`.<br>Note:<br>The `BucketRegion` response element is not part of the `ListDirectoryBuckets` Response Syntax.<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /?x-id=ListDirectoryBuckets` (success 200)
- CLI: `aws s3api list-directory-buckets`
- boto3: `list_directory_buckets` (client `s3`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:ListAllMyDirectoryBuckets`
- Paginated: inputToken `ContinuationToken`, outputToken `ContinuationToken`, items `Buckets`, pageSize `MaxDirectoryBuckets`

Request (`ListDirectoryBucketsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContinuationToken` | string | query `continuation-token` | no | length 0..1024 | `ContinuationToken` indicates to Amazon S3 that the list is being continued on buckets in this account with a token. `ContinuationToken` is obfuscated and is not a real bucket name. You can use this `ContinuationToken` for the pagination of the list results. |
| `MaxDirectoryBuckets` | integer | query `max-directory-buckets` | no | range 0..1000 | Maximum number of buckets to be returned in response. When the number is more than the count of buckets that are owned by an Amazon Web Services account, return all the buckets in response. |

Response (`ListDirectoryBucketsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Buckets` | list<[Bucket](shapes-1.md#bucket)> | body |  | The list of buckets owned by the requester. |
| `ContinuationToken` | string | body | length 0..1024 | If `ContinuationToken` was sent with the request, it is included in the response. You can use the returned `ContinuationToken` for pagination of the list response. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3-object-lambda.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3outposts.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `GetBucketPolicy`: `s3express:GetBucketPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketPolicy.html) | `GetBucketVersioning`: `s3-outposts:GetBucketVersioning` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html) | `GetObject`: `s3-outposts:GetObject` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) | `GetObjectAnnotation`: `s3:GetObjectAnnotation` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAnnotation.html) | `GetObjectAttributes`: `s3:GetObjectAttributes` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html) | `GetObjectTagging`: `s3-outposts:GetObjectTagging` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTagging.html) | `GetObjectTorrent`: `s3:GetObjectTorrent` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTorrent.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/s3/2006-03-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Also named in the description of `GetPart` (General purpose bucket permissions): `s3:GetIncompleteUpload` ("For all requests to in-progress multipart uploads, the `s3:GetIncompleteUpload` permission is also required."). It is not an action in the actions table of the Service Authorization Reference (retrieved 2026-12-01), so it is not on the "Also named in the description" line, which lists only actions in that table.
- Adapted from the official docs: in `GetBucketPolicy`, the stray entity-like token `TCX5-2025-waiver` between `Version` and `Id` in the model's example `Policy` string is removed so that the string is valid JSON (see the `Adapted` line before that example).
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3api/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
