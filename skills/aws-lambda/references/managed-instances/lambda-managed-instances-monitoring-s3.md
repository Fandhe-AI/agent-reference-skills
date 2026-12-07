---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-s3.html
---

# Sending capacity provider system logs to Amazon S3

## Signature / Usage

You can send capacity provider system logs to Amazon Simple Storage Service. With Amazon S3, you can store logs cost-effectively for long-term retention and analyze them using services like Athena.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-cwl-view-logs.html

```
aws logs get-log-events \
  --log-group-name /aws/lambda/capacity-provider/{{my-capacity-provider}} \
  --log-stream-name {{my-capacity-provider}}/managed-instances
```

> [!NOTE]
> You can configure capacity provider system logs to be sent to Amazon S3 using the AWS CLI, AWS CloudFormation, and all AWS SDKs.

### Pricing

For more information about pricing, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/#Vended_Logs).

### Setting up Amazon S3 log delivery

To send capacity provider system logs to Amazon S3, create a CloudWatch Logs subscription filter on your capacity provider's log group. The subscription filter routes log events to your Amazon S3 bucket.

By default, your capacity provider's log group is named `/aws/lambda/capacity-provider/{{<capacity-provider-name>}}`. Use this log group when creating the subscription filter.

For instructions on setting up a subscription filter for Amazon S3, including IAM role creation and bucket permissions, see [Sending Lambda Event Function logs to Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html).

### Cross-account logging

You can configure your capacity provider to send logs to an Amazon S3 bucket in a different AWS account. This requires setting up a destination and configuring appropriate permissions in both accounts.

For instructions on setting up cross-account logging, including required IAM roles and policies, see [Setting up a new cross-account subscription](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html) in the *Amazon CloudWatch User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-s3.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-cwl-view-logs.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that reads a capacity provider's default log group is shown here, because the CloudWatch Logs subscription filter that this page describes is created on that log group.

## Related

- [README](./README.md)
- [Capacity provider system logs for Lambda Managed Instances](./lambda-managed-instances-monitoring-system-logs.md)
- [Sending capacity provider system logs to CloudWatch Logs](./lambda-managed-instances-monitoring-cwl.md)
- [Sending capacity provider system logs to Firehose](./lambda-managed-instances-monitoring-firehose.md)
- [Configuring CloudWatch log groups](./lambda-managed-instances-cwl-configure.md)
