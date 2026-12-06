# monitoring-and-debugging

| Name | Description | Path |
| --- | --- | --- |
| Monitoring, debugging, and troubleshooting Lambda Event Functions | AWS Lambda integrates with other AWS services to help you monitor and troubleshoot your Lambda Event Functions. | [lambda-monitoring.md](./lambda-monitoring.md) |
| Viewing metrics for Lambda Event Functions | Learn how to view CloudWatch metrics for your Lambda Event Function using the Lambda console. | [monitoring-metrics-view.md](./monitoring-metrics-view.md) |
| Types of metrics for Lambda Event Functions | Learn about the different types of metrics for Lambda: invocation metrics, performance metrics, concurrency metrics, asynchronous invocation metrics, event source mapping metrics, and customer-managed runtime metrics. | [monitoring-metrics-types.md](./monitoring-metrics-types.md) |
| Working with Lambda Event Function logs | To help you troubleshoot failures, AWS Lambda automatically monitors Lambda Event Functions on your behalf. | [monitoring-logs.md](./monitoring-logs.md) |
| Configuring JSON and plain text log formats | Capturing your log outputs as JSON key value pairs makes it easier to search and filter when debugging your Event Functions. | [monitoring-cloudwatchlogs-logformat.md](./monitoring-cloudwatchlogs-logformat.md) |
| Log-level filtering | Lambda can filter your Event Function's logs so that only logs of a certain detail level or lower are sent to CloudWatch Logs. | [monitoring-cloudwatchlogs-log-level.md](./monitoring-cloudwatchlogs-log-level.md) |
| Sending Lambda Event Function logs to CloudWatch Logs | By default, Lambda automatically captures logs for all Event Function invocations and sends them to CloudWatch Logs, provided your Event Function's execution role has the necessary permissions. | [monitoring-cloudwatchlogs.md](./monitoring-cloudwatchlogs.md) |
| Configuring CloudWatch log groups | By default, CloudWatch automatically creates a log group named /aws/lambda/<function name> for your Lambda Event Function when it's first invoked. | [monitoring-cloudwatchlogs-loggroups.md](./monitoring-cloudwatchlogs-loggroups.md) |
| Viewing CloudWatch logs for Lambda Event Functions | You can view Amazon CloudWatch logs for your Lambda Event Function using the Lambda console, the CloudWatch console, or the AWS Command Line Interface (AWS CLI). | [monitoring-cloudwatchlogs-view.md](./monitoring-cloudwatchlogs-view.md) |
| Sending Lambda Event Function logs to Firehose | Configure your Lambda Event Function to send logs directly to Firehose for real-time streaming and analysis. | [logging-with-firehose.md](./logging-with-firehose.md) |
| Sending Lambda Event Function logs to Amazon S3 | Configure your Lambda Event Function to send logs directly to Amazon S3 for long-term storage and analysis. | [logging-with-s3.md](./logging-with-s3.md) |
| Logging AWS Lambda API calls using AWS CloudTrail | Learn about logging AWS Lambda with AWS CloudTrail. | [logging-using-cloudtrail.md](./logging-using-cloudtrail.md) |
| Visualize Lambda Event Function invocations using AWS X-Ray | Use AWS X-Ray with Lambda to visualize components of your applications and understand performance | [services-xray.md](./services-xray.md) |
| Lambda Function state events in Amazon EventBridge | Use Amazon EventBridge events to track when an Event Function version is created, updated, published, deactivated, or deleted. | [monitoring-eventbridge-function-state.md](./monitoring-eventbridge-function-state.md) |
| Monitor Event Function performance with Amazon CloudWatch Lambda Insights | This page describes how to enable and use Amazon CloudWatch Lambda Insights to diagnose issues with your AWS Lambda Event Functions. | [monitoring-insights.md](./monitoring-insights.md) |
| Monitoring Lambda applications | Learn how to monitor Lambda applications. | [applications-console-monitoring.md](./applications-console-monitoring.md) |
| Monitor application performance with Amazon CloudWatch Application Signals | This page describes how to enable and use Amazon CloudWatch Application Signals to view metrics related to your application performance. | [monitoring-application-signals.md](./monitoring-application-signals.md) |
| Remotely debug Lambda Event Functions with Visual Studio Code | Remotely debug Lambda Event Functions with Visual Studio Code | [debugging.md](./debugging.md) |
