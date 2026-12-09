---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TroubleshootingThrottling.html
---

# Troubleshooting throttling in Amazon DynamoDB

## Signature / Usage

DynamoDB implements throttling for two primary purposes: maintaining overall service performance and cost control. Throttling either serves as an intentional safeguard that prevents performance degradation when consumption rates exceed capacity or as a cost control mechanism when you reach maximum throughput or service quota limits. When throttling occurs, DynamoDB returns specific exceptions with detailed information about why the request was throttled and which resource was impacted. Each reason for throttling corresponds to specific CloudWatch metrics that provide additional insights into the frequency and patterns of throttling events.

The following diagram illustrates the four primary scenarios where DynamoDB implements protective throttling:

1. **Key range throughput exceeded (in both modes)**:

   Consumption directed at specific partitions exceeds the [internal partition-level throughput limits](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html).

1. **Provisioned throughput exceeded (in provisioned mode)**:

   Consumption exceeds the [provisioned capacity units](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html) (read or write) configured for a table or a global secondary index (GSI).

1. **Account-level service quotas exceeded (in on-demand mode)**:

   Consumption causes a table or GSI to exceed the [per-table account-level service quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#default-limits-throughput) for read/write throughput in the current AWS Region. These quotas serve as backstop safeguards and can be increased.

1. **On-demand maximum throughput exceeded (in on-demand mode)**:

   Consumption exceeds the configured [maximum throughput limits](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode-max-throughput.html) set for a table or GSI. These are limits you configure specifically for cost control purposes.

This guide is organized to help you understand and work with throttling in DynamoDB. First, this guide helps you identify the specific type of throttling affecting your workload through a [diagnostic framework](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html).

Then, the [resolution guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/troubleshooting-throttling-diagnostics.html) section offers specific guidance for each throttling scenario, including CloudWatch metrics to monitor for detection and analysis, and recommended steps for optimization. By following this structured approach, you can better diagnose the root cause of throttling and implement the appropriate solution to make sure your DynamoDB tables operate efficiently.

To get started, follow [Diagnosing throttling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html) to learn how to identify which type of throttling is affecting your workload and implement the recommended resolution strategy.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html

```json
{
    "ThrottlingReasons": [
        {
            "reason": "IndexWriteProvisionedThroughputExceeded",
            "resource": "arn:aws:dynamodb:us-west-2:123456789012:table/CustomerOrders/index/OrderDateIndex"
        }
    ],
    "awsErrorDetails": {
        "errorCode": "ProvisionedThroughputExceeded",
        "errorMessage": "The level of configured provisioned throughput for the index was exceeded",
        "serviceName": "DynamoDB",
        "sdkHttpResponse": {
            "statusText": "Bad Request",
            "statusCode": 400
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TroubleshootingThrottling.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TroubleshootingThrottling.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The in-page `Topics` list of the source is not reproduced.
- The figures (images) of the source are not reproduced.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (retrieved 2026-12-02; guide Document history latest entry 2026-11-20): an example `ThrottlingReasons` exception (`IndexWriteProvisionedThroughputExceeded` on a global secondary index) from the "Diagnosing throttling" page of the same Troubleshooting category; this page has no code of its own.

## Related

- [troubleshootinglatency](./troubleshootinglatency.md)
- [throttling-diagnosing-workflow](./throttling-diagnosing-workflow.md)
- [troubleshooting](./README.md)
