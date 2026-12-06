---
source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-loggroups.html
---

# Configuring CloudWatch log groups

## Signature / Usage

By default, CloudWatch automatically creates a log group named `/aws/lambda/<function name>` for your Lambda Event Function when it's first invoked. To configure your Event Function to send logs to an existing log group, or to create a new log group for your Event Function, you can use the Lambda console or the AWS CLI. You can also configure custom log groups using the [CreateFunction](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html) and [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html) Lambda API commands and the AWS Serverless Application Model (AWS SAM) [AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html) resource.

You can configure multiple Lambda Event Functions to send logs to the same CloudWatch log group. For example, you could use a single log group to store logs for all of the Lambda Event Functions that make up a particular application. When you use a custom log group for a Lambda Event Function, the log streams Lambda creates include the Event Function name and Event Function version. This ensures that the mapping between log messages and Event Functions is preserved, even if you use the same log group for multiple Event Functions.

The log stream naming format for custom log groups follows this convention:

```
YYYY/MM/DD/<function_name>[<function_version>][<execution_environment_GUID>]
```

Note that when configuring a custom log group, the name you select for your log group must follow the [CloudWatch Logs naming rules](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateLogGroup.html). Additionally, custom log group names mustn't begin with the string `aws/`. If you create a custom log group beginning with `aws/`, Lambda won't be able to create the log group. As a result of this, your Event Function's logs won't be sent to CloudWatch.

**To change a function’s log group (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose an Event Function.

1. On the Event Function configuration page, choose **Monitoring and operations tools**.

1. In the **Logging configuration** pane, choose **Edit**.

1. In the **Logging group** pane, for **CloudWatch log group**, choose **Custom**.

1. Under **Custom log group**, enter the name of the CloudWatch log group you want your function to send logs to. If you enter the name of an existing log group, then your function will use that group. If no log group exists with the name that you enter, then Lambda will create a new log group for your function with that name.

**To change an Event Function's log group (AWS CLI)**
- To change the log group of an existing Event Function, use the [update-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-configuration.html) command.

  ```
  aws lambda update-function-configuration \
    --function-name myFunction \
    --logging-config LogGroup=myLogGroup
  ```

**To specify a custom log group when you create an Event Function (AWS CLI)**
- To specify a custom log group when you create a new Lambda Event Function using the AWS CLI, use the `--logging-config` option. The following example command creates a Node.js Lambda Event Function that sends logs to a log group named `myLogGroup`.

  ```
  aws lambda create-function \
    --function-name myFunction \
    --runtime nodejs24.x \
    --handler index.handler \
    --zip-file fileb://function.zip \
    --role arn:aws:iam::123456789012:role/LambdaRole \
    --logging-config LogGroup=myLogGroup
  ```

### Execution role permissions

For your Event Function to send logs to CloudWatch Logs, it must have the [logs:PutLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutLogEvents.html) permission. When you configure your Event Function's log group using the Lambda console, Lambda adds this permission to the role under the following conditions:
- The service destination is set to CloudWatch Logs
- Your Event Function's execution role doesn't have permissions to upload logs to CloudWatch Logs (the default destination)

> [!NOTE]
> Lambda does not add any Put permission for Amazon S3 or Firehose log destinations.

When Lambda adds this permission, it gives the Event Function permission to send logs to any CloudWatch Logs log group.

To prevent Lambda from automatically updating the Event Function's execution role and edit it manually instead, expand **Permissions** and uncheck **Add required permissions**.

When you configure your Event Function's log group using the AWS CLI, Lambda won't automatically add the `logs:PutLogEvents` permission. Add the permission to your Event Function's execution role if it doesn't already have it. This permission is included in the [AWSLambdaBasicExecutionRole](https://console.aws.amazon.com/iam/home#/policies/arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole$jsonEditor) managed policy.

### CloudWatch logging for Lambda Managed Instances

When using [Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances.html), there are additional considerations for sending logs to CloudWatch Logs:

#### VPC networking requirements

Lambda Managed Instances run on customer-owned EC2 instances within your VPC. To send logs to CloudWatch Logs and traces to X-Ray, you must ensure that these AWS APIs are routable from your VPC. You have several options:
- **AWS PrivateLink (recommended)**: Use [AWS PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html) to create VPC endpoints for CloudWatch Logs and X-Ray services. This allows your instances to access these services privately without requiring an internet gateway or NAT gateway. For more information, see [Using CloudWatch Logs with interface VPC endpoints](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/cloudwatch-logs-and-interface-VPC.html).
- **NAT Gateway**: Configure a NAT gateway to allow outbound internet access from your private subnets.
- **Internet Gateway**: For public subnets, ensure your VPC has an internet gateway configured.

If CloudWatch Logs or X-Ray APIs are not routable from your VPC, your Event Function logs and traces are not delivered.

#### Concurrent invocations and log attribution

Lambda Managed Instances execution environments can process multiple invocations concurrently. When multiple invocations run simultaneously, their log entries are interleaved in the same log stream. To effectively filter and analyze logs from concurrent invocations, you should ensure each log entry includes the AWS request ID.

We recommend one of the following approaches:
- **Use default Lambda runtime loggers (recommended)**: The default logging libraries provided by Lambda managed runtimes automatically include the request ID in each log entry.
- **Implement structured JSON logging**: If you're building a [custom runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html) or need custom logging, implement JSON-formatted logs that include the request ID in each entry. Lambda Managed Instances only support the JSON log format. Include the `requestId` field in your JSON logs to enable filtering by invocation:

  ```json
  {
    "timestamp": "2025-01-15T10:30:00.000Z",
    "level": "INFO",
    "requestId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "message": "Processing request"
  }
  ```

With request ID attribution, you can filter CloudWatch Logs log entries for a specific invocation using CloudWatch Logs Insights queries. For example:

```
fields @timestamp, @message
| filter requestId = "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
| sort @timestamp asc
```

For more information about Lambda Managed Instances logging requirements, see [Understanding the Lambda Managed Instances execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-execution-environment.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-loggroups.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-loggroups.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
<!-- markdownlint-disable MD042 -->
- Corrected from the official docs: the source says "[AWS::Serverless::Function]()"; the link has no target in the source (an empty link), and https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html (retrieved 2026-12-02) links the same resource type `AWS::Serverless::Function` to https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html, which is used here.
- Caution: the source says "When Lambda adds this permission, it gives the Event Function permission to send logs to any CloudWatch Logs log group." The page describes the **Add required permissions** check box (uncheck it to edit the execution role manually instead); for real use, check what the added permission allows before accepting it.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-cloudwatchlogs](./monitoring-cloudwatchlogs.md)
- [monitoring-cloudwatchlogs-logformat](./monitoring-cloudwatchlogs-logformat.md)
- [monitoring-cloudwatchlogs-view](./monitoring-cloudwatchlogs-view.md)
