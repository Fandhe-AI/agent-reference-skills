---
source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs.html
---

# Sending Lambda Event Function logs to CloudWatch Logs

## Signature / Usage

By default, Lambda automatically captures logs for all Event Function invocations and sends them to CloudWatch Logs, provided your Event Function's execution role has the necessary permissions. These logs are, by default, stored in a log group named /aws/lambda/{{<function-name>}}. To enhance debugging, you can insert custom logging statements into your code, which Lambda seamlessly integrates with CloudWatch Logs. If needed, you can configure your Event Function to send logs to a different group using the Lambda console, AWS CLI, or Lambda API. See [Configuring CloudWatch log groups](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-loggroups.html) to learn more.

You can view logs for Lambda Event Functions using the Lambda console, the CloudWatch console, the AWS Command Line Interface (AWS CLI), or the CloudWatch API. For more information, see to [Viewing CloudWatch logs for Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-view.html).

> [!NOTE]
> It might take 5 to 10 minutes for logs to show up after an Event Function invocation.

### Required IAM permissions

Your [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) needs the following permissions to upload logs to CloudWatch Logs:
- `logs:CreateLogGroup`
- `logs:CreateLogStream`
- `logs:PutLogEvents`

To learn more, see [Using identity-based policies (IAM policies) for CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/iam-identity-based-access-control-cwl.html) in the *Amazon CloudWatch User Guide*.

You can add these CloudWatch Logs permissions using the `AWSLambdaBasicExecutionRole` AWS managed policy provided by Lambda. To add this policy to your role, run the following command:

```
aws iam attach-role-policy --role-name {{your-role}} --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
```

For more information, see [Working with AWS managed policies in the execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-managed-policies.html).

### Pricing

There is no additional charge for using Lambda logs; however, standard CloudWatch Logs charges apply. For more information, see [CloudWatch pricing.](https://aws.amazon.com/cloudwatch/pricing/)

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-logs](./monitoring-logs.md)
- [monitoring-cloudwatchlogs-loggroups](./monitoring-cloudwatchlogs-loggroups.md)
- [monitoring-cloudwatchlogs-view](./monitoring-cloudwatchlogs-view.md)
