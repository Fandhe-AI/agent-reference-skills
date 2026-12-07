---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-system-logs.html
---

# Capacity provider system logs for Lambda Managed Instances

## Signature / Usage

To help you monitor and troubleshoot your Lambda Managed Instances environment, Lambda automatically generates system logs for your capacity providers. You can view logs for capacity providers using the Lambda console, the CloudWatch console, the AWS Command Line Interface (AWS CLI), or the CloudWatch API. You can also route logs to Firehose using CloudWatch Logs subscription filters.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-log-levels.html

```
aws lambda update-capacity-provider \
  --capacity-provider-name my-capacity-provider \
  --telemetry-config LoggingConfig={SystemLogLevel=WARN}
```

As long as your capacity provider's [operator role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-operator-role.html) has the necessary permissions, Lambda captures system logs and sends them to Amazon CloudWatch Logs, which is the default destination.

> [!NOTE]
> Capacity provider system logs are enabled by default. Lambda sends system logs to CloudWatch Logs automatically when you create a capacity provider.
> - **CloudWatch Logs** is the default logging destination for capacity provider system logs. CloudWatch Logs provides real-time log viewing and analysis capabilities, with support for creating metrics and alarms based on your log data.
> - **Amazon S3** is economical for long-term storage, and services like Athena can be used to analyze logs. Latency is typically higher.
> - **Firehose** offers managed streaming of logs to various destinations. If you need to send logs to other AWS services (for example, OpenSearch Service or Redshift Data API) or third-party platforms (like Datadog, New Relic, or Splunk), Firehose simplifies that process by providing pre-built integrations.

### Configuring log destinations

Lambda supports multiple destinations for your capacity provider system logs. Regardless of your chosen destination, Lambda provides options to control log filtering and delivery.

Capacity provider system logs use JSON structured format exclusively. JSON structured logs provide enhanced searchability and enable automated analysis. You can control which logs Lambda sends to your chosen destination by configuring the system log level. Filtering helps you manage storage costs and makes it easier to find relevant log entries during debugging.

For more information about setting up each destination, see the following topics:
- [Sending capacity provider system logs to CloudWatch Logs](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-cwl.html)
- [Sending capacity provider system logs to Firehose](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-firehose.html)
- [Sending capacity provider system logs to Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-s3.html)

### Configuring logging controls for capacity providers

To give you more control over how your capacity provider system logs are captured, processed, and consumed, Lambda offers the following logging configuration options:
- **Log level** — choose the detail level of system logs Lambda sends to CloudWatch Logs: `DEBUG`, `INFO`, or `WARN`.
- **Log group** — choose the CloudWatch Logs log group your capacity provider sends logs to.

For more information about configuring logging controls, see the following topics:
- [Log-level filtering for capacity provider system logs](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-log-levels.html)
- [Capacity provider system log event reference](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-system-log-events.html)
- [Using capacity provider system logs](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-system-logs-usage.html)

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-system-logs.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-system-logs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "route logs to Amazon S3 and Firehose using CloudWatch Logs subscription filters"; the CloudWatch Logs API Reference for `PutSubscriptionFilter` (https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutSubscriptionFilter.html, retrieved 2026-12-07) states for `destinationArn` that "Currently, the supported destinations are:" and lists an Amazon Kinesis stream, a logical destination, a Kinesis Data Firehose delivery stream and a Lambda function, not Amazon S3, so the sentence names only Firehose. The Amazon S3 setup steps are also omitted from `lambda-managed-instances-monitoring-cwl.md`.
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-log-levels.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that sets the system log level of a capacity provider is shown here, because it is one of the logging controls that the section "Configuring logging controls for capacity providers" describes.

## Related

- [README](./README.md)
- [Log-level filtering for capacity provider system logs](./lambda-managed-instances-monitoring-log-levels.md)
- [Capacity provider system log event reference](./lambda-managed-instances-monitoring-system-log-events.md)
- [Using capacity provider system logs](./lambda-managed-instances-monitoring-system-logs-usage.md)
- [Sending capacity provider system logs to CloudWatch Logs](./lambda-managed-instances-monitoring-cwl.md)
- [Sending capacity provider system logs to Firehose](./lambda-managed-instances-monitoring-cwl.md)
- [Sending capacity provider system logs to Amazon S3](./lambda-managed-instances-monitoring-cwl.md)
- [Lambda operator role for Lambda Managed Instances](./lambda-managed-instances-operator-role.md)
