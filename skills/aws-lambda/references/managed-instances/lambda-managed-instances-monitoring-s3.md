---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-s3.html
---

# Sending capacity provider system logs to Amazon S3

## Signature / Usage

You can send capacity provider system logs to Amazon Simple Storage Service. With Amazon S3, you can store logs cost-effectively for long-term retention and analyze them using services like Athena.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-cwl.html

```
aws iam attach-role-policy --role-name {{your-role}} --policy-arn arn:aws:iam::aws:policy/AWSLambdaManagedEC2ResourceOperator
```

> [!NOTE]
> You can configure capacity provider system logs to be sent to Amazon S3 using the AWS CLI, AWS CloudFormation, and all AWS SDKs.

### Pricing

For more information about pricing, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/#Vended_Logs).

### Setting up Amazon S3 log delivery

To send capacity provider system logs to Amazon S3, create a CloudWatch Logs subscription filter on your capacity provider's log group. The subscription filter routes log events to your Amazon S3 bucket.

Note: the CloudWatch Logs `PutSubscriptionFilter` API does not accept Amazon S3 as a direct destination. Its supported destinations are an Amazon Kinesis stream, a logical destination, an Amazon Data Firehose delivery stream, and a Lambda function, so delivery to S3 needs an intermediary such as Firehose (see the Firehose page under Related).

By default, your capacity provider's log group is named `/aws/lambda/capacity-provider/{{<capacity-provider-name>}}`. Use this log group when creating the subscription filter.

For instructions on setting up a subscription filter for Amazon S3, including IAM role creation and bucket permissions, see [Sending Lambda Event Function logs to Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html).

### Cross-account logging

You can configure your capacity provider to send logs to an Amazon S3 bucket in a different AWS account. This requires setting up a destination and configuring appropriate permissions in both accounts.

For instructions on setting up cross-account logging, including required IAM roles and policies, see [Setting up a new cross-account subscription](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html) in the *Amazon CloudWatch User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-s3.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source inconsistency: the source says the subscription filter routes log events to an Amazon S3 bucket; the CloudWatch Logs API Reference for `PutSubscriptionFilter` (https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutSubscriptionFilter.html, retrieved 2026-12-06) lists only a Kinesis stream, a logical destination, a Firehose delivery stream and a Lambda function as supported `destinationArn` values, not Amazon S3. See also `monitoring-and-debugging/logging-with-s3.md` in this skill.
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-cwl.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that attaches the `AWSLambdaManagedEC2ResourceOperator` managed policy to the operator role is shown here. Lambda delivers system logs to the capacity provider's CloudWatch Logs log group only when the operator role has these permissions, and the subscription filter described on this page reads from that log group. The command does not create the subscription filter or configure delivery; follow the linked instructions for that.

## Related

- [README](./README.md)
- [Capacity provider system logs for Lambda Managed Instances](./lambda-managed-instances-monitoring-system-logs.md)
- [Sending capacity provider system logs to CloudWatch Logs](./lambda-managed-instances-monitoring-cwl.md)
- [Sending capacity provider system logs to Firehose](./lambda-managed-instances-monitoring-firehose.md)
- [Configuring CloudWatch log groups](./lambda-managed-instances-cwl-configure.md)
