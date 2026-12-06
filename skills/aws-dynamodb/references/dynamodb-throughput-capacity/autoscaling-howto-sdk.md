---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.html
---

# Using the AWS SDK to configure auto scaling on Amazon DynamoDB tables

## Signature / Usage

In addition to using the AWS Management Console and the AWS Command Line Interface (AWS CLI), you can write applications that interact with Amazon DynamoDB auto scaling.

### Enabling Application Auto Scaling for a table

> [!NOTE]
> When you manually remove a table or global table replica, you do not automatically remove any associated scalable targets, scaling policies, or CloudWatch alarms.

Enter the following command to register the scalable target.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```
aws application-autoscaling register-scalable-target \
    --service-namespace dynamodb \
    --resource-id "table/TestTable" \
    --scalable-dimension "dynamodb:table:WriteCapacityUnits" \
    --min-capacity 5 \
    --max-capacity 10
```

Create a file named `scaling-policy.json` with the following contents.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```json
{
    "PredefinedMetricSpecification": {
        "PredefinedMetricType": "DynamoDBWriteCapacityUtilization"
    },
    "ScaleOutCooldown": 60,
    "ScaleInCooldown": 60,
    "TargetValue": 50.0
}
```

Use the following AWS CLI command to create the policy.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```
aws application-autoscaling put-scaling-policy \
    --service-namespace dynamodb \
    --resource-id "table/TestTable" \
    --scalable-dimension "dynamodb:table:WriteCapacityUnits" \
    --policy-name "MyScalingPolicy" \
    --policy-type "TargetTrackingScaling" \
    --target-tracking-scaling-policy-configuration file://scaling-policy.json
```

### Disabling Application Auto Scaling for a table

Delete the scaling policy for `TestTable`.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```
aws application-autoscaling delete-scaling-policy \
    --service-namespace dynamodb \
    --resource-id "table/TestTable" \
    --scalable-dimension "dynamodb:table:WriteCapacityUnits" \
    --policy-name "MyScalingPolicy"
```

Deregister the scalable target.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```
aws application-autoscaling deregister-scalable-target \
    --service-namespace dynamodb \
    --resource-id "table/TestTable" \
    --scalable-dimension "dynamodb:table:WriteCapacityUnits"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java v1, Java v2 (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html (retrieved 2026-12-02): the source page has no code after the Java tabs are dropped, so commands from a related page of this skill are borrowed. Under the enabling heading, the borrowed commands register write capacity units of `TestTable` as a scalable target (5 to 10 units) and create a target tracking scaling policy with a 50 percent target value, the steps that the source describes for its enabling program; under the disabling heading, they remove the scaling policy and then deregister the scalable target, the steps that the source describes for its disabling program.
- The source page contains only Java programs (`EnableDynamoDBAutoscaling.java`, `DisableDynamoDBAutoscaling.java`). The sentences that introduce and describe them are omitted because the programs are not reproduced here. See the SDK programs at https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.html#AutoScaling.HowTo.SDK-enable (enabling) and https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.HowTo.SDK.html#AutoScaling.HowTo.SDK-disable (disabling).
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.

## Related

- [dynamodb-throughput-capacity](./README.md)
- [autoscaling-cli](./autoscaling-cli.md)
- [check-warm-throughput](./check-warm-throughput.md)
