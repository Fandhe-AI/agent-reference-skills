---
source: https://docs.aws.amazon.com/lambda/latest/dg/logging-with-firehose.html
---

# Sending Lambda Event Function logs to Firehose

## Signature / Usage

The Lambda console now offers the option to send Event Function logs to Firehose. This enables real-time streaming of your logs to various destinations supported by Firehose, including third-party analytics tools and custom endpoints.

> [!NOTE]
> You can configure Lambda Event Function logs to be sent to Firehose using the Lambda console, AWS CLI, AWS CloudFormation, and all AWS SDKs.

### Pricing

For details on pricing, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/#Vended_Logs).

### Required permissions for Firehose log destination

When using the Lambda console to configure Firehose as your Event Function's log destination, you need:

1. The [required IAM permissions](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs.html#monitoring-cloudwatchlogs-prereqs) to use CloudWatch Logs with Lambda.

1. To [set up subscription filters with Firehose](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/SubscriptionFilters.html#FirehoseExample). This filter defines which log events are delivered to your Firehose stream.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html

```bash
aws logs create-log-group --log-group-name my-logs --log-group-class DELIVERY --region REGION_NAME
```

### Sending Lambda Event Function logs to Firehose

In the Lambda console, you can send Event Function logs directly to Firehose after creating a new Event Function. To do this, complete these steps:

1. Sign in to the AWS Management Console and open the Lambda console.

1. Choose your Event Function's name.

1. Choose the **Configuration** tab.

1. Choose the **Monitoring and operations tools** tab.

1. In the "Logging configuration" section, choose **Edit**.

1. In the "Log content" section, select a log format.

1. In the "Log destination" section, complete the following steps:

   1. Select a destination service.

   1. Choose to **Create a new log group** or use an **Existing log group**.

      > [!NOTE]
      > If choosing an existing log group for a Firehose destination, ensure the log group you choose is a `Delivery` log group type.

   1. Choose a Firehose stream.

   1. The CloudWatch `Delivery` log group will appear.

1. Choose **Save**.

> [!NOTE]
> If the IAM role provided in the console doesn't have the required permission, then the destination setup fails. To fix this, refer to Required permissions for Firehose log destination to provide the required permissions.

### Cross-Account Logging

You can configure Lambda to send logs to Firehose delivery stream in a different AWS account. This requires setting up a destination and configuring appropriate permissions in both accounts.

For detailed instructions on setting up cross-account logging, including required IAM roles and policies, see [Setting up a new cross-account subscription](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html) in the CloudWatch Logs documentation.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/logging-with-firehose.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/logging-with-firehose.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that creates a `Delivery` log group is shown here, because the page requires a `Delivery` log group type for a Firehose destination (the same command applies to the Amazon S3 destination page).

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-logs](./monitoring-logs.md)
- [logging-with-s3](./logging-with-s3.md)
- [monitoring-cloudwatchlogs](./monitoring-cloudwatchlogs.md)
