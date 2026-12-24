---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics/service/2015-08-14/kinesis-analytics-2015-08-14.json
---

# Amazon Kinesis Analytics data types (kinesis-analytics)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kinesis-analytics`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics/service/2015-08-14/kinesis-analytics-2015-08-14.json#L3929-L3940 (shape `ResourceProvisionedThroughputExceededException`, lines 3929-3940 of the model file, verbatim):

```json
    "com.amazonaws.kinesisanalytics#ResourceProvisionedThroughputExceededException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.kinesisanalytics#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Discovery failed to get a record from the \n            streaming source because of the Amazon Kinesis Streams  \n            ProvisionedThroughputExceededException. For more information, \n            see <a href=\"https://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html\">GetRecords</a> \n            in the Amazon Kinesis Streams API Reference.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ApplicationDetail

- Kind: structure
- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Provides a description of the application, including the application Amazon Resource Name (ARN), status, latest version, and input and output configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the application. |
| `ApplicationDescription` | string | no | length 0..1024 | Description of the application. |
| `ApplicationARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the application. |
| `ApplicationStatus` | [ApplicationStatus](shapes-1.md#applicationstatus) | yes |  | Status of the application. |
| `CreateTimestamp` | timestamp | no |  | Time stamp when the application version was created. |
| `LastUpdateTimestamp` | timestamp | no |  | Time stamp when the application was last updated. |
| `InputDescriptions` | list<[InputDescription](shapes-1.md#inputdescription)> | no |  | Describes the application input configuration. For more information, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html). |
| `OutputDescriptions` | list<[OutputDescription](shapes-1.md#outputdescription)> | no |  | Describes the application output configuration. For more information, see [Configuring Application Output](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-output.html). |
| `ReferenceDataSourceDescriptions` | list<[ReferenceDataSourceDescription](shapes-1.md#referencedatasourcedescription)> | no |  | Describes reference data sources configured for the application. For more information, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html). |
| `CloudWatchLoggingOptionDescriptions` | list<[CloudWatchLoggingOptionDescription](shapes-1.md#cloudwatchloggingoptiondescription)> | no |  | Describes the CloudWatch log streams that are configured to receive application messages. For more information about using CloudWatch log streams with Amazon Kinesis Analytics applications, see [Working with Amazon CloudWatch Logs](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/cloudwatch-logs.html). |
| `ApplicationCode` | string | no | length 0..102400 | Returns the application code that you provided to perform data analysis on any of the in-application streams in your application. |
| `ApplicationVersionId` | long | yes | range 1..999999999 | Provides the current application version. |

### ApplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `DELETING` |  |
| `STARTING` |  |
| `STOPPING` |  |
| `READY` |  |
| `RUNNING` |  |
| `UPDATING` |  |

### ApplicationSummary

- Kind: structure
- Note:<br>This documentation is for version 1 of the Amazon Kinesis Data Analytics API, which only supports SQL applications. Version 2 of the API supports SQL and Java applications. For more information about version 2, see Amazon Kinesis Data Analytics API V2 Documentation.<br>Provides application summary information, including the application Amazon Resource Name (ARN), name, and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | Name of the application. |
| `ApplicationARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the application. |
| `ApplicationStatus` | [ApplicationStatus](shapes-1.md#applicationstatus) | yes |  | Status of the application. |

### ApplicationUpdate

- Kind: structure
- Describes updates to apply to an existing Amazon Kinesis Analytics application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputUpdates` | list<[InputUpdate](shapes-1.md#inputupdate)> | no |  | Describes application input configuration updates. |
| `ApplicationCodeUpdate` | string | no | length 0..102400 | Describes application code updates. |
| `OutputUpdates` | list<[OutputUpdate](shapes-1.md#outputupdate)> | no |  | Describes application output configuration updates. |
| `ReferenceDataSourceUpdates` | list<[ReferenceDataSourceUpdate](shapes-1.md#referencedatasourceupdate)> | no |  | Describes application reference data source updates. |
| `CloudWatchLoggingOptionUpdates` | list<[CloudWatchLoggingOptionUpdate](shapes-1.md#cloudwatchloggingoptionupdate)> | no |  | Describes application CloudWatch logging option updates. |

### CSVMappingParameters

- Kind: structure
- Provides additional mapping information when the record format uses delimiters, such as CSV. For example, the following sample records use CSV format, where the records use the '\n' as the row delimiter and a comma (",") as the column delimiter:<br>`"name1", "address1"`<br>`"name2", "address2"`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordRowDelimiter` | string | yes | length 1.. | Row delimiter. For example, in a CSV format, '\n' is the typical row delimiter. |
| `RecordColumnDelimiter` | string | yes | length 1.. | Column delimiter. For example, in a CSV format, a comma (",") is the typical column delimiter. |

### CloudWatchLoggingOption

- Kind: structure
- Provides a description of CloudWatch logging options, including the log stream Amazon Resource Name (ARN) and the role ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogStreamARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the CloudWatch log to receive application messages. |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | IAM ARN of the role to use to send application messages. Note: To write application messages to CloudWatch, the IAM role that is used must have the `PutLogEvents` policy action enabled. |

### CloudWatchLoggingOptionDescription

- Kind: structure
- Description of the CloudWatch logging option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLoggingOptionId` | string | no | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | ID of the CloudWatch logging option description. |
| `LogStreamARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the CloudWatch log to receive application messages. |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | IAM ARN of the role to use to send application messages. Note: To write application messages to CloudWatch, the IAM role used must have the `PutLogEvents` policy action enabled. |

### CloudWatchLoggingOptionUpdate

- Kind: structure
- Describes CloudWatch logging option updates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLoggingOptionId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | ID of the CloudWatch logging option to update |
| `LogStreamARNUpdate` | string | no | length 1..2048; pattern `^arn:` | ARN of the CloudWatch log to receive application messages. |
| `RoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | IAM ARN of the role to use to send application messages. Note: To write application messages to CloudWatch, the IAM role used must have the `PutLogEvents` policy action enabled. |

### CodeValidationException

- Kind: structure (error, client)
- User-provided application code (query) is invalid. This can be a simple syntax error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Test |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- Exception thrown as a result of concurrent modification to an application. For example, two individuals attempting to edit the same application at the same time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DestinationSchema

- Kind: structure
- Describes the data format when records are written to the destination. For more information, see [Configuring Application Output](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-output.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormatType` | [RecordFormatType](shapes-1.md#recordformattype) | yes |  | Specifies the format of the records on the output stream. |

### Input

- Kind: structure
- When you configure the application input, you specify the streaming source, the in-application stream name that is created, and the mapping between the two. For more information, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamePrefix` | string | yes | length 1..32 | Name prefix to use when creating an in-application stream. Suppose that you specify a prefix "MyInApplicationStream." Amazon Kinesis Analytics then creates one or more (as per the `InputParallelism` count you specified) in-application streams with names "MyInApplicationStream_001," "MyInApplicationStream_002," and so on. |
| `InputProcessingConfiguration` | [InputProcessingConfiguration](shapes-1.md#inputprocessingconfiguration) | no |  | The [InputProcessingConfiguration](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html) for the input. An input processor transforms records as they are received from the stream, before the application's SQL code executes. Currently, the only input processing configuration available is [InputLambdaProcessor](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputLambdaProcessor.html). |
| `KinesisStreamsInput` | [KinesisStreamsInput](shapes-1.md#kinesisstreamsinput) | no |  | If the streaming source is an Amazon Kinesis stream, identifies the stream's Amazon Resource Name (ARN) and an IAM role that enables Amazon Kinesis Analytics to access the stream on your behalf.<br>Note: Either `KinesisStreamsInput` or `KinesisFirehoseInput` is required. |
| `KinesisFirehoseInput` | [KinesisFirehoseInput](shapes-1.md#kinesisfirehoseinput) | no |  | If the streaming source is an Amazon Kinesis Firehose delivery stream, identifies the delivery stream's ARN and an IAM role that enables Amazon Kinesis Analytics to access the stream on your behalf.<br>Note: Either `KinesisStreamsInput` or `KinesisFirehoseInput` is required. |
| `InputParallelism` | [InputParallelism](shapes-1.md#inputparallelism) | no |  | Describes the number of in-application streams to create.<br>Data from your source is routed to these in-application input streams.<br>(see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html). |
| `InputSchema` | [SourceSchema](shapes-1.md#sourceschema) | yes |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns in the in-application stream that is being created.<br>Also used to describe the format of the reference data source. |

### InputConfiguration

- Kind: structure
- When you start your application, you provide this configuration, which identifies the input source and the point in the input source at which you want the application to start processing records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | Input source ID. You can get this ID by calling the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation. |
| `InputStartingPositionConfiguration` | [InputStartingPositionConfiguration](shapes-1.md#inputstartingpositionconfiguration) | yes |  | Point at which you want the application to start processing records from the streaming source. |

### InputDescription

- Kind: structure
- Describes the application input configuration. For more information, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputId` | string | no | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | Input ID associated with the application input. This is the ID that Amazon Kinesis Analytics assigns to each input configuration you add to your application. |
| `NamePrefix` | string | no | length 1..32 | In-application name prefix. |
| `InAppStreamNames` | list<string> | no |  | Returns the in-application stream names that are mapped to the stream source. |
| `InputProcessingConfigurationDescription` | [InputProcessingConfigurationDescription](shapes-1.md#inputprocessingconfigurationdescription) | no |  | The description of the preprocessor that executes on records in this input before the application's code is run. |
| `KinesisStreamsInputDescription` | [KinesisStreamsInputDescription](shapes-1.md#kinesisstreamsinputdescription) | no |  | If an Amazon Kinesis stream is configured as streaming source, provides Amazon Kinesis stream's Amazon Resource Name (ARN) and an IAM role that enables Amazon Kinesis Analytics to access the stream on your behalf. |
| `KinesisFirehoseInputDescription` | [KinesisFirehoseInputDescription](shapes-1.md#kinesisfirehoseinputdescription) | no |  | If an Amazon Kinesis Firehose delivery stream is configured as a streaming source, provides the delivery stream's ARN and an IAM role that enables Amazon Kinesis Analytics to access the stream on your behalf. |
| `InputSchema` | [SourceSchema](shapes-1.md#sourceschema) | no |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns in the in-application stream that is being created. |
| `InputParallelism` | [InputParallelism](shapes-1.md#inputparallelism) | no |  | Describes the configured parallelism (number of in-application streams mapped to the streaming source). |
| `InputStartingPositionConfiguration` | [InputStartingPositionConfiguration](shapes-1.md#inputstartingpositionconfiguration) | no |  | Point at which the application is configured to read from the input stream. |

### InputLambdaProcessor

- Kind: structure
- An object that contains the Amazon Resource Name (ARN) of the [AWS Lambda](https://docs.aws.amazon.com/lambda/) function that is used to preprocess records in the stream, and the ARN of the IAM role that is used to access the AWS Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | The ARN of the [AWS Lambda](https://docs.aws.amazon.com/lambda/) function that operates on records in the stream.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see Example ARNs: AWS Lambda |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that is used to access the AWS Lambda function. |

### InputLambdaProcessorDescription

- Kind: structure
- An object that contains the Amazon Resource Name (ARN) of the [AWS Lambda](https://docs.aws.amazon.com/lambda/) function that is used to preprocess records in the stream, and the ARN of the IAM role that is used to access the AWS Lambda expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | The ARN of the [AWS Lambda](https://docs.aws.amazon.com/lambda/) function that is used to preprocess the records in the stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that is used to access the AWS Lambda function. |

### InputLambdaProcessorUpdate

- Kind: structure
- Represents an update to the [InputLambdaProcessor](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputLambdaProcessor.html) that is used to preprocess the records in the stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | no | length 1..2048; pattern `^arn:` | The Amazon Resource Name (ARN) of the new [AWS Lambda](https://docs.aws.amazon.com/lambda/) function that is used to preprocess the records in the stream.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see Example ARNs: AWS Lambda |
| `RoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the new IAM role that is used to access the AWS Lambda function. |

### InputParallelism

- Kind: structure
- Describes the number of in-application streams to create for a given streaming source. For information about parallelism, see [Configuring Application Input](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-input.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | range 1..64 | Number of in-application streams to create. For more information, see [Limits](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/limits.html). |

### InputParallelismUpdate

- Kind: structure
- Provides updates to the parallelism count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountUpdate` | integer | no | range 1..64 | Number of in-application streams to create for the specified streaming source. |

### InputProcessingConfiguration

- Kind: structure
- Provides a description of a processor that is used to preprocess the records in the stream before being processed by your application code. Currently, the only input processor available is [AWS Lambda](https://docs.aws.amazon.com/lambda/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputLambdaProcessor` | [InputLambdaProcessor](shapes-1.md#inputlambdaprocessor) | yes |  | The [InputLambdaProcessor](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputLambdaProcessor.html) that is used to preprocess the records in the stream before being processed by your application code. |

### InputProcessingConfigurationDescription

- Kind: structure
- Provides configuration information about an input processor. Currently, the only input processor available is [AWS Lambda](https://docs.aws.amazon.com/lambda/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputLambdaProcessorDescription` | [InputLambdaProcessorDescription](shapes-1.md#inputlambdaprocessordescription) | no |  | Provides configuration information about the associated [InputLambdaProcessorDescription](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputLambdaProcessorDescription.html). |

### InputProcessingConfigurationUpdate

- Kind: structure
- Describes updates to an [InputProcessingConfiguration](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputLambdaProcessorUpdate` | [InputLambdaProcessorUpdate](shapes-1.md#inputlambdaprocessorupdate) | yes |  | Provides update information for an [InputLambdaProcessor](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputLambdaProcessor.html). |

### InputSchemaUpdate

- Kind: structure
- Describes updates for the application's input schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormatUpdate` | [RecordFormat](shapes-1.md#recordformat) | no |  | Specifies the format of the records on the streaming source. |
| `RecordEncodingUpdate` | string | no | pattern `^UTF-8$` | Specifies the encoding of the records in the streaming source. For example, UTF-8. |
| `RecordColumnUpdates` | list<[RecordColumn](shapes-1.md#recordcolumn)> | no | length 1..1000 | A list of `RecordColumn` objects. Each object describes the mapping of the streaming source element to the corresponding column in the in-application stream. |

### InputStartingPosition

- Kind: enum

| Value | Description |
|---|---|
| `NOW` |  |
| `TRIM_HORIZON` |  |
| `LAST_STOPPED_POINT` |  |

### InputStartingPositionConfiguration

- Kind: structure
- Describes the point at which the application reads from the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputStartingPosition` | [InputStartingPosition](shapes-1.md#inputstartingposition) | no |  | The starting position on the stream.<br>- `NOW` - Start reading just after the most recent record in the stream, start at the request time stamp that the customer issued.<br>- `TRIM_HORIZON` - Start reading at the last untrimmed record in the stream, which is the oldest record available in the stream. This option is not available for an Amazon Kinesis Firehose delivery stream.<br>- `LAST_STOPPED_POINT` - Resume reading from where the application last stopped reading. |

### InputUpdate

- Kind: structure
- Describes updates to a specific input configuration (identified by the `InputId` of an application).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | Input ID of the application input to be updated. |
| `NamePrefixUpdate` | string | no | length 1..32 | Name prefix for in-application streams that Amazon Kinesis Analytics creates for the specific streaming source. |
| `InputProcessingConfigurationUpdate` | [InputProcessingConfigurationUpdate](shapes-1.md#inputprocessingconfigurationupdate) | no |  | Describes updates for an input processing configuration. |
| `KinesisStreamsInputUpdate` | [KinesisStreamsInputUpdate](shapes-1.md#kinesisstreamsinputupdate) | no |  | If an Amazon Kinesis stream is the streaming source to be updated, provides an updated stream Amazon Resource Name (ARN) and IAM role ARN. |
| `KinesisFirehoseInputUpdate` | [KinesisFirehoseInputUpdate](shapes-1.md#kinesisfirehoseinputupdate) | no |  | If an Amazon Kinesis Firehose delivery stream is the streaming source to be updated, provides an updated stream ARN and IAM role ARN. |
| `InputSchemaUpdate` | [InputSchemaUpdate](shapes-1.md#inputschemaupdate) | no |  | Describes the data format on the streaming source, and how record elements on the streaming source map to columns of the in-application stream that is created. |
| `InputParallelismUpdate` | [InputParallelismUpdate](shapes-1.md#inputparallelismupdate) | no |  | Describes the parallelism updates (the number in-application streams Amazon Kinesis Analytics creates for the specific streaming source). |

### InvalidApplicationConfigurationException

- Kind: structure (error, client)
- User-provided application configuration is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | test |

### InvalidArgumentException

- Kind: structure (error, client)
- Specified input parameter value is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### JSONMappingParameters

- Kind: structure
- Provides additional mapping information when JSON is the record format on the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordRowPath` | string | yes | length 1.. | Path to the top-level parent that contains the records. |

### KinesisFirehoseInput

- Kind: structure
- Identifies an Amazon Kinesis Firehose delivery stream as the streaming source. You provide the delivery stream's Amazon Resource Name (ARN) and an IAM role ARN that enables Amazon Kinesis Analytics to access the stream on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the input delivery stream. |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. You need to make sure that the role has the necessary permissions to access the stream. |

### KinesisFirehoseInputDescription

- Kind: structure
- Describes the Amazon Kinesis Firehose delivery stream that is configured as the streaming source in the application input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the Amazon Kinesis Firehose delivery stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics assumes to access the stream. |

### KinesisFirehoseInputUpdate

- Kind: structure
- When updating application input configuration, provides information about an Amazon Kinesis Firehose delivery stream as the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the input Amazon Kinesis Firehose delivery stream to read. |
| `RoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. You need to grant the necessary permissions to this role. |

### KinesisFirehoseOutput

- Kind: structure
- When configuring application output, identifies an Amazon Kinesis Firehose delivery stream as the destination. You provide the stream Amazon Resource Name (ARN) and an IAM role that enables Amazon Kinesis Analytics to write to the stream on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the destination Amazon Kinesis Firehose delivery stream to write to. |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to write to the destination stream on your behalf. You need to grant the necessary permissions to this role. |

### KinesisFirehoseOutputDescription

- Kind: structure
- For an application output, describes the Amazon Kinesis Firehose delivery stream configured as its destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the Amazon Kinesis Firehose delivery stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream. |

### KinesisFirehoseOutputUpdate

- Kind: structure
- When updating an output configuration using the [UpdateApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_UpdateApplication.html) operation, provides information about an Amazon Kinesis Firehose delivery stream configured as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the Amazon Kinesis Firehose delivery stream to write to. |
| `RoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. You need to grant the necessary permissions to this role. |

### KinesisStreamsInput

- Kind: structure
- Identifies an Amazon Kinesis stream as the streaming source. You provide the stream's Amazon Resource Name (ARN) and an IAM role ARN that enables Amazon Kinesis Analytics to access the stream on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the input Amazon Kinesis stream to read. |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. You need to grant the necessary permissions to this role. |

### KinesisStreamsInputDescription

- Kind: structure
- Describes the Amazon Kinesis stream that is configured as the streaming source in the application input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the Amazon Kinesis stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream. |

### KinesisStreamsInputUpdate

- Kind: structure
- When updating application input configuration, provides information about an Amazon Kinesis stream as the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the input Amazon Kinesis stream to read. |
| `RoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. You need to grant the necessary permissions to this role. |

### KinesisStreamsOutput

- Kind: structure
- When configuring application output, identifies an Amazon Kinesis stream as the destination. You provide the stream Amazon Resource Name (ARN) and also an IAM role ARN that Amazon Kinesis Analytics can use to write to the stream on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the destination Amazon Kinesis stream to write to. |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to write to the destination stream on your behalf. You need to grant the necessary permissions to this role. |

### KinesisStreamsOutputDescription

- Kind: structure
- For an application output, describes the Amazon Kinesis stream configured as its destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the Amazon Kinesis stream. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream. |

### KinesisStreamsOutputUpdate

- Kind: structure
- When updating an output configuration using the [UpdateApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_UpdateApplication.html) operation, provides information about an Amazon Kinesis stream configured as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the Amazon Kinesis stream where you want to write the output. |
| `RoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. You need to grant the necessary permissions to this role. |

### LambdaOutput

- Kind: structure
- When configuring application output, identifies an AWS Lambda function as the destination. You provide the function Amazon Resource Name (ARN) and also an IAM role ARN that Amazon Kinesis Analytics can use to write to the function on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the destination Lambda function to write to.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see Example ARNs: AWS Lambda |
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to write to the destination function on your behalf. You need to grant the necessary permissions to this role. |

### LambdaOutputDescription

- Kind: structure
- For an application output, describes the AWS Lambda function configured as its destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the destination Lambda function. |
| `RoleARN` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to write to the destination function. |

### LambdaOutputUpdate

- Kind: structure
- When updating an output configuration using the [UpdateApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_UpdateApplication.html) operation, provides information about an AWS Lambda function configured as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNUpdate` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the destination Lambda function.<br>Note:<br>To specify an earlier version of the Lambda function than the latest, include the Lambda function version in the Lambda function ARN. For more information about Lambda ARNs, see Example ARNs: AWS Lambda |
| `RoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to write to the destination function on your behalf. You need to grant the necessary permissions to this role. |

### LimitExceededException

- Kind: structure (error, client)
- Exceeded the number of applications allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MappingParameters

- Kind: structure
- When configuring application input at the time of creating or updating an application, provides additional mapping information specific to the record format (such as JSON, CSV, or record fields delimited by some delimiter) on the streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JSONMappingParameters` | [JSONMappingParameters](shapes-1.md#jsonmappingparameters) | no |  | Provides additional mapping information when JSON is the record format on the streaming source. |
| `CSVMappingParameters` | [CSVMappingParameters](shapes-1.md#csvmappingparameters) | no |  | Provides additional mapping information when the record format uses delimiters (for example, CSV). |

### Output

- Kind: structure
- Describes application output configuration in which you identify an in-application stream and a destination where you want the in-application stream data to be written. The destination can be an Amazon Kinesis stream or an Amazon Kinesis Firehose delivery stream.<br>For limits on how many destinations an application can write and other limitations, see [Limits](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..32 | Name of the in-application stream. |
| `KinesisStreamsOutput` | [KinesisStreamsOutput](shapes-1.md#kinesisstreamsoutput) | no |  | Identifies an Amazon Kinesis stream as the destination. |
| `KinesisFirehoseOutput` | [KinesisFirehoseOutput](shapes-1.md#kinesisfirehoseoutput) | no |  | Identifies an Amazon Kinesis Firehose delivery stream as the destination. |
| `LambdaOutput` | [LambdaOutput](shapes-1.md#lambdaoutput) | no |  | Identifies an AWS Lambda function as the destination. |
| `DestinationSchema` | [DestinationSchema](shapes-1.md#destinationschema) | yes |  | Describes the data format when records are written to the destination. For more information, see [Configuring Application Output](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-output.html). |

### OutputDescription

- Kind: structure
- Describes the application output configuration, which includes the in-application stream name and the destination where the stream data is written. The destination can be an Amazon Kinesis stream or an Amazon Kinesis Firehose delivery stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputId` | string | no | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | A unique identifier for the output configuration. |
| `Name` | string | no | length 1..32 | Name of the in-application stream configured as output. |
| `KinesisStreamsOutputDescription` | [KinesisStreamsOutputDescription](shapes-1.md#kinesisstreamsoutputdescription) | no |  | Describes Amazon Kinesis stream configured as the destination where output is written. |
| `KinesisFirehoseOutputDescription` | [KinesisFirehoseOutputDescription](shapes-1.md#kinesisfirehoseoutputdescription) | no |  | Describes the Amazon Kinesis Firehose delivery stream configured as the destination where output is written. |
| `LambdaOutputDescription` | [LambdaOutputDescription](shapes-1.md#lambdaoutputdescription) | no |  | Describes the AWS Lambda function configured as the destination where output is written. |
| `DestinationSchema` | [DestinationSchema](shapes-1.md#destinationschema) | no |  | Data format used for writing data to the destination. |

### OutputUpdate

- Kind: structure
- Describes updates to the output configuration identified by the `OutputId`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | Identifies the specific output configuration that you want to update. |
| `NameUpdate` | string | no | length 1..32 | If you want to specify a different in-application stream for this output configuration, use this field to specify the new in-application stream name. |
| `KinesisStreamsOutputUpdate` | [KinesisStreamsOutputUpdate](shapes-1.md#kinesisstreamsoutputupdate) | no |  | Describes an Amazon Kinesis stream as the destination for the output. |
| `KinesisFirehoseOutputUpdate` | [KinesisFirehoseOutputUpdate](shapes-1.md#kinesisfirehoseoutputupdate) | no |  | Describes an Amazon Kinesis Firehose delivery stream as the destination for the output. |
| `LambdaOutputUpdate` | [LambdaOutputUpdate](shapes-1.md#lambdaoutputupdate) | no |  | Describes an AWS Lambda function as the destination for the output. |
| `DestinationSchemaUpdate` | [DestinationSchema](shapes-1.md#destinationschema) | no |  | Describes the data format when records are written to the destination. For more information, see [Configuring Application Output](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-it-works-output.html). |

### RecordColumn

- Kind: structure
- Describes the mapping of each data element in the streaming source to the corresponding column in the in-application stream.<br>Also used to describe the format of the reference data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Name of the column created in the in-application input stream or reference table. |
| `Mapping` | string | no |  | Reference to the data element in the streaming input or the reference data source. This element is required if the [RecordFormatType](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_RecordFormat.html#analytics-Type-RecordFormat-RecordFormatTypel) is `JSON`. |
| `SqlType` | string | yes | length 1.. | Type of column created in the in-application input stream or reference table. |

### RecordFormat

- Kind: structure
- Describes the record format and relevant mapping information that should be applied to schematize the records on the stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormatType` | [RecordFormatType](shapes-1.md#recordformattype) | yes |  | The type of record format. |
| `MappingParameters` | [MappingParameters](shapes-1.md#mappingparameters) | no |  | When configuring application input at the time of creating or updating an application, provides additional mapping information specific to the record format (such as JSON, CSV, or record fields delimited by some delimiter) on the streaming source. |

### RecordFormatType

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `CSV` |  |

### ReferenceDataSource

- Kind: structure
- Describes the reference data source by providing the source information (S3 bucket name and object key name), the resulting in-application table name that is created, and the necessary schema to map the data elements in the Amazon S3 object to the in-application table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..32 | Name of the in-application table to create. |
| `S3ReferenceDataSource` | [S3ReferenceDataSource](shapes-1.md#s3referencedatasource) | no |  | Identifies the S3 bucket and object that contains the reference data. Also identifies the IAM role Amazon Kinesis Analytics can assume to read this object on your behalf. An Amazon Kinesis Analytics application loads reference data only once. If the data changes, you call the `UpdateApplication` operation to trigger reloading of data into your application. |
| `ReferenceSchema` | [SourceSchema](shapes-1.md#sourceschema) | yes |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream. |

### ReferenceDataSourceDescription

- Kind: structure
- Describes the reference data source configured for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | ID of the reference data source. This is the ID that Amazon Kinesis Analytics assigns when you add the reference data source to your application using the [AddApplicationReferenceDataSource](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_AddApplicationReferenceDataSource.html) operation. |
| `TableName` | string | yes | length 1..32 | The in-application table name created by the specific reference data source configuration. |
| `S3ReferenceDataSourceDescription` | [S3ReferenceDataSourceDescription](shapes-1.md#s3referencedatasourcedescription) | yes |  | Provides the S3 bucket name, the object key name that contains the reference data. It also provides the Amazon Resource Name (ARN) of the IAM role that Amazon Kinesis Analytics can assume to read the Amazon S3 object and populate the in-application reference table. |
| `ReferenceSchema` | [SourceSchema](shapes-1.md#sourceschema) | no |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream. |

### ReferenceDataSourceUpdate

- Kind: structure
- When you update a reference data source configuration for an application, this object provides all the updated values (such as the source bucket name and object key name), the in-application table name that is created, and updated mapping information that maps the data in the Amazon S3 object to the in-application reference table that is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceId` | string | yes | length 1..50; pattern `^[a-zA-Z0-9_.-]+$` | ID of the reference data source being updated. You can use the [DescribeApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html) operation to get this value. |
| `TableNameUpdate` | string | no | length 1..32 | In-application table name that is created by this update. |
| `S3ReferenceDataSourceUpdate` | [S3ReferenceDataSourceUpdate](shapes-1.md#s3referencedatasourceupdate) | no |  | Describes the S3 bucket name, object key name, and IAM role that Amazon Kinesis Analytics can assume to read the Amazon S3 object on your behalf and populate the in-application reference table. |
| `ReferenceSchemaUpdate` | [SourceSchema](shapes-1.md#sourceschema) | no |  | Describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream. |

### ResourceInUseException

- Kind: structure (error, client)
- Application is not available for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- Specified application can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceProvisionedThroughputExceededException

- Kind: structure (error, client)
- Discovery failed to get a record from the streaming source because of the Amazon Kinesis Streams ProvisionedThroughputExceededException. For more information, see [GetRecords](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html) in the Amazon Kinesis Streams API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### S3Configuration

- Kind: structure
- Provides a description of an Amazon S3 data source, including the Amazon Resource Name (ARN) of the S3 bucket, the ARN of the IAM role that is used to access the bucket, and the name of the Amazon S3 object that contains the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | IAM ARN of the role used to access the data. |
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | ARN of the S3 bucket that contains the data. |
| `FileKey` | string | yes | length 1..1024 | The name of the object that contains the data. |

### S3ReferenceDataSource

- Kind: structure
- Identifies the S3 bucket and object that contains the reference data. Also identifies the IAM role Amazon Kinesis Analytics can assume to read this object on your behalf.<br>An Amazon Kinesis Analytics application loads reference data only once. If the data changes, you call the [UpdateApplication](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_UpdateApplication.html) operation to trigger reloading of data into your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the S3 bucket. |
| `FileKey` | string | yes | length 1..1024 | Object key name containing reference data. |
| `ReferenceRoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that the service can assume to read data on your behalf. This role must have permission for the `s3:GetObject` action on the object and trust policy that allows Amazon Kinesis Analytics service principal to assume this role. |

### S3ReferenceDataSourceDescription

- Kind: structure
- Provides the bucket name and object key name that stores the reference data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the S3 bucket. |
| `FileKey` | string | yes | length 1..1024 | Amazon S3 object key name. |
| `ReferenceRoleARN` | string | yes | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to read the Amazon S3 object on your behalf to populate the in-application reference table. |

### S3ReferenceDataSourceUpdate

- Kind: structure
- Describes the S3 bucket name, object key name, and IAM role that Amazon Kinesis Analytics can assume to read the Amazon S3 object on your behalf and populate the in-application reference table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketARNUpdate` | string | no | length 1..2048; pattern `^arn:` | Amazon Resource Name (ARN) of the S3 bucket. |
| `FileKeyUpdate` | string | no | length 1..1024 | Object key name. |
| `ReferenceRoleARNUpdate` | string | no | length 1..2048; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | ARN of the IAM role that Amazon Kinesis Analytics can assume to read the Amazon S3 object and populate the in-application. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is unavailable. Back off and retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceSchema

- Kind: structure
- Describes the format of the data in the streaming source, and how each data element maps to corresponding columns created in the in-application stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordFormat` | [RecordFormat](shapes-1.md#recordformat) | yes |  | Specifies the format of the records on the streaming source. |
| `RecordEncoding` | string | no | pattern `^UTF-8$` | Specifies the encoding of the records in the streaming source. For example, UTF-8. |
| `RecordColumns` | list<[RecordColumn](shapes-1.md#recordcolumn)> | yes | length 1..1000 | A list of `RecordColumn` objects. |

### Tag

- Kind: structure
- A key-value pair (the value is optional) that you can define and assign to AWS resources. If you specify a tag that already exists, the tag value is replaced with the value that you specify in the request. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see [Using Tagging](https://docs.aws.amazon.com/kinesisanalytics/latest/dev/how-tagging.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the key-value tag. |
| `Value` | string | no | length 0..256 | The value of the key-value tag. The value is optional. |

### TooManyTagsException

- Kind: structure (error, client)
- Application created with too many tags, or too many tags added to an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnableToDetectSchemaException

- Kind: structure (error, client)
- Data format is not valid. Amazon Kinesis Analytics is not able to detect schema for the given streaming source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `RawInputRecords` | list<string> | no |  |  |
| `ProcessedInputRecords` | list<string> | no |  |  |

### UnsupportedOperationException

- Kind: structure (error, client)
- The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kinesis-analytics/service/2015-08-14/kinesis-analytics-2015-08-14.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
