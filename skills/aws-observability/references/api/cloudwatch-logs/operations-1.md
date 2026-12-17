---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json
---

# Amazon CloudWatch Logs operations (cloudwatch-logs) (part 1/2)

## Signature / Usage

Operations of `cloudwatch-logs` (sdkId `CloudWatch Logs`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateKmsKey`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Logs_20140328.AssociateKmsKey
```

## Options / Props

### `AssociateKmsKey`

- Associates the specified KMS key with either one log group in the account, or with all stored CloudWatch Logs query insights results in the account.<br>When you use `AssociateKmsKey`, you specify either the `logGroupName` parameter or the `resourceIdentifier` parameter. You can't specify both of those parameters in the same operation.<br>- Specify the `logGroupName` parameter to cause log events ingested into that log group to be encrypted with that key. Only the log events ingested after the key is associated are encrypted with that key.<br>Associating a KMS key with a log group overrides any existing associations between the log group and a KMS key. After a KMS key is associated with a log group, all newly ingested data for the log group is encrypted using the KMS key. This association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is requested.<br>Associating a key with a log group does not cause the results of queries of that log group to be encrypted with that key. To have query results encrypted with a KMS key, you must use an `AssociateKmsKey` operation with the `resourceIdentifier` parameter that specifies a `query-result` resource.<br>- Specify the `resourceIdentifier` parameter with a `query-result` resource, to use that key to encrypt the stored results of all future [StartQuery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartQuery.html) operations in the account. The response from a [GetQueryResults](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetQueryResults.html) operation will still return the query results in plain text.<br>Even if you have not associated a key with your query results, the query results are encrypted when stored, using the default CloudWatch Logs method.<br>If you run a query from a monitoring account that queries logs in a source account, the query results key from the monitoring account, if any, is used.<br>Important:<br>If you delete the key that is used to encrypt log events or log group query results, then all the associated stored log events or query results that were encrypted with that key will be unencryptable and unusable.<br>Note:<br>CloudWatch Logs supports only symmetric KMS keys. Do not associate an asymmetric KMS key with your log group or query results. For more information, see [Using Symmetric and Asymmetric Keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html).<br>It can take up to 5 minutes for this operation to take effect.<br>If you attempt to associate a KMS key with a log group but the KMS key does not exist or the KMS key is disabled, you receive an `InvalidParameterException` error.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.AssociateKmsKey`
- CLI: `aws logs associate-kms-key`
- boto3: `associate_kms_key` (client `logs`)
- IAM actions: `logs:AssociateKmsKey`

Request (`AssociateKmsKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group.<br>In your `AssociateKmsKey` operation, you must specify either the `resourceIdentifier` parameter or the `logGroup` parameter, but you can't specify both. |
| `kmsKeyId` | string | yes | length 0..256 | The Amazon Resource Name (ARN) of the KMS key to use when encrypting log data. This must be a symmetric KMS key. For more information, see [Amazon Resource Names](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kms) and [Using Symmetric and Asymmetric Keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html). |
| `resourceIdentifier` | string | no | length 1..2048; pattern `^[\w+=/:,.@\-\*]*$` | Specifies the target for this operation. You must specify one of the following:<br>- Specify the following ARN to have future [GetQueryResults](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetQueryResults.html) operations in this account encrypt the results with the specified KMS key. Replace REGION and ACCOUNT_ID with your Region and account ID.<br>`arn:aws:logs:REGION:ACCOUNT_ID:query-result:*`<br>- Specify the ARN of a log group to have CloudWatch Logs use the KMS key to encrypt log events that are ingested and stored by that log group. The log group ARN must be in the following format. Replace REGION and ACCOUNT_ID with your Region and account ID.<br>`arn:aws:logs:REGION:ACCOUNT_ID:log-group:LOG_GROUP_NAME`<br>In your `AssociateKmsKey` operation, you must specify either the `resourceIdentifier` parameter or the `logGroup` parameter, but you can't specify both. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `AssociateSourceToS3TableIntegration`

- Associates a data source with an S3 Table Integration for query access in the 'logs' namespace. This enables querying log data using analytics engines that support Iceberg such as Amazon Athena, Amazon Redshift, and Apache Spark.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.AssociateSourceToS3TableIntegration`
- CLI: `aws logs associate-source-to-s3-table-integration`
- boto3: `associate_source_to_s3_table_integration` (client `logs`)
- IAM actions: `logs:AssociateSourceToS3TableIntegration`

Request (`AssociateSourceToS3TableIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | yes |  | The Amazon Resource Name (ARN) of the S3 Table Integration to associate the data source with. |
| `dataSource` | [DataSource](shapes-1.md#datasource) | yes |  | The data source to associate with the S3 Table Integration. Contains the name and type of the data source. |

Response (`AssociateSourceToS3TableIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `identifier` | string | length 1..2048 | The unique identifier for the association between the data source and S3 Table Integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CancelExportTask`

- Cancels the specified export task.<br>The task must be in the `PENDING` or `RUNNING` state.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CancelExportTask`
- CLI: `aws logs cancel-export-task`
- boto3: `cancel_export_task` (client `logs`)
- IAM actions: `logs:CancelExportTask`

Request (`CancelExportTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes | length 1..512 | The ID of the export task. |

Response: none

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CancelImportTask`

- Cancels an active import task and stops importing data from the CloudTrail Lake Event Data Store.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CancelImportTask`
- CLI: `aws logs cancel-import-task`
- boto3: `cancel_import_task` (client `logs`)
- IAM actions: `logs:CancelImportTask`

Request (`CancelImportTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | yes | length 1..256; pattern `^[\-a-zA-Z0-9]+$` | The ID of the import task to cancel. |

Response (`CancelImportTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `importId` | string | length 1..256; pattern `^[\-a-zA-Z0-9]+$` | The ID of the cancelled import task. |
| `importStatistics` | [ImportStatistics](shapes-1.md#importstatistics) |  | Statistics about the import progress at the time of cancellation. |
| `importStatus` | [ImportStatus](shapes-1.md#importstatus) |  | The final status of the import task. This will be set to CANCELLED. |
| `creationTime` | long | range 0.. | The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |
| `lastUpdatedTime` | long | range 0.. | The timestamp when the import task was cancelled, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateDelivery`

- Creates a delivery. A delivery is a connection between a logical delivery source and a logical delivery destination that you have already created.<br>Only some Amazon Web Services services support being configured as a delivery source using this operation. These services are listed as Supported [V2 Permissions] in the table at [Enabling logging from Amazon Web Services services.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html)<br>A delivery destination can represent a log group in CloudWatch Logs, an Amazon S3 bucket, a delivery stream in Firehose, or X-Ray.<br>To configure logs delivery between a supported Amazon Web Services service and a destination, you must do the following:<br>- Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see [PutDeliverySource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html).<br>- Create a delivery destination, which is a logical object that represents the actual delivery destination. For more information, see [PutDeliveryDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestination.html).<br>- If you are delivering logs cross-account, you must use [PutDeliveryDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestinationPolicy.html) in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination.<br>- Use `CreateDelivery` to create a delivery by pairing exactly one delivery source and one delivery destination.<br>You can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries. You can also create multiple deliveries to configure multiple delivery sources to send logs to the same delivery destination.<br>To update an existing delivery configuration, use [UpdateDeliveryConfiguration](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UpdateDeliveryConfiguration.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateDelivery`
- CLI: `aws logs create-delivery`
- boto3: `create_delivery` (client `logs`)
- IAM actions: `logs:CreateDelivery`, `logs:TagResource`

Request (`CreateDeliveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliverySourceName` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery source to use for this delivery. |
| `deliveryDestinationArn` | string | yes |  | The ARN of the delivery destination to use for this delivery. |
| `recordFields` | list<string> | no | length 0..128 | The list of record fields to be delivered to the destination, in order. If the delivery's log source has mandatory fields, they must be included in this list. |
| `fieldDelimiter` | string | no | length 0..5 | The field delimiter to use between record fields when the final output format of a delivery is in `Plain`, `W3C`, or `Raw` format. |
| `s3DeliveryConfiguration` | [S3DeliveryConfiguration](shapes-2.md#s3deliveryconfiguration) | no |  | This structure contains parameters that are valid only when the delivery's delivery destination is an S3 bucket. |
| `tags` | map<string, string> | no | length 1..50 | An optional list of key-value pairs to associate with the resource.<br>For more information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) |

Response (`CreateDeliveryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `delivery` | [Delivery](shapes-2.md#delivery) |  | A structure that contains information about the delivery that you just created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateExportTask`

- Creates an export task so that you can efficiently export data from a log group to an Amazon S3 bucket. When you perform a `CreateExportTask` operation, you must use credentials that have permission to write to the S3 bucket that you specify as the destination.<br>Exporting log data to S3 buckets that are encrypted by KMS is supported. Exporting log data to Amazon S3 buckets that have S3 Object Lock enabled with a retention period is also supported.<br>Exporting to S3 buckets that are encrypted with AES-256 is supported.<br>This is an asynchronous call. If all the required information is provided, this operation initiates an export task and responds with the ID of the task. After the task has started, you can use [DescribeExportTasks](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeExportTasks.html) to get the status of the export task. Each account can only have one active (`RUNNING` or `PENDING`) export task at a time. To cancel an export task, use [CancelExportTask](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CancelExportTask.html).<br>You can export logs from multiple log groups or multiple time ranges to the same S3 bucket. To separate log data for each export task, specify a prefix to be used as the Amazon S3 key prefix for all exported objects.<br>Note:<br>We recommend that you don't regularly export to Amazon S3 as a way to continuously archive your logs. For that use case, we instead recommend that you use subscriptions. For more information about subscriptions, see [Real-time processing of log data with subscriptions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions.html).<br>Note:<br>Time-based sorting on chunks of log data inside an exported file is not guaranteed. You can sort the exported log field data by using Linux utilities.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateExportTask`
- CLI: `aws logs create-export-task`
- boto3: `create_export_task` (client `logs`)
- IAM actions: `logs:CreateExportTask`

Request (`CreateExportTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskName` | string | no | length 1..512 | The name of the export task. |
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `logStreamNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | Export only log streams that match the provided prefix. If you don't specify a value, no prefix filter is applied. |
| `from` | long | yes | range 0.. | The start time of the range for the request, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp earlier than this time are not exported. |
| `to` | long | yes | range 0.. | The end time of the range for the request, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp later than this time are not exported.<br>You must specify a time that is not earlier than when this log group was created. |
| `destination` | string | yes | length 1..512 | The name of S3 bucket for the exported log data. The bucket must be in the same Amazon Web Services Region. |
| `destinationPrefix` | string | no |  | The prefix used as the start of the key for every object exported. If you don't specify a value, the default is `exportedlogs`.<br>The length of this parameter must comply with the S3 object key name length limits. The object key name is a sequence of Unicode characters with UTF-8 encoding, and can be up to 1,024 bytes. |

Response (`CreateExportTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskId` | string | length 1..512 | The ID of the export task. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CreateImportTask`

- Starts an import from a data source to CloudWatch Log and creates a managed log group as the destination for the imported data. Currently, [CloudTrail Event Data Store](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-event-data-store.html) is the only supported data source.<br>The import task must satisfy the following constraints:<br>- The specified source must be in an ACTIVE state.<br>- The API caller must have permissions to access the data in the provided source and to perform iam:PassRole on the provided import role which has the same permissions, as described below.<br>- The provided IAM role must trust the "cloudtrail.amazonaws.com" principal and have the following permissions:<br>- cloudtrail:GetEventDataStoreData<br>- logs:CreateLogGroup<br>- logs:CreateLogStream<br>- logs:PutResourcePolicy<br>- (If source has an associated Amazon Web Services KMS Key) kms:Decrypt<br>- (If source has an associated Amazon Web Services KMS Key) kms:GenerateDataKey<br>Example IAM policy for provided import role:<br>`[ { "Effect": "Allow", "Action": "iam:PassRole", "Resource": "arn:aws:iam::123456789012:role/apiCallerCredentials", "Condition": { "StringLike": { "iam:AssociatedResourceARN": "arn:aws:logs:us-east-1:123456789012:log-group:aws/cloudtrail/f1d45bff-d0e3-4868-b5d9-2eb678aa32fb:*" } } }, { "Effect": "Allow", "Action": [ "cloudtrail:GetEventDataStoreData" ], "Resource": [ "arn:aws:cloudtrail:us-east-1:123456789012:eventdatastore/f1d45bff-d0e3-4868-b5d9-2eb678aa32fb" ] }, { "Effect": "Allow", "Action": [ "logs:CreateImportTask", "logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutResourcePolicy" ], "Resource": [ "arn:aws:logs:us-east-1:123456789012:log-group:/aws/cloudtrail/*" ] }, { "Effect": "Allow", "Action": [ "kms:Decrypt", "kms:GenerateDataKey" ], "Resource": [ "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012" ] } ]`<br>- If the import source has a customer managed key, the "cloudtrail.amazonaws.com" principal needs permissions to perform kms:Decrypt and kms:GenerateDataKey.<br>- There can be no more than 3 active imports per account at a given time.<br>- The startEventTime must be less than or equal to endEventTime.<br>- The data being imported must be within the specified source's retention period.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateImportTask`
- CLI: `aws logs create-import-task`
- boto3: `create_import_task` (client `logs`)
- IAM actions: `logs:CreateImportTask`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudtrail:GetEventDataStoreData`, `logs:CreateLogGroup`, `logs:CreateLogStream`, `logs:PutResourcePolicy`, `kms:Decrypt`, `kms:GenerateDataKey`

Request (`CreateImportTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `importSourceArn` | string | yes |  | The ARN of the source to import from. |
| `importRoleArn` | string | yes | length 1.. | The ARN of the IAM role that grants CloudWatch Logs permission to import from the CloudTrail Lake Event Data Store. |
| `importFilter` | [ImportFilter](shapes-1.md#importfilter) | no |  | Optional filters to constrain the import by CloudTrail event time. Times are specified in Unix timestamp milliseconds. The range of data being imported must be within the specified source's retention period. |

Response (`CreateImportTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `importId` | string | length 1..256; pattern `^[\-a-zA-Z0-9]+$` | A unique identifier for the import task. |
| `importDestinationArn` | string |  | The ARN of the CloudWatch Logs log group created as the destination for the imported events. |
| `creationTime` | long | range 0.. | The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateLogAnomalyDetector`

- Creates an anomaly detector that regularly scans one or more log groups and look for patterns and anomalies in the logs.<br>An anomaly detector can help surface issues by automatically discovering anomalies in your log event traffic. An anomaly detector uses machine learning algorithms to scan log events and find patterns. A pattern is a shared text structure that recurs among your log fields. Patterns provide a useful tool for analyzing large sets of logs because a large number of log events can often be compressed into a few patterns.<br>The anomaly detector uses pattern recognition to find `anomalies`, which are unusual log events. It uses the `evaluationFrequency` to compare current log events and patterns with trained baselines.<br>Fields within a pattern are called tokens. Fields that vary within a pattern, such as a request ID or timestamp, are referred to as dynamic tokens and represented by `<*>`.<br>The following is an example of a pattern:<br>`[INFO] Request time: <*> ms`<br>This pattern represents log events like `[INFO] Request time: 327 ms` and other similar log events that differ only by the number, in this csse 327. When the pattern is displayed, the different numbers are replaced by `<*>`<br>Note:<br>Any parts of log events that are masked as sensitive data are not scanned for anomalies. For more information about masking sensitive data, see [Help protect sensitive log data with masking](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateLogAnomalyDetector`
- CLI: `aws logs create-log-anomaly-detector`
- boto3: `create_log_anomaly_detector` (client `logs`)
- IAM actions: `logs:CreateLogAnomalyDetector`, `logs:TagResource`

Request (`CreateLogAnomalyDetectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupArnList` | list<string> | yes |  | An array containing the ARN of the log group that this anomaly detector will watch. You can specify only one log group ARN. |
| `detectorName` | string | no | length 1.. | A name for this anomaly detector. |
| `evaluationFrequency` | [EvaluationFrequency](shapes-1.md#evaluationfrequency) | no |  | Specifies how often the anomaly detector is to run and look for anomalies. Set this value according to the frequency that the log group receives new logs. For example, if the log group receives new log events every 10 minutes, then 15 minutes might be a good setting for `evaluationFrequency` . |
| `filterPattern` | string | no | length 0..1024 | You can use this parameter to limit the anomaly detection model to examine only log events that match the pattern you specify here. For more information, see [Filter and Pattern Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html). |
| `kmsKeyId` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:kms:[-a-z0-9]*:[0-9]*:key/[-a-z0-9]*$` | Optionally assigns a KMS key to secure this anomaly detector and its findings. If a key is assigned, the anomalies found and the model used by this detector are encrypted at rest with the key. If a key is assigned to an anomaly detector, a user must have permissions for both this key and for the anomaly detector to retrieve information about the anomalies that it finds.<br>Make sure the value provided is a valid KMS key ARN. For more information about using a KMS key and to see the required IAM policy, see [Use a KMS key with an anomaly detector](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/LogsAnomalyDetection-KMS.html). |
| `anomalyVisibilityTime` | long | no | range 7..90 | The number of days to have visibility on an anomaly. After this time period has elapsed for an anomaly, it will be automatically baselined and the anomaly detector will treat new occurrences of a similar anomaly as normal. Therefore, if you do not correct the cause of an anomaly during the time period specified in `anomalyVisibilityTime`, it will be considered normal going forward and will not be detected as an anomaly. |
| `tags` | map<string, string> | no | length 1..50 | An optional list of key-value pairs to associate with the resource.<br>For more information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) |

Response (`CreateLogAnomalyDetectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `anomalyDetectorArn` | string | length 1..; pattern `^[\w#+=/:,.@-]*$` | The ARN of the log anomaly detector that you just created. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CreateLogGroup`

- Creates a log group with the specified name. You can create up to 1,000,000 log groups per Region per account.<br>You must use the following guidelines when naming a log group:<br>- Log group names must be unique within a Region for an Amazon Web Services account.<br>- Log group names can be between 1 and 512 characters long.<br>- Log group names consist of the following characters: a-z, A-Z, 0-9, '\_' (underscore), '-' (hyphen), '/' (forward slash), '.' (period), and '#' (number sign)<br>- Log group names can't start with the string `aws/`<br>When you create a log group, by default the log events in the log group do not expire. To set a retention policy so that events expire and are deleted after a specified time, use [PutRetentionPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutRetentionPolicy.html).<br>If you associate an KMS key with the log group, ingested data is encrypted using the KMS key. This association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is requested.<br>If you attempt to associate a KMS key with the log group but the KMS key does not exist or the KMS key is disabled, you receive an `InvalidParameterException` error.<br>Important:<br>CloudWatch Logs supports only symmetric KMS keys. Do not associate an asymmetric KMS key with your log group. For more information, see [Using Symmetric and Asymmetric Keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateLogGroup`
- CLI: `aws logs create-log-group`
- boto3: `create_log_group` (client `logs`)
- IAM actions: `logs:CreateLogGroup`, `logs:TagLogGroup`, `logs:TagResource`

Request (`CreateLogGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | A name for the log group. |
| `kmsKeyId` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the KMS key to use when encrypting log data. For more information, see [Amazon Resource Names](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kms). |
| `tags` | map<string, string> | no | length 1..50 | The key-value pairs to use for the tags.<br>You can grant users access to certain log groups while preventing them from accessing other log groups. To do so, tag your groups and use IAM policies that refer to those tags. To assign tags when you create a log group, you must have either the `logs:TagResource` or `logs:TagLogGroup` permission. For more information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). For more information about using tags to control access, see [Controlling access to Amazon Web Services resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html). |
| `logGroupClass` | [LogGroupClass](shapes-1.md#loggroupclass) | no |  | Use this parameter to specify the log group class for this log group. There are four classes:<br>- The `Standard` log class supports all CloudWatch Logs features.<br>- The `Infrequent Access` log class supports a subset of CloudWatch Logs features and incurs lower costs.<br>- The `Essentials` log class supports a subset of CloudWatch Logs features and incurs lower costs.<br>- Use the `Delivery` log class only for delivering Lambda logs to store in Amazon S3 or Amazon Data Firehose. Log events in log groups in the Delivery class are kept in CloudWatch Logs for only one day. This log class doesn't offer rich CloudWatch Logs capabilities such as CloudWatch Logs Insights queries.<br>If you omit this parameter, the default of `STANDARD` is used.<br>Important:<br>The value of `logGroupClass` can't be changed after a log group is created.<br>For details about the features supported by each class, see [Log classes](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html) |
| `deletionProtectionEnabled` | boolean | no |  | Use this parameter to enable deletion protection for the new log group. When enabled on a log group, deletion protection blocks all deletion operations until it is explicitly disabled. By default log groups are created without deletion protection enabled. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CreateLogStream`

- Creates a log stream for the specified log group. A log stream is a sequence of log events that originate from a single source, such as an application instance or a resource that is being monitored.<br>There is no limit on the number of log streams that you can create for a log group. There is a limit of 50 TPS on `CreateLogStream` operations, after which transactions are throttled.<br>You must use the following guidelines when naming a log stream:<br>- Log stream names must be unique within the log group.<br>- Log stream names can be between 1 and 512 characters long.<br>- Don't use ':' (colon) or '\*' (asterisk) characters.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateLogStream`
- CLI: `aws logs create-log-stream`
- boto3: `create_log_stream` (client `logs`)
- IAM actions: `logs:CreateLogStream`

Request (`CreateLogStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `logStreamName` | string | yes | length 1..512; pattern `^[^:*]*$` | The name of the log stream. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CreateLookupTable`

- Creates a lookup table by uploading CSV data or from CloudWatch Logs query results. You can use lookup tables to enrich log data in CloudWatch Logs queries with reference data such as user details, application names, or error descriptions.<br>The table name must be unique within your account and Region. You must specify either `tableBody` or `queryId`, but not both. If you use `tableBody`, the CSV content must include a header row with column names, use UTF-8 encoding, and not exceed 10 MB.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateLookupTable`
- CLI: `aws logs create-lookup-table`
- boto3: `create_lookup_table` (client `logs`)
- IAM actions: `logs:CreateLookupTable`, `logs:GetQueryResults`, `logs:TagResource`

Request (`CreateLookupTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lookupTableName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the lookup table. The name must be unique within your account and Region. The name can contain only alphanumeric characters and underscores, and can be up to 256 characters long. |
| `description` | string | no | length 0..1024 | A description of the lookup table. The description can be up to 1024 characters long. |
| `tableBody` | string | no | length 1..10485760 | The CSV content of the lookup table. The first row must be a header row with column names. The content must use UTF-8 encoding and not exceed 10 MB.<br>You must specify either `tableBody` or `queryId`, but not both. |
| `queryId` | string | no | length 1..256 | The ID of a completed or cancelled CloudWatch Logs query whose results populate the lookup table. A cancelled query populates the table with the partial results that were available when the query was stopped.<br>You must specify either `tableBody` or `queryId`, but not both. |
| `kmsKeyId` | string | no | length 0..256 | The ARN of the KMS key to use to encrypt the lookup table data. If you don't specify a key, the data is encrypted with an Amazon Web Services-owned key. |
| `tags` | map<string, string> | no | length 1..50 | A list of key-value pairs to associate with the lookup table. You can associate as many as 50 tags with a lookup table. Tags can help you organize and categorize your resources. |

Response (`CreateLookupTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lookupTableArn` | string |  | The ARN of the lookup table that was created. |
| `createdAt` | long | range 0.. | The time when the lookup table was created, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateScheduledQuery`

- Creates a scheduled query that runs CloudWatch Logs Insights queries at regular intervals. Scheduled queries enable proactive monitoring by automatically executing queries to detect patterns and anomalies in your log data. Query results can be delivered to Amazon S3 for analysis or further processing.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.CreateScheduledQuery`
- CLI: `aws logs create-scheduled-query`
- boto3: `create_scheduled_query` (client `logs`)
- IAM actions: `logs:CreateScheduledQuery`, `logs:TagResource`, `iam:PassRole`

Request (`CreateScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..300 | The name of the scheduled query. The name must be unique within your account and region. Length must be between 1 and 300 characters. |
| `description` | string | no | length 0..1024 | An optional description for the scheduled query to help identify its purpose and functionality. |
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | yes |  | The query language to use for the scheduled query. Valid values are `CWLI`, `PPL`, and `SQL`. |
| `queryString` | string | yes | length 0..10000 | The query string to execute. This is the same query syntax used in CloudWatch Logs Insights. Maximum length is 10,000 characters. |
| `logGroupIdentifiers` | list<string> | no | length 1..50 | An array of log group names or ARNs to query. You can specify between 1 and 50 log groups. Log groups can be identified by name or full ARN. |
| `scheduleExpression` | string | yes | length 0..256 | A cron expression that defines when the scheduled query runs. The expression uses standard cron syntax and supports minute-level precision. Maximum length is 256 characters. |
| `timezone` | string | no | length 1.. | The timezone for evaluating the schedule expression. This determines when the scheduled query executes relative to the specified timezone. |
| `startTimeOffset` | long | no |  | The time offset in seconds that defines the lookback period for the query. This determines how far back in time the query searches from the execution time. |
| `endTimeOffset` | long | no |  | The time offset in seconds that defines the end of the lookback period for the query. Together with `startTimeOffset`, this determines the time window relative to the execution time over which the query runs. |
| `destinationConfiguration` | [DestinationConfiguration](shapes-2.md#destinationconfiguration) | no |  | Configuration for where to deliver query results. Supports Amazon S3 destinations for storing query output and lookup table destinations for automatically refreshing lookup tables with query results. You can configure one or both destination types. |
| `scheduleStartTime` | long | no | range 0.. | The start time for the scheduled query in Unix epoch format. The query will not execute before this time. |
| `scheduleEndTime` | long | no | range 0.. | The end time for the scheduled query in Unix epoch format. The query will stop executing after this time. |
| `executionRoleArn` | string | yes | length 1.. | The ARN of the IAM role that grants permissions to execute the query and deliver results to the specified destination. The role must have permissions to read from the specified log groups and write to the destination. |
| `state` | [ScheduledQueryState](shapes-2.md#scheduledquerystate) | no |  | The initial state of the scheduled query. Valid values are `ENABLED` and `DISABLED`. Default is `ENABLED`. |
| `tags` | map<string, string> | no | length 1..50 | Key-value pairs to associate with the scheduled query for resource management and cost allocation. |

Response (`CreateScheduledQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledQueryArn` | string |  | The ARN of the created scheduled query. |
| `state` | [ScheduledQueryState](shapes-2.md#scheduledquerystate) |  | The current state of the scheduled query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAccountPolicy`

- Deletes a CloudWatch Logs account policy. This stops the account-wide policy from applying to log groups or data sources in the account. If you delete a data protection policy or subscription filter policy, any log-group level policies of those types remain in effect. If you delete a retention policy, the log groups that it applied to use their own retention setting, unless another retention policy applies to them. Deleting a retention policy does not restore log events that CloudWatch Logs has already deleted. This operation supports deletion of data source-based field index policies, including facet configurations, in addition to log group-based policies.<br>To use this operation, you must be signed on with the correct permissions depending on the type of policy that you are deleting.<br>- To delete a data protection policy, you must have the `logs:DeleteDataProtectionPolicy` and `logs:DeleteAccountPolicy` permissions.<br>- To delete a subscription filter policy, you must have the `logs:DeleteSubscriptionFilter` and `logs:DeleteAccountPolicy` permissions.<br>- To delete a transformer policy, you must have the `logs:DeleteTransformer` and `logs:DeleteAccountPolicy` permissions.<br>- To delete a field index policy, you must have the `logs:DeleteIndexPolicy` and `logs:DeleteAccountPolicy` permissions.<br>If you delete a field index policy that included facet configurations, those facets will no longer be available for interactive exploration in the CloudWatch Logs Insights console. However, facet data is retained for up to 30 days.<br>- To delete a retention policy, you must have the `logs:DeleteRetentionPolicy` and `logs:DeleteAccountPolicy` permissions. To preview the impact of deleting a retention policy, specify `true` for `dryRun`. A dry run requires the same permissions as the operation that it previews, and no additional permissions.<br>If you delete a field index policy, the indexing of the log events that happened before you deleted the policy will still be used for up to 30 days to improve CloudWatch Logs Insights queries.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteAccountPolicy`
- CLI: `aws logs delete-account-policy`
- boto3: `delete_account_policy` (client `logs`)
- IAM actions: `logs:DeleteAccountPolicy`, `logs:DeleteDataProtectionPolicy`, `logs:DeleteIndexPolicy`, `logs:DeleteRetentionPolicy`, `logs:DeleteSubscriptionFilter`, `logs:DeleteTransformer`

Request (`DeleteAccountPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | yes |  | The name of the policy to delete. |
| `policyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of policy to delete. |
| `dryRun` | boolean | no | model default `false` | Specifies whether to preview the impact of deleting the policy without deleting it. If you specify `true`, CloudWatch Logs does not delete the policy and returns the estimated impact in `dryRunResult`. The default is `false`.<br>Specifying `dryRun` is valid only when you specify `RETENTION_POLICY` for `policyType`. Only one dry run can be in progress for an account at a time. |

Response (`DeleteAccountPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dryRunResult` | [DryRunResult](shapes-1.md#dryrunresult) |  | The estimated impact of deleting the policy. This field is returned only when the request specifies `dryRun` as `true`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteDataProtectionPolicy`

- Deletes the data protection policy from the specified log group.<br>For more information about data protection policies, see [PutDataProtectionPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDataProtectionPolicy.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteDataProtectionPolicy`
- CLI: `aws logs delete-data-protection-policy`
- boto3: `delete_data_protection_policy` (client `logs`)
- IAM actions: `logs:DeleteDataProtectionPolicy`

Request (`DeleteDataProtectionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group that you want to delete the data protection policy for. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteDelivery`

- Deletes a delivery. A delivery is a connection between a logical delivery source and a logical delivery destination. Deleting a delivery only deletes the connection between the delivery source and delivery destination. It does not delete the delivery destination or the delivery source.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteDelivery`
- CLI: `aws logs delete-delivery`
- boto3: `delete_delivery` (client `logs`)
- IAM actions: `logs:DeleteDelivery`

Request (`DeleteDeliveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[0-9A-Za-z]+$` | The unique ID of the delivery to delete. You can find the ID of a delivery with the [DescribeDeliveries](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeDeliveries.html) operation. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDeliveryDestination`

- Deletes a delivery destination. A delivery is a connection between a logical delivery source and a logical delivery destination.<br>You can't delete a delivery destination if any current deliveries are associated with it. To find whether any deliveries are associated with this delivery destination, use the [DescribeDeliveries](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeDeliveries.html) operation and check the `deliveryDestinationArn` field in the results.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteDeliveryDestination`
- CLI: `aws logs delete-delivery-destination`
- boto3: `delete_delivery_destination` (client `logs`)
- IAM actions: `logs:DeleteDeliveryDestination`

Request (`DeleteDeliveryDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery destination that you want to delete. You can find a list of delivery destination names by using the [DescribeDeliveryDestinations](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeDeliveryDestinations.html) operation. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDeliveryDestinationPolicy`

- Deletes a delivery destination policy. For more information about these policies, see [PutDeliveryDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestinationPolicy.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteDeliveryDestinationPolicy`
- CLI: `aws logs delete-delivery-destination-policy`
- boto3: `delete_delivery_destination_policy` (client `logs`)
- IAM actions: `logs:DeleteDeliveryDestinationPolicy`

Request (`DeleteDeliveryDestinationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryDestinationName` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery destination that you want to delete the policy for. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDeliverySource`

- Deletes a delivery source. A delivery is a connection between a logical delivery source and a logical delivery destination.<br>You can't delete a delivery source if any current deliveries are associated with it. To find whether any deliveries are associated with this delivery source, use the [DescribeDeliveries](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeDeliveries.html) operation and check the `deliverySourceName` field in the results.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteDeliverySource`
- CLI: `aws logs delete-delivery-source`
- boto3: `delete_delivery_source` (client `logs`)
- IAM actions: `logs:DeleteDeliverySource`

Request (`DeleteDeliverySourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery source that you want to delete. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDestination`

- Deletes the specified destination, and eventually disables all the subscription filters that publish to it. This operation does not delete the physical resource encapsulated by the destination.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteDestination`
- CLI: `aws logs delete-destination`
- boto3: `delete_destination` (client `logs`)
- IAM actions: `logs:DeleteDestination`

Request (`DeleteDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationName` | string | yes | length 1..512; pattern `^[^:*]*$` | The name of the destination. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteIndexPolicy`

- Deletes a log-group level field index policy that was applied to a single log group. The indexing of the log events that happened before you delete the policy will still be used for as many as 30 days to improve CloudWatch Logs Insights queries.<br>If the deleted policy included facet configurations, those facets will no longer be available for interactive exploration in the CloudWatch Logs Insights console for this log group. However, facet data is retained for up to 30 days.<br>You can't use this operation to delete an account-level index policy. Instead, use [DeleteAccountPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DeleteAccountPolicy.html).<br>If you delete a log-group level field index policy and there is an account-level field index policy, in a few minutes the log group begins using that account-wide policy to index new incoming log events. This operation only affects log group-level policies, including any facet configurations, and preserves any data source-based account policies that may apply to the log group.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteIndexPolicy`
- CLI: `aws logs delete-index-policy`
- boto3: `delete_index_policy` (client `logs`)
- IAM actions: `logs:DeleteIndexPolicy`

Request (`DeleteIndexPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The log group to delete the index policy for. You can specify either the name or the ARN of the log group. |

Response (`DeleteIndexPolicyResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteIntegration`

- Deletes the integration between CloudWatch Logs and OpenSearch Service. If your integration has active vended logs dashboards, you must specify `true` for the `force` parameter, otherwise the operation will fail. If you delete the integration by setting `force` to `true`, all your vended logs dashboards powered by OpenSearch Service will be deleted and the data that was on them will no longer be accessible.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteIntegration`
- CLI: `aws logs delete-integration`
- boto3: `delete_integration` (client `logs`)
- IAM actions: `logs:DeleteIntegration`

Request (`DeleteIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationName` | string | yes | length 1..50; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the integration to delete. To find the name of your integration, use [ListIntegrations](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListIntegrations.html). |
| `force` | boolean | no | model default `false` | Specify `true` to force the deletion of the integration even if vended logs dashboards currently exist.<br>The default is `false`. |

Response (`DeleteIntegrationResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteLogAnomalyDetector`

- Deletes the specified CloudWatch Logs anomaly detector.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteLogAnomalyDetector`
- CLI: `aws logs delete-log-anomaly-detector`
- boto3: `delete_log_anomaly_detector` (client `logs`)
- IAM actions: `logs:DeleteLogAnomalyDetector`

Request (`DeleteLogAnomalyDetectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectorArn` | string | yes | length 1..; pattern `^[\w#+=/:,.@-]*$` | The ARN of the anomaly detector to delete. You can find the ARNs of log anomaly detectors in your account by using the [ListLogAnomalyDetectors](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListLogAnomalyDetectors.html) operation. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteLogGroup`

- Deletes the specified log group and permanently deletes all the archived log events associated with the log group.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteLogGroup`
- CLI: `aws logs delete-log-group`
- boto3: `delete_log_group` (client `logs`)
- IAM actions: `logs:DeleteLogGroup`

Request (`DeleteLogGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteLogStream`

- Deletes the specified log stream and permanently deletes all the archived log events associated with the log stream.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteLogStream`
- CLI: `aws logs delete-log-stream`
- boto3: `delete_log_stream` (client `logs`)
- IAM actions: `logs:DeleteLogStream`

Request (`DeleteLogStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `logStreamName` | string | yes | length 1..512; pattern `^[^:*]*$` | The name of the log stream. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteLookupTable`

- Deletes a lookup table permanently. This operation cannot be undone.<br>Queries that reference a deleted table will return an error. Before deleting a lookup table, review any saved queries or dashboards that may reference it.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteLookupTable`
- CLI: `aws logs delete-lookup-table`
- boto3: `delete_lookup_table` (client `logs`)
- IAM actions: `logs:DeleteLookupTable`

Request (`DeleteLookupTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lookupTableArn` | string | yes |  | The ARN of the lookup table to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteMetricFilter`

- Deletes the specified metric filter.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteMetricFilter`
- CLI: `aws logs delete-metric-filter`
- boto3: `delete_metric_filter` (client `logs`)
- IAM actions: `logs:DeleteMetricFilter`

Request (`DeleteMetricFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `filterName` | string | yes | length 1..512; pattern `^[^:*]*$` | The name of the metric filter. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteQueryDefinition`

- Deletes a saved CloudWatch Logs Insights query definition. A query definition contains details about a saved CloudWatch Logs Insights query.<br>Each `DeleteQueryDefinition` operation can delete one query definition.<br>You must have the `logs:DeleteQueryDefinition` permission to be able to perform this operation.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteQueryDefinition`
- CLI: `aws logs delete-query-definition`
- boto3: `delete_query_definition` (client `logs`)
- IAM actions: `logs:DeleteQueryDefinition`

Request (`DeleteQueryDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryDefinitionId` | string | yes | length 1..256 | The ID of the query definition that you want to delete. You can use [DescribeQueryDefinitions](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeQueryDefinitions.html) to retrieve the IDs of your saved query definitions. |

Response (`DeleteQueryDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `success` | boolean | model default `false` | A value of TRUE indicates that the operation succeeded. FALSE indicates that the operation failed. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteResourcePolicy`

- Deletes a resource policy from this account. This revokes the access of the identities in that policy to put log events to this account.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteResourcePolicy`
- CLI: `aws logs delete-resource-policy`
- boto3: `delete_resource_policy` (client `logs`)
- IAM actions: `logs:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no |  | The name of the policy to be revoked. This parameter is required. |
| `resourceArn` | string | no |  | The ARN of the CloudWatch Logs resource for which the resource policy needs to be deleted |
| `expectedRevisionId` | string | no | length 1.. | The expected revision ID of the resource policy. Required when deleting a resource-scoped policy to prevent concurrent modifications. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteRetentionPolicy`

- Deletes the specified retention policy.<br>Log events do not expire if they belong to log groups without a retention policy.<br>If an account-level retention policy applies to this log group, the log group uses the retention period from that policy. For more information about account-level retention policies, see [PutAccountPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutAccountPolicy.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteRetentionPolicy`
- CLI: `aws logs delete-retention-policy`
- boto3: `delete_retention_policy` (client `logs`)
- IAM actions: `logs:DeleteRetentionPolicy`

Request (`DeleteRetentionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteScheduledQuery`

- Deletes a scheduled query and stops all future executions. This operation also removes any configured actions and associated resources.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteScheduledQuery`
- CLI: `aws logs delete-scheduled-query`
- boto3: `delete_scheduled_query` (client `logs`)
- IAM actions: `logs:DeleteScheduledQuery`

Request (`DeleteScheduledQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..300 | The ARN or name of the scheduled query to delete. |

Response (`DeleteScheduledQueryResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteSubscriptionFilter`

- Deletes the specified subscription filter.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteSubscriptionFilter`
- CLI: `aws logs delete-subscription-filter`
- boto3: `delete_subscription_filter` (client `logs`)
- IAM actions: `logs:DeleteSubscriptionFilter`

Request (`DeleteSubscriptionFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `filterName` | string | yes | length 1..512; pattern `^[^:*]*$` | The name of the subscription filter. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteSyslogConfiguration`

- Deletes a syslog configuration for a log group. After deletion, syslog data is no longer ingested through the specified VPC endpoint.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteSyslogConfiguration`
- CLI: `aws logs delete-syslog-configuration`
- boto3: `delete_syslog_configuration` (client `logs`)
- IAM actions: `logs:DeleteSyslogConfiguration`

Request (`DeleteSyslogConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group to remove the syslog configuration from. |
| `vpcEndpointId` | string | no | pattern `^vpce-[0-9a-f]{1,64}$` | The ID of the VPC endpoint associated with the syslog configuration to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteTransformer`

- Deletes the log transformer for the specified log group. As soon as you do this, the transformation of incoming log events according to that transformer stops. If this account has an account-level transformer that applies to this log group, the log group begins using that account-level transformer when this log-group level transformer is deleted.<br>After you delete a transformer, be sure to edit any metric filters or subscription filters that relied on the transformed versions of the log events.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DeleteTransformer`
- CLI: `aws logs delete-transformer`
- boto3: `delete_transformer` (client `logs`)
- IAM actions: `logs:DeleteTransformer`

Request (`DeleteTransformerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the name or ARN of the log group to delete the transformer for. If the log group is in a source account and you are using a monitoring account, you must use the log group ARN. |

Response: none

Errors: [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeAccountPolicies`

- Returns a list of all CloudWatch Logs account policies in the account.<br>To use this operation, you must be signed on with the correct permissions depending on the type of policy that you are retrieving information for.<br>- To see data protection policies, you must have the `logs:GetDataProtectionPolicy` and `logs:DescribeAccountPolicies` permissions.<br>- To see subscription filter policies, you must have the `logs:DescribeSubscriptionFilters` and `logs:DescribeAccountPolicies` permissions.<br>- To see transformer policies, you must have the `logs:GetTransformer` and `logs:DescribeAccountPolicies` permissions.<br>- To see field index policies, you must have the `logs:DescribeIndexPolicies` and `logs:DescribeAccountPolicies` permissions.<br>- To see retention policies, you must have the `logs:DescribeAccountPolicies` permission.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeAccountPolicies`
- CLI: `aws logs describe-account-policies`
- boto3: `describe_account_policies` (client `logs`)
- IAM actions: `logs:DescribeAccountPolicies`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `logs:GetDataProtectionPolicy`, `logs:DescribeSubscriptionFilters`, `logs:GetTransformer`, `logs:DescribeIndexPolicies`

Request (`DescribeAccountPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyType` | [PolicyType](shapes-1.md#policytype) | yes |  | Use this parameter to limit the returned policies to only the policies that match the policy type that you specify. |
| `policyName` | string | no |  | Use this parameter to limit the returned policies to only the policy with the name that you specify. |
| `accountIdentifiers` | list<string> | no | length 0..20 | If you are using an account that is set up as a monitoring account for CloudWatch unified cross-account observability, you can use this to specify the account ID of a source account. If you do, the operation returns the account policy for the specified account. Currently, you can specify only one account ID in this parameter.<br>If you omit this parameter, only the policy in the current account is returned. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeAccountPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountPolicies` | list<[AccountPolicy](shapes-2.md#accountpolicy)> |  | An array of structures that contain information about the CloudWatch Logs account policies that match the specified filters. |
| `nextToken` | string | length 1.. | The token to use when requesting the next set of items. The token expires after 24 hours. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeConfigurationTemplates`

- Use this operation to return the valid and default values that are used when creating delivery sources, delivery destinations, and deliveries. For more information about deliveries, see [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeConfigurationTemplates`
- CLI: `aws logs describe-configuration-templates`
- boto3: `describe_configuration_templates` (client `logs`)
- IAM actions: `logs:DescribeConfigurationTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `configurationTemplates`, pageSize `limit`

Request (`DescribeConfigurationTemplatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | no | length 1..255; pattern `^[\w_-]*$` | Use this parameter to filter the response to include only the configuration templates that apply to the Amazon Web Services service that you specify here. |
| `logTypes` | list<string> | no | length 1..10 | Use this parameter to filter the response to include only the configuration templates that apply to the log types that you specify here. |
| `resourceTypes` | list<string> | no | length 1..10 | Use this parameter to filter the response to include only the configuration templates that apply to the resource types that you specify here. |
| `deliveryDestinationTypes` | list<[DeliveryDestinationType](shapes-1.md#deliverydestinationtype)> | no | length 1..4 | Use this parameter to filter the response to include only the configuration templates that apply to the delivery destination types that you specify here. |
| `nextToken` | string | no | length 1.. |  |
| `limit` | integer | no | range 1..50 | Use this parameter to limit the number of configuration templates that are returned in the response. |

Response (`DescribeConfigurationTemplatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configurationTemplates` | list<[ConfigurationTemplate](shapes-2.md#configurationtemplate)> |  | An array of objects, where each object describes one configuration template that matches the filters that you specified in the request. |
| `nextToken` | string | length 1.. |  |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeDeliveries`

- Retrieves a list of the deliveries that have been created in the account.<br>A delivery is a connection between a [delivery source](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html) and a [delivery destination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestination.html).<br>A delivery source represents an Amazon Web Services resource that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or X-Ray. Only some Amazon Web Services services support being configured as a delivery source. These services are listed in [Enable logging from Amazon Web Services services.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html)
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeDeliveries`
- CLI: `aws logs describe-deliveries`
- boto3: `describe_deliveries` (client `logs`)
- IAM actions: `logs:DescribeDeliveries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `deliveries`, pageSize `limit`

Request (`DescribeDeliveriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1.. |  |
| `limit` | integer | no | range 1..50 | Optionally specify the maximum number of deliveries to return in the response. |
| `deliverySourceNames` | list<string> | no | length 1..20 | An array of delivery source names that filters the results to deliveries associated with any specified delivery source. |

Response (`DescribeDeliveriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deliveries` | list<[Delivery](shapes-2.md#delivery)> |  | An array of structures. Each structure contains information about one delivery in the account. |
| `nextToken` | string | length 1.. |  |

Errors: [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeDeliveryDestinations`

- Retrieves a list of the delivery destinations that have been created in the account.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeDeliveryDestinations`
- CLI: `aws logs describe-delivery-destinations`
- boto3: `describe_delivery_destinations` (client `logs`)
- IAM actions: `logs:DescribeDeliveryDestinations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `deliveryDestinations`, pageSize `limit`

Request (`DescribeDeliveryDestinationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1.. |  |
| `limit` | integer | no | range 1..50 | Optionally specify the maximum number of delivery destinations to return in the response. |
| `names` | list<string> | no | length 1..20 | An array of delivery destination names that filters the results to delivery destinations with any specified name. |

Response (`DescribeDeliveryDestinationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deliveryDestinations` | list<[DeliveryDestination](shapes-1.md#deliverydestination)> |  | An array of structures. Each structure contains information about one delivery destination in the account. |
| `nextToken` | string | length 1.. |  |

Errors: [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeDeliverySources`

- Retrieves a list of the delivery sources that have been created in the account.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeDeliverySources`
- CLI: `aws logs describe-delivery-sources`
- boto3: `describe_delivery_sources` (client `logs`)
- IAM actions: `logs:DescribeDeliverySources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `deliverySources`, pageSize `limit`

Request (`DescribeDeliverySourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1.. |  |
| `limit` | integer | no | range 1..50 | Optionally specify the maximum number of delivery sources to return in the response. |
| `resourceArns` | list<string> | no | length 1..20 | An array of Amazon Resource Names (ARNs) that filters the results to delivery sources associated with any specified ARN. |

Response (`DescribeDeliverySourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deliverySources` | list<[DeliverySource](shapes-1.md#deliverysource)> |  | An array of structures. Each structure contains information about one delivery source in the account. |
| `nextToken` | string | length 1.. |  |

Errors: [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeDestinations`

- Lists all your destinations. The results are ASCII-sorted by destination name.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeDestinations`
- CLI: `aws logs describe-destinations`
- boto3: `describe_destinations` (client `logs`)
- IAM actions: `logs:DescribeDestinations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `destinations`, pageSize `limit`

Request (`DescribeDestinationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | The prefix to match. If you don't specify a value, no prefix filter is applied. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..50 | The maximum number of items returned. If you don't specify a value, the default maximum value of 50 items is used. |

Response (`DescribeDestinationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `destinations` | list<[Destination](shapes-1.md#destination)> |  | The destinations. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeExportTasks`

- Lists the specified export tasks. You can list all your export tasks or filter the results based on task ID or task status.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeExportTasks`
- CLI: `aws logs describe-export-tasks`
- boto3: `describe_export_tasks` (client `logs`)
- IAM actions: `logs:DescribeExportTasks`

Request (`DescribeExportTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | no | length 1..512 | The ID of the export task. Specifying a task ID filters the results to one or zero export tasks. |
| `statusCode` | [ExportTaskStatusCode](shapes-1.md#exporttaskstatuscode) | no |  | The status code of the export task. Specifying a status code filters the results to zero or more export tasks. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..50 | The maximum number of items returned. If you don't specify a value, the default is up to 50 items. |

Response (`DescribeExportTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `exportTasks` | list<[ExportTask](shapes-1.md#exporttask)> |  | The export tasks. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeFieldIndexes`

- Returns a list of field indexes discovered in log data. By default, the response includes the `DEFAULT`, `CUSTOM`, and `INACTIVE` index categories. To return indexes from other categories, use the `indexCategories` parameter.<br>For more information about field index policies, see [PutIndexPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutIndexPolicy.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeFieldIndexes`
- CLI: `aws logs describe-field-indexes`
- boto3: `describe_field_indexes` (client `logs`)
- IAM actions: `logs:DescribeFieldIndexes`

Request (`DescribeFieldIndexesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifiers` | list<string> | yes | length 1..100 | An array containing the names or ARNs of the log groups that you want to retrieve field indexes for. |
| `indexCategories` | list<[IndexCategory](shapes-1.md#indexcategory)> | no | length 0..4 | The index categories to return. The following values are supported:<br>- `DEFAULT`: Fields that CloudWatch Logs indexes by default. Examples include `@logStream` and `@data_format`.<br>- `CUSTOM`: Fields that you added manually to the field index policy. CloudWatch Logs always indexes these fields. These fields count toward the quota of 20 fields for each log group.<br>- `AUTO`: Fields that CloudWatch Logs indexes automatically based on your query patterns and usage. These fields do not count toward the field index quota. CloudWatch Logs might update these fields based on changes in your query patterns. To keep a field indexed permanently, add it to an account-level or log-group level field index policy.<br>- `INACTIVE`: Fields that CloudWatch Logs indexed before but does not index now. This happens if you remove a field from the field index policy or if CloudWatch Logs automatically selects a different field based on your queries.<br>If you omit this parameter, the response includes the `DEFAULT`, `CUSTOM`, and `INACTIVE` categories.<br>For more information about automatically indexed fields and using the `AUTO` category, see [Automatically indexed fields](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing-Automatic.html). |
| `nextToken` | string | no | length 1.. |  |

Response (`DescribeFieldIndexesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `fieldIndexes` | list<[FieldIndex](shapes-1.md#fieldindex)> |  | An array containing the field index information. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeImportTaskBatches`

- Gets detailed information about the individual batches within an import task, including their status and any error messages. For CloudTrail Event Data Store sources, a batch refers to a subset of stored events grouped by their eventTime.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeImportTaskBatches`
- CLI: `aws logs describe-import-task-batches`
- boto3: `describe_import_task_batches` (client `logs`)
- IAM actions: `logs:DescribeImportTaskBatches`

Request (`DescribeImportTaskBatchesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | yes | length 1..256; pattern `^[\-a-zA-Z0-9]+$` | The ID of the import task to get batch information for. |
| `batchImportStatus` | list<[ImportStatus](shapes-1.md#importstatus)> | no |  | Optional filter to list import batches by their status. Accepts multiple status values: IN_PROGRESS, CANCELLED, COMPLETED and FAILED. |
| `limit` | integer | no | range 1..50 | The maximum number of import batches to return in the response. Default: 10 |
| `nextToken` | string | no | length 1.. | The pagination token for the next set of results. |

Response (`DescribeImportTaskBatchesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `importSourceArn` | string |  | The ARN of the source being imported from. |
| `importId` | string | length 1..256; pattern `^[\-a-zA-Z0-9]+$` | The ID of the import task. |
| `importBatches` | list<[ImportBatch](shapes-1.md#importbatch)> |  | The list of import batches that match the request filters. |
| `nextToken` | string | length 1.. | The token to use when requesting the next set of results. Not present if there are no additional results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeImportTasks`

- Lists and describes import tasks, with optional filtering by import status and source ARN.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeImportTasks`
- CLI: `aws logs describe-import-tasks`
- boto3: `describe_import_tasks` (client `logs`)
- IAM actions: `logs:DescribeImportTasks`

Request (`DescribeImportTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | no | length 1..256; pattern `^[\-a-zA-Z0-9]+$` | Optional filter to describe a specific import task by its ID. |
| `importStatus` | [ImportStatus](shapes-1.md#importstatus) | no |  | Optional filter to list imports by their status. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED. |
| `importSourceArn` | string | no |  | Optional filter to list imports from a specific source |
| `limit` | integer | no | range 1..50 | The maximum number of import tasks to return in the response. Default: 50 |
| `nextToken` | string | no | length 1.. | The pagination token for the next set of results. |

Response (`DescribeImportTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `imports` | list<[Import](shapes-1.md#import)> |  | The list of import tasks that match the request filters. |
| `nextToken` | string | length 1.. | The token to use when requesting the next set of results. Not present if there are no additional results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeIndexPolicies`

- Returns the field index policies of the specified log group. For more information about field index policies, see [PutIndexPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutIndexPolicy.html).<br>If a specified log group has a log-group level index policy, that policy is returned by this operation.<br>If a specified log group doesn't have a log-group level index policy, but an account-wide index policy applies to it, that account-wide policy is returned by this operation.<br>To find information about only account-level policies, use [DescribeAccountPolicies](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeAccountPolicies.html) instead.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeIndexPolicies`
- CLI: `aws logs describe-index-policies`
- boto3: `describe_index_policies` (client `logs`)
- IAM actions: `logs:DescribeIndexPolicies`

Request (`DescribeIndexPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifiers` | list<string> | yes | length 1..1 | An array containing the name or ARN of the log group that you want to retrieve field index policies for. |
| `nextToken` | string | no | length 1.. |  |

Response (`DescribeIndexPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `indexPolicies` | list<[IndexPolicy](shapes-1.md#indexpolicy)> |  | An array containing the field index policies. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeLogGroups`

- Returns information about log groups, including data sources that ingest into each log group. You can return all your log groups or filter the results by prefix. The results are ASCII-sorted by log group name.<br>If an account-level retention policy applies to a log group, `retentionInDays` shows the retention period from that policy, and `retentionPolicyName` shows the name of the policy.<br>CloudWatch Logs doesn't support IAM policies that control access to the `DescribeLogGroups` action by using the `aws:ResourceTag/key-name` condition key. Other CloudWatch Logs actions do support the use of the `aws:ResourceTag/key-name` condition key to control access. For more information about using tags to control access, see [Controlling access to Amazon Web Services resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html).<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeLogGroups`
- CLI: `aws logs describe-log-groups`
- boto3: `describe_log_groups` (client `logs`)
- IAM actions: `logs:DescribeLogGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `logGroups`, pageSize `limit`

Request (`DescribeLogGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIdentifiers` | list<string> | no | length 0..20 | When `includeLinkedAccounts` is set to `true`, use this parameter to specify the list of accounts to search. You can specify as many as 20 account IDs in the array. |
| `logGroupNamePrefix` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The prefix to match.<br>Note:<br>`logGroupNamePrefix` and `logGroupNamePattern` are mutually exclusive. Only one of these parameters can be passed. |
| `logGroupNamePattern` | string | no | length 0..512; pattern `^[\.\-_/#A-Za-z0-9]*$` | If you specify a string for this parameter, the operation returns only log groups that have names that match the string based on a case-sensitive substring search. For example, if you specify `DataLogs`, log groups named `DataLogs`, `aws/DataLogs`, and `GroupDataLogs` would match, but `datalogs`, `Data/log/s` and `Groupdata` would not match.<br>If you specify `logGroupNamePattern` in your request, then only `arn`, `creationTime`, and `logGroupName` are included in the response.<br>Note:<br>`logGroupNamePattern` and `logGroupNamePrefix` are mutually exclusive. Only one of these parameters can be passed. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..50 | The maximum number of items returned. If you don't specify a value, the default is up to 50 items. |
| `includeLinkedAccounts` | boolean | no |  | If you are using a monitoring account, set this to `true` to have the operation return log groups in the accounts listed in `accountIdentifiers`.<br>If this parameter is set to `true` and `accountIdentifiers` contains a null value, the operation returns all log groups in the monitoring account and all log groups in all source accounts that are linked to the monitoring account.<br>The default for this parameter is `false`. |
| `logGroupClass` | [LogGroupClass](shapes-1.md#loggroupclass) | no |  | Use this parameter to limit the results to only those log groups in the specified log group class. If you omit this parameter, log groups of all classes can be returned.<br>If you specify either `INFREQUENT_ACCESS` or `ESSENTIALS`, the results include log groups in both the Infrequent Access and Essentials log classes.<br>Specifies the log group class for this log group. There are four classes:<br>- The `Standard` log class supports all CloudWatch Logs features.<br>- The `Infrequent Access` log class supports a subset of CloudWatch Logs features and incurs lower costs.<br>- The `Essentials` log class supports a subset of CloudWatch Logs features and incurs lower costs.<br>- Use the `Delivery` log class only for delivering Lambda logs to store in Amazon S3 or Amazon Data Firehose. Log events in log groups in the Delivery class are kept in CloudWatch Logs for only one day. This log class doesn't offer rich CloudWatch Logs capabilities such as CloudWatch Logs Insights queries.<br>For details about the features supported by each class, see [Log classes](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html) |
| `logGroupIdentifiers` | list<string> | no | length 1..50 | Use this array to filter the list of log groups returned. If you specify this parameter, the only other filter that you can choose to specify is `includeLinkedAccounts`.<br>If you are using this operation in a monitoring account, you can specify the ARNs of log groups in source accounts and in the monitoring account itself. If you are using this operation in an account that is not a cross-account monitoring account, you can specify only log group names in the same account as the operation. |

Response (`DescribeLogGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logGroups` | list<[LogGroup](shapes-1.md#loggroup)> |  | An array of structures, where each structure contains the information about one log group. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeLogStreams`

- Lists the log streams for the specified log group. You can list all the log streams or filter the results by prefix. You can also control how the results are ordered.<br>You can specify the log group to search by using either `logGroupIdentifier` or `logGroupName`. You must include one of these two parameters, but you can't include both.<br>This operation has a limit of 25 transactions per second, after which transactions are throttled.<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeLogStreams`
- CLI: `aws logs describe-log-streams`
- boto3: `describe_log_streams` (client `logs`)
- IAM actions: `logs:DescribeLogStreams`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `logStreams`, pageSize `limit`

Request (`DescribeLogStreamsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the name or ARN of the log group to view. If the log group is in a source account and you are using a monitoring account, you must use the log group ARN.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |
| `logStreamNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | The prefix to match.<br>If `orderBy` is `LastEventTime`, you cannot specify this parameter. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | If the value is `LogStreamName`, the results are ordered by log stream name. If the value is `LastEventTime`, the results are ordered by the event time. The default value is `LogStreamName`.<br>If you order the results by event time, you cannot specify the `logStreamNamePrefix` parameter.<br>`lastEventTimestamp` represents the time of the most recent log event in the log stream in CloudWatch Logs. This number is expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. `lastEventTimestamp` updates on an eventual consistency basis. It typically updates in less than an hour from ingestion, but in rare situations might take longer. |
| `descending` | boolean | no |  | If the value is true, results are returned in descending order. If the value is to false, results are returned in ascending order. The default value is false. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..50 | The maximum number of items returned. If you don't specify a value, the default is up to 50 items. |

Response (`DescribeLogStreamsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logStreams` | list<[LogStream](shapes-1.md#logstream)> |  | The log streams. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeLookupTables`

- Retrieves metadata about lookup tables in your account. You can optionally filter the results by table name prefix. Results are sorted by table name in ascending order.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeLookupTables`
- CLI: `aws logs describe-lookup-tables`
- boto3: `describe_lookup_tables` (client `logs`)
- IAM actions: `logs:DescribeLookupTables`

Request (`DescribeLookupTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lookupTableNamePrefix` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | A prefix to filter lookup tables by name. Only tables whose names start with this prefix are returned. If you don't specify a prefix, all tables in the account and Region are returned. |
| `maxResults` | integer | no | range ..100; model default `0` | The maximum number of lookup tables to return in the response. The default value is 50 and the maximum value is 100. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeLookupTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lookupTables` | list<[LookupTable](shapes-1.md#lookuptable)> |  | An array of structures, where each structure contains metadata about one lookup table. |
| `nextToken` | string | length 1.. | The token to use when requesting the next set of items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeMetricFilters`

- Lists the specified metric filters. You can list all of the metric filters or filter the results by log name, prefix, metric name, or metric namespace. The results are ASCII-sorted by filter name.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeMetricFilters`
- CLI: `aws logs describe-metric-filters`
- boto3: `describe_metric_filters` (client `logs`)
- IAM actions: `logs:DescribeMetricFilters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `metricFilters`, pageSize `limit`

Request (`DescribeMetricFiltersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `filterNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | The prefix to match. CloudWatch Logs uses the value that you set here only if you also include the `logGroupName` parameter in your request. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..50 | The maximum number of items returned. If you don't specify a value, the default is up to 50 items. |
| `metricName` | string | no | length 0..255; pattern `^[^:*$]*$` | Filters results to include only those with the specified metric name. If you include this parameter in your request, you must also include the `metricNamespace` parameter. |
| `metricNamespace` | string | no | length 0..255; pattern `^[^:*$]*$` | Filters results to include only those in the specified namespace. If you include this parameter in your request, you must also include the `metricName` parameter. |

Response (`DescribeMetricFiltersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricFilters` | list<[MetricFilter](shapes-2.md#metricfilter)> |  | The metric filters. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeQueries`

- Returns a list of CloudWatch Logs Insights queries that are scheduled, running, or have been run recently in this account. You can request all queries or limit it to queries of a specific log group or queries with a certain status.<br>This operation includes both interactive queries started directly by users and automated queries executed by scheduled query configurations. Scheduled query executions appear in the results alongside manually initiated queries, providing visibility into all query activity in your account.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeQueries`
- CLI: `aws logs describe-queries`
- boto3: `describe_queries` (client `logs`)
- IAM actions: `logs:DescribeQueries`, `logs:FilterLogEvents`

Request (`DescribeQueriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | Limits the returned queries to only those for the specified log group. |
| `status` | [QueryStatus](shapes-1.md#querystatus) | no |  | Limits the returned queries to only those that have the specified status. Valid values are `Cancelled`, `Complete`, `Failed`, `Running`, and `Scheduled`. |
| `maxResults` | integer | no | range 1..1000 | Limits the number of returned queries to the specified number. |
| `nextToken` | string | no | length 1.. |  |
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | no |  | Limits the returned queries to only the queries that use the specified query language. |

Response (`DescribeQueriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queries` | list<[QueryInfo](shapes-1.md#queryinfo)> |  | The list of queries that match the request. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeQueryDefinitions`

- This operation returns a paginated list of your saved CloudWatch Logs Insights query definitions. You can retrieve query definitions from the current account or from a source account that is linked to the current account.<br>You can use the `queryDefinitionNamePrefix` parameter to limit the results to only the query definitions that have names that start with a certain string.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeQueryDefinitions`
- CLI: `aws logs describe-query-definitions`
- boto3: `describe_query_definitions` (client `logs`)
- IAM actions: `logs:DescribeQueryDefinitions`

Request (`DescribeQueryDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | no |  | The query language used for this query. For more information about the query languages that CloudWatch Logs supports, see [Supported query languages](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData_Languages.html). |
| `queryDefinitionNamePrefix` | string | no | length 1..255 | Use this parameter to filter your results to only the query definitions that have names that start with the prefix you specify. |
| `maxResults` | integer | no | range 1..1000 | Limits the number of returned query definitions to the specified number. |
| `nextToken` | string | no | length 1.. |  |

Response (`DescribeQueryDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queryDefinitions` | list<[QueryDefinition](shapes-1.md#querydefinition)> |  | The list of query definitions that match your request. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeResourcePolicies`

- Lists the resource policies in this account.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeResourcePolicies`
- CLI: `aws logs describe-resource-policies`
- boto3: `describe_resource_policies` (client `logs`)
- IAM actions: `logs:DescribeResourcePolicies`

Request (`DescribeResourcePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1.. |  |
| `limit` | integer | no | range 1..50 | The maximum number of resource policies to be displayed with one call of this API. |
| `resourceArn` | string | no |  | The ARN of the CloudWatch Logs resource for which to query the resource policy. |
| `policyScope` | [PolicyScope](shapes-1.md#policyscope) | no |  | Specifies the scope of the resource policy. Valid values are `ACCOUNT` or `RESOURCE`. When not specified, defaults to `ACCOUNT`. |

Response (`DescribeResourcePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourcePolicies` | list<[ResourcePolicy](shapes-2.md#resourcepolicy)> |  | The resource policies that exist in this account. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeSubscriptionFilters`

- Lists the subscription filters for the specified log group. You can list all the subscription filters or filter the results by prefix. The results are ASCII-sorted by filter name.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DescribeSubscriptionFilters`
- CLI: `aws logs describe-subscription-filters`
- boto3: `describe_subscription_filters` (client `logs`)
- IAM actions: `logs:DescribeSubscriptionFilters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `subscriptionFilters`, pageSize `limit`

Request (`DescribeSubscriptionFiltersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `filterNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | The prefix to match. If you don't specify a value, no prefix filter is applied. |
| `nextToken` | string | no | length 1.. | The token for the next set of items to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..50 | The maximum number of items returned. If you don't specify a value, the default is up to 50 items. |

Response (`DescribeSubscriptionFiltersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `subscriptionFilters` | list<[SubscriptionFilter](shapes-2.md#subscriptionfilter)> |  | The subscription filters. |
| `nextToken` | string | length 1.. |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DisassociateKmsKey`

- Disassociates the specified KMS key from the specified log group or from all CloudWatch Logs Insights query results in the account.<br>When you use `DisassociateKmsKey`, you specify either the `logGroupName` parameter or the `resourceIdentifier` parameter. You can't specify both of those parameters in the same operation.<br>- Specify the `logGroupName` parameter to stop using the KMS key to encrypt future log events ingested and stored in the log group. Instead, they will be encrypted with the default CloudWatch Logs method. The log events that were ingested while the key was associated with the log group are still encrypted with that key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed.<br>- Specify the `resourceIdentifier` parameter with the `query-result` resource to stop using the KMS key to encrypt the results of all future [StartQuery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartQuery.html) operations in the account. They will instead be encrypted with the default CloudWatch Logs method. The results from queries that ran while the key was associated with the account are still encrypted with that key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed.<br>It can take up to 5 minutes for this operation to take effect.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DisassociateKmsKey`
- CLI: `aws logs disassociate-kms-key`
- boto3: `disassociate_kms_key` (client `logs`)
- IAM actions: `logs:DisassociateKmsKey`

Request (`DisassociateKmsKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group.<br>In your `DisassociateKmsKey` operation, you must specify either the `resourceIdentifier` parameter or the `logGroup` parameter, but you can't specify both. |
| `resourceIdentifier` | string | no | length 1..2048; pattern `^[\w+=/:,.@\-\*]*$` | Specifies the target for this operation. You must specify one of the following:<br>- Specify the ARN of a log group to stop having CloudWatch Logs use the KMS key to encrypt log events that are ingested and stored by that log group. After you run this operation, CloudWatch Logs encrypts ingested log events with the default CloudWatch Logs method. The log group ARN must be in the following format. Replace REGION and ACCOUNT_ID with your Region and account ID.<br>`arn:aws:logs:REGION:ACCOUNT_ID:log-group:LOG_GROUP_NAME`<br>- Specify the following ARN to stop using this key to encrypt the results of future [StartQuery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_StartQuery.html) operations in this account. Replace REGION and ACCOUNT_ID with your Region and account ID.<br>`arn:aws:logs:REGION:ACCOUNT_ID:query-result:*`<br>In your `DisssociateKmsKey` operation, you must specify either the `resourceIdentifier` parameter or the `logGroup` parameter, but you can't specify both. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DisassociateSourceFromS3TableIntegration`

- Disassociates a data source from an S3 Table Integration, removing query access and deleting all associated data from the integration.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.DisassociateSourceFromS3TableIntegration`
- CLI: `aws logs disassociate-source-from-s3-table-integration`
- boto3: `disassociate_source_from_s3_table_integration` (client `logs`)
- IAM actions: `logs:DisassociateSourceFromS3TableIntegration`

Request (`DisassociateSourceFromS3TableIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..2048 | The unique identifier of the association to remove between the data source and S3 Table Integration. |

Response (`DisassociateSourceFromS3TableIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `identifier` | string | length 1..2048 | The unique identifier of the association that was removed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `FilterLogEvents`

- Lists log events from the specified log group. You can list all the log events or filter the results using one or more of the following:<br>- A filter pattern<br>- A time range<br>- The log stream name, or a log stream name prefix that matches multiple log streams<br>You must have the `logs:FilterLogEvents` permission to perform this operation.<br>You can specify the log group to search by using either `logGroupIdentifier` or `logGroupName`. You must include one of these two parameters, but you can't include both.<br>`FilterLogEvents` is a paginated operation. Each page returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB.<br>Partially full or empty pages don't necessarily mean that pagination is finished. If the results include a `nextToken`, there might be more log events available. You can return these additional log events by providing the nextToken in a subsequent `FilterLogEvents` operation. If the results don't include a `nextToken`, then pagination is finished.<br>Specifying the `limit` parameter only guarantees that a single page doesn't return more log events than the specified limit, but it might return fewer events than the limit. This is the expected API behavior.<br>The returned log events are sorted by event timestamp, the timestamp when the event was ingested by CloudWatch Logs, and the ID of the `PutLogEvents` request. By default, the events are returned in ascending timestamp order (oldest first). To return events in descending timestamp order (newest first), set the `startFromHead` parameter to `false`.<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).<br>Note:<br>If you are using [log transformation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html), the `FilterLogEvents` operation returns only the original versions of log events, before they were transformed. To view the transformed versions, you must use a [CloudWatch Logs query.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html)
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.FilterLogEvents`
- CLI: `aws logs filter-log-events`
- boto3: `filter_log_events` (client `logs`)
- IAM actions: `logs:FilterLogEvents`, `logs:Unmask`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`

Request (`FilterLogEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group to search.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | Specify either the name or ARN of the log group to view log events from. If the log group is in a source account and you are using a monitoring account, you must use the log group ARN.<br>Note:<br>You must include either `logGroupIdentifier` or `logGroupName`, but not both. |
| `logStreamNames` | list<string> | no | length 1..100 | Filters the results to only logs from the log streams in this list.<br>If you specify a value for both `logStreamNames` and `logStreamNamePrefix`, the action returns an `InvalidParameterException` error. |
| `logStreamNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | Filters the results to include only events from log streams that have names starting with this prefix.<br>If you specify a value for both `logStreamNamePrefix` and `logStreamNames`, the action returns an `InvalidParameterException` error. |
| `startTime` | long | no | range 0.. | The start of the time range, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp before this time are not returned.<br>Note:<br>Set `startTime` explicitly to reduce the chances of empty pages in the response. |
| `endTime` | long | no | range 0.. | The end of the time range, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp later than this time are not returned. |
| `filterPattern` | string | no | length 0..1024 | The filter pattern to use. For more information, see [Filter and Pattern Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html).<br>If not provided, all the events are matched. |
| `nextToken` | string | no | length 1.. | The token for the next set of events to return. (You received this token from a previous call.) |
| `limit` | integer | no | range 1..10000 | The maximum number of events to return. The default is 10,000 events. |
| `startFromHead` | boolean | no |  | If the value is true, the earliest log events are returned first. If the value is false, the latest log events are returned first. The default value is true.<br>The `startFromHead` parameter sets the sort direction on the first request. On subsequent requests, the `nextToken` determines the sort direction. To continue paginating in the same direction, provide the returned `nextToken`. If you provide both `nextToken` and `startFromHead`, the direction of the `nextToken` is used.<br>Note:<br>Setting `startFromHead` to `false` is supported only when `startTime` is on or after `Jan 1, 2024 00:00:00 UTC`. A request with `startFromHead` set to `false` and a `startTime` before this date returns an `InvalidParameterException`. |
| `interleaved` | boolean | no | deprecated: Starting on June 17, 2019, this parameter will be ignored and the value will be assumed to be true. The response from this operation will always interleave events from multiple log streams within a log group. | If the value is true, the operation attempts to provide responses that contain events from multiple log streams within the log group, interleaved in a single response. If the value is false, all the matched log events in the first log stream are searched first, then those in the next log stream, and so on.<br>Important As of June 17, 2019, this parameter is ignored and the value is assumed to be true. The response from this operation always interleaves events from multiple log streams within a log group. |
| `unmask` | boolean | no | model default `false` | Specify `true` to display the log event fields with all sensitive data unmasked and visible. The default is `false`.<br>To use this operation with this parameter, you must be signed into an account with the `logs:Unmask` permission. |

Response (`FilterLogEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[FilteredLogEvent](shapes-1.md#filteredlogevent)> |  | The matched events. |
| `searchedLogStreams` | list<[SearchedLogStream](shapes-2.md#searchedlogstream)> |  | Important As of May 15, 2020, this parameter is no longer supported. This parameter returns an empty list.<br>Indicates which log streams have been searched and whether each has been searched completely. |
| `nextToken` | string | length 1.. | The token for the next set of items in the sorting direction specified by the `startFromHead` parameter in the first request. The token expires after 24 hours.<br>If the results don't include a `nextToken`, then pagination is finished. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetDataProtectionPolicy`

- Returns information about a log group data protection policy.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetDataProtectionPolicy`
- CLI: `aws logs get-data-protection-policy`
- boto3: `get_data_protection_policy` (client `logs`)
- IAM actions: `logs:GetDataProtectionPolicy`

Request (`GetDataProtectionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | yes | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group that contains the data protection policy that you want to see. |

Response (`GetDataProtectionPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logGroupIdentifier` | string | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The log group name or ARN that you specified in your request. |
| `policyDocument` | string |  | The data protection policy document for this log group. |
| `lastUpdatedTime` | long | range 0.. | The date and time that this policy was most recently updated. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetDelivery`

- Returns complete information about one logical delivery. A delivery is a connection between a [delivery source](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html) and a [delivery destination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestination.html).<br>A delivery source represents an Amazon Web Services resource that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, or Firehose. Only some Amazon Web Services services support being configured as a delivery source. These services are listed in [Enable logging from Amazon Web Services services.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html)<br>You need to specify the delivery `id` in this operation. You can find the IDs of the deliveries in your account with the [DescribeDeliveries](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeDeliveries.html) operation.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetDelivery`
- CLI: `aws logs get-delivery`
- boto3: `get_delivery` (client `logs`)
- IAM actions: `logs:GetDelivery`

Request (`GetDeliveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[0-9A-Za-z]+$` | The ID of the delivery that you want to retrieve. |

Response (`GetDeliveryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `delivery` | [Delivery](shapes-2.md#delivery) |  | A structure that contains information about the delivery. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDeliveryDestination`

- Retrieves complete information about one delivery destination.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetDeliveryDestination`
- CLI: `aws logs get-delivery-destination`
- boto3: `get_delivery_destination` (client `logs`)
- IAM actions: `logs:GetDeliveryDestination`

Request (`GetDeliveryDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery destination that you want to retrieve. |

Response (`GetDeliveryDestinationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deliveryDestination` | [DeliveryDestination](shapes-1.md#deliverydestination) |  | A structure containing information about the delivery destination. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDeliveryDestinationPolicy`

- Retrieves the delivery destination policy assigned to the delivery destination that you specify. For more information about delivery destinations and their policies, see [PutDeliveryDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestinationPolicy.html).
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetDeliveryDestinationPolicy`
- CLI: `aws logs get-delivery-destination-policy`
- boto3: `get_delivery_destination_policy` (client `logs`)
- IAM actions: `logs:GetDeliveryDestinationPolicy`

Request (`GetDeliveryDestinationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryDestinationName` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery destination that you want to retrieve the policy of. |

Response (`GetDeliveryDestinationPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policy` | [Policy](shapes-1.md#policy) |  | The IAM policy for this delivery destination. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDeliverySource`

- Retrieves complete information about one delivery source.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetDeliverySource`
- CLI: `aws logs get-delivery-source`
- boto3: `get_delivery_source` (client `logs`)
- IAM actions: `logs:GetDeliverySource`

Request (`GetDeliverySourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..60; pattern `^[\w-]*$` | The name of the delivery source that you want to retrieve. |

Response (`GetDeliverySourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deliverySource` | [DeliverySource](shapes-1.md#deliverysource) |  | A structure containing information about the delivery source. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIntegration`

- Returns information about one integration between CloudWatch Logs and OpenSearch Service.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetIntegration`
- CLI: `aws logs get-integration`
- boto3: `get_integration` (client `logs`)
- IAM actions: `logs:GetIntegration`

Request (`GetIntegrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationName` | string | yes | length 1..50; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the integration that you want to find information about. To find the name of your integration, use [ListIntegrations](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListIntegrations.html) |

Response (`GetIntegrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `integrationName` | string | length 1..50; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the integration. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) |  | The type of integration. Integrations with OpenSearch Service have the type `OPENSEARCH`. |
| `integrationStatus` | [IntegrationStatus](shapes-1.md#integrationstatus) |  | The current status of this integration. |
| `integrationDetails` | [IntegrationDetails](shapes-1.md#integrationdetails) |  | A structure that contains information about the integration configuration. For an integration with OpenSearch Service, this includes information about OpenSearch Service resources such as the collection, the workspace, and policies. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `GetLogAnomalyDetector`

- Retrieves information about the log anomaly detector that you specify. The KMS key ARN detected is valid.
- HTTP: `POST /` with `X-Amz-Target: Logs_20140328.GetLogAnomalyDetector`
- CLI: `aws logs get-log-anomaly-detector`
- boto3: `get_log_anomaly_detector` (client `logs`)
- IAM actions: `logs:GetLogAnomalyDetector`

Request (`GetLogAnomalyDetectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectorArn` | string | yes | length 1..; pattern `^[\w#+=/:,.@-]*$` | The ARN of the anomaly detector to retrieve information about. You can find the ARNs of log anomaly detectors in your account by using the [ListLogAnomalyDetectors](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListLogAnomalyDetectors.html) operation. |

Response (`GetLogAnomalyDetectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `detectorName` | string | length 1.. | The name of the log anomaly detector |
| `logGroupArnList` | list<string> |  | An array of structures, where each structure contains the ARN of a log group associated with this anomaly detector. |
| `evaluationFrequency` | [EvaluationFrequency](shapes-1.md#evaluationfrequency) |  | Specifies how often the anomaly detector runs and look for anomalies. Set this value according to the frequency that the log group receives new logs. For example, if the log group receives new log events every 10 minutes, then setting `evaluationFrequency` to `FIFTEEN_MIN` might be appropriate. |
| `filterPattern` | string | length 0..1024 |  |
| `anomalyDetectorStatus` | [AnomalyDetectorStatus](shapes-1.md#anomalydetectorstatus) |  | Specifies whether the anomaly detector is currently active. To change its status, use the `enabled` parameter in the [UpdateLogAnomalyDetector](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UpdateLogAnomalyDetector.html) operation. |
| `kmsKeyId` | string | length 0..256 | The ARN of the KMS key assigned to this anomaly detector, if any. |
| `creationTimeStamp` | long | range 0..; model default `0` | The date and time when this anomaly detector was created. |
| `lastModifiedTimeStamp` | long | range 0..; model default `0` | The date and time when this anomaly detector was most recently modified. |
| `anomalyVisibilityTime` | long | range 7..90 | The number of days used as the life cycle of anomalies. After this time, anomalies are automatically baselined and the anomaly detector model will treat new occurrences of similar event as normal. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationAbortedException`](shapes-1.md#operationabortedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `FilterLogEvents`: `interleaved` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Starting on June 17, 2019, this parameter will be ignored and the value will be assumed to be true. The response from this operation will always interleave events from multiple log streams within a log group.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/logs/2014-03-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/logs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
