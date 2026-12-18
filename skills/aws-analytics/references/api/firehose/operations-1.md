---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json
---

# Amazon Kinesis Firehose operations (firehose)

## Signature / Usage

Operations of `firehose` (sdkId `Firehose`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateDeliveryStream`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Firehose_20150804.CreateDeliveryStream
```

## Options / Props

### `CreateDeliveryStream`

- Creates a Firehose stream.<br>By default, you can create up to 5,000 Firehose streams per Amazon Web Services Region.<br>This is an asynchronous operation that immediately returns. The initial status of the Firehose stream is `CREATING`. After the Firehose stream is created, its status is `ACTIVE` and it now accepts data. If the Firehose stream creation fails, the status transitions to `CREATING_FAILED`. Attempts to send data to a delivery stream that is not in the `ACTIVE` state cause an exception. To check the state of a Firehose stream, use DescribeDeliveryStream.<br>If the status of a Firehose stream is `CREATING_FAILED`, this status doesn't change, and you can't invoke `CreateDeliveryStream` again on it. However, you can invoke the DeleteDeliveryStream operation to delete it.<br>A Firehose stream can be configured to receive records directly from providers using PutRecord or PutRecordBatch, or it can be configured to use an existing Kinesis stream as its source. To specify a Kinesis data stream as input, set the `DeliveryStreamType` parameter to `KinesisStreamAsSource`, and provide the Kinesis stream Amazon Resource Name (ARN) and role ARN in the `KinesisStreamSourceConfiguration` parameter.<br>To create a Firehose stream with server-side encryption (SSE) enabled, include DeliveryStreamEncryptionConfigurationInput in your request. This is optional. You can also invoke StartDeliveryStreamEncryption to turn on SSE for an existing Firehose stream that doesn't have SSE enabled.<br>A Firehose stream is configured with a single destination, such as Amazon Simple Storage Service (Amazon S3), Amazon Redshift, Amazon OpenSearch Service, Amazon OpenSearch Serverless, Splunk, and any custom HTTP endpoint or HTTP endpoints owned by or supported by third-party service providers, including Datadog, Dynatrace, LogicMonitor, MongoDB, New Relic, and Sumo Logic. You must specify only one of the following destination configuration parameters: `ExtendedS3DestinationConfiguration`, `S3DestinationConfiguration`, `ElasticsearchDestinationConfiguration`, `RedshiftDestinationConfiguration`, or `SplunkDestinationConfiguration`.<br>When you specify `S3DestinationConfiguration`, you can also provide the following optional values: BufferingHints, `EncryptionConfiguration`, and `CompressionFormat`. By default, if no `BufferingHints` value is provided, Firehose buffers data up to 5 MB or for 5 minutes, whichever condition is satisfied first. `BufferingHints` is a hint, so there are some cases where the service cannot adhere to these conditions strictly. For example, record boundaries might be such that the size is a little over or under the configured buffering size. By default, no encryption is performed. We strongly recommend that you enable encryption to ensure secure data storage in Amazon S3.<br>A few notes about Amazon Redshift as a destination:<br>- An Amazon Redshift destination requires an S3 bucket as intermediate location. Firehose first delivers data to Amazon S3 and then uses `COPY` syntax to load data into an Amazon Redshift table. This is specified in the `RedshiftDestinationConfiguration.S3Configuration` parameter.<br>- The compression formats `SNAPPY` or `ZIP` cannot be specified in `RedshiftDestinationConfiguration.S3Configuration` because the Amazon Redshift `COPY` operation that reads from the S3 bucket doesn't support these compression formats.<br>- We strongly recommend that you use the user name and password you provide exclusively with Firehose, and that the permissions for the account are restricted for Amazon Redshift `INSERT` permissions.<br>Firehose assumes the IAM role that is configured as part of the destination. The role should allow the Firehose principal to assume the role, and the role should have permissions that allow the service to deliver the data. For more information, see [Grant Firehose Access to an Amazon S3 Destination](https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.html#using-iam-s3) in the Amazon Firehose Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.CreateDeliveryStream`
- CLI: `aws firehose create-delivery-stream`
- boto3: `create_delivery_stream` (client `firehose`)
- IAM actions: `firehose:CreateDeliveryStream`, `firehose:TagDeliveryStream`, `iam:PassRole`

Request (`CreateDeliveryStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. This name must be unique per Amazon Web Services account in the same Amazon Web Services Region. If the Firehose streams are in different accounts or different Regions, you can have multiple Firehose streams with the same name. |
| `DeliveryStreamType` | [DeliveryStreamType](shapes-1.md#deliverystreamtype) | no |  | The Firehose stream type. This parameter can be one of the following values:<br>- `DirectPut`: Provider applications access the Firehose stream directly.<br>- `KinesisStreamAsSource`: The Firehose stream uses a Kinesis data stream as a source. |
| `DirectPutSourceConfiguration` | [DirectPutSourceConfiguration](shapes-1.md#directputsourceconfiguration) | no |  | The structure that configures parameters such as `ThroughputHintInMBs` for a stream configured with Direct PUT as a source. |
| `KinesisStreamSourceConfiguration` | [KinesisStreamSourceConfiguration](shapes-1.md#kinesisstreamsourceconfiguration) | no |  | When a Kinesis data stream is used as the source for the Firehose stream, a KinesisStreamSourceConfiguration containing the Kinesis data stream Amazon Resource Name (ARN) and the role ARN for the source stream. |
| `DeliveryStreamEncryptionConfigurationInput` | [DeliveryStreamEncryptionConfigurationInput](shapes-1.md#deliverystreamencryptionconfigurationinput) | no |  | Used to specify the type and Amazon Resource Name (ARN) of the KMS key needed for Server-Side Encryption (SSE). |
| `S3DestinationConfiguration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | no | deprecated | [Deprecated] The destination in Amazon S3. You can specify only one destination. |
| `ExtendedS3DestinationConfiguration` | [ExtendedS3DestinationConfiguration](shapes-1.md#extendeds3destinationconfiguration) | no |  | The destination in Amazon S3. You can specify only one destination. |
| `RedshiftDestinationConfiguration` | [RedshiftDestinationConfiguration](shapes-1.md#redshiftdestinationconfiguration) | no |  | The destination in Amazon Redshift. You can specify only one destination. |
| `ElasticsearchDestinationConfiguration` | [ElasticsearchDestinationConfiguration](shapes-2.md#elasticsearchdestinationconfiguration) | no |  | The destination in Amazon OpenSearch Service. You can specify only one destination. |
| `AmazonopensearchserviceDestinationConfiguration` | [AmazonopensearchserviceDestinationConfiguration](shapes-2.md#amazonopensearchservicedestinationconfiguration) | no |  | The destination in Amazon OpenSearch Service. You can specify only one destination. |
| `SplunkDestinationConfiguration` | [SplunkDestinationConfiguration](shapes-2.md#splunkdestinationconfiguration) | no |  | The destination in Splunk. You can specify only one destination. |
| `HttpEndpointDestinationConfiguration` | [HttpEndpointDestinationConfiguration](shapes-1.md#httpendpointdestinationconfiguration) | no |  | Enables configuring Kinesis Firehose to deliver data to any HTTP endpoint destination. You can specify only one destination. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | A set of tags to assign to the Firehose stream. A tag is a key-value pair that you can define and assign to Amazon Web Services resources. Tags are metadata. For example, you can add friendly names and descriptions or other types of information that can help you distinguish the Firehose stream. For more information about tags, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Amazon Web Services Billing and Cost Management User Guide.<br>You can specify up to 50 tags when creating a Firehose stream.<br>If you specify tags in the `CreateDeliveryStream` action, Amazon Data Firehose performs an additional authorization on the `firehose:TagDeliveryStream` action to verify if users have permissions to create tags. If you do not provide this permission, requests to create new Firehose streams with IAM resource tags will fail with an `AccessDeniedException` such as following.<br>AccessDeniedException<br>User: arn:aws:sts::x:assumed-role/x/x is not authorized to perform: firehose:TagDeliveryStream on resource: arn:aws:firehose:us-east-1:x:deliverystream/x with an explicit deny in an identity-based policy.<br>For an example IAM policy, see [Tag example.](https://docs.aws.amazon.com/firehose/latest/APIReference/API_CreateDeliveryStream.html#API_CreateDeliveryStream_Examples) |
| `AmazonOpenSearchServerlessDestinationConfiguration` | [AmazonOpenSearchServerlessDestinationConfiguration](shapes-2.md#amazonopensearchserverlessdestinationconfiguration) | no |  | The destination in the Serverless offering for Amazon OpenSearch Service. You can specify only one destination. |
| `MSKSourceConfiguration` | [MSKSourceConfiguration](shapes-1.md#msksourceconfiguration) | no |  |  |
| `SnowflakeDestinationConfiguration` | [SnowflakeDestinationConfiguration](shapes-1.md#snowflakedestinationconfiguration) | no |  | Configure Snowflake destination |
| `IcebergDestinationConfiguration` | [IcebergDestinationConfiguration](shapes-2.md#icebergdestinationconfiguration) | no |  | Configure Apache Iceberg Tables destination. |
| `DatabaseSourceConfiguration` | [DatabaseSourceConfiguration](shapes-1.md#databasesourceconfiguration) | no |  | The top level object for configuring streams with database as a source.<br>Amazon Data Firehose is in preview release and is subject to change. |

Response (`CreateDeliveryStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeliveryStreamARN` | string | length 1..512; pattern `^arn:.*:firehose:[a-zA-Z0-9\-]+:\d{12}:deliverystream/[a-zA-Z0-9._-]+$` | The ARN of the Firehose stream. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidKMSResourceException`](shapes-1.md#invalidkmsresourceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

### `DeleteDeliveryStream`

- Deletes a Firehose stream and its data.<br>You can delete a Firehose stream only if it is in one of the following states: `ACTIVE`, `DELETING`, `CREATING_FAILED`, or `DELETING_FAILED`. You can't delete a Firehose stream that is in the `CREATING` state. To check the state of a Firehose stream, use DescribeDeliveryStream.<br>DeleteDeliveryStream is an asynchronous API. When an API request to DeleteDeliveryStream succeeds, the Firehose stream is marked for deletion, and it goes into the `DELETING` state.While the Firehose stream is in the `DELETING` state, the service might continue to accept records, but it doesn't make any guarantees with respect to delivering the data. Therefore, as a best practice, first stop any applications that are sending records before you delete a Firehose stream.<br>Removal of a Firehose stream that is in the `DELETING` state is a low priority operation for the service. A stream may remain in the `DELETING` state for several minutes. Therefore, as a best practice, applications should not wait for streams in the `DELETING` state to be removed.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.DeleteDeliveryStream`
- CLI: `aws firehose delete-delivery-stream`
- boto3: `delete_delivery_stream` (client `firehose`)
- IAM actions: `firehose:DeleteDeliveryStream`

Request (`DeleteDeliveryStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. |
| `AllowForceDelete` | boolean | no |  | Set this to true if you want to delete the Firehose stream even if Firehose is unable to retire the grant for the CMK. Firehose might be unable to retire the grant due to a customer error, such as when the CMK or the grant are in an invalid state. If you force deletion, you can then use the [RevokeGrant](https://docs.aws.amazon.com/kms/latest/APIReference/API_RevokeGrant.html) operation to revoke the grant you gave to Firehose. If a failure to retire the grant happens due to an Amazon Web Services KMS issue, Firehose keeps retrying the delete operation.<br>The default value is false. |

Response (`DeleteDeliveryStreamOutput`):

(no members)

Errors: [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDeliveryStream`

- Describes the specified Firehose stream and its status. For example, after your Firehose stream is created, call `DescribeDeliveryStream` to see whether the Firehose stream is `ACTIVE` and therefore ready for data to be sent to it.<br>If the status of a Firehose stream is `CREATING_FAILED`, this status doesn't change, and you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. If the status is `DELETING_FAILED`, you can force deletion by invoking DeleteDeliveryStream again but with DeleteDeliveryStreamInput$AllowForceDelete set to true.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.DescribeDeliveryStream`
- CLI: `aws firehose describe-delivery-stream`
- boto3: `describe_delivery_stream` (client `firehose`)
- IAM actions: `firehose:DescribeDeliveryStream`

Request (`DescribeDeliveryStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. |
| `Limit` | integer | no | range 1..10000 | The limit on the number of destinations to return. You can have one destination per Firehose stream. |
| `ExclusiveStartDestinationId` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The ID of the destination to start returning the destination information. Firehose supports one destination per Firehose stream. |

Response (`DescribeDeliveryStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeliveryStreamDescription` | [DeliveryStreamDescription](shapes-2.md#deliverystreamdescription) |  | Information about the Firehose stream. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListDeliveryStreams`

- Lists your Firehose streams in alphabetical order of their names.<br>The number of Firehose streams might be too large to return using a single call to `ListDeliveryStreams`. You can limit the number of Firehose streams returned, using the `Limit` parameter. To determine whether there are more delivery streams to list, check the value of `HasMoreDeliveryStreams` in the output. If there are more Firehose streams to list, you can request them by calling this operation again and setting the `ExclusiveStartDeliveryStreamName` parameter to the name of the last Firehose stream returned in the last call.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.ListDeliveryStreams`
- CLI: `aws firehose list-delivery-streams`
- boto3: `list_delivery_streams` (client `firehose`)
- IAM actions: `firehose:ListDeliveryStreams`

Request (`ListDeliveryStreamsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 1..10000 | The maximum number of Firehose streams to list. The default value is 10. |
| `DeliveryStreamType` | [DeliveryStreamType](shapes-1.md#deliverystreamtype) | no |  | The Firehose stream type. This can be one of the following values:<br>- `DirectPut`: Provider applications access the Firehose stream directly.<br>- `KinesisStreamAsSource`: The Firehose stream uses a Kinesis data stream as a source.<br>This parameter is optional. If this parameter is omitted, Firehose streams of all types are returned. |
| `ExclusiveStartDeliveryStreamName` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The list of Firehose streams returned by this call to `ListDeliveryStreams` will start with the Firehose stream whose name comes alphabetically immediately after the name you specify in `ExclusiveStartDeliveryStreamName`. |

Response (`ListDeliveryStreamsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeliveryStreamNames` | list<string> |  | The names of the Firehose streams. |
| `HasMoreDeliveryStreams` | boolean |  | Indicates whether there are more Firehose streams available to list. |

### `ListTagsForDeliveryStream`

- Lists the tags for the specified Firehose stream. This operation has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.ListTagsForDeliveryStream`
- CLI: `aws firehose list-tags-for-delivery-stream`
- boto3: `list_tags_for_delivery_stream` (client `firehose`)
- IAM actions: `firehose:ListTagsForDeliveryStream`

Request (`ListTagsForDeliveryStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream whose tags you want to list. |
| `ExclusiveStartTagKey` | string | no | length 1..128; pattern `^(?!aws:)[\p{L}\p{Z}\p{N}_.:\/=+\-@%]*$` | The key to use as the starting point for the list of tags. If you set this parameter, `ListTagsForDeliveryStream` gets all tags that occur after `ExclusiveStartTagKey`. |
| `Limit` | integer | no | range 1..50 | The number of tags to return. If this number is less than the total number of tags associated with the Firehose stream, `HasMoreTags` is set to `true` in the response. To list additional tags, set `ExclusiveStartTagKey` to the last key in the response. |

Response (`ListTagsForDeliveryStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 0..50 | A list of tags associated with `DeliveryStreamName`, starting with the first tag after `ExclusiveStartTagKey` and up to the specified `Limit`. |
| `HasMoreTags` | boolean |  | If this is `true` in the response, more tags are available. To list the remaining tags, set `ExclusiveStartTagKey` to the key of the last tag returned and call `ListTagsForDeliveryStream` again. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutRecord`

- Writes a single data record into an Firehose stream. To write multiple data records into a Firehose stream, use PutRecordBatch. Applications using these operations are referred to as producers.<br>By default, each Firehose stream can take in up to 2,000 transactions per second, 5,000 records per second, or 5 MB per second. If you use PutRecord and PutRecordBatch, the limits are an aggregate across these two operations for each Firehose stream. For more information about limits and how to request an increase, see [Amazon Firehose Limits](https://docs.aws.amazon.com/firehose/latest/dev/limits.html).<br>Firehose accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics.<br>You must specify the name of the Firehose stream and the data record when using PutRecord. The data record consists of a data blob that can be up to 1,000 KiB in size, and any kind of data. For example, it can be a segment from a log file, geographic location data, website clickstream data, and so on.<br>For multi record de-aggregation, you can not put more than 500 records even if the data blob length is less than 1000 KiB. If you include more than 500 records, the request succeeds but the record de-aggregation doesn't work as expected and transformation lambda is invoked with the complete base64 encoded data blob instead of de-aggregated base64 decoded records.<br>Firehose buffers records before delivering them to the destination. To disambiguate the data blobs at the destination, a common solution is to use delimiters in the data, such as a newline (`\n`) or some other character unique within the data. This allows the consumer application to parse individual data items when reading the data from the destination.<br>The `PutRecord` operation returns a `RecordId`, which is a unique string assigned to each record. Producer applications can use this ID for purposes such as auditability and investigation.<br>If the `PutRecord` operation throws a `ServiceUnavailableException`, the API is automatically reinvoked (retried) 3 times. If the exception persists, it is possible that the throughput limits have been exceeded for the Firehose stream.<br>Re-invoking the Put API operations (for example, PutRecord and PutRecordBatch) can result in data duplicates. For larger data assets, allow for a longer time out before retrying Put API operations.<br>Data records sent to Firehose are stored for 24 hours from the time they are added to a Firehose stream as it tries to send the records to the destination. If the destination is unreachable for more than 24 hours, the data is no longer available.<br>Important:<br>Don't concatenate two or more base64 strings to form the data fields of your records. Instead, concatenate the raw data, then perform base64 encoding.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.PutRecord`
- CLI: `aws firehose put-record`
- boto3: `put_record` (client `firehose`)
- IAM actions: `firehose:PutRecord`

Request (`PutRecordInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. |
| `Record` | [Record](shapes-1.md#record) | yes |  | The record. |

Response (`PutRecordOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordId` | string | length 1.. | The ID of the record. |
| `Encrypted` | boolean |  | Indicates whether server-side encryption (SSE) was enabled during this operation. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidKMSResourceException`](shapes-1.md#invalidkmsresourceexception), [`InvalidSourceException`](shapes-1.md#invalidsourceexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutRecordBatch`

- Writes multiple data records into a Firehose stream in a single call, which can achieve higher throughput per producer than when writing single records. To write single data records into a Firehose stream, use PutRecord. Applications using these operations are referred to as producers.<br>Firehose accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics.<br>For information about service quota, see [Amazon Firehose Quota](https://docs.aws.amazon.com/firehose/latest/dev/limits.html).<br>Each PutRecordBatch request supports up to 500 records. Each record in the request can be as large as 1,000 KB (before base64 encoding), up to a limit of 4 MB for the entire request. These limits cannot be changed.<br>You must specify the name of the Firehose stream and the data record when using PutRecord. The data record consists of a data blob that can be up to 1,000 KB in size, and any kind of data. For example, it could be a segment from a log file, geographic location data, website clickstream data, and so on.<br>For multi record de-aggregation, you can not put more than 500 records even if the data blob length is less than 1000 KiB. If you include more than 500 records, the request succeeds but the record de-aggregation doesn't work as expected and transformation lambda is invoked with the complete base64 encoded data blob instead of de-aggregated base64 decoded records.<br>Firehose buffers records before delivering them to the destination. To disambiguate the data blobs at the destination, a common solution is to use delimiters in the data, such as a newline (`\n`) or some other character unique within the data. This allows the consumer application to parse individual data items when reading the data from the destination.<br>The PutRecordBatch response includes a count of failed records, `FailedPutCount`, and an array of responses, `RequestResponses`. Even if the PutRecordBatch call succeeds, the value of `FailedPutCount` may be greater than 0, indicating that there are records for which the operation didn't succeed. Each entry in the `RequestResponses` array provides additional information about the processed record. It directly correlates with a record in the request array using the same ordering, from the top to the bottom. The response array always includes the same number of records as the request array. `RequestResponses` includes both successfully and unsuccessfully processed records. Firehose tries to process all records in each PutRecordBatch request. A single record failure does not stop the processing of subsequent records.<br>A successfully processed record includes a `RecordId` value, which is unique for the record. An unsuccessfully processed record includes `ErrorCode` and `ErrorMessage` values. `ErrorCode` reflects the type of error, and is one of the following values: `ServiceUnavailableException` or `InternalFailure`. `ErrorMessage` provides more detailed information about the error.<br>If there is an internal server error or a timeout, the write might have completed or it might have failed. If `FailedPutCount` is greater than 0, retry the request, resending only those records that might have failed processing. This minimizes the possible duplicate records and also reduces the total bytes sent (and corresponding charges). We recommend that you handle any duplicates at the destination.<br>If PutRecordBatch throws `ServiceUnavailableException`, the API is automatically reinvoked (retried) 3 times. If the exception persists, it is possible that the throughput limits have been exceeded for the Firehose stream.<br>Re-invoking the Put API operations (for example, PutRecord and PutRecordBatch) can result in data duplicates. For larger data assets, allow for a longer time out before retrying Put API operations.<br>Data records sent to Firehose are stored for 24 hours from the time they are added to a Firehose stream as it attempts to send the records to the destination. If the destination is unreachable for more than 24 hours, the data is no longer available.<br>Important:<br>Don't concatenate two or more base64 strings to form the data fields of your records. Instead, concatenate the raw data, then perform base64 encoding.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.PutRecordBatch`
- CLI: `aws firehose put-record-batch`
- boto3: `put_record_batch` (client `firehose`)
- IAM actions: `firehose:PutRecordBatch`

Request (`PutRecordBatchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. |
| `Records` | list<[Record](shapes-1.md#record)> | yes | length 1..500 | One or more records. |

Response (`PutRecordBatchOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedPutCount` | integer | range 0.. | The number of records that might have failed processing. This number might be greater than 0 even if the PutRecordBatch call succeeds. Check `FailedPutCount` to determine whether there are records that you need to resend. |
| `Encrypted` | boolean |  | Indicates whether server-side encryption (SSE) was enabled during this operation. |
| `RequestResponses` | list<[PutRecordBatchResponseEntry](shapes-1.md#putrecordbatchresponseentry)> | length 1..500 | The results array. For each record, the index of the response element is the same as the index used in the request array. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidKMSResourceException`](shapes-1.md#invalidkmsresourceexception), [`InvalidSourceException`](shapes-1.md#invalidsourceexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `StartDeliveryStreamEncryption`

- Enables server-side encryption (SSE) for the Firehose stream.<br>This operation is asynchronous. It returns immediately. When you invoke it, Firehose first sets the encryption status of the stream to `ENABLING`, and then to `ENABLED`. The encryption status of a Firehose stream is the `Status` property in DeliveryStreamEncryptionConfiguration. If the operation fails, the encryption status changes to `ENABLING_FAILED`. You can continue to read and write data to your Firehose stream while the encryption status is `ENABLING`, but the data is not encrypted. It can take up to 5 seconds after the encryption status changes to `ENABLED` before all records written to the Firehose stream are encrypted. To find out whether a record or a batch of records was encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively.<br>To check the encryption status of a Firehose stream, use DescribeDeliveryStream.<br>Even if encryption is currently enabled for a Firehose stream, you can still invoke this operation on it to change the ARN of the CMK or both its type and ARN. If you invoke this method to change the CMK, and the old CMK is of type `CUSTOMER_MANAGED_CMK`, Firehose schedules the grant it had on the old CMK for retirement. If the new CMK is of type `CUSTOMER_MANAGED_CMK`, Firehose creates a grant that enables it to use the new CMK to encrypt and decrypt data and to manage the grant.<br>For the KMS grant creation to be successful, the Firehose API operations `StartDeliveryStreamEncryption` and `CreateDeliveryStream` should not be called with session credentials that are more than 6 hours old.<br>If a Firehose stream already has encryption enabled and then you invoke this operation to change the ARN of the CMK or both its type and ARN and you get `ENABLING_FAILED`, this only means that the attempt to change the CMK failed. In this case, encryption remains enabled with the old CMK.<br>If the encryption status of your Firehose stream is `ENABLING_FAILED`, you can invoke this operation again with a valid CMK. The CMK must be enabled and the key policy mustn't explicitly deny the permission for Firehose to invoke KMS encrypt and decrypt operations.<br>You can enable SSE for a Firehose stream only if it's a Firehose stream that uses `DirectPut` as its source.<br>The `StartDeliveryStreamEncryption` and `StopDeliveryStreamEncryption` operations have a combined limit of 25 calls per Firehose stream per 24 hours. For example, you reach the limit if you call `StartDeliveryStreamEncryption` 13 times and `StopDeliveryStreamEncryption` 12 times for the same Firehose stream in a 24-hour period.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.StartDeliveryStreamEncryption`
- CLI: `aws firehose start-delivery-stream-encryption`
- boto3: `start_delivery_stream_encryption` (client `firehose`)
- IAM actions: `firehose:StartDeliveryStreamEncryption`

Request (`StartDeliveryStreamEncryptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream for which you want to enable server-side encryption (SSE). |
| `DeliveryStreamEncryptionConfigurationInput` | [DeliveryStreamEncryptionConfigurationInput](shapes-1.md#deliverystreamencryptionconfigurationinput) | no |  | Used to specify the type and Amazon Resource Name (ARN) of the KMS key needed for Server-Side Encryption (SSE). |

Response (`StartDeliveryStreamEncryptionOutput`):

(no members)

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidKMSResourceException`](shapes-1.md#invalidkmsresourceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopDeliveryStreamEncryption`

- Disables server-side encryption (SSE) for the Firehose stream.<br>This operation is asynchronous. It returns immediately. When you invoke it, Firehose first sets the encryption status of the stream to `DISABLING`, and then to `DISABLED`. You can continue to read and write data to your stream while its status is `DISABLING`. It can take up to 5 seconds after the encryption status changes to `DISABLED` before all records written to the Firehose stream are no longer subject to encryption. To find out whether a record or a batch of records was encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively.<br>To check the encryption state of a Firehose stream, use DescribeDeliveryStream.<br>If SSE is enabled using a customer managed CMK and then you invoke `StopDeliveryStreamEncryption`, Firehose schedules the related KMS grant for retirement and then retires it after it ensures that it is finished delivering records to the destination.<br>The `StartDeliveryStreamEncryption` and `StopDeliveryStreamEncryption` operations have a combined limit of 25 calls per Firehose stream per 24 hours. For example, you reach the limit if you call `StartDeliveryStreamEncryption` 13 times and `StopDeliveryStreamEncryption` 12 times for the same Firehose stream in a 24-hour period.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.StopDeliveryStreamEncryption`
- CLI: `aws firehose stop-delivery-stream-encryption`
- boto3: `stop_delivery_stream_encryption` (client `firehose`)
- IAM actions: `firehose:StopDeliveryStreamEncryption`

Request (`StopDeliveryStreamEncryptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream for which you want to disable server-side encryption (SSE). |

Response (`StopDeliveryStreamEncryptionOutput`):

(no members)

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagDeliveryStream`

- Adds or updates tags for the specified Firehose stream. A tag is a key-value pair that you can define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced with the value that you specify in the request. Tags are metadata. For example, you can add friendly names and descriptions or other types of information that can help you distinguish the Firehose stream. For more information about tags, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Amazon Web Services Billing and Cost Management User Guide.<br>Each Firehose stream can have up to 50 tags.<br>This operation has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.TagDeliveryStream`
- CLI: `aws firehose tag-delivery-stream`
- boto3: `tag_delivery_stream` (client `firehose`)
- IAM actions: `firehose:TagDeliveryStream`

Request (`TagDeliveryStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream to which you want to add the tags. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..50 | A set of key-value pairs to use to create the tags. |

Response (`TagDeliveryStreamOutput`):

(no members)

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagDeliveryStream`

- Removes tags from the specified Firehose stream. Removed tags are deleted, and you can't recover them after this operation successfully completes.<br>If you specify a tag that doesn't exist, the operation ignores it.<br>This operation has a limit of five transactions per second per account.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.UntagDeliveryStream`
- CLI: `aws firehose untag-delivery-stream`
- boto3: `untag_delivery_stream` (client `firehose`)
- IAM actions: `firehose:UntagDeliveryStream`

Request (`UntagDeliveryStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. |
| `TagKeys` | list<string> | yes | length 1..50 | A list of tag keys. Each corresponding tag is removed from the delivery stream. |

Response (`UntagDeliveryStreamOutput`):

(no members)

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateDestination`

- Updates the specified destination of the specified Firehose stream.<br>Use this operation to change the destination type (for example, to replace the Amazon S3 destination with Amazon Redshift) or change the parameters associated with a destination (for example, to change the bucket name of the Amazon S3 destination). The update might not occur immediately. The target Firehose stream remains active while the configurations are updated, so data writes to the Firehose stream can continue during this process. The updated configurations are usually effective within a few minutes.<br>Switching between Amazon OpenSearch Service and other services is not supported. For an Amazon OpenSearch Service destination, you can only update to another Amazon OpenSearch Service destination.<br>If the destination type is the same, Firehose merges the configuration parameters specified with the destination configuration that already exists on the delivery stream. If any of the parameters are not specified in the call, the existing values are retained. For example, in the Amazon S3 destination, if EncryptionConfiguration is not specified, then the existing `EncryptionConfiguration` is maintained on the destination.<br>If the destination type is not the same, for example, changing the destination from Amazon S3 to Amazon Redshift, Firehose does not merge any parameters. In this case, all parameters must be specified.<br>Firehose uses `CurrentDeliveryStreamVersionId` to avoid race conditions and conflicting merges. This is a required field, and the service updates the configuration only if the existing configuration has a version ID that matches. After the update is applied successfully, the version ID is updated, and can be retrieved using DescribeDeliveryStream. Use the new version ID to set `CurrentDeliveryStreamVersionId` in the next call.
- HTTP: `POST /` with `X-Amz-Target: Firehose_20150804.UpdateDestination`
- CLI: `aws firehose update-destination`
- boto3: `update_destination` (client `firehose`)
- IAM actions: `firehose:UpdateDestination`, `iam:PassRole`

Request (`UpdateDestinationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. |
| `CurrentDeliveryStreamVersionId` | string | yes | length 1..50; pattern `^[0-9]+$` | Obtain this value from the `VersionId` result of DeliveryStreamDescription. This value is required, and helps the service perform conditional operations. For example, if there is an interleaving update and this value is null, then the update destination fails. After the update is successful, the `VersionId` value is updated. The service then performs a merge of the old configuration with the new configuration. |
| `DestinationId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The ID of the destination. |
| `S3DestinationUpdate` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no | deprecated | [Deprecated] Describes an update for a destination in Amazon S3. |
| `ExtendedS3DestinationUpdate` | [ExtendedS3DestinationUpdate](shapes-1.md#extendeds3destinationupdate) | no |  | Describes an update for a destination in Amazon S3. |
| `RedshiftDestinationUpdate` | [RedshiftDestinationUpdate](shapes-1.md#redshiftdestinationupdate) | no |  | Describes an update for a destination in Amazon Redshift. |
| `ElasticsearchDestinationUpdate` | [ElasticsearchDestinationUpdate](shapes-1.md#elasticsearchdestinationupdate) | no |  | Describes an update for a destination in Amazon OpenSearch Service. |
| `AmazonopensearchserviceDestinationUpdate` | [AmazonopensearchserviceDestinationUpdate](shapes-1.md#amazonopensearchservicedestinationupdate) | no |  | Describes an update for a destination in Amazon OpenSearch Service. |
| `SplunkDestinationUpdate` | [SplunkDestinationUpdate](shapes-2.md#splunkdestinationupdate) | no |  | Describes an update for a destination in Splunk. |
| `HttpEndpointDestinationUpdate` | [HttpEndpointDestinationUpdate](shapes-1.md#httpendpointdestinationupdate) | no |  | Describes an update to the specified HTTP endpoint destination. |
| `AmazonOpenSearchServerlessDestinationUpdate` | [AmazonOpenSearchServerlessDestinationUpdate](shapes-1.md#amazonopensearchserverlessdestinationupdate) | no |  | Describes an update for a destination in the Serverless offering for Amazon OpenSearch Service. |
| `SnowflakeDestinationUpdate` | [SnowflakeDestinationUpdate](shapes-1.md#snowflakedestinationupdate) | no |  | Update to the Snowflake destination configuration settings. |
| `IcebergDestinationUpdate` | [IcebergDestinationUpdate](shapes-2.md#icebergdestinationupdate) | no |  | Describes an update for a destination in Apache Iceberg Tables. |

Response (`UpdateDestinationOutput`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateDeliveryStream`: `S3DestinationConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: input members of the operation `UpdateDestination`: `S3DestinationUpdate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_firehose.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/firehose/2015-08-04/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/firehose/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
