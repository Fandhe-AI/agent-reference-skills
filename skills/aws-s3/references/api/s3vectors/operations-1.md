---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3vectors/service/2025-07-15/s3vectors-2025-07-15.json
---

# Amazon S3 Vectors operations (s3vectors)

## Signature / Usage

Operations of `s3vectors` (sdkId `S3Vectors`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateIndex`, built from the `smithy.api#http` trait; no values or body.

```http
POST /CreateIndex HTTP/1.1
```

## Options / Props

### `CreateIndex`

- Creates a vector index within a vector bucket. To specify the vector bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:CreateIndex` permission to use this operation.<br>You must have the `s3vectors:TagResource` permission in addition to `s3vectors:CreateIndex` permission to create a vector index with tags.
- HTTP: `POST /CreateIndex`
- CLI: `aws s3vectors create-index`
- boto3: `create_index` (client `s3vectors`)
- IAM actions: `s3vectors:CreateIndex`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3vectors:TagResource`

Request (`CreateIndexInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket to create the vector index in. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector bucket to create the vector index in. |
| `indexName` | string | body | yes | length 3..63 | The name of the vector index to create. |
| `dataType` | [DataType](shapes-1.md#datatype) | body | yes |  | The data type of the vectors to be inserted into the vector index. |
| `dimension` | integer | body | yes | range 1..4096 | The dimensions of the vectors to be inserted into the vector index. |
| `distanceMetric` | [DistanceMetric](shapes-1.md#distancemetric) | body | yes |  | The distance metric to be used for similarity search. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-1.md#metadataconfiguration) | body | no |  | The metadata configuration for the vector index. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The encryption configuration for a vector index. By default, if you don't specify, all new vectors in the vector index will use the encryption configuration of the vector bucket. |
| `tags` | map<string, string> | body | no |  | An array of user-defined tags that you would like to apply to the vector index that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs, and control access to resources. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).<br>Note:<br>You must have the `s3vectors:TagResource` permission in addition to `s3vectors:CreateIndex` permission to create a vector index with tags. |

Response (`CreateIndexOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `indexArn` | string | body | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the newly created vector index. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateVectorBucket`

- Creates a vector bucket in the Amazon Web Services Region that you want your bucket to be in.<br>Permissions<br>You must have the `s3vectors:CreateVectorBucket` permission to use this operation.<br>You must have the `s3vectors:TagResource` permission in addition to `s3vectors:CreateVectorBucket` permission to create a vector bucket with tags.
- HTTP: `POST /CreateVectorBucket`
- CLI: `aws s3vectors create-vector-bucket`
- boto3: `create_vector_bucket` (client `s3vectors`)
- IAM actions: `s3vectors:CreateVectorBucket`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3vectors:TagResource`

Request (`CreateVectorBucketInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | yes | length 3..63 | The name of the vector bucket to create. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The encryption configuration for the vector bucket. By default, if you don't specify, all new vectors in Amazon S3 vector buckets use server-side encryption with Amazon S3 managed keys (SSE-S3), specifically `AES256`. |
| `tags` | map<string, string> | body | no |  | An array of user-defined tags that you would like to apply to the vector bucket that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize and control access to resources. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).<br>Note:<br>You must have the `s3vectors:TagResource` permission in addition to `s3vectors:CreateVectorBucket` permission to create a vector bucket with tags. |

Response (`CreateVectorBucketOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vectorBucketArn` | string | body | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the newly created vector bucket. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteIndex`

- Deletes a vector index. To specify the vector index, you can either use both the vector bucket name and vector index name, or use the vector index Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:DeleteIndex` permission to use this operation.
- HTTP: `POST /DeleteIndex`
- CLI: `aws s3vectors delete-index`
- boto3: `delete_index` (client `s3vectors`)
- IAM actions: `s3vectors:DeleteIndex`

Request (`DeleteIndexInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index to delete. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector index to delete. |

Response (`DeleteIndexOutput`):

(no members)

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteVectorBucket`

- Deletes a vector bucket. All vector indexes in the vector bucket must be deleted before the vector bucket can be deleted. To perform this operation, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:DeleteVectorBucket` permission to use this operation.
- HTTP: `POST /DeleteVectorBucket`
- CLI: `aws s3vectors delete-vector-bucket`
- boto3: `delete_vector_bucket` (client `s3vectors`)
- IAM actions: `s3vectors:DeleteVectorBucket`

Request (`DeleteVectorBucketInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket to delete. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector bucket to delete. |

Response (`DeleteVectorBucketOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteVectorBucketPolicy`

- Deletes a vector bucket policy. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:DeleteVectorBucketPolicy` permission to use this operation.
- HTTP: `POST /DeleteVectorBucketPolicy`
- CLI: `aws s3vectors delete-vector-bucket-policy`
- boto3: `delete_vector_bucket_policy` (client `s3vectors`)
- IAM actions: `s3vectors:DeleteVectorBucketPolicy`
- Idempotent

Request (`DeleteVectorBucketPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket to delete the policy from. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector bucket to delete the policy from. |

Response (`DeleteVectorBucketPolicyOutput`):

(no members)

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteVectors`

- Deletes one or more vectors in a vector index. To specify the vector index, you can either use both the vector bucket name and vector index name, or use the vector index Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:DeleteVectors` permission to use this operation.
- HTTP: `POST /DeleteVectors`
- CLI: `aws s3vectors delete-vectors`
- boto3: `delete_vectors` (client `s3vectors`)
- IAM actions: `s3vectors:DeleteVectors`
- Idempotent

Request (`DeleteVectorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index that contains a vector you want to delete. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector index that contains a vector you want to delete. |
| `keys` | list<string> | body | yes | length 1..500 | The keys of the vectors to delete. |

Response (`DeleteVectorsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`KmsDisabledException`](shapes-1.md#kmsdisabledexception), [`KmsInvalidKeyUsageException`](shapes-1.md#kmsinvalidkeyusageexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsNotFoundException`](shapes-1.md#kmsnotfoundexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetIndex`

- Returns vector index attributes. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:GetIndex` permission to use this operation.
- HTTP: `POST /GetIndex`
- CLI: `aws s3vectors get-index`
- boto3: `get_index` (client `s3vectors`)
- IAM actions: `s3vectors:GetIndex`
- Read-only

Request (`GetIndexInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector index. |

Response (`GetIndexOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `index` | [Index](shapes-1.md#index) | body |  | The attributes of the vector index. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetVectorBucket`

- Returns vector bucket attributes. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:GetVectorBucket` permission to use this operation.
- HTTP: `POST /GetVectorBucket`
- CLI: `aws s3vectors get-vector-bucket`
- boto3: `get_vector_bucket` (client `s3vectors`)
- IAM actions: `s3vectors:GetVectorBucket`
- Read-only

Request (`GetVectorBucketInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket to retrieve information about. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector bucket to retrieve information about. |

Response (`GetVectorBucketOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vectorBucket` | [VectorBucket](shapes-1.md#vectorbucket) | body |  | The attributes of the vector bucket. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetVectorBucketLogging`

- Gets the server access logging configuration for a vector bucket. To specify the bucket, use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). For more information, see [Server access logging for vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html) in the Amazon Simple Storage Service User Guide.<br>Permissions<br>You must have the `s3vectors:GetVectorBucketLogging` permission to use this operation.
- HTTP: `POST /GetVectorBucketLogging`
- CLI: `aws s3vectors get-vector-bucket-logging`
- boto3: `get_vector_bucket_logging` (client `s3vectors`)
- IAM actions: `s3vectors:GetVectorBucketLogging`
- Read-only

Request (`GetVectorBucketLoggingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`. |

Response (`GetVectorBucketLoggingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vectorBucketLoggingStatus` | [VectorBucketLoggingStatus](shapes-1.md#vectorbucketloggingstatus) | body |  | The logging status of the vector bucket. If logging is disabled, `loggingEnabled` is absent. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetVectorBucketPolicy`

- Gets details about a vector bucket policy. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:GetVectorBucketPolicy` permission to use this operation.
- HTTP: `POST /GetVectorBucketPolicy`
- CLI: `aws s3vectors get-vector-bucket-policy`
- boto3: `get_vector_bucket_policy` (client `s3vectors`)
- IAM actions: `s3vectors:GetVectorBucketPolicy`
- Read-only

Request (`GetVectorBucketPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector bucket. |

Response (`GetVectorBucketPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body |  | The `JSON` that defines the policy. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetVectors`

- Returns vector attributes. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:GetVectors` permission to use this operation.
- HTTP: `POST /GetVectors`
- CLI: `aws s3vectors get-vectors`
- boto3: `get_vectors` (client `s3vectors`)
- IAM actions: `s3vectors:GetVectors`
- Read-only

Request (`GetVectorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector index. |
| `keys` | list<string> | body | yes | length 1..100 | The names of the vectors you want to return attributes for. |
| `returnData` | boolean | body | no | model default `false` | Indicates whether to include the vector data in the response. The default value is `false`. |
| `returnMetadata` | boolean | body | no | model default `false` | Indicates whether to include metadata in the response. The default value is `false`. |

Response (`GetVectorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vectors` | list<[GetOutputVector](shapes-1.md#getoutputvector)> | body |  | The attributes of the vectors. |

Errors: [`KmsDisabledException`](shapes-1.md#kmsdisabledexception), [`KmsInvalidKeyUsageException`](shapes-1.md#kmsinvalidkeyusageexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsNotFoundException`](shapes-1.md#kmsnotfoundexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListIndexes`

- Returns a list of all the vector indexes within the specified vector bucket. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:ListIndexes` permission to use this operation.
- HTTP: `POST /ListIndexes`
- CLI: `aws s3vectors list-indexes`
- boto3: `list_indexes` (client `s3vectors`)
- IAM actions: `s3vectors:ListIndexes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `indexes`, pageSize `maxResults`
- Read-only

Request (`ListIndexesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector indexes. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector bucket that contains the vector indexes. |
| `maxResults` | integer | body | no | range 1..500 | The maximum number of items to be returned in the response. |
| `nextToken` | string | body | no | length 1..512 | The previous pagination token. |
| `prefix` | string | body | no | length 1..63 | Limits the response to vector indexes that begin with the specified prefix. |

Response (`ListIndexesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..512 | The next pagination token. |
| `indexes` | list<[IndexSummary](shapes-1.md#indexsummary)> | body |  | The attributes of the vector indexes |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListTagsForResource`

- Lists all of the tags applied to a specified Amazon S3 Vectors resource. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to resources.<br>Note:<br>For a list of S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags).<br>Permissions<br>For vector buckets and vector indexes, you must have the `s3vectors:ListTagsForResource` permission to use this operation.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws s3vectors list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `s3vectors`)
- IAM actions: `s3vectors:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..1011 | The Amazon Resource Name (ARN) of the Amazon S3 Vectors resource that you want to list tags for. The tagged resource can be a vector bucket or a vector index. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The user-defined tags that are applied to the S3 Vectors resource. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListVectorBuckets`

- Returns a list of all the vector buckets that are owned by the authenticated sender of the request.<br>Permissions<br>You must have the `s3vectors:ListVectorBuckets` permission to use this operation.
- HTTP: `POST /ListVectorBuckets`
- CLI: `aws s3vectors list-vector-buckets`
- boto3: `list_vector_buckets` (client `s3vectors`)
- IAM actions: `s3vectors:ListVectorBuckets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `vectorBuckets`, pageSize `maxResults`
- Read-only

Request (`ListVectorBucketsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..500 | The maximum number of vector buckets to be returned in the response. |
| `nextToken` | string | body | no | length 1..512 | The previous pagination token. |
| `prefix` | string | body | no | length 1..63 | Limits the response to vector buckets that begin with the specified prefix. |

Response (`ListVectorBucketsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..512 | The element is included in the response when there are more buckets to be listed with pagination. |
| `vectorBuckets` | list<[VectorBucketSummary](shapes-1.md#vectorbucketsummary)> | body |  | The list of vector buckets owned by the requester. |

Errors: [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListVectors`

- List vectors in the specified vector index. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN).<br>`ListVectors` operations proceed sequentially; however, for faster performance on a large number of vectors in a vector index, applications can request a parallel `ListVectors` operation by providing the `segmentCount` and `segmentIndex` parameters.<br>Permissions<br>You must have the `s3vectors:ListVectors` permission to use this operation. Additional permissions are required based on the request parameters you specify:<br>- With only `s3vectors:ListVectors` permission, you can list vector keys when `returnData` and `returnMetadata` are both set to false or not specified..<br>- If you set `returnData` or `returnMetadata` to true, you must have both `s3vectors:ListVectors` and `s3vectors:GetVectors` permissions. The request fails with a `403 Forbidden` error if you request vector data or metadata without the `s3vectors:GetVectors` permission.
- HTTP: `POST /ListVectors`
- CLI: `aws s3vectors list-vectors`
- boto3: `list_vectors` (client `s3vectors`)
- IAM actions: `s3vectors:ListVectors`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3vectors:GetVectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `vectors`, pageSize `maxResults`
- Read-only

Request (`ListVectorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon resource Name (ARN) of the vector index. |
| `maxResults` | integer | body | no | range 1..1000; model default `500` | The maximum number of vectors to return on a page.<br>If you don't specify `maxResults`, the `ListVectors` operation uses a default value of 500.<br>If the processed dataset size exceeds 60 MB before reaching the `maxResults` value, the operation stops and returns the vectors that are retrieved up to that point, along with a `nextToken` that you can use in a subsequent request to retrieve the next set of results. |
| `nextToken` | string | body | no | length 1..2048 | Pagination token from a previous request. The value of this field is empty for an initial request. |
| `segmentCount` | integer | body | no | range 1..16; model default `1` | For a parallel `ListVectors` request, `segmentCount` represents the total number of vector segments into which the `ListVectors` operation will be divided. The value of `segmentCount` corresponds to the number of application workers that will perform the parallel `ListVectors` operation. For example, if you want to use four application threads to list vectors in a vector index, specify a `segmentCount` value of 4.<br>If you specify a `segmentCount` value of 1, the `ListVectors` operation will be sequential rather than parallel.<br>If you specify `segmentCount`, you must also specify `segmentIndex`. |
| `segmentIndex` | integer | body | no | range 0..15; model default `0` | For a parallel `ListVectors` request, `segmentIndex` is the index of the segment from which to list vectors in the current request. It identifies an individual segment to be listed by an application worker.<br>Segment IDs are zero-based, so the first segment is always 0. For example, if you want to use four application threads to list vectors in a vector index, then the first thread specifies a `segmentIndex` value of 0, the second thread specifies 1, and so on.<br>The value of `segmentIndex` must be less than the value provided for `segmentCount`.<br>If you provide `segmentIndex`, you must also provide `segmentCount`. |
| `returnData` | boolean | body | no | model default `false` | If true, the vector data of each vector will be included in the response. The default value is `false`. |
| `returnMetadata` | boolean | body | no | model default `false` | If true, the metadata associated with each vector will be included in the response. The default value is `false`. |

Response (`ListVectorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | Pagination token to be used in the subsequent request. The field is empty if no further pagination is required. |
| `vectors` | list<[ListOutputVector](shapes-1.md#listoutputvector)> | body |  | Vectors in the current segment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutVectorBucketDefaultIndexMode`

- Updates the default index mode for a vector bucket. The updated default applies to vector indexes that you create after the request succeeds. The operation doesn't change existing vector indexes. To specify the vector bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:PutVectorBucketDefaultIndexMode` permission to use this operation.
- HTTP: `POST /PutVectorBucketDefaultIndexMode`
- CLI: `aws s3vectors put-vector-bucket-default-index-mode`
- boto3: `put_vector_bucket_default_index_mode` (client `s3vectors`)
- IAM actions: `s3vectors:PutVectorBucketDefaultIndexMode`
- Idempotent

Request (`PutVectorBucketDefaultIndexModeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket to update. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector bucket to update. |
| `defaultIndexMode` | [IndexMode](shapes-1.md#indexmode) | body | yes |  | The default mode to assign to new vector indexes in the vector bucket. This change doesn't affect existing vector indexes. |

Response (`PutVectorBucketDefaultIndexModeOutput`):

(no members)

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutVectorBucketLogging`

- Sets, updates, or removes the server access logging configuration for a vector bucket. When logging is enabled, Amazon S3 delivers a record of the requests made to the vector bucket and its vector indexes to the target general purpose bucket that you specify. To disable logging, call this operation with an empty `vectorBucketLoggingStatus`. For more information, see [Server access logging for vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html) in the Amazon Simple Storage Service User Guide.<br>To specify the vector bucket, use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>When you enable or update logging, `PutVectorBucketLogging` checks that the target bucket is in the same Amazon Web Services Region and owned by the same Amazon Web Services account as the vector bucket, doesn't use SSE-KMS or DSSE-KMS default encryption, and doesn't have S3 Object Lock enabled. If a check fails, the request returns a `ValidationException` that identifies the failed requirement.<br>Permissions<br>You must have the `s3vectors:PutVectorBucketLogging` permission to use this operation.<br>To enable or update logging, you also need the `s3:ListBucket`, `s3:GetBucketLocation`, `s3:GetEncryptionConfiguration`, and `s3:GetBucketObjectLockConfiguration` permissions on the target bucket. S3 Vectors uses your permissions to check the target bucket requirements.<br>To deliver logs, the target bucket must have a bucket policy that grants `s3:PutObject` to the logging service principal (`logging.s3.amazonaws.com`). If you enable logging with the Amazon Web Services SDKs, the Amazon Web Services CLI, or the S3 Vectors API, you must add this bucket policy. For more information, see [Server access logging for vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html) in the Amazon Simple Storage Service User Guide.
- HTTP: `POST /PutVectorBucketLogging`
- CLI: `aws s3vectors put-vector-bucket-logging`
- boto3: `put_vector_bucket_logging` (client `s3vectors`)
- IAM actions: `s3vectors:PutVectorBucketLogging`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:ListBucket`, `s3:GetBucketLocation`, `s3:GetEncryptionConfiguration`, `s3:GetBucketObjectLockConfiguration`, `s3:PutObject`
- Idempotent

Request (`PutVectorBucketLoggingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector bucket. Specify either `vectorBucketName` or `vectorBucketArn`. |
| `vectorBucketLoggingStatus` | [VectorBucketLoggingStatus](shapes-1.md#vectorbucketloggingstatus) | body | yes |  | The logging status to apply to the vector bucket. To disable logging, specify an empty `vectorBucketLoggingStatus`. |

Response (`PutVectorBucketLoggingOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutVectorBucketPolicy`

- Creates a bucket policy for a vector bucket. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:PutVectorBucketPolicy` permission to use this operation.
- HTTP: `POST /PutVectorBucketPolicy`
- CLI: `aws s3vectors put-vector-bucket-policy`
- boto3: `put_vector_bucket_policy` (client `s3vectors`)
- IAM actions: `s3vectors:PutVectorBucketPolicy`
- Idempotent

Request (`PutVectorBucketPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket. |
| `vectorBucketArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector bucket. |
| `policy` | string | body | yes |  | The `JSON` that defines the policy. For more information about bucket policies for S3 Vectors, see [Managing vector bucket policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-bucket-policy.html) in the Amazon S3 User Guide. |

Response (`PutVectorBucketPolicyOutput`):

(no members)

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutVectors`

- Adds one or more vectors to a vector index. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN).<br>For more information about limits, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html) in the Amazon S3 User Guide.<br>Note:<br>When inserting vector data into your vector index, you must provide the vector data as `float32` (32-bit floating point) values. If you pass higher-precision values to an Amazon Web Services SDK, S3 Vectors converts the values to 32-bit floating point before storing them, and `GetVectors`, `ListVectors`, and `QueryVectors` operations return the float32 values. Different Amazon Web Services SDKs may have different default numeric types, so ensure your vectors are properly formatted as `float32` values regardless of which SDK you're using. For example, in Python, use `numpy.float32` or explicitly cast your values.<br>Permissions<br>You must have the `s3vectors:PutVectors` permission to use this operation.
- HTTP: `POST /PutVectors`
- CLI: `aws s3vectors put-vectors`
- boto3: `put_vectors` (client `s3vectors`)
- IAM actions: `s3vectors:PutVectors`
- Idempotent

Request (`PutVectorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index where you want to write vectors. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector index where you want to write vectors. |
| `vectors` | list<[PutInputVector](shapes-1.md#putinputvector)> | body | yes | length 1..500 | The vectors to add to a vector index. The number of vectors in a single request must not exceed the resource capacity, otherwise the request will be rejected with the error `ServiceUnavailableException` with the error message "Currently unable to handle the request". |

Response (`PutVectorsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`KmsDisabledException`](shapes-1.md#kmsdisabledexception), [`KmsInvalidKeyUsageException`](shapes-1.md#kmsinvalidkeyusageexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsNotFoundException`](shapes-1.md#kmsnotfoundexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `QueryVectors`

- Returns matching vector keys from a vector index ranked by vector similarity, full-text relevance, or both. Specify `queryVector` to perform a vector search, specify `queryTexts` to perform a full-text search, or specify both to perform a hybrid search. Full-text search ranks results using BM25. Hybrid search combines the vector and full-text rankings using Reciprocal Rank Fusion (RRF).<br>Amazon S3 Vectors ranks results by distance for a vector-only search, by BM25 score for a full-text-only search, and by RRF score for a hybrid search. You can optionally include computed distances, relevance scores, and vector metadata in the response. Full-text and hybrid searches require a vector index in `ENHANCED` mode.<br>To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN).<br>Permissions<br>You must have the `s3vectors:QueryVectors` permission to use this operation. Additional permissions are required based on the request parameters you specify:<br>- With only `s3vectors:QueryVectors` permission, you can retrieve vector keys of approximate nearest neighbors and computed distances between these vectors. This permission is sufficient only when you don't set `queryTexts`, don't set any metadata filters, and don't request metadata (by keeping the `returnMetadata` parameter set to `false` or not specified).<br>- To use `queryTexts`, a metadata filter, or `returnMetadata` set to `true` with this operation, you must have both the `s3vectors:QueryVectors` and `s3vectors:GetVectors` permissions. If you use any of these options without the `s3vectors:GetVectors` permission, Amazon S3 Vectors returns an `AccessDeniedException`.
- HTTP: `POST /QueryVectors`
- CLI: `aws s3vectors query-vectors`
- boto3: `query_vectors` (client `s3vectors`)
- IAM actions: `s3vectors:QueryVectors`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3vectors:GetVectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `vectors`
- Read-only

Request (`QueryVectorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index that you want to query. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The ARN of the vector index that you want to query. |
| `topK` | integer | body | yes | range 1.. | The number of results to return for each query. |
| `queryVector` | [VectorData](shapes-1.md#vectordata) | body | no |  | The query vector for vector similarity search. The query vector must have the same dimension as the vector index. For example, if the vector index has 384 dimensions, the query vector must also have 384 dimensions. You can omit this parameter when you supply `queryTexts` to perform a full-text-only search. A request must include `queryVector`, `queryTexts`, or both. |
| `filter` | document | body | no |  | Metadata filter to apply during the query. For more information about metadata keys, see [Metadata filtering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html) in the Amazon S3 User Guide. |
| `queryMode` | [IndexMode](shapes-1.md#indexmode) | body | no |  | The mode to use to process the query. If you don't specify a query mode, the operation uses the mode that's currently configured for the vector index.<br>Valid values:<br>- `CLASSIC` - Applies metadata filters during the vector search. You can't specify `CLASSIC` for an `ENHANCED` index.<br>- `ENHANCED` - Applies metadata filters before the vector search. |
| `returnMetadata` | boolean | body | no | model default `false` | Indicates whether to include metadata in the response. The default value is `false`. |
| `returnDistance` | boolean | body | no | model default `false` | Indicates whether to include the computed distance in the response. The default value is `false`. |
| `queryTexts` | list<[QueryText](shapes-1.md#querytext)> | body | no | length 1..10 | Full-text queries for searchable metadata keys. Omit `queryVector` to run a full-text-only search, or provide both fields to run a hybrid search. Each entry must target a distinct searchable metadata key. |
| `returnScores` | boolean | body | no | model default `false` | Indicates whether to include relevance scores in the response. Full-text-only results can include BM25 scores. Hybrid results can also include a Reciprocal Rank Fusion (RRF) score and vector distance. This setting doesn't add scores to vector-only requests. The default value is `false`. |
| `nextToken` | string | body | no | length 1..4096 | Pagination token from a previous request. The value of this field is empty for an initial request. |

Response (`QueryVectorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vectors` | list<[QueryOutputVector](shapes-1.md#queryoutputvector)> | body |  | The matching vector results in ranked order. Results are ranked by vector distance for a vector-only search, by BM25 relevance for a full-text-only search, and by RRF score for a hybrid search. |
| `distanceMetric` | [DistanceMetric](shapes-1.md#distancemetric) | body |  | The distance metric that was used for the similarity search calculation. This is the same distance metric that was configured for the vector index when it was created. |
| `nextToken` | string | body | length 1..4096 | Pagination token to be used in the subsequent page request. The field is empty if no further pagination is required. |

Errors: [`KmsDisabledException`](shapes-1.md#kmsdisabledexception), [`KmsInvalidKeyUsageException`](shapes-1.md#kmsinvalidkeyusageexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsNotFoundException`](shapes-1.md#kmsnotfoundexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `TagResource`

- Applies one or more user-defined tags to an Amazon S3 Vectors resource or updates existing tags. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to your resources. You can add up to 50 tags for each resource.<br>Note:<br>For a list of S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags).<br>Permissions<br>For vector buckets and vector indexes, you must have the `s3vectors:TagResource` permission to use this operation.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws s3vectors tag-resource`
- boto3: `tag_resource` (client `s3vectors`)
- IAM actions: `s3vectors:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..1011 | The Amazon Resource Name (ARN) of the Amazon S3 Vectors resource that you're applying tags to. The tagged resource can be a vector bucket or a vector index. |
| `tags` | map<string, string> | body | yes |  | The user-defined tag that you want to add to the specified S3 Vectors resource. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). |

Response (`TagResourceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UntagResource`

- Removes the specified user-defined tags from an Amazon S3 Vectors resource. You can pass one or more tag keys.<br>Note:<br>For a list of S3 resources that support tagging, see [Managing tags for Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags).<br>Permissions<br>For vector buckets and vector indexes, you must have the `s3vectors:UntagResource` permission to use this operation.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws s3vectors untag-resource`
- boto3: `untag_resource` (client `s3vectors`)
- IAM actions: `s3vectors:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..1011 | The Amazon Resource Name (ARN) of the Amazon S3 Vectors resource that you're removing tags from. The tagged resource can be a vector bucket or a vector index. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The array of tag keys that you're removing from the S3 Vectors resource. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateIndexMode`

- Updates the mode for an existing vector index. You can set the mode to `ENHANCED` for any vector index. You can set the mode to `CLASSIC` only for a vector index in a vector bucket created before September 30, 2026. This operation doesn't change the default index mode of the vector bucket or the mode of other vector indexes. Specify the vector index by using its Amazon Resource Name (ARN) or both the vector bucket name and vector index name.<br>Permissions<br>You must have the `s3vectors:UpdateIndexMode` permission to use this operation.
- HTTP: `POST /UpdateIndexMode`
- CLI: `aws s3vectors update-index-mode`
- boto3: `update_index_mode` (client `s3vectors`)
- IAM actions: `s3vectors:UpdateIndexMode`
- Idempotent

Request (`UpdateIndexModeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index to update. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector index to update. |
| `indexMode` | [IndexMode](shapes-1.md#indexmode) | body | yes |  | The new mode for the vector index.<br>Valid values:<br>- `CLASSIC` - Applies metadata filters during the vector search. You can specify `CLASSIC` only for a vector index in a vector bucket created before September 30, 2026.<br>- `ENHANCED` - Applies metadata filters before the vector search. |

Response (`UpdateIndexModeOutput`):

(no members)

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateMetadataConfiguration`

- Adds or deletes text search configurations on a vector index. Specify either `add` or `delete`, but not both. The vector index must be in `ENHANCED` mode.<br>Permissions<br>You must have the `s3vectors:UpdateMetadataConfiguration` permission to use this operation.
- HTTP: `POST /UpdateMetadataConfiguration`
- CLI: `aws s3vectors update-metadata-configuration`
- boto3: `update_metadata_configuration` (client `s3vectors`)
- IAM actions: `s3vectors:UpdateMetadataConfiguration`

Request (`UpdateMetadataConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vectorBucketName` | string | body | no | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | body | no | length 3..63 | The name of the vector index to update. |
| `indexArn` | string | body | no | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector index to update. |
| `add` | [MetadataConfigurationAdd](shapes-1.md#metadataconfigurationadd) | body | no |  | Text search configurations to add to the vector index. |
| `delete` | [MetadataConfigurationDelete](shapes-1.md#metadataconfigurationdelete) | body | no |  | Text search configurations to delete from the vector index. |

Response (`UpdateMetadataConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `indexArn` | string | body | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the updated vector index. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3vectors/service/2025-07-15/s3vectors-2025-07-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3vectors.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateIndex`: `s3vectors:CreateIndex` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_CreateIndex.html) | `CreateVectorBucket`: `s3vectors:CreateVectorBucket` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_CreateVectorBucket.html) | `DeleteIndex`: `s3vectors:DeleteIndex` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_DeleteIndex.html) | `DeleteVectorBucket`: `s3vectors:DeleteVectorBucket` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_DeleteVectorBucket.html) | `DeleteVectorBucketPolicy`: `s3vectors:DeleteVectorBucketPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_DeleteVectorBucketPolicy.html) | `DeleteVectors`: `s3vectors:DeleteVectors` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_DeleteVectors.html) | `GetIndex`: `s3vectors:GetIndex` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetIndex.html) | `GetVectorBucket`: `s3vectors:GetVectorBucket` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectorBucket.html) | `GetVectorBucketLogging`: `s3vectors:GetVectorBucketLogging` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectorBucketLogging.html) | `GetVectorBucketPolicy`: `s3vectors:GetVectorBucketPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectorBucketPolicy.html) | `GetVectors`: `s3vectors:GetVectors` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectors.html) | `ListIndexes`: `s3vectors:ListIndexes` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListIndexes.html) | `ListTagsForResource`: `s3vectors:ListTagsForResource` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListTagsForResource.html) | `ListVectorBuckets`: `s3vectors:ListVectorBuckets` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListVectorBuckets.html) | `ListVectors`: `s3vectors:ListVectors` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListVectors.html) | `PutVectorBucketDefaultIndexMode`: `s3vectors:PutVectorBucketDefaultIndexMode` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PutVectorBucketDefaultIndexMode.html) | `PutVectorBucketLogging`: `s3vectors:PutVectorBucketLogging` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PutVectorBucketLogging.html) | `PutVectorBucketPolicy`: `s3vectors:PutVectorBucketPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PutVectorBucketPolicy.html) | `PutVectors`: `s3vectors:PutVectors` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PutVectors.html) | `QueryVectors`: `s3vectors:QueryVectors` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_QueryVectors.html) | `TagResource`: `s3vectors:TagResource` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_TagResource.html) | `UntagResource`: `s3vectors:UntagResource` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_UntagResource.html) | `UpdateIndexMode`: `s3vectors:UpdateIndexMode` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_UpdateIndexMode.html) | `UpdateMetadataConfiguration`: `s3vectors:UpdateMetadataConfiguration` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_UpdateMetadataConfiguration.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/s3vectors/2025-07-15/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3vectors/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
