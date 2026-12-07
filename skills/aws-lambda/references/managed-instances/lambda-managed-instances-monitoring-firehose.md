---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-firehose.html
---

# Sending capacity provider system logs to Firehose

## Signature / Usage

You can send capacity provider system logs to Amazon Data Firehose. With Firehose, you can stream logs in real time to various destinations, including third-party analytics tools and custom endpoints.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-cwl.html

```
aws iam attach-role-policy --role-name {{your-role}} --policy-arn arn:aws:iam::aws:policy/AWSLambdaManagedEC2ResourceOperator
```

> [!NOTE]
> You can configure capacity provider system logs to be sent to Firehose using the AWS CLI, AWS CloudFormation, and all AWS SDKs.

### Pricing

For more information about pricing, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/#Vended_Logs).

### Setting up Firehose log delivery

To send capacity provider system logs to Firehose, create a CloudWatch Logs subscription filter on your capacity provider's log group. The subscription filter routes log events to your Firehose delivery stream.

By default, your capacity provider's log group is named `/aws/lambda/capacity-provider/{{<capacity-provider-name>}}`. Use this log group when creating the subscription filter.

For instructions on setting up a subscription filter for Firehose, including IAM role creation and permissions, see [Subscription filters with Firehose](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/SubscriptionFilters.html#FirehoseExample) in the *Amazon CloudWatch User Guide*.

### Cross-account logging

You can configure your capacity provider to send logs to a Firehose delivery stream in a different AWS account. This requires setting up a destination and configuring appropriate permissions in both accounts.

For instructions on setting up cross-account logging, including required IAM roles and policies, see [Setting up a new cross-account subscription](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html) in the *Amazon CloudWatch User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-firehose.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-firehose.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring-cwl.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that attaches the `AWSLambdaManagedEC2ResourceOperator` managed policy to the operator role is shown here. Lambda delivers system logs to the capacity provider's CloudWatch Logs log group only when the operator role has these permissions, and the subscription filter described on this page reads from that log group. The command does not create the subscription filter or configure delivery; follow the linked instructions for that.

## Related

- [README](./README.md)
- [Capacity provider system logs for Lambda Managed Instances](./lambda-managed-instances-monitoring-system-logs.md)
- [Sending capacity provider system logs to CloudWatch Logs](./lambda-managed-instances-monitoring-cwl.md)
- [Sending capacity provider system logs to Amazon S3](./lambda-managed-instances-monitoring-s3.md)
- [Configuring CloudWatch log groups](./lambda-managed-instances-cwl-configure.md)
