---
source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html
---

# Configuring JSON and plain text log formats

## Signature / Usage

Capturing your log outputs as JSON key value pairs makes it easier to search and filter when debugging your Event Functions. With JSON formatted logs, you can also add tags and contextual information to your logs. This can help you to perform automated analysis of large volumes of log data. Unless your development workflow relies on existing tooling that consumes Lambda logs in plain text, we recommend that you select JSON for your log format.

**Lambda Managed Instances**  
Lambda Managed Instances only support JSON log format. When you create a Managed Instances function, Lambda automatically configures the log format to JSON and you cannot change it to plain text. For more information about Managed Instances, see [Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances.html).

For all Lambda managed runtimes, you can choose whether your Event Function's system logs are sent to CloudWatch Logs in unstructured plain text or JSON format. System logs are the logs that Lambda generates and are sometimes known as platform event logs.

For [supported runtimes](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html#monitoring-cloudwatchlogs-logformat-supported), when you use one of the supported built-in logging methods, Lambda can also output your Event Function's application logs (the logs your Event Function code generates) in structured JSON format. When you configure your Event Function's log format for these runtimes, the configuration you choose applies to both system and application logs.

For supported runtimes, if your Event Function uses a supported logging library or method, you don't need to make any changes to your existing code for Lambda to capture logs in structured JSON.

> [!NOTE]
> Using JSON log formatting adds additional metadata and encodes log messages as JSON objects containing a series of key value pairs. Because of this, the size of your Event Function's log messages can increase.

### Default log formats

Currently, the default log format for all Lambda runtimes is plain text. For Lambda Managed Instances, the log format is always JSON and cannot be changed.

If you're already using logging libraries like Powertools for AWS Lambda to generate your Event Function logs in JSON structured format, you don't need to change your code if you select JSON log formatting. Lambda doesn't double-encode any logs that are already JSON encoded, so your Event Function's application logs continue to be captured as before.

### JSON format for system logs

When you configure your Event Function's log format as JSON, each system log item (platform event) is captured as a JSON object that contains key value pairs with the following keys:
- `"time"` - the time the log message was generated
- `"type"` - the type of event being logged
- `"record"` - the contents of the log output

The format of the `"record"` value varies according to the type of event being logged. For more information see [Telemetry API `Event` object types](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#telemetry-api-events). For more information about the log levels assigned to system log events, see [System log level event mapping](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-log-level.html#monitoring-cloudwatchlogs-log-level-mapping).

For comparison, the following two examples show the same log output in both plain text and structured JSON formats. Note that in most cases, system log events contain more information when output in JSON format than when output in plain text.

**Example plain text:**  

```
2024-03-13 18:56:24.046000 fbe8c1   INIT_START  Runtime Version: python:3.12.v18  Runtime Version ARN: arn:aws:lambda:eu-west-1::runtime:edb5a058bfa782cb9cedc6d534ac8b8c193bc28e9a9879d9f5ebaaf619cd0fc0
```

**Example structured JSON:**  

```JSON
{
  "time": "2024-03-13T18:56:24.046Z",
  "type": "platform.initStart",
  "record": {
    "initializationType": "on-demand",
    "phase": "init",
    "runtimeVersion": "python:3.12.v18",
    "runtimeVersionArn": "arn:aws:lambda:eu-west-1::runtime:edb5a058bfa782cb9cedc6d534ac8b8c193bc28e9a9879d9f5ebaaf619cd0fc0"
  }
}
```

> [!NOTE]
> The [Accessing real-time telemetry data for extensions using the Telemetry API](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api.html) always emits platform events such as `START` and `REPORT` in JSON format. Configuring the format of the system logs Lambda sends to CloudWatch doesn't affect Lambda Telemetry API behavior.

### JSON format for application logs

When you configure your Event Function's log format as JSON, application log outputs written using supported logging libraries and methods are captured as a JSON object that contains key value pairs with the following keys.
- `"timestamp"` - the time the log message was generated
- `"level"` - the log level assigned to the message
- `"message"` - the contents of the log message
- `"requestId"` (Python, .NET, and Node.js) or `"AWSrequestId"` (Java) - the unique request ID for the Event Function invocation

Depending on the runtime and logging method that your function uses, this JSON object might also contain additional key pairs. For example, in Node.js, if your function uses `console` methods to log error objects using multiple arguments, The JSON object contains extra key value pairs with the keys `errorMessage`, `errorType`, and `stackTrace`. To learn more about JSON formatted logs in different Lambda runtimes, see [Log and monitor Python Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/python-logging.html), [Log and monitor Node.js Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-logging.html), and [Log and monitor Java Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/java-logging.html).

> [!NOTE]
> The key Lambda uses for the timestamp value is different for system logs and application logs. For system logs, Lambda uses the key `"time"` to maintain consistency with Telemetry API. For application logs, Lambda follows the conventions of the supported runtimes and uses `"timestamp"`.

For comparison, the following two examples show the same log output in both plain text and structured JSON formats.

**Example plain text:**  

```
2024-10-27T19:17:45.586Z 79b4f56e-95b1-4643-9700-2807f4e68189 INFO some log message
```

**Example structured JSON:**  

```JSON
{
    "timestamp":"2024-10-27T19:17:45.586Z",
    "level":"INFO",
    "message":"some log message",
    "requestId":"79b4f56e-95b1-4643-9700-2807f4e68189"
}
```

### Setting your Event Function's log format

To configure the log format for your Event Function, you can use the Lambda console or the AWS Command Line Interface (AWS CLI). You can also configure an Event Function's log format using the [CreateFunction](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html) and [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html) Lambda API commands, the AWS Serverless Application Model (AWS SAM) [AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html) resource, and the CloudFormation [AWS::Lambda::Function](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-function.html) resource.

Changing your Event Function's log format doesn't affect existing logs stored in CloudWatch Logs. Only new logs use the updated format.

If you change your Event Function's log format to JSON and do not set log level, then Lambda automatically sets your Event Function's application log level and system log level to INFO. This means that Lambda sends only log outputs of level INFO and lower to CloudWatch Logs. To learn more about application and system log-level filtering see [Log-level filtering](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-log-level.html) 

> [!NOTE]
> For Python runtimes, when your Event Function's log format is set to plain text, the default log-level setting is WARN. This means that Lambda only sends log outputs of level WARN and lower to CloudWatch Logs. Changing your Event Function's log format to JSON changes this default behavior. To learn more about logging in Python, see [Log and monitor Python Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/python-logging.html).

For Node.js functions that emit embedded metric format (EMF) logs, changing your Event Function's log format to JSON could result in CloudWatch being unable to recognize your metrics.

> [!IMPORTANT]
> If your Event Function uses Powertools for AWS Lambda (TypeScript) or the open-sourced EMF client libraries to emit EMF logs, update your [Powertools](https://github.com/aws-powertools/powertools-lambda-typescript) and [EMF](https://www.npmjs.com/package/aws-embedded-metrics) libraries to the latest versions to ensure that CloudWatch can continue to parse your logs correctly. If you switch to the JSON log format, we also recommend that you carry out testing to ensure compatibility with your Event Function's embedded metrics. For further advice about node.js functions that emit EMF logs, see [Using embedded metric format (EMF) client libraries with structured JSON logs](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-logging.html#nodejs-logging-advanced-emf).

**To configure an Event Function's log format (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose an Event Function

1. On the Event Function configuration page, choose **Monitoring and operations tools**.

1. In the **Logging configuration** pane, choose **Edit**.

1. Under **Log content**, for **Log format** select either **Text** or **JSON**.

1. Choose **Save**.

**To change the log format of an existing function (AWS CLI)**
- To change the log format of an existing function, use the [update-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-configuration.html) command. Set the `LogFormat` option in `LoggingConfig` to either `JSON` or `Text`.

  ```
  aws lambda update-function-configuration \
    --function-name myFunction \
    --logging-config LogFormat=JSON
  ```

**To set log format when you create a function (AWS CLI)**
- To configure log format when you create a new function, use the `--logging-config` option in the [create-function](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-function.html) command. Set `LogFormat` to either `JSON` or `Text`. The following example command creates a Node.js function that outputs logs in structured JSON.

  If you don't specify a log format when you create a function, Lambda uses the default log format for the runtime version you select. For information about default logging formats, see [Default log formats](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html#monitoring-cloudwatchlogs-format-default).

  Adapted (not in the official docs): the space after each line-continuation backslash was removed so that the line continuation works.

  ```
  aws lambda create-function \
    --function-name myFunction \
    --runtime nodejs24.x \
    --handler index.handler \
    --zip-file fileb://function.zip \
    --role arn:aws:iam::123456789012:role/LambdaRole \
    --logging-config LogFormat=JSON
  ```

## Options / Props

### Supported runtimes and logging methods

 Lambda currently supports the option to output JSON structured application logs for the following runtimes. 

| Language | Supported versions | 
| --- | --- | 
| Java | All Java runtimes except Java 8 on Amazon Linux 1 | 
| .NET | .NET 8 and later | 
| Node.js | Node.js 16 and later | 
| Python | Python 3.8 and later | 
| Ruby | Ruby 4.0 and later | 
| Rust | n/a | 

For Lambda to send your Event Function's application logs to CloudWatch in structured JSON format, your Event Function must use the following built-in logging tools to output logs:
- **Java**: The `LambdaLogger` logger or Log4j2. For more information, see [Log and monitor Java Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/java-logging.html).
- **.NET**: The `ILambdaLogger` instance on the context object. For more information, see [Log and monitor C\# Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/csharp-logging.html).
- **Node.js** - The console methods `console.trace`, `console.debug`, `console.log`, `console.info`, `console.error`, and `console.warn`. For more information, see [Log and monitor Node.js Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-logging.html).
- **Python**: The standard Python `logging` library. For more information, see [Log and monitor Python Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/python-logging.html).
- **Ruby**: The standard Ruby `Logger` library. For more information, see [Log and monitor Ruby Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/ruby-logging.html).
- **Rust**: The `tracing` crate. For more information, see [Log and monitor Rust Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/rust-logging.html).

For other managed Lambda runtimes, Lambda currently only natively supports capturing system logs in structured JSON format. However, you can still capture application logs in structured JSON format in any runtime by using logging tools such as Powertools for AWS Lambda that output JSON formatted log outputs.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD051): the in-page fragment links (`#monitoring-cloudwatchlogs-logformat-supported`, `#monitoring-cloudwatchlogs-format-default`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html#<fragment>); the wording is unchanged.
- Corrected from the official docs: the source writes `create-function \ ` and `--function-name myFunction \ ` with a space after the backslash in the first two lines of the AWS CLI example; a backslash followed by a space does not continue the line in a shell, so the backslashes were placed at the end of the lines (https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-function.html, retrieved 2026-12-06).
- Adapted (not in the official docs): the space after the line-continuation backslash was removed in the two lines of the `create-function` example.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-cloudwatchlogs-log-level](./monitoring-cloudwatchlogs-log-level.md)
- [monitoring-cloudwatchlogs-loggroups](./monitoring-cloudwatchlogs-loggroups.md)
- [monitoring-logs](./monitoring-logs.md)
