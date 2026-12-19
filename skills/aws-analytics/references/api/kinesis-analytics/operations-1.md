---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-analytics/service/2015-08-14/kinesis-analytics-2015-08-14.json
---

# Amazon Kinesis Analytics operations (kinesis-analytics)

## Signature / Usage

Operations of `kinesis-analytics` (sdkId `Kinesis Analytics`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddApplicationCloudWatchLoggingOption`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: KinesisAnalytics_20150814.AddApplicationCloudWatchLoggingOption
```

## Options / Props

### `AddApplicationCloudWatchLoggingOption`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Adds a CloudWatch log stream to monitor application configuration errors. For more information about using CloudWatch log streams with Amazon Kinesis Analytics applications, see [Working with Amazon CloudWatch Logs](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/cloudwatch-logs.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.AddApplicationCloudWatchLoggingOption`
- CLI: `aws kinesisanalytics add-application-cloud-watch-logging-option`
- boto3: `add_application_cloud_watch_logging_option` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:AddApplicationCloudWatchLoggingOption`, `iam:PassRole`

Request (`AddApplicationCloudWatchLoggingOptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The Kinesis Analytics application name. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The version ID of the Kinesis Analytics application. |
| `CloudWatchLoggingOption` | [CloudWatchLoggingOption](shapes-1.md#cloudwatchloggingoption) | yes |  | Provides the CloudWatch log stream Amazon Resource Name (ARN) and the IAM role ARN. Note: To write application messages to CloudWatch, the IAM role that is used must have the `PutLogEvents` policy action enabled. |

Response (`AddApplicationCloudWatchLoggingOptionResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `AddApplicationInput`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Adds a streaming source to your Amazon Kinesis application. For conceptual information, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html).<br>You can add a streaming source either when you create an application or you can use this operation to add a streaming source after you create an application. For more information, see [CreateApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_CreateApplication.html).<br>Any configuration update, including adding a streaming source using this operation, results in a new version of the application. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to find the current application version.<br>This operation requires permissions to perform the `kinesisanalytics:AddApplicationInput` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.AddApplicationInput`
- CLI: `aws kinesisanalytics add-application-input`
- boto3: `add_application_input` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:AddApplicationInput`, `iam:PassRole`

Request (`AddApplicationInputRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of your existing Amazon Kinesis Analytics application to which you want to add the streaming source. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | Current version of your Amazon Kinesis Analytics application. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to find the current application version. |
| `Input` | [Input](shapes-1.md#input) | yes |  | The [Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_Input.html) to add. |

Response (`AddApplicationInputResponse`):

(no members)

Errors: [`CodeValidationException`](shapes-1.md#codevalidationexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `AddApplicationInputProcessingConfiguration`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Adds an [InputProcessingConfiguration](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html) to an application. An input processor preprocesses records on the input stream before the application's SQL code executes. Currently, the only input processor available is [AWS Lambda](https://docs.aws.amazon.com/lambda/).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.AddApplicationInputProcessingConfiguration`
- CLI: `aws kinesisanalytics add-application-input-processing-configuration`
- boto3: `add_application_input_processing_configuration` (client `kinesisanalytics`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AddApplicationInputProcessingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the application to which you want to add the input processing configuration. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | Version of the application to which you want to add the input processing configuration. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `InputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the input configuration to add the input processing configuration to. You can get a list of the input IDs for an application using the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation. |
| `InputProcessingConfiguration` | [InputProcessingConfiguration](shapes-1.md#inputprocessingconfiguration) | yes |  | The [InputProcessingConfiguration](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html) to add to the application. |

Response (`AddApplicationInputProcessingConfigurationResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `AddApplicationOutput`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Adds an external destination to your Amazon Kinesis Analytics application.<br>If you want Amazon Kinesis Analytics to deliver data from an in-application stream within your application to an external destination (such as an Amazon Kinesis stream, an Amazon Kinesis Firehose delivery stream, or an AWS Lambda function), you add the relevant configuration to your application using this operation. You can configure one or more outputs for your application. Each output configuration maps an in-application stream and an external destination.<br>You can use one of the output configurations to deliver data from your in-application error stream to an external destination so that you can analyze the errors. For more information, see [Understanding Application Output (Destination)](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-output.html).<br>Any configuration update, including adding a streaming source using this operation, results in a new version of the application. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to find the current application version.<br>For the limits on the number of application inputs and outputs you can configure, see [Limits](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/limits.html).<br>This operation requires permissions to perform the `kinesisanalytics:AddApplicationOutput` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.AddApplicationOutput`
- CLI: `aws kinesisanalytics add-application-output`
- boto3: `add_application_output` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:AddApplicationOutput`, `iam:PassRole`

Request (`AddApplicationOutputRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the application to which you want to add the output configuration. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | Version of the application to which you want to add the output configuration. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `Output` | [Output](shapes-1.md#output) | yes |  | An array of objects, each describing one output configuration. In the output configuration, you specify the name of an in-application stream, a destination (that is, an Amazon Kinesis stream, an Amazon Kinesis Firehose delivery stream, or an AWS Lambda function), and record the formation to use when writing to the destination. |

Response (`AddApplicationOutputResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `AddApplicationReferenceDataSource`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Adds a reference data source to an existing application.<br>Amazon Kinesis Analytics reads reference data (that is, an Amazon S3 object) and creates an in-application table within your application. In the request, you provide the source (S3 bucket name and object key name), name of the in-application table to create, and the necessary mapping information that describes how data in Amazon S3 object maps to columns in the resulting in-application table.<br>For conceptual information, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html). For the limits on data sources you can add to your application, see [Limits](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/limits.html).<br>This operation requires permissions to perform the `kinesisanalytics:AddApplicationOutput` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.AddApplicationReferenceDataSource`
- CLI: `aws kinesisanalytics add-application-reference-data-source`
- boto3: `add_application_reference_data_source` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:AddApplicationReferenceDataSource`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kinesisanalytics:AddApplicationOutput`

Request (`AddApplicationReferenceDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of an existing application. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | Version of the application for which you are adding the reference data source. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `ReferenceDataSource` | [ReferenceDataSource](shapes-1.md#referencedatasource) | yes |  | The reference data source can be an object in your Amazon S3 bucket. Amazon Kinesis Analytics reads the object and copies the data into the in-application table that is created. You provide an S3 bucket, object key name, and the resulting in-application table that is created. You must also provide an IAM role with the necessary permissions that Amazon Kinesis Analytics can assume to read the object from your S3 bucket on your behalf. |

Response (`AddApplicationReferenceDataSourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateApplication`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Creates an Amazon Kinesis Analytics application. You can configure each application with one streaming source as input, application code to process the input, and up to three destinations where you want Amazon Kinesis Analytics to write the output data from your application. For an overview, see [How it Works](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works.html).<br>In the input configuration, you map the streaming source to an in-application stream, which you can think of as a constantly updating table. In the mapping, you must provide a schema for the in-application stream and map each data column in the in-application stream to a data element in the streaming source.<br>Your application code is one or more SQL statements that read input data, transform it, and generate output. Your application code can create one or more SQL artifacts like SQL streams or pumps.<br>In the output configuration, you can configure the application to write data from in-application streams created in your applications to up to three destinations.<br>To read data from your source stream or write data to destination streams, Amazon Kinesis Analytics needs your permissions. You grant these permissions by creating IAM roles. This operation requires permissions to perform the `kinesisanalytics:CreateApplication` action.<br>For introductory exercises to create an Amazon Kinesis Analytics application, see [Getting Started](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/getting-started.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.CreateApplication`
- CLI: `aws kinesisanalytics create-application`
- boto3: `create_application` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:CreateApplication`, `kinesisanalytics:TagResource`, `iam:PassRole`

Request (`CreateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of your Amazon Kinesis Analytics application (for example, `sample-app`). |
| `ApplicationDescription` | string | no | length 0..1024 | Summary description of the application. |
| `Inputs` | list<[Input](shapes-1.md#input)> | no |  | Use this parameter to configure the application input.<br>You can configure your application to receive input from a single streaming source. In this configuration, you map this streaming source to an in-application stream that is created. Your application code can then query the in-application stream like a table (you can think of it as a constantly updating table).<br>For the streaming source, you provide its Amazon Resource Name (ARN) and format of data on the stream (for example, JSON, CSV, etc.). You also must provide an IAM role that Amazon Kinesis Analytics can assume to read this stream on your behalf.<br>To create the in-application stream, you need to specify a schema to transform your data into a schematized version used in SQL. In the schema, you provide the necessary mapping of the data elements in the streaming source to record columns in the in-app stream. |
| `Outputs` | list<[Output](shapes-1.md#output)> | no |  | You can configure application output to write data from any of the in-application streams to up to three destinations.<br>These destinations can be Amazon Kinesis streams, Amazon Kinesis Firehose delivery streams, AWS Lambda destinations, or any combination of the three.<br>In the configuration, you specify the in-application stream name, the destination stream or Lambda function Amazon Resource Name (ARN), and the format to use when writing data. You must also provide an IAM role that Amazon Kinesis Analytics can assume to write to the destination stream or Lambda function on your behalf.<br>In the output configuration, you also provide the output stream or Lambda function ARN. For stream destinations, you provide the format of data in the stream (for example, JSON, CSV). You also must provide an IAM role that Amazon Kinesis Analytics can assume to write to the stream or Lambda function on your behalf. |
| `CloudWatchLoggingOptions` | list<[CloudWatchLoggingOption](shapes-1.md#cloudwatchloggingoption)> | no |  | Use this parameter to configure a CloudWatch log stream to monitor application configuration errors. For more information, see [Working with Amazon CloudWatch Logs](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/cloudwatch-logs.html). |
| `ApplicationCode` | string | no | length 0..102400 | One or more SQL statements that read input data, transform it, and generate output. For example, you can write a SQL statement that reads data from one in-application stream, generates a running average of the number of advertisement clicks by vendor, and insert resulting rows in another in-application stream using pumps. For more information about the typical pattern, see [Application Code](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-app-code.html).<br>You can provide such series of SQL statements, where output of one statement can be used as the input for the next statement. You store intermediate results by creating in-application streams and pumps.<br>Note that the application code must create the streams with names specified in the `Outputs`. For example, if your `Outputs` defines output streams named `ExampleOutputStream1` and `ExampleOutputStream2`, then your application code must create these streams. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | A list of one or more tags to assign to the application. A tag is a key-value pair that identifies an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-tagging.html). |

Response (`CreateApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationSummary` | [ApplicationSummary](shapes-1.md#applicationsummary) |  | In response to your `CreateApplication` request, Amazon Kinesis Analytics returns a response with a summary of the application it created, including the application Amazon Resource Name (ARN), name, and status. |

Errors: [`CodeValidationException`](shapes-1.md#codevalidationexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `DeleteApplication`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Deletes the specified application. Amazon Kinesis Analytics halts application execution and deletes the application, including any application artifacts (such as in-application streams, reference table, and application code).<br>This operation requires permissions to perform the `kinesisanalytics:DeleteApplication` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.DeleteApplication`
- CLI: `aws kinesisanalytics delete-application`
- boto3: `delete_application` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the Amazon Kinesis Analytics application to delete. |
| `CreateTimestamp` | timestamp | yes |  | You can use the `DescribeApplication` operation to get this value. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteApplicationCloudWatchLoggingOption`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Deletes a CloudWatch log stream from an application. For more information about using CloudWatch log streams with Amazon Kinesis Analytics applications, see [Working with Amazon CloudWatch Logs](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/cloudwatch-logs.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.DeleteApplicationCloudWatchLoggingOption`
- CLI: `aws kinesisanalytics delete-application-cloud-watch-logging-option`
- boto3: `delete_application_cloud_watch_logging_option` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:DeleteApplicationCloudWatchLoggingOption`

Request (`DeleteApplicationCloudWatchLoggingOptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The Kinesis Analytics application name. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The version ID of the Kinesis Analytics application. |
| `CloudWatchLoggingOptionId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The `CloudWatchLoggingOptionId` of the CloudWatch logging option to delete. You can get the `CloudWatchLoggingOptionId` by using the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation. |

Response (`DeleteApplicationCloudWatchLoggingOptionResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteApplicationInputProcessingConfiguration`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Deletes an [InputProcessingConfiguration](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html) from an input.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.DeleteApplicationInputProcessingConfiguration`
- CLI: `aws kinesisanalytics delete-application-input-processing-configuration`
- boto3: `delete_application_input_processing_configuration` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:DeleteApplicationInputProcessingConfiguration`

Request (`DeleteApplicationInputProcessingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The Kinesis Analytics application name. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The version ID of the Kinesis Analytics application. |
| `InputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the input configuration from which to delete the input processing configuration. You can get a list of the input IDs for an application by using the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation. |

Response (`DeleteApplicationInputProcessingConfigurationResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteApplicationOutput`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Deletes output destination configuration from your application configuration. Amazon Kinesis Analytics will no longer write data from the corresponding in-application stream to the external output destination.<br>This operation requires permissions to perform the `kinesisanalytics:DeleteApplicationOutput` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.DeleteApplicationOutput`
- CLI: `aws kinesisanalytics delete-application-output`
- boto3: `delete_application_output` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:DeleteApplicationOutput`

Request (`DeleteApplicationOutputRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Amazon Kinesis Analytics application name. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | Amazon Kinesis Analytics application version. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `OutputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the configuration to delete. Each output configuration that is added to the application, either when the application is created or later using the [AddApplicationOutput](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_AddApplicationOutput.html) operation, has a unique ID. You need to provide the ID to uniquely identify the output configuration that you want to delete from the application configuration. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get the specific `OutputId`. |

Response (`DeleteApplicationOutputResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteApplicationReferenceDataSource`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Deletes a reference data source configuration from the specified application configuration.<br>If the application is running, Amazon Kinesis Analytics immediately removes the in-application table that you created using the [AddApplicationReferenceDataSource](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_AddApplicationReferenceDataSource.html) operation.<br>This operation requires permissions to perform the `kinesisanalytics.DeleteApplicationReferenceDataSource` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.DeleteApplicationReferenceDataSource`
- CLI: `aws kinesisanalytics delete-application-reference-data-source`
- boto3: `delete_application_reference_data_source` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:DeleteApplicationReferenceDataSource`

Request (`DeleteApplicationReferenceDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of an existing application. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | Version of the application. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get the current application version. If the version specified is not the current version, the `ConcurrentModificationException` is returned. |
| `ReferenceId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | ID of the reference data source. When you add a reference data source to your application using the [AddApplicationReferenceDataSource](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_AddApplicationReferenceDataSource.html), Amazon Kinesis Analytics assigns an ID. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get the reference ID. |

Response (`DeleteApplicationReferenceDataSourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeApplication`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Returns information about a specific Amazon Kinesis Analytics application.<br>If you want to retrieve a list of all applications in your account, use the [ListApplications](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_ListApplications.html) operation.<br>This operation requires permissions to perform the `kinesisanalytics:DescribeApplication` action. You can use `DescribeApplication` to get the current application versionId, which you need to call other operations such as `Update`.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.DescribeApplication`
- CLI: `aws kinesisanalytics describe-application`
- boto3: `describe_application` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:DescribeApplication`

Request (`DescribeApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the application. |

Response (`DescribeApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationDetail` | [ApplicationDetail](shapes-1.md#applicationdetail) |  | Provides a description of the application, such as the application Amazon Resource Name (ARN), status, latest version, and input and output configuration details. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DiscoverInputSchema`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Infers a schema by evaluating sample records on the specified streaming source (Amazon Kinesis stream or Amazon Kinesis Firehose delivery stream) or S3 object. In the response, the operation returns the inferred schema and also the sample records that the operation used to infer the schema.<br>You can use the inferred schema when configuring a streaming source for your application. For conceptual information, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html). Note that when you create an application using the Amazon Kinesis Analytics console, the console uses this operation to infer a schema and show it in the console user interface.<br>This operation requires permissions to perform the `kinesisanalytics:DiscoverInputSchema` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.DiscoverInputSchema`
- CLI: `aws kinesisanalytics discover-input-schema`
- boto3: `discover_input_schema` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:DiscoverInputSchema`, `iam:PassRole`

Request (`DiscoverInputSchemaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the streaming source. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. |
| `InputStartingPositionConfiguration` | [InputStartingPositionConfiguration](shapes-1.md#inputstartingpositionconfiguration) | no |  | Point at which you want Amazon Kinesis Analytics to start reading records from the specified streaming source discovery purposes. |
| `S3Configuration` | [S3Configuration](shapes-1.md#s3configuration) | no |  | Specify this parameter to discover a schema from data in an Amazon S3 object. |
| `InputProcessingConfiguration` | [InputProcessingConfiguration](shapes-1.md#inputprocessingconfiguration) | no |  | The [InputProcessingConfiguration](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html) to use to preprocess the records before discovering the schema of the records. |

Response (`DiscoverInputSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InputSchema` | [SourceSchema](shapes-1.md#sourceschema) |  | Schema inferred from the streaming source. It identifies the format of the data in the streaming source and how each data element maps to corresponding columns in the in-application stream that you can create. |
| `ParsedInputRecords` | list<list<string>> |  | An array of elements, where each element corresponds to a row in a stream record (a stream record can have more than one row). |
| `ProcessedInputRecords` | list<string> |  | Stream data that was modified by the processor specified in the `InputProcessingConfiguration` parameter. |
| `RawInputRecords` | list<string> |  | Raw stream data that was sampled to infer the schema. |

Errors: [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceProvisionedThroughputExceededException`](shapes-1.md#resourceprovisionedthroughputexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnableToDetectSchemaException`](shapes-1.md#unabletodetectschemaexception)

### `ListApplications`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Returns a list of Amazon Kinesis Analytics applications in your account. For each application, the response includes the application name, Amazon Resource Name (ARN), and status. If the response returns the `HasMoreApplications` value as true, you can send another request by adding the `ExclusiveStartApplicationName` in the request body, and set the value of this to the last application name from the previous response.<br>If you want detailed information about a specific application, use [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html).<br>This operation requires permissions to perform the `kinesisanalytics:ListApplications` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.ListApplications`
- CLI: `aws kinesisanalytics list-applications`
- boto3: `list_applications` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:ListApplications`

Request (`ListApplicationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 1..50 | Maximum number of applications to list. |
| `ExclusiveStartApplicationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the application to start the list with. When using pagination to retrieve the list, you don't need to specify this parameter in the first request. However, in subsequent requests, you add the last application name from the previous response to get the next page of applications. |

Response (`ListApplicationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationSummaries` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> |  | List of `ApplicationSummary` objects. |
| `HasMoreApplications` | boolean |  | Returns true if there are more applications to retrieve. |

### `ListTagsForResource`

- Retrieves the list of key-value tags assigned to the application. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-tagging.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.ListTagsForResource`
- CLI: `aws kinesisanalytics list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws:kinesisanalytics:[a-z]{2}-[a-z]+-\d{1}+:\d{12}+:application/[a-zA-Z0-9_.-]{1,128}$` | The ARN of the application for which to retrieve tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 1..200 | The key-value tags assigned to the application. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartApplication`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Starts the specified Amazon Kinesis Analytics application. After creating an application, you must exclusively call this operation to start your application.<br>After the application starts, it begins consuming the input data, processes it, and writes the output to the configured destination.<br>The application status must be `READY` for you to start an application. You can get the application status in the console or using the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation.<br>After you start the application, you can stop the application from processing the input by calling the [StopApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_StopApplication.html) operation.<br>This operation requires permissions to perform the `kinesisanalytics:StartApplication` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.StartApplication`
- CLI: `aws kinesisanalytics start-application`
- boto3: `start_application` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:StartApplication`

Request (`StartApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the application. |
| `InputConfigurations` | list<[InputConfiguration](shapes-1.md#inputconfiguration)> | yes |  | Identifies the specific input, by ID, that the application starts consuming. Amazon Kinesis Analytics starts reading the streaming source associated with the input. You can also specify where in the streaming source you want Amazon Kinesis Analytics to start reading. |

Response (`StartApplicationResponse`):

(no members)

Errors: [`InvalidApplicationConfigurationException`](shapes-1.md#invalidapplicationconfigurationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StopApplication`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Stops the application from processing input data. You can stop an application only if it is in the running state. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to find the application state. After the application is stopped, Amazon Kinesis Analytics stops reading data from the input, the application stops processing data, and there is no output written to the destination.<br>This operation requires permissions to perform the `kinesisanalytics:StopApplication` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.StopApplication`
- CLI: `aws kinesisanalytics stop-application`
- boto3: `stop_application` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:StopApplication`

Request (`StopApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the running application to stop. |

Response (`StopApplicationResponse`):

(no members)

Errors: [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `TagResource`

- Adds one or more key-value tags to a Kinesis Analytics application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-tagging.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.TagResource`
- CLI: `aws kinesisanalytics tag-resource`
- boto3: `tag_resource` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws:kinesisanalytics:[a-z]{2}-[a-z]+-\d{1}+:\d{12}+:application/[a-zA-Z0-9_.-]{1,128}$` | The ARN of the application to assign the tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1..200 | The key-value tags to assign to the application. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Removes one or more tags from a Kinesis Analytics application. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-tagging.html).
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.UntagResource`
- CLI: `aws kinesisanalytics untag-resource`
- boto3: `untag_resource` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:aws:kinesisanalytics:[a-z]{2}-[a-z]+-\d{1}+:\d{12}+:application/[a-zA-Z0-9_.-]{1,128}$` | The ARN of the Kinesis Analytics application from which to remove the tags. |
| `TagKeys` | list<string> | yes | length 1..200 | A list of keys of tags to remove from the specified application. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UpdateApplication`

- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Updates an existing Amazon Kinesis Analytics application. Using this API, you can update application code, input configuration, and output configuration.<br>Note that Amazon Kinesis Analytics updates the `CurrentApplicationVersionId` each time you update your application.<br>This operation requires permission for the `kinesisanalytics:UpdateApplication` action.
- HTTP: `POST /` with `X-Amz-Target: KinesisAnalytics_20150814.UpdateApplication`
- CLI: `aws kinesisanalytics update-application`
- boto3: `update_application` (client `kinesisanalytics`)
- IAM actions: `kinesisanalytics:UpdateApplication`, `iam:PassRole`

Request (`UpdateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the Amazon Kinesis Analytics application to update. |
| `CurrentApplicationVersionId` | long | yes | range 1..999999999 | The current application version ID. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get this value. |
| `ApplicationUpdate` | [ApplicationUpdate](shapes-1.md#applicationupdate) | yes |  | Describes application updates. |

Response (`UpdateApplicationResponse`):

(no members)

Errors: [`CodeValidationException`](shapes-1.md#codevalidationexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-analytics/service/2015-08-14/kinesis-analytics-2015-08-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kinesisanalytics/2015-08-14/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesisanalytics/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
