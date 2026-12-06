---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.html
---

# Using the AWS SDK to configure auto scaling on Amazon DynamoDB tables

## Signature / Usage

In addition to using the AWS Management Console and the AWS Command Line Interface (AWS CLI), you can write applications that interact with Amazon DynamoDB auto scaling.

### Enabling Application Auto Scaling for a table

> [!NOTE]
> When you manually remove a table or global table replica, you do not automatically remove any associated scalable targets, scaling policies, or CloudWatch alarms.

### Disabling Application Auto Scaling for a table

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```
aws application-autoscaling describe-scaling-policies \
    --service-namespace dynamodb \
    --resource-id "table/TestTable" \
    --policy-name "MyScalingPolicy"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java v1, Java v2 (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes the programs that set up and remove an auto scaling policy and the borrowed command lists the scaling policies that such a program creates.
- The source page contains only Java programs, so after the Java tabs are dropped only a callout remains. The sentences that introduce and describe the two programs (`EnableDynamoDBAutoscaling.java`, `DisableDynamoDBAutoscaling.java`) are omitted because they describe Java programs that are not reproduced here. See the Java programs at https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.html.
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.

## Related

- [dynamodb-throughput-capacity](./README.md)
- [autoscaling-cli](./autoscaling-cli.md)
- [check-warm-throughput](./check-warm-throughput.md)
