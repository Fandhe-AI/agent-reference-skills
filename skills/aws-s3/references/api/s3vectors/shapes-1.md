---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3vectors/service/2025-07-15/s3vectors-2025-07-15.json
---

# Amazon S3 Vectors data types (s3vectors)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `s3vectors`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3vectors/service/2025-07-15/s3vectors-2025-07-15.json#L271-L281 (shape `DataType`, lines 271-281 of the model file, verbatim):

```json
    "com.amazonaws.s3vectors#DataType": {
      "type": "enum",
      "members": {
        "FLOAT32": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "float32"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AnalyzerStatus

- Kind: enum
- The backfill status of a text search analyzer.

| Value | Description |
|---|---|
| `ACTIVE` | The analyzer is built and serving queries. |
| `BUILDING` | The analyzer is being backfilled and isn't yet serving queries. |

### Bm25Score

- Kind: structure
- The raw BM25 relevance score for a single searchable metadata key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataKey` | string | yes | length 1..63 | The searchable metadata key that the score applies to. |
| `score` | float | yes |  | The BM25 relevance score. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### DataType

- Kind: enum

| Value | Description |
|---|---|
| `float32` |  |

### DistanceMetric

- Kind: enum

| Value | Description |
|---|---|
| `euclidean` |  |
| `cosine` |  |

### EncryptionConfiguration

- Kind: structure
- The encryption configuration for a vector bucket or index. By default, if you don't specify, all new vectors in Amazon S3 vector buckets use server-side encryption with Amazon S3 managed keys (SSE-S3), specifically `AES256`. You can optionally override bucket level encryption settings, and set a specific encryption configuration for a vector index at the time of index creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sseType` | [SseType](shapes-1.md#ssetype) | no | model default `"AES256"` | The server-side encryption type to use for the encryption configuration of the vector bucket. By default, if you don't specify, all new vectors in Amazon S3 vector buckets use server-side encryption with Amazon S3 managed keys (SSE-S3), specifically `AES256`. |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^(arn:aws[-a-z0-9]*:kms:[-a-z0-9]*:[0-9]{12}:key/.+)$` | Amazon Web Services Key Management Service (KMS) customer managed key ID to use for the encryption configuration. This parameter is allowed if and only if `sseType` is set to `aws:kms`.<br>To specify the KMS key, you must use the format of the KMS key Amazon Resource Name (ARN).<br>For example, specify Key ARN in the following format: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab` |

### GetOutputVector

- Kind: structure
- The attributes of a vector returned by the `GetVectors` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..1024 | The name of the vector. |
| `data` | [VectorData](shapes-1.md#vectordata) | no |  | The vector data of the vector. |
| `metadata` | document | no |  | Metadata about the vector. |

### Index

- Kind: structure
- The attributes of a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorBucketName` | string | yes | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | yes | length 3..63 | The name of the vector index. |
| `indexArn` | string | yes | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector index. |
| `creationTime` | timestamp | yes |  | Date and time when the vector index was created. |
| `dataType` | [DataType](shapes-1.md#datatype) | yes |  | The data type of the vectors inserted into the vector index. |
| `dimension` | integer | yes | range 1..4096 | The number of values in the vectors that are inserted into the vector index. |
| `distanceMetric` | [DistanceMetric](shapes-1.md#distancemetric) | yes |  | The distance metric to be used for similarity search. |
| `metadataConfiguration` | [MetadataConfiguration](shapes-1.md#metadataconfiguration) | no |  | The metadata configuration for the vector index. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration for a vector index. By default, if you don't specify, all new vectors in the vector index will use the encryption configuration of the vector bucket. |
| `indexMode` | [IndexMode](shapes-1.md#indexmode) | no |  | The mode that determines how the vector index processes queries.<br>Valid values:<br>- `CLASSIC` - Applies metadata filters during the vector search.<br>- `ENHANCED` - Applies metadata filters before the vector search. |

### IndexMode

- Kind: enum

| Value | Description |
|---|---|
| `CLASSIC` |  |
| `ENHANCED` |  |

### IndexSummary

- Kind: structure
- Summary information about a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorBucketName` | string | yes | length 3..63 | The name of the vector bucket that contains the vector index. |
| `indexName` | string | yes | length 3..63 | The name of the vector index. |
| `indexArn` | string | yes | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]/index/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector index. |
| `creationTime` | timestamp | yes |  | Date and time when the vector index was created. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed due to an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### KmsDisabledException

- Kind: structure (error, client, HTTP 400)
- The specified Amazon Web Services KMS key isn't enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### KmsInvalidKeyUsageException

- Kind: structure (error, client, HTTP 400)
- The request was rejected for one of the following reasons:<br>- The `KeyUsage` value of the KMS key is incompatible with the API operation.<br>- The encryption algorithm or signing algorithm specified for the operation is incompatible with the type of key material in the KMS key (`KeySpec`).<br>For more information, see [InvalidKeyUsageException](https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors) in the Amazon Web Services Key Management Service API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### KmsInvalidStateException

- Kind: structure (error, client, HTTP 400)
- The key state of the KMS key isn't compatible with the operation.<br>For more information, see [KMSInvalidStateException](https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors) in the Amazon Web Services Key Management Service API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### KmsNotFoundException

- Kind: structure (error, client, HTTP 400)
- The KMS key can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LanguageCode

- Kind: enum
- The analysis language for a text search analyzer. Valid values are `en` (English), `fr` (French), `es` (Spanish), `pt` (Portuguese), `it` (Italian), `de` (German), `nl` (Dutch), `zh` (Chinese), `ja` (Japanese), and `ko` (Korean).

| Value | Description |
|---|---|
| `en` |  |
| `fr` |  |
| `es` |  |
| `pt` |  |
| `it` |  |
| `de` |  |
| `nl` |  |
| `zh` |  |
| `ja` |  |
| `ko` |  |

### ListOutputVector

- Kind: structure
- The attributes of a vector returned by the `ListVectors` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..1024 | The name of the vector. |
| `data` | [VectorData](shapes-1.md#vectordata) | no |  | The vector data of the vector. |
| `metadata` | document | no |  | Metadata about the vector. |

### LoggingEnabled

- Kind: structure
- Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a vector bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetBucket` | string | yes | length 3..63 | The name of the general purpose bucket that logs are delivered to. The bucket must be in the same Amazon Web Services Region and owned by the same Amazon Web Services account as the vector bucket. The bucket can't use SSE-KMS or DSSE-KMS default encryption and can't have S3 Object Lock enabled.<br>The bucket also can't have Requester Pays enabled. S3 Vectors doesn't check for Requester Pays when you enable or update logging. If the target bucket has Requester Pays enabled, log records can't be delivered and are lost.<br>You can deliver logs from multiple vector buckets to the same target bucket. In this case, choose a different `targetPrefix` for each vector bucket so that you can tell their log objects apart. |
| `targetPrefix` | string | yes |  | The prefix for the keys of the log objects that are delivered to the target bucket. Specify an empty string if you don't want to add a prefix. The prefix can be up to 800 bytes in UTF-8 encoding. |
| `targetObjectKeyFormat` | [TargetObjectKeyFormat](shapes-1.md#targetobjectkeyformat) | yes |  | The key format of the log objects. Log object keys are always partitioned by date. |

### MetadataConfiguration

- Kind: structure
- The metadata configuration for a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nonFilterableMetadataKeys` | list<string> | no | length 0..10; model default `[]` | Non-filterable metadata keys allow you to enrich vectors with additional context during storage and retrieval. You can't use these keys in metadata filters. You can still make a non-filterable key full-text searchable by configuring it separately in `textSearchConfigurations`. You can retrieve non-filterable metadata keys after finding the vectors. For more information about non-filterable metadata keys, see [Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-vectors.html) and [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html) in the Amazon S3 User Guide. |
| `textSearchConfigurations` | list<[TextSearchConfiguration](shapes-1.md#textsearchconfiguration)> | no | length 0..10; model default `[]` | Full-text search configurations for searchable metadata keys. |

### MetadataConfigurationAdd

- Kind: structure
- Text search configurations to add to a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textSearchConfigurations` | list<[TextSearchConfiguration](shapes-1.md#textsearchconfiguration)> | no | length 0..10 | Text search configurations to add. Amazon S3 Vectors begins building the corresponding full-text indexes after the update is accepted. |

### MetadataConfigurationDelete

- Kind: structure
- Text search configurations to delete from a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textSearchConfigurations` | list<[TextSearchConfigurationKey](shapes-1.md#textsearchconfigurationkey)> | no | length 1..10 | Searchable metadata keys whose text search configurations to delete. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The request was rejected because the specified resource can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PartitionDateSource

- Kind: enum

| Value | Description |
|---|---|
| `EventTime` |  |
| `DeliveryTime` |  |

### PartitionedPrefix

- Kind: structure
- Amazon S3 keys for log objects are partitioned in the following format: `[DestinationPrefix][SourceAccountId]/[SourceRegion]/[SourceBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]`<br>`DestinationPrefix` is the value of `targetPrefix`, and `SourceBucket` is the name of the source vector bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partitionDateSource` | [PartitionDateSource](shapes-1.md#partitiondatesource) | yes |  | The date to use for the log object key partitions. Valid values are `EventTime`, the time that the requests in the log were made, and `DeliveryTime`, the time that the log was delivered. |

### PutInputVector

- Kind: structure
- The attributes of a vector to add to a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..1024 | The name of the vector. The key uniquely identifies the vector in a vector index. |
| `data` | [VectorData](shapes-1.md#vectordata) | yes |  | The vector data of the vector.<br>Vector dimensions must match the dimension count that's configured for the vector index.<br>- For the `cosine` distance metric, zero vectors (vectors containing all zeros) aren't allowed.<br>- For both `cosine` and `euclidean` distance metrics, vector data must contain only valid floating-point values. Invalid values such as NaN (Not a Number) or Infinity aren't allowed. |
| `metadata` | document | no | model default `{}` | Metadata about the vector. All metadata entries undergo validation to ensure they meet the format requirements for size and data types. |

### QueryOutputVector

- Kind: structure
- Contains the key and optional distance, relevance scores, and metadata for a vector returned by the `QueryVectors` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distance` | float | no |  | The measure of similarity between the vector in the response and the query vector. |
| `scores` | [QueryScores](shapes-1.md#queryscores) | no |  | The relevance scores for a full-text-only or hybrid result, when requested through `returnScores`. |
| `key` | string | yes | length 1..1024 | The key of the matching vector. |
| `metadata` | document | no |  | The metadata associated with the vector, if requested. |

### QueryScores

- Kind: structure
- Relevance scores for a full-text-only or hybrid search result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fused` | float | no |  | The Reciprocal Rank Fusion (RRF) score that combines the vector and full-text rankings. This field is returned only for hybrid requests. |
| `bm25Scores` | list<[Bm25Score](shapes-1.md#bm25score)> | no |  | The BM25 scores for the searchable metadata keys that the result matched. |
| `vectorDistance` | float | no |  | The distance from the query vector. This field is returned when a hybrid result matches the vector search. |

### QueryText

- Kind: structure
- A full-text search query for a single metadata key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..1024 | The full-text query string. |
| `metadataKey` | string | yes | length 1..63 | The searchable metadata key to query. |

### RequestTimeoutException

- Kind: structure (error, client, HTTP 408)
- The request timed out. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Your request exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SseType

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `aws:kms` |  |

### TargetObjectKeyFormat

- Kind: structure
- The key format of the log objects. Only `partitionedPrefix` is supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partitionedPrefix` | [PartitionedPrefix](shapes-1.md#partitionedprefix) | yes |  | Partitions log object keys by date. |

### TextSearchConfiguration

- Kind: structure
- A full-text search configuration for a single metadata key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataKey` | string | yes | length 1..63 | The metadata key to make full-text searchable. |
| `language` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language that the text search analyzer uses. Valid values are `en` (English), `fr` (French), `es` (Spanish), `pt` (Portuguese), `it` (Italian), `de` (German), `nl` (Dutch), `zh` (Chinese), `ja` (Japanese), and `ko` (Korean). If you don't specify a language, Amazon S3 Vectors uses the default standard analyzer. |
| `status` | [AnalyzerStatus](shapes-1.md#analyzerstatus) | no |  | The backfill status of the text search configuration. Valid values are `ACTIVE`, which indicates that the analyzer is built and serving queries, and `BUILDING`, which indicates that the analyzer is being backfilled and isn't yet serving queries. This field is returned by `GetIndex`. |

### TextSearchConfigurationKey

- Kind: structure
- A searchable metadata key that identifies a text search configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataKey` | string | yes | length 1..63 | The searchable metadata key whose text search configuration to delete. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client)
- The requested action isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of specific validation failures that are encountered during input processing. Each entry in the list contains a path to the field that failed validation and a detailed message that explains why the validation failed. To satisfy multiple constraints, a field can appear multiple times in this list if it failed. You can use the information to identify and fix the specific validation issues in your request. |

### ValidationExceptionField

- Kind: structure
- Contains information about a validation exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | A path about the validation exception. |
| `message` | string | yes |  | A message about the validation exception. |

### VectorBucket

- Kind: structure
- The attributes of a vector bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorBucketName` | string | yes | length 3..63 | The name of the vector bucket. |
| `vectorBucketArn` | string | yes | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector bucket. |
| `creationTime` | timestamp | yes |  | Date and time when the vector bucket was created. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration for the vector bucket. |
| `defaultIndexMode` | [IndexMode](shapes-1.md#indexmode) | no |  | The mode that is automatically assigned to new vector indexes in the vector bucket. Changing the default index mode doesn't affect existing vector indexes. |

### VectorBucketLoggingStatus

- Kind: structure
- The server access logging status of a vector bucket. To enable logging, specify `loggingEnabled`. To disable logging, specify an empty `vectorBucketLoggingStatus`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loggingEnabled` | [LoggingEnabled](shapes-1.md#loggingenabled) | no |  | Where logs for the vector bucket are delivered and how the log objects are named. Must be populated to enable logging. |

### VectorBucketSummary

- Kind: structure
- Summary information about a vector bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vectorBucketName` | string | yes | length 3..63 | The name of the vector bucket. |
| `vectorBucketArn` | string | yes | pattern `^arn:aws[-a-z0-9]*:s3vectors:[a-z0-9-]+:[0-9]{12}:bucket/[a-z0-9][a-z0-9-.]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the vector bucket. |
| `creationTime` | timestamp | yes |  | Date and time when the vector bucket was created. |

### VectorData

- Kind: union
- The vector data in different formats.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `float32` | list<float> | no |  | The vector data as 32-bit floating point numbers. The number of elements in this array must exactly match the dimension of the vector index where the operation is being performed. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3vectors/service/2025-07-15/s3vectors-2025-07-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
