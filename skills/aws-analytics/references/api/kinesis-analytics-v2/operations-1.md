---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json
---

# Amazon Kinesis Analytics operations (kinesis-analytics-v2)

## Signature / Usage

Operations of `kinesis-analytics-v2` (sdkId `Kinesis Analytics V2`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddApplicationCloudWatchLoggingOption`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: KinesisAnalytics_20180523.AddApplicationCloudWatchLoggingOption
```

## Options / Props

### `AddApplicationCloudWatchLoggingOption`

- Adds an Amazon CloudWatch log stream to monitor application configuration errors.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.AddApplicationCloudWatchLoggingOption`
- CLI: `aws kinesisanalyticsv2 add-application-cloud-watch-logging-option`
- boto3: `add_application_cloud_watch_logging_option` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:AddApplicationCloudWatchLoggingOption`, `iam:PassRole`

Request (`AddApplicationCloudWatchLoggingOptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The Kinesis Data Analytics application name. |
| `CurrentApplicationVersionId` | long | no | range 1..999999999 | The version ID of the SQL-based Kinesis Data Analytics application. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`.You can retrieve the application version ID using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |
| `CloudWatchLoggingOption` | [CloudWatchLoggingOption](shapes-1.md#cloudwatchloggingoption) | yes |  | Provides the Amazon CloudWatch log stream Amazon Resource Name (ARN). |
| `ConditionalToken` | string | no | length 1..512; pattern `^[a-zA-Z0-9-_+/=]+$` | A value you use to implement strong concurrency for application updates. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`. You get the application's current `ConditionalToken` using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |

Response (`AddApplicationCloudWatchLoggingOptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The application's ARN. |
| `ApplicationVersionId` | long | range 1..999999999 | The new version ID of the SQL-based Kinesis Data Analytics application. Kinesis Data Analytics updates the `ApplicationVersionId` each time you change the CloudWatch logging options. |
| `CloudWatchLoggingOptionDescriptions` | list<[CloudWatchLoggingOptionDescription](shapes-1.md#cloudwatchloggingoptiondescription)> |  | The descriptions of the current CloudWatch logging options for the SQL-based Kinesis Data Analytics application. |
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AddApplicationInput`

- Adds a streaming source to your SQL-based Kinesis Data Analytics application.<br>You can add a streaming source when you create an application, or you can use this operation to add a streaming source after you create an application. For more information, see CreateApplication.<br>Any configuration update, including adding a streaming source using this operation, results in a new version of the application. You can use the DescribeApplication operation to find the current application version.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.AddApplicationInput`
- CLI: `aws kinesisanalyticsv2 add-application-input`
- boto3: `add_application_input` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:AddApplicationInput`, `iam:PassRole`

Request (`AddApplicationInputRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of your existing application to which you want to add the streaming source. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The current version of your application. You must provide the `ApplicationVersionID` or the `ConditionalToken`.You can use the DescribeApplication operation to find the current application version. |
| `Input` | [Input](shapes-2.md#input) | yes |  | The Input to add. |

Response (`AddApplicationInputResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the application. |
| `ApplicationVersionId` | long | range 1..999999999 | Provides the current application version. |
| `InputDescriptions` | list<[InputDescription](shapes-2.md#inputdescription)> |  | Describes the application input configuration. |

Errors: [`CodeValidationException`](shapes-1.md#codevalidationexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AddApplicationInputProcessingConfiguration`

- Adds an InputProcessingConfiguration to a SQL-based Kinesis Data Analytics application. An input processor pre-processes records on the input stream before the application's SQL code executes. Currently, the only input processor available is [Amazon Lambda](https://docs.aws.amazon.com/lambda/).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.AddApplicationInputProcessingConfiguration`
- CLI: `aws kinesisanalyticsv2 add-application-input-processing-configuration`
- boto3: `add_application_input_processing_configuration` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:AddApplicationInputProcessingConfiguration`

Request (`AddApplicationInputProcessingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application to which you want to add the input processing configuration. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The version of the application to which you want to add the input processing configuration. You can use the DescribeApplication operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `InputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the input configuration to add the input processing configuration to. You can get a list of the input IDs for an application using the DescribeApplication operation. |
| `InputProcessingConfiguration` | [InputProcessingConfiguration](shapes-1.md#inputprocessingconfiguration) | yes |  | The InputProcessingConfiguration to add to the application. |

Response (`AddApplicationInputProcessingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the application. |
| `ApplicationVersionId` | long | range 1..999999999 | Provides the current application version. |
| `InputId` | string | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The input ID that is associated with the application input. This is the ID that Kinesis Data Analytics assigns to each input configuration that you add to your application. |
| `InputProcessingConfigurationDescription` | [InputProcessingConfigurationDescription](shapes-1.md#inputprocessingconfigurationdescription) |  | The description of the preprocessor that executes on records in this input before the application's code is run. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AddApplicationOutput`

- Adds an external destination to your SQL-based Kinesis Data Analytics application.<br>If you want Kinesis Data Analytics to deliver data from an in-application stream within your application to an external destination (such as an Kinesis data stream, a Kinesis Data Firehose delivery stream, or an Amazon Lambda function), you add the relevant configuration to your application using this operation. You can configure one or more outputs for your application. Each output configuration maps an in-application stream and an external destination.<br>You can use one of the output configurations to deliver data from your in-application error stream to an external destination so that you can analyze the errors.<br>Any configuration update, including adding a streaming source using this operation, results in a new version of the application. You can use the DescribeApplication operation to find the current application version.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.AddApplicationOutput`
- CLI: `aws kinesisanalyticsv2 add-application-output`
- boto3: `add_application_output` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:AddApplicationOutput`, `iam:PassRole`

Request (`AddApplicationOutputRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application to which you want to add the output configuration. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The version of the application to which you want to add the output configuration. You can use the DescribeApplication operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `Output` | [Output](shapes-1.md#output) | yes |  | An array of objects, each describing one output configuration. In the output configuration, you specify the name of an in-application stream, a destination (that is, a Kinesis data stream, a Kinesis Data Firehose delivery stream, or an Amazon Lambda function), and record the formation to use when writing to the destination. |

Response (`AddApplicationOutputResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The application Amazon Resource Name (ARN). |
| `ApplicationVersionId` | long | range 1..999999999 | The updated application version ID. Kinesis Data Analytics increments this ID when the application is updated. |
| `OutputDescriptions` | list<[OutputDescription](shapes-1.md#outputdescription)> |  | Describes the application output configuration. For more information, see [Configuring Application Output](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-output.html). |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AddApplicationReferenceDataSource`

- Adds a reference data source to an existing SQL-based Kinesis Data Analytics application.<br>Kinesis Data Analytics reads reference data (that is, an Amazon S3 object) and creates an in-application table within your application. In the request, you provide the source (S3 bucket name and object key name), name of the in-application table to create, and the necessary mapping information that describes how data in an Amazon S3 object maps to columns in the resulting in-application table.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.AddApplicationReferenceDataSource`
- CLI: `aws kinesisanalyticsv2 add-application-reference-data-source`
- boto3: `add_application_reference_data_source` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:AddApplicationReferenceDataSource`

Request (`AddApplicationReferenceDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The version of the application for which you are adding the reference data source. You can use the DescribeApplication operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `ReferenceDataSource` | [ReferenceDataSource](shapes-2.md#referencedatasource) | yes |  | The reference data source can be an object in your Amazon S3 bucket. Kinesis Data Analytics reads the object and copies the data into the in-application table that is created. You provide an S3 bucket, object key name, and the resulting in-application table that is created. |

Response (`AddApplicationReferenceDataSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The application Amazon Resource Name (ARN). |
| `ApplicationVersionId` | long | range 1..999999999 | The updated application version ID. Kinesis Data Analytics increments this ID when the application is updated. |
| `ReferenceDataSourceDescriptions` | list<[ReferenceDataSourceDescription](shapes-2.md#referencedatasourcedescription)> |  | Describes reference data sources configured for the application. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AddApplicationVpcConfiguration`

- Adds a Virtual Private Cloud (VPC) configuration to the application. Applications can use VPCs to store and access resources securely.<br>Note the following about VPC configurations for Managed Service for Apache Flink applications:<br>- VPC configurations are not supported for SQL applications.<br>- When a VPC is added to a Managed Service for Apache Flink application, the application can no longer be accessed from the Internet directly. To enable Internet access to the application, add an Internet gateway to your VPC.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.AddApplicationVpcConfiguration`
- CLI: `aws kinesisanalyticsv2 add-application-vpc-configuration`
- boto3: `add_application_vpc_configuration` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:AddApplicationVpcConfiguration`

Request (`AddApplicationVpcConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application. |
| `CurrentApplicationVersionId` | long | no | range 1..999999999 | The version of the application to which you want to add the VPC configuration. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`. You can use the DescribeApplication operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |
| `VpcConfiguration` | [VpcConfiguration](shapes-2.md#vpcconfiguration) | yes |  | Description of the VPC to add to the application. |
| `ConditionalToken` | string | no | length 1..512; pattern `^[a-zA-Z0-9-_+/=]+$` | A value you use to implement strong concurrency for application updates. You must provide the `ApplicationVersionID` or the `ConditionalToken`. You get the application's current `ConditionalToken` using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |

Response (`AddApplicationVpcConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The ARN of the application. |
| `ApplicationVersionId` | long | range 1..999999999 | Provides the current application version. Managed Service for Apache Flink updates the ApplicationVersionId each time you update the application. |
| `VpcConfigurationDescription` | [VpcConfigurationDescription](shapes-2.md#vpcconfigurationdescription) |  | The parameters of the new VPC configuration. |
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateApplication`

- Creates a Managed Service for Apache Flink application. For information about creating a Managed Service for Apache Flink application, see [Creating an Application](https://docs.aws.amazon.com/kinesisanalytics/latest/java/getting-started.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.CreateApplication`
- CLI: `aws kinesisanalyticsv2 create-application`
- boto3: `create_application` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:CreateApplication`, `kinesisanalytics:TagResource`, `iam:PassRole`

Request (`CreateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of your application (for example, `sample-app`). |
| `ApplicationDescription` | string | no | length 0..1024 | A summary description of the application. |
| `RuntimeEnvironment` | [RuntimeEnvironment](shapes-1.md#runtimeenvironment) | yes |  | The runtime environment for the application. |
| `ServiceExecutionRole` | string | yes | length 1..2048; pattern `^arn:` | The IAM role used by the application to access Kinesis data streams, Kinesis Data Firehose delivery streams, Amazon S3 objects, and other external resources. |
| `ApplicationConfiguration` | [ApplicationConfiguration](shapes-2.md#applicationconfiguration) | no |  | Use this parameter to configure the application. |
| `CloudWatchLoggingOptions` | list<[CloudWatchLoggingOption](shapes-1.md#cloudwatchloggingoption)> | no |  | Use this parameter to configure an Amazon CloudWatch log stream to monitor application configuration errors. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | A list of one or more tags to assign to the application. A tag is a key-value pair that identifies an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html). |
| `ApplicationMode` | [ApplicationMode](shapes-1.md#applicationmode) | no |  | Use the `STREAMING` mode to create a Managed Service for Apache Flink application. To create a Managed Service for Apache Flink Studio notebook, use the `INTERACTIVE` mode. |

Response (`CreateApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationDetail` | [ApplicationDetail](shapes-2.md#applicationdetail) |  | In response to your `CreateApplication` request, Managed Service for Apache Flink returns a response with details of the application it created. |

Errors: [`CodeValidationException`](shapes-1.md#codevalidationexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `CreateApplicationPresignedUrl`

- Creates and returns a URL that you can use to connect to an application's extension.<br>The IAM role or user used to call this API defines the permissions to access the extension. After the presigned URL is created, no additional permission is required to access this URL. IAM authorization policies for this API are also enforced for every HTTP request that attempts to connect to the extension.<br>You control the amount of time that the URL will be valid using the `SessionExpirationDurationInSeconds` parameter. If you do not provide this parameter, the returned URL is valid for twelve hours.<br>Note:<br>The URL that you get from a call to CreateApplicationPresignedUrl must be used within 3 minutes to be valid. If you first try to use the URL after the 3-minute limit expires, the service returns an HTTP 403 Forbidden error.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.CreateApplicationPresignedUrl`
- CLI: `aws kinesisanalyticsv2 create-application-presigned-url`
- boto3: `create_application_presigned_url` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:CreateApplicationPresignedUrl`

Request (`CreateApplicationPresignedUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application. |
| `UrlType` | [UrlType](shapes-2.md#urltype) | yes |  | The type of the extension for which to create and return a URL. Currently, the only valid extension URL type is `FLINK_DASHBOARD_URL`. |
| `SessionExpirationDurationInSeconds` | long | no | range 1800..43200 | The duration in seconds for which the returned URL will be valid. |

Response (`CreateApplicationPresignedUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizedUrl` | string | length 1..2048 | The URL of the extension. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateApplicationSnapshot`

- Creates a snapshot of the application's state data.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.CreateApplicationSnapshot`
- CLI: `aws kinesisanalyticsv2 create-application-snapshot`
- boto3: `create_application_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:CreateApplicationSnapshot`

Request (`CreateApplicationSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application |
| `SnapshotName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | An identifier for the application snapshot. |

Response (`CreateApplicationSnapshotResponse`):

(no members)

Errors: [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `CreateSnapshot`

- Creates an enhanced snapshot of the state data of a running Managed Service for Apache Flink application. The application must be in the `RUNNING` status, use Apache Flink version 1.20 or later, and use the `ENHANCED_SNAPSHOTS` snapshot mode.<br>This operation is asynchronous. The response returns the snapshot ARN with the `CREATING` status. To check the status of the snapshot, use `DescribeSnapshot`. To track the progress of the operation, use `DescribeSnapshotOperation`.<br>An application can have only one `CreateSnapshot` operation in progress at a time. For information about limits, see [Managed Service for Apache Flink Quotas](https://docs.aws.amazon.com/managed-flink/latest/java/limits.html). For more information about snapshots, see [Enhanced Snapshots](https://docs.aws.amazon.com/managed-flink/latest/java/how-snapshots.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.CreateSnapshot`
- CLI: `aws kinesisanalyticsv2 create-snapshot`
- boto3: `create_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:CreateSnapshot`, `kinesisanalytics:TagResource`

Request (`CreateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` |  |
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot. The name must be unique among the snapshots in your account and Region. You can't reuse the name of an existing snapshot, including a snapshot in the `FAILED` status, until you delete that snapshot. Names that begin with `SYSTEMSNAPSHOT` are reserved. |
| `SnapshotDescription` | string | no | length 0..1024; pattern `^[^\u0000-\u001F\u007F]*$` | A summary description of the snapshot. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | A list of one or more tags to assign to the snapshot. A tag is a key-value pair that identifies a snapshot. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html). |

Response (`CreateSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotArn` | string | length 1..2048 | The ARN of the enhanced snapshot. |
| `SnapshotStatus` | [SnapshotStatus](shapes-2.md#snapshotstatus) |  | The status of the snapshot. When Managed Service for Apache Flink accepts the request, the status is `CREATING`. |
| `SnapshotOperationId` | string | length 1..64 | The ID of the snapshot operation. You can use this value with `DescribeSnapshotOperation` to track the progress of the operation. |
| `SnapshotOperationStatus` | [SnapshotOperationStatus](shapes-1.md#snapshotoperationstatus) |  | The status of the snapshot operation. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DeleteApplication`

- Deletes the specified application. Managed Service for Apache Flink halts application execution and deletes the application.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteApplication`
- CLI: `aws kinesisanalyticsv2 delete-application`
- boto3: `delete_application` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application to delete. |
| `CreateTimestamp` | timestamp | yes |  | Use the `DescribeApplication` operation to get this value. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteApplicationCloudWatchLoggingOption`

- Deletes an Amazon CloudWatch log stream from an SQL-based Kinesis Data Analytics application.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteApplicationCloudWatchLoggingOption`
- CLI: `aws kinesisanalyticsv2 delete-application-cloud-watch-logging-option`
- boto3: `delete_application_cloud_watch_logging_option` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteApplicationCloudWatchLoggingOption`

Request (`DeleteApplicationCloudWatchLoggingOptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The application name. |
| `CurrentApplicationVersionId` | long | no | range 1..999999999 | The version ID of the application. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`. You can retrieve the application version ID using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |
| `CloudWatchLoggingOptionId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The `CloudWatchLoggingOptionId` of the Amazon CloudWatch logging option to delete. You can get the `CloudWatchLoggingOptionId` by using the DescribeApplication operation. |
| `ConditionalToken` | string | no | length 1..512; pattern `^[a-zA-Z0-9-_+/=]+$` | A value you use to implement strong concurrency for application updates. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`. You get the application's current `ConditionalToken` using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |

Response (`DeleteApplicationCloudWatchLoggingOptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The application's Amazon Resource Name (ARN). |
| `ApplicationVersionId` | long | range 1..999999999 | The version ID of the application. Kinesis Data Analytics updates the `ApplicationVersionId` each time you change the CloudWatch logging options. |
| `CloudWatchLoggingOptionDescriptions` | list<[CloudWatchLoggingOptionDescription](shapes-1.md#cloudwatchloggingoptiondescription)> |  | The descriptions of the remaining CloudWatch logging options for the application. |
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteApplicationInputProcessingConfiguration`

- Deletes an InputProcessingConfiguration from an input.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteApplicationInputProcessingConfiguration`
- CLI: `aws kinesisanalyticsv2 delete-application-input-processing-configuration`
- boto3: `delete_application_input_processing_configuration` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteApplicationInputProcessingConfiguration`

Request (`DeleteApplicationInputProcessingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The application version. You can use the DescribeApplication operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `InputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the input configuration from which to delete the input processing configuration. You can get a list of the input IDs for an application by using the DescribeApplication operation. |

Response (`DeleteApplicationInputProcessingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the application. |
| `ApplicationVersionId` | long | range 1..999999999 | The current application version ID. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteApplicationOutput`

- Deletes the output destination configuration from your SQL-based Kinesis Data Analytics application's configuration. Kinesis Data Analytics will no longer write data from the corresponding in-application stream to the external output destination.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteApplicationOutput`
- CLI: `aws kinesisanalyticsv2 delete-application-output`
- boto3: `delete_application_output` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteApplicationOutput`

Request (`DeleteApplicationOutputRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The application name. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The application version. You can use the DescribeApplication operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `OutputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the configuration to delete. Each output configuration that is added to the application (either when the application is created or later) using the AddApplicationOutput operation has a unique ID. You need to provide the ID to uniquely identify the output configuration that you want to delete from the application configuration. You can use the DescribeApplication operation to get the specific `OutputId`. |

Response (`DeleteApplicationOutputResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The application Amazon Resource Name (ARN). |
| `ApplicationVersionId` | long | range 1..999999999 | The current application version ID. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteApplicationReferenceDataSource`

- Deletes a reference data source configuration from the specified SQL-based Kinesis Data Analytics application's configuration.<br>If the application is running, Kinesis Data Analytics immediately removes the in-application table that you created using the AddApplicationReferenceDataSource operation.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteApplicationReferenceDataSource`
- CLI: `aws kinesisanalyticsv2 delete-application-reference-data-source`
- boto3: `delete_application_reference_data_source` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteApplicationReferenceDataSource`

Request (`DeleteApplicationReferenceDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The current application version. You can use the DescribeApplication operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `ReferenceId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the reference data source. When you add a reference data source to your application using the AddApplicationReferenceDataSource, Kinesis Data Analytics assigns an ID. You can use the DescribeApplication operation to get the reference ID. |

Response (`DeleteApplicationReferenceDataSourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The application Amazon Resource Name (ARN). |
| `ApplicationVersionId` | long | range 1..999999999 | The updated version ID of the application. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteApplicationSnapshot`

- Deletes a snapshot of application state.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteApplicationSnapshot`
- CLI: `aws kinesisanalyticsv2 delete-application-snapshot`
- boto3: `delete_application_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteApplicationSnapshot`

Request (`DeleteApplicationSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application. |
| `SnapshotName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | The identifier for the snapshot delete. |
| `SnapshotCreationTimestamp` | timestamp | yes |  | The creation timestamp of the application snapshot to delete. You can retrieve this value using DescribeApplicationSnapshot or ListApplicationSnapshots. |

Response (`DeleteApplicationSnapshotResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DeleteApplicationVpcConfiguration`

- Removes a VPC configuration from a Managed Service for Apache Flink application.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteApplicationVpcConfiguration`
- CLI: `aws kinesisanalyticsv2 delete-application-vpc-configuration`
- boto3: `delete_application_vpc_configuration` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteApplicationVpcConfiguration`

Request (`DeleteApplicationVpcConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application. |
| `CurrentApplicationVersionId` | long | no | range 1..999999999 | The current application version ID. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`. You can retrieve the application version ID using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |
| `VpcConfigurationId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the VPC configuration to delete. |
| `ConditionalToken` | string | no | length 1..512; pattern `^[a-zA-Z0-9-_+/=]+$` | A value you use to implement strong concurrency for application updates. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`. You get the application's current `ConditionalToken` using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |

Response (`DeleteApplicationVpcConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The ARN of the Managed Service for Apache Flink application. |
| `ApplicationVersionId` | long | range 1..999999999 | The updated version ID of the application. |
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSnapshot`

- Deletes an enhanced snapshot. Snapshots are not scoped to an application, so you can delete a snapshot independently of the application that it was created from.<br>This operation is asynchronous. The response returns the snapshot ARN with the `DELETING` status. To track the progress of the operation, use `DescribeSnapshotOperation`.<br>You can delete a snapshot in the `READY` or `FAILED` status. If a snapshot operation, such as an export, uses the snapshot, Managed Service for Apache Flink waits for that operation to finish before it deletes the snapshot. For a snapshot in any other status, `ResourceInUseException` is returned.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DeleteSnapshot`
- CLI: `aws kinesisanalyticsv2 delete-snapshot`
- boto3: `delete_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DeleteSnapshot`

Request (`DeleteSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot to delete. |
| `SnapshotCreationTimestamp` | timestamp | yes |  | The creation timestamp of the enhanced snapshot to delete. Use the `DescribeSnapshot` operation to get this value. |

Response (`DeleteSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotArn` | string | length 1..2048 | The ARN of the enhanced snapshot. |
| `SnapshotStatus` | [SnapshotStatus](shapes-2.md#snapshotstatus) |  | The status of the snapshot. When Managed Service for Apache Flink accepts the request, the status is `DELETING`. If a snapshot operation, such as an export, uses the snapshot, the status stays `DELETING` until that operation finishes and Managed Service for Apache Flink deletes the snapshot. |
| `SnapshotOperationId` | string | length 1..64 | The ID of the snapshot operation. You can use this value with `DescribeSnapshotOperation` to track the progress of the operation. |
| `SnapshotOperationStatus` | [SnapshotOperationStatus](shapes-1.md#snapshotoperationstatus) |  | The status of the snapshot operation. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DescribeApplication`

- Returns information about a specific Managed Service for Apache Flink application.<br>If you want to retrieve a list of all applications in your account, use the ListApplications operation.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DescribeApplication`
- CLI: `aws kinesisanalyticsv2 describe-application`
- boto3: `describe_application` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DescribeApplication`

Request (`DescribeApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application. |
| `IncludeAdditionalDetails` | boolean | no |  | Displays verbose information about a Managed Service for Apache Flink application, including the application's job plan. |

Response (`DescribeApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationDetail` | [ApplicationDetail](shapes-2.md#applicationdetail) |  | Provides a description of the application, such as the application's Amazon Resource Name (ARN), status, and latest version. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeApplicationOperation`

- Provides a detailed description of a specified application operation. To see a list of all the operations of an application, invoke the ListApplicationOperations operation.<br>Note:<br>This operation is supported only for Managed Service for Apache Flink.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DescribeApplicationOperation`
- CLI: `aws kinesisanalyticsv2 describe-application-operation`
- boto3: `describe_application_operation` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DescribeApplicationOperation`

Request (`DescribeApplicationOperationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` |  |
| `OperationId` | string | yes | length 1..64 |  |

Response (`DescribeApplicationOperationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationOperationInfoDetails` | [ApplicationOperationInfoDetails](shapes-1.md#applicationoperationinfodetails) |  |  |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DescribeApplicationSnapshot`

- Returns information about a snapshot of application state data.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DescribeApplicationSnapshot`
- CLI: `aws kinesisanalyticsv2 describe-application-snapshot`
- boto3: `describe_application_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DescribeApplicationSnapshot`

Request (`DescribeApplicationSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application. |
| `SnapshotName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.-]+$` | The identifier of an application snapshot. You can retrieve this value using ListApplicationSnapshots. |

Response (`DescribeApplicationSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotDetails` | [SnapshotDetails](shapes-2.md#snapshotdetails) |  | An object containing information about the application snapshot. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DescribeApplicationVersion`

- Provides a detailed description of a specified version of the application. To see a list of all the versions of an application, invoke the ListApplicationVersions operation.<br>Note:<br>This operation is supported only for Managed Service for Apache Flink.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DescribeApplicationVersion`
- CLI: `aws kinesisanalyticsv2 describe-application-version`
- boto3: `describe_application_version` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DescribeApplicationVersion`

Request (`DescribeApplicationVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application for which you want to get the version description. |
| `ApplicationVersionId` | long | yes | range 1..999999999 | The ID of the application version for which you want to get the description. |

Response (`DescribeApplicationVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationVersionDetail` | [ApplicationDetail](shapes-2.md#applicationdetail) |  |  |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DescribeSnapshot`

- Returns information about an enhanced snapshot. To see a list of the snapshots in your account, use `ListSnapshots`.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DescribeSnapshot`
- CLI: `aws kinesisanalyticsv2 describe-snapshot`
- boto3: `describe_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DescribeSnapshot`

Request (`DescribeSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot. You can retrieve this value using `ListSnapshots`. |

Response (`DescribeSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotInfoDetails` | [SnapshotInfoDetails](shapes-2.md#snapshotinfodetails) |  | An object containing information about the enhanced snapshot. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DescribeSnapshotOperation`

- Provides a detailed description of a specified operation that was performed on an enhanced snapshot. To see a list of the operations of a snapshot, use `ListSnapshotOperations`.<br>Snapshot operations are available for 90 days after they are created.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DescribeSnapshotOperation`
- CLI: `aws kinesisanalyticsv2 describe-snapshot-operation`
- boto3: `describe_snapshot_operation` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DescribeSnapshotOperation`

Request (`DescribeSnapshotOperationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot. |
| `SnapshotOperationId` | string | yes | length 1..64 | The ID of the snapshot operation. You can retrieve this value using `ListSnapshotOperations`. |

Response (`DescribeSnapshotOperationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotOperationInfoDetails` | [SnapshotOperationInfoDetails](shapes-2.md#snapshotoperationinfodetails) |  | An object containing information about the snapshot operation. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DiscoverInputSchema`

- Infers a schema for a SQL-based Kinesis Data Analytics application by evaluating sample records on the specified streaming source (Kinesis data stream or Kinesis Data Firehose delivery stream) or Amazon S3 object. In the response, the operation returns the inferred schema and also the sample records that the operation used to infer the schema.<br>You can use the inferred schema when configuring a streaming source for your application. When you create an application using the Kinesis Data Analytics console, the console uses this operation to infer a schema and show it in the console user interface.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.DiscoverInputSchema`
- CLI: `aws kinesisanalyticsv2 discover-input-schema`
- boto3: `discover_input_schema` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:DiscoverInputSchema`, `iam:PassRole`

Request (`DiscoverInputSchemaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the streaming source. |
| `ServiceExecutionRole` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the role that is used to access the streaming source. |
| `InputStartingPositionConfiguration` | [InputStartingPositionConfiguration](shapes-1.md#inputstartingpositionconfiguration) | no |  | The point at which you want Kinesis Data Analytics to start reading records from the specified streaming source for discovery purposes. |
| `S3Configuration` | [S3Configuration](shapes-1.md#s3configuration) | no |  | Specify this parameter to discover a schema from data in an Amazon S3 object. |
| `InputProcessingConfiguration` | [InputProcessingConfiguration](shapes-1.md#inputprocessingconfiguration) | no |  | The InputProcessingConfiguration to use to preprocess the records before discovering the schema of the records. |

Response (`DiscoverInputSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InputSchema` | [SourceSchema](shapes-2.md#sourceschema) |  | The schema inferred from the streaming source. It identifies the format of the data in the streaming source and how each data element maps to corresponding columns in the in-application stream that you can create. |
| `ParsedInputRecords` | list<list<string>> |  | An array of elements, where each element corresponds to a row in a stream record (a stream record can have more than one row). |
| `ProcessedInputRecords` | list<string> |  | The stream data that was modified by the processor specified in the `InputProcessingConfiguration` parameter. |
| `RawInputRecords` | list<string> |  | The raw stream data that was sampled to infer the schema. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceProvisionedThroughputExceededException`](shapes-1.md#resourceprovisionedthroughputexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnableToDetectSchemaException`](shapes-2.md#unabletodetectschemaexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ExportSnapshot`

- Exports the data of an enhanced snapshot to an Amazon S3 location. Managed Service for Apache Flink assumes the IAM role that you specify in `ExportDestinationConfiguration` to write the snapshot data. The snapshot must be in the `READY` status.<br>This operation is asynchronous. To track the progress of the export, use `DescribeSnapshotOperation`.<br>A snapshot can have only one export in progress at a time. If an export of the snapshot is already in progress, `LimitExceededException` is returned.<br>For more information, see [Import and export](https://docs.aws.amazon.com/managed-flink/latest/java/snapshots-import-export.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ExportSnapshot`
- CLI: `aws kinesisanalyticsv2 export-snapshot`
- boto3: `export_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ExportSnapshot`, `iam:PassRole`

Request (`ExportSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot to export. |
| `ExportDestinationConfiguration` | [ExportDestinationConfiguration](shapes-2.md#exportdestinationconfiguration) | yes |  | Describes the location, IAM role, and encryption configuration of the export destination. |

Response (`ExportSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotOperationId` | string | length 1..64 | The ID of the snapshot operation. You can use this value with `DescribeSnapshotOperation` to track the progress of the export. |
| `SnapshotOperationStatus` | [SnapshotOperationStatus](shapes-1.md#snapshotoperationstatus) |  | The status of the snapshot operation. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ImportSnapshot`

- Imports an Apache Flink savepoint from an Amazon S3 location as an enhanced snapshot. Managed Service for Apache Flink assumes the IAM role that you specify in `ImportSourceConfiguration` to read the savepoint data.<br>This operation is asynchronous. The response returns the snapshot ARN with the `CREATING` status. To track the progress of the import, use `DescribeSnapshotOperation`.<br>For more information, see [Import and export](https://docs.aws.amazon.com/managed-flink/latest/java/snapshots-import-export.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ImportSnapshot`
- CLI: `aws kinesisanalyticsv2 import-snapshot`
- boto3: `import_snapshot` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ImportSnapshot`, `kinesisanalytics:TagResource`, `iam:PassRole`

Request (`ImportSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot. The name must be unique among the snapshots in your account and Region. You can't reuse the name of an existing snapshot, including a snapshot in the `FAILED` status, until you delete that snapshot. Names that begin with `SYSTEMSNAPSHOT` are reserved. |
| `ImportSourceConfiguration` | [ImportSourceConfiguration](shapes-2.md#importsourceconfiguration) | yes |  | Describes the location, IAM role, and encryption configuration of the savepoint data to import. |
| `DestinationEncryptionConfiguration` | [SnapshotEncryptionConfiguration](shapes-1.md#snapshotencryptionconfiguration) | no |  | The encryption configuration of the imported snapshot. If you don't specify this parameter, the snapshot is encrypted using a key of type `AWS_OWNED_KEY`. If you specify a KMS key, you must specify the key ARN. |
| `SnapshotDescription` | string | no | length 0..1024; pattern `^[^\u0000-\u001F\u007F]*$` | A summary description of the snapshot. |
| `SnapshotFormat` | [SnapshotFormat](shapes-1.md#snapshotformat) | no |  | The format of the snapshot being imported. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | A list of one or more tags to assign to the snapshot. A tag is a key-value pair that identifies a snapshot. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html). |

Response (`ImportSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotArn` | string | length 1..2048 | The ARN of the enhanced snapshot. |
| `SnapshotStatus` | [SnapshotStatus](shapes-2.md#snapshotstatus) |  | The status of the snapshot. When Managed Service for Apache Flink accepts the request, the status is `CREATING`. |
| `SnapshotOperationId` | string | length 1..64 | The ID of the snapshot operation. You can use this value with `DescribeSnapshotOperation` to track the progress of the import. |
| `SnapshotOperationStatus` | [SnapshotOperationStatus](shapes-1.md#snapshotoperationstatus) |  | The status of the snapshot operation. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ListApplicationOperations`

- Lists all the operations performed for the specified application such as UpdateApplication, StartApplication etc. The response also includes a summary of the operation.<br>To get the complete description of a specific operation, invoke the DescribeApplicationOperation operation.<br>Note:<br>This operation is supported only for Managed Service for Apache Flink.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ListApplicationOperations`
- CLI: `aws kinesisanalyticsv2 list-application-operations`
- boto3: `list_application_operations` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ListApplicationOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ApplicationOperationInfoList`, pageSize `Limit`

Request (`ListApplicationOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` |  |
| `Limit` | integer | no | range 1..50 |  |
| `NextToken` | string | no | length 1..512 |  |
| `Operation` | string | no | length 1..64 |  |
| `OperationStatus` | [OperationStatus](shapes-1.md#operationstatus) | no |  |  |

Response (`ListApplicationOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationOperationInfoList` | list<[ApplicationOperationInfo](shapes-1.md#applicationoperationinfo)> |  |  |
| `NextToken` | string | length 1..512 |  |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ListApplicationSnapshots`

- Lists information about the current application snapshots.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ListApplicationSnapshots`
- CLI: `aws kinesisanalyticsv2 list-application-snapshots`
- boto3: `list_application_snapshots` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ListApplicationSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SnapshotSummaries`, pageSize `Limit`

Request (`ListApplicationSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of an existing application. |
| `Limit` | integer | no | range 1..50 | The maximum number of application snapshots to list. |
| `NextToken` | string | no | length 1..512 | Use this parameter if you receive a `NextToken` response in a previous request that indicates that there is more output available. Set it to the value of the previous call's `NextToken` response to indicate where the output should continue from. |

Response (`ListApplicationSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotSummaries` | list<[SnapshotDetails](shapes-2.md#snapshotdetails)> |  | A collection of objects containing information about the application snapshots. |
| `NextToken` | string | length 1..512 | The token for the next set of results, or `null` if there are no additional results. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ListApplicationVersions`

- Lists all the versions for the specified application, including versions that were rolled back. The response also includes a summary of the configuration associated with each version.<br>To get the complete description of a specific application version, invoke the DescribeApplicationVersion operation.<br>Note:<br>This operation is supported only for Managed Service for Apache Flink.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ListApplicationVersions`
- CLI: `aws kinesisanalyticsv2 list-application-versions`
- boto3: `list_application_versions` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ListApplicationVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ApplicationVersionSummaries`, pageSize `Limit`

Request (`ListApplicationVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application for which you want to list all versions. |
| `Limit` | integer | no | range 1..50 | The maximum number of versions to list in this invocation of the operation. |
| `NextToken` | string | no | length 1..512 | If a previous invocation of this operation returned a pagination token, pass it into this value to retrieve the next set of results. For more information about pagination, see [Using the Amazon Command Line Interface's Pagination Options](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html). |

Response (`ListApplicationVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationVersionSummaries` | list<[ApplicationVersionSummary](shapes-1.md#applicationversionsummary)> |  | A list of the application versions and the associated configuration summaries. The list includes application versions that were rolled back.<br>To get the complete description of a specific application version, invoke the DescribeApplicationVersion operation. |
| `NextToken` | string | length 1..512 | The pagination token for the next set of results, or `null` if there are no additional results. To retrieve the next set of items, pass this token into a subsequent invocation of this operation. For more information about pagination, see [Using the Amazon Command Line Interface's Pagination Options](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html). |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ListApplications`

- Returns a list of Managed Service for Apache Flink applications in your account. For each application, the response includes the application name, Amazon Resource Name (ARN), and status.<br>If you want detailed information about a specific application, use DescribeApplication.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ListApplications`
- CLI: `aws kinesisanalyticsv2 list-applications`
- boto3: `list_applications` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ListApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ApplicationSummaries`, pageSize `Limit`

Request (`ListApplicationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 1..50 | The maximum number of applications to list. |
| `NextToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | If a previous command returned a pagination token, pass it into this value to retrieve the next set of results. For more information about pagination, see [Using the Amazon Command Line Interface's Pagination Options](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html). |

Response (`ListApplicationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationSummaries` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> |  | A list of `ApplicationSummary` objects. |
| `NextToken` | string | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The pagination token for the next set of results, or `null` if there are no additional results. Pass this token into a subsequent command to retrieve the next set of items For more information about pagination, see [Using the Amazon Command Line Interface's Pagination Options](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html). |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListSnapshotOperations`

- Lists the operations that were performed on the specified enhanced snapshot, such as `CreateSnapshot`, `ImportSnapshot`, and `ExportSnapshot`. The response includes a summary of each operation.<br>You can specify only one of the `SnapshotOperation` or `SnapshotOperationStatus` filters in a request. If you specify both, `InvalidArgumentException` is returned.<br>To get the complete description of a specific operation, use `DescribeSnapshotOperation`. Snapshot operations are available for 90 days after they are created.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ListSnapshotOperations`
- CLI: `aws kinesisanalyticsv2 list-snapshot-operations`
- boto3: `list_snapshot_operations` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ListSnapshotOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SnapshotOperationInfoList`, pageSize `Limit`

Request (`ListSnapshotOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The name of the enhanced snapshot. |
| `SnapshotOperation` | [SnapshotOperation](shapes-1.md#snapshotoperation) | no |  | Use this parameter to list only the operations of the specified type. |
| `SnapshotOperationStatus` | [SnapshotOperationStatus](shapes-1.md#snapshotoperationstatus) | no |  | Use this parameter to list only the operations with the specified status. |
| `Limit` | integer | no | range 1..50 | The maximum number of snapshot operations to list. |
| `NextToken` | string | no | length 1..512 |  |

Response (`ListSnapshotOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotOperationInfoList` | list<[SnapshotOperationInfo](shapes-2.md#snapshotoperationinfo)> |  | A list of `SnapshotOperationInfo` objects. |
| `NextToken` | string | length 1..512 |  |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ListSnapshots`

- Lists the enhanced snapshots in your account. Snapshots are not scoped to an application. To list the snapshots that were created from a specific application, use the `SourceApplicationName` parameter.<br>You can specify only one of the following filters in a request: `SourceApplicationName`, `SnapshotInitiator`, `SnapshotInitiatorOperation`, or `SnapshotStatus`. If you specify more than one filter, `InvalidArgumentException` is returned.<br>The results are sorted in descending order of snapshot creation timestamp. To get detailed information about a specific snapshot, use `DescribeSnapshot`.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ListSnapshots`
- CLI: `aws kinesisanalyticsv2 list-snapshots`
- boto3: `list_snapshots` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ListSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SnapshotInfoList`, pageSize `Limit`

Request (`ListSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceApplicationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` |  |
| `SnapshotInitiator` | [SnapshotInitiator](shapes-1.md#snapshotinitiator) | no |  | Use this parameter to list only the snapshots with the specified initiator. |
| `SnapshotInitiatorOperation` | [SnapshotInitiatorOperation](shapes-1.md#snapshotinitiatoroperation) | no |  | Use this parameter to list only the snapshots that were created by the specified operation. |
| `SnapshotStatus` | [SnapshotStatus](shapes-2.md#snapshotstatus) | no |  | Use this parameter to list only the snapshots with the specified status. |
| `Limit` | integer | no | range 1..50 | The maximum number of snapshots to list. |
| `NextToken` | string | no | length 1..512 |  |

Response (`ListSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotInfoList` | list<[SnapshotInfo](shapes-2.md#snapshotinfo)> |  | A list of `SnapshotInfo` objects. |
| `NextToken` | string | length 1..512 |  |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `ListTagsForResource`

- Retrieves the list of key-value tags assigned to the application. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.ListTagsForResource`
- CLI: `aws kinesisanalyticsv2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the application for which to retrieve tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..200 | The key-value tags assigned to the application. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RollbackApplication`

- Reverts the application to the previous running version. You can roll back an application if you suspect it is stuck in a transient status or in the running status.<br>You can roll back an application only if it is in the `UPDATING`, `AUTOSCALING`, or `RUNNING` statuses.<br>When you rollback an application, it loads state data from the last successful snapshot. If the application has no snapshots, Managed Service for Apache Flink rejects the rollback request.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.RollbackApplication`
- CLI: `aws kinesisanalyticsv2 rollback-application`
- boto3: `rollback_application` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:RollbackApplication`

Request (`RollbackApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The current application version ID. You can retrieve the application version ID using DescribeApplication. |

Response (`RollbackApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationDetail` | [ApplicationDetail](shapes-2.md#applicationdetail) |  |  |
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `StartApplication`

- Starts the specified Managed Service for Apache Flink application. After creating an application, you must exclusively call this operation to start your application.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.StartApplication`
- CLI: `aws kinesisanalyticsv2 start-application`
- boto3: `start_application` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:StartApplication`

Request (`StartApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application. |
| `RunConfiguration` | [RunConfiguration](shapes-2.md#runconfiguration) | no |  | Identifies the run configuration (start parameters) of a Managed Service for Apache Flink application. |

Response (`StartApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `StopApplication`

- Stops the application from processing data. You can stop an application only if it is in the running status, unless you set the `Force` parameter to `true`.<br>You can use the DescribeApplication operation to find the application status.<br>Managed Service for Apache Flink takes a snapshot when the application is stopped, unless `Force` is set to `true`.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.StopApplication`
- CLI: `aws kinesisanalyticsv2 stop-application`
- boto3: `stop_application` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:StopApplication`

Request (`StopApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the running application to stop. |
| `Force` | boolean | no |  | Set to `true` to force the application to stop. If you set `Force` to `true`, Managed Service for Apache Flink stops the application without taking a snapshot.<br>Note:<br>Force-stopping your application may lead to data loss or duplication. To prevent data loss or duplicate processing of data during application restarts, we recommend you to take frequent snapshots of your application.<br>You can only force stop a Managed Service for Apache Flink application. You can't force stop a SQL-based Kinesis Data Analytics application.<br>The application must be in the `STARTING`, `UPDATING`, `STOPPING`, `AUTOSCALING`, or `RUNNING` status. |

Response (`StopApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds one or more key-value tags to a Managed Service for Apache Flink application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.TagResource`
- CLI: `aws kinesisanalyticsv2 tag-resource`
- boto3: `tag_resource` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the application to assign the tags. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..200 | The key-value tags to assign to the application. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `UntagResource`

- Removes one or more tags from a Managed Service for Apache Flink application. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.UntagResource`
- CLI: `aws kinesisanalyticsv2 untag-resource`
- boto3: `untag_resource` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the Managed Service for Apache Flink application from which to remove the tags. |
| `TagKeys` | list<string> | yes | length 1..200 | A list of keys of tags to remove from the specified application. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `UpdateApplication`

- Updates an existing Managed Service for Apache Flink application. Using this operation, you can update application code, input configuration, and output configuration.<br>Managed Service for Apache Flink updates the `ApplicationVersionId` each time you update your application.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.UpdateApplication`
- CLI: `aws kinesisanalyticsv2 update-application`
- boto3: `update_application` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:UpdateApplication`, `iam:PassRole`

Request (`UpdateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application to update. |
| `CurrentApplicationVersionId` | long | no | range 1..999999999 | The current application version ID. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`.You can retrieve the application version ID using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |
| `ApplicationConfigurationUpdate` | [ApplicationConfigurationUpdate](shapes-2.md#applicationconfigurationupdate) | no |  | Describes application configuration updates. |
| `ServiceExecutionRoleUpdate` | string | no | length 1..2048; pattern `^arn:` | Describes updates to the service execution role. |
| `RunConfigurationUpdate` | [RunConfigurationUpdate](shapes-1.md#runconfigurationupdate) | no |  | Describes updates to the application's starting parameters. |
| `CloudWatchLoggingOptionUpdates` | list<[CloudWatchLoggingOptionUpdate](shapes-1.md#cloudwatchloggingoptionupdate)> | no |  | Describes application Amazon CloudWatch logging option updates. You can only update existing CloudWatch logging options with this action. To add a new CloudWatch logging option, use AddApplicationCloudWatchLoggingOption. |
| `ConditionalToken` | string | no | length 1..512; pattern `^[a-zA-Z0-9-_+/=]+$` | A value you use to implement strong concurrency for application updates. You must provide the `CurrentApplicationVersionId` or the `ConditionalToken`. You get the application's current `ConditionalToken` using DescribeApplication. For better concurrency support, use the `ConditionalToken` parameter instead of `CurrentApplicationVersionId`. |
| `RuntimeEnvironmentUpdate` | [RuntimeEnvironment](shapes-1.md#runtimeenvironment) | no |  | Updates the Managed Service for Apache Flink runtime environment used to run your code. To avoid issues you must:<br>- Ensure your new jar and dependencies are compatible with the new runtime selected.<br>- Ensure your new code's state is compatible with the snapshot from which your application will start |

Response (`UpdateApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationDetail` | [ApplicationDetail](shapes-2.md#applicationdetail) |  | Describes application updates. |
| `OperationId` | string | length 1..64 | The operation ID that can be used to track the request. |

Errors: [`CodeValidationException`](shapes-1.md#codevalidationexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `UpdateApplicationMaintenanceConfiguration`

- Updates the maintenance configuration of the Managed Service for Apache Flink application.<br>You can invoke this operation on an application that is in one of the two following states: `READY` or `RUNNING`. If you invoke it when the application is in a state other than these two states, it throws a `ResourceInUseException`. The service makes use of the updated configuration the next time it schedules maintenance for the application. If you invoke this operation after the service schedules maintenance, the service will apply the configuration update the next time it schedules maintenance for the application. This means that you might not see the maintenance configuration update applied to the maintenance process that follows a successful invocation of this operation, but to the following maintenance process instead.<br>To see the current maintenance configuration of your application, invoke the DescribeApplication operation.<br>For information about application maintenance, see [Managed Service for Apache Flink for Apache Flink Maintenance](https://docs.aws.amazon.com/kinesisanalytics/latest/java/maintenance.html).<br>Note:<br>This operation is supported only for Managed Service for Apache Flink.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20180523.UpdateApplicationMaintenanceConfiguration`
- CLI: `aws kinesisanalyticsv2 update-application-maintenance-configuration`
- boto3: `update_application_maintenance_configuration` (client `kinesisanalyticsv2`)
- IAM actions: `kinesisanalytics:UpdateApplicationMaintenanceConfiguration`

Request (`UpdateApplicationMaintenanceConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The name of the application for which you want to update the maintenance configuration. |
| `ApplicationMaintenanceConfigurationUpdate` | [ApplicationMaintenanceConfigurationUpdate](shapes-1.md#applicationmaintenanceconfigurationupdate) | yes |  | Describes the application maintenance configuration update. |

Response (`UpdateApplicationMaintenanceConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationARN` | string | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the application. |
| `ApplicationMaintenanceConfigurationDescription` | [ApplicationMaintenanceConfigurationDescription](shapes-1.md#applicationmaintenanceconfigurationdescription) |  | The application maintenance configuration description after the update. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `AddApplicationInputProcessingConfiguration`: `kinesisanalytics:AddApplicationInputProcessingConfiguration` (linked to https://docs.aws.amazon.com/managed-flink/latest/apiv2/API_AddApplicationInputProcessingConfiguration.html) | `AddApplicationReferenceDataSource`: `kinesisanalytics:AddApplicationReferenceDataSource` (linked to https://docs.aws.amazon.com/managed-flink/latest/apiv2/API_AddApplicationReferenceDataSource.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/kinesisanalyticsv2/2018-05-23/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesisanalyticsv2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
