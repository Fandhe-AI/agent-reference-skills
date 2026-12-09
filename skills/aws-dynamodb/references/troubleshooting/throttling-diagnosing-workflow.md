---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html
---

# Diagnosing throttling

## Signature / Usage

When your application experiences throttling, DynamoDB provides detailed exception information and targeted CloudWatch metrics to help you diagnose these events.

This section presents a systematic approach to understanding throttling events in your DynamoDB applications. It shows how to interpret throttling exceptions, correlate them with CloudWatch metrics for deeper insights, and understand what changes would reduce throttling in your DynamoDB applications.

### Understanding throttling exceptions

When DynamoDB throttles a request, it returns specific exceptions with detailed diagnostic information. For example, in Java, these include `ProvisionedThroughputExceededException`, `RequestLimitExceeded`, or `ThrottlingException`.

Each exception includes `ThrottlingReasons`, a collection of individual `ThrottlingReason` containing two key fields to help you identify and understand the throttling:
- **A reason** - A concatenated field following the format `<ResourceType><OperationType><LimitType>`
- **A resource ARN** - The Amazon Resource Name (ARN) of the affected table or index

The reason field follows a consistent patern that helps you understand exactly what's happening:
- **ResourceType** (What is being throttled): `Table` or `Index`
- **OperationType** (What kind of operation): `Read` or `Write`
- **LimitType** (Why the throttling occurred):
  - `KeyRangeThroughputExceeded`: This occurs when a specific partition backing your table or index has consumed read or write capacity exceeding the internal per-partition throughput limits.
  - `ProvisionedThroughputExceeded`: This happens on a provisioned table or global secondary index when the read or write consumption rate has exceeded the provisioned amount.
  - `AccountLimitExceeded`: This happens on an on-demand table or index when the read or write consumption rate has exceeded the maximum consumption rate for a table and its indexes as set at the account level. You can request a raise in this quota.
  - `MaxOnDemandThroughputExceeded`: This happens on an on-demand table or index when the read or write consumption rate has exceeded the user-provided maximum consumption rate configured for the table or index. You can raise this value yourself to any value up to the account limit or set to -1 to indicate no user-provided limit.

The resource ARN identifies exactly which table or index is being throttled:
- For tables: `arn:aws:dynamodb:[region]:[account-id]:table/[table-name]`
- For indexes: `arn:aws:dynamodb:[region]:[account-id]:table/[table-name]/index/[index-name]`

Examples of complete throttling reasons:
- `TableReadProvisionedThroughputExceeded`
- `IndexWriteAccountLimitExceeded`

This helps identify exactly what resource is being throttled, what type of operation caused it, and why the throttling occurred.

#### Example exceptions

##### Example 1: Provisioned capacity exceeded on a GSI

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

In this example, the application receives a `ProvisionedThroughputExceededException` with the reason `IndexWriteProvisionedThroughputExceeded`. Writes to the `OrderDateIndex` are being throttled because the write consumption has exceeded the GSI's configured provisioned write capacity.

##### Example 2: On-demand maximum throughput exceeded

```json
{
    "ThrottlingReasons": [
        {
            "reason": "TableReadMaxOnDemandThroughputExceeded",
            "resource": "arn:aws:dynamodb:us-east-1:123456789012:table/UserSessions"
        }
    ],
    "awsErrorDetails": {
        "errorMessage": "Throughput exceeds the maximum OnDemandThroughput configured on table or index",
        "errorCode": "ThrottlingException",
        "serviceName": "DynamoDB",
        "sdkHttpResponse": {
            "statusText": "Bad Request",
            "statusCode": 400
        }
    }
}
```

In this example, reads from the `UserSessions` table are being throttled because they exceed the configured maximum on-demand throughput limit on the table.

### DynamoDB throttling diagnosis framework

When your application encounters throttling, follow these steps to diagnose and resolve the issue.

#### Step 1 - Analyze the `ThrottlingReason` details

1. Check the **reason** field to identify the specific reason for throttling. The reason details the type of resource throttled (table or index), the type of operation causing the throttling event (read or write), and the limit type that was exceeded (partition, provisioned throughput, account limit).

1. Check the **resource** field to identify which resource (table or GSI) is being throttled.

1. Use this combined information to understand the full context of the throttling issue.

   For example, consider this scenario where you receive the following exception `ProvisionedThroughputExceededException` with a throttling reason `TableWriteKeyRangeThroughputExceeded`. The impacted resource is `arn:aws:dynamodb:us-west-2:123456789012:table/CustomerOrders`.

   This combination informs you that write operations to your `CustomerOrders` table are being throttled. The throttling is occurring at the partition level (not the table level, which would show as `TableWriteProvisionedThroughputExceeded`). The root cause is that you've exceeded the maximum throughput capacity for a specific partition key value or range, indicating a hot partition issue.

   Understanding this relationship between the exception elements helps you implement the appropriate mitigation strategy - in this case, addressing the hot partition rather than increasing the table's overall provisioned capacity.

#### Step 2 - Identify and analyze the related CloudWatch metrics

1. **Identify your metrics:** Each throttling reason in DynamoDB directly corresponds to specific CloudWatch metrics that you can monitor to track and analyze throttling events. You can systematically derive the appropriate CloudWatch metric names from the throttling reason.

1. Match your throttling reason to the corresponding CloudWatch metrics using this reference table:

**Complete throttling reasons and CloudWatch metrics reference**  
<table>
<thead>
  <tr><th>Category</th><th>Throttling reason</th><th>Primary CloudWatch metrics</th></tr>
</thead>
<tbody>
  <tr><td rowspan="4">Provisioned capacity exceeded</td><td>TableReadProvisionedThroughputExceeded</td><td>ReadProvisionedThroughputThrottleEvents</td></tr>
  <tr><td>TableWriteProvisionedThroughputExceeded</td><td>WriteProvisionedThroughputThrottleEvents</td></tr>
  <tr><td>IndexReadProvisionedThroughputExceeded</td><td>ReadProvisionedThroughputThrottleEvents (GSI)</td></tr>
  <tr><td>IndexWriteProvisionedThroughputExceeded</td><td>WriteProvisionedThroughputThrottleEvents (GSI)</td></tr>
  <tr><td rowspan="4">Partition limits exceeded</td><td>TableReadKeyRangeThroughputExceeded</td><td>ReadKeyRangeThroughputThrottleEvents</td></tr>
  <tr><td>TableWriteKeyRangeThroughputExceeded</td><td>WriteKeyRangeThroughputThrottleEvents</td></tr>
  <tr><td>IndexReadKeyRangeThroughputExceeded</td><td>ReadKeyRangeThroughputThrottleEvents (GSI)</td></tr>
  <tr><td>IndexWriteKeyRangeThroughputExceeded</td><td>WriteKeyRangeThroughputThrottleEvents (GSI)</td></tr>
  <tr><td rowspan="4">On-demand maximum exceeded</td><td>TableReadMaxOnDemandThroughputExceeded</td><td>ReadMaxOnDemandThroughputThrottleEvents</td></tr>
  <tr><td>TableWriteMaxOnDemandThroughputExceeded</td><td>WriteMaxOnDemandThroughputThrottleEvents</td></tr>
  <tr><td>IndexReadMaxOnDemandThroughputExceeded</td><td>ReadMaxOnDemandThroughputThrottleEvents (GSI)</td></tr>
  <tr><td>IndexWriteMaxOnDemandThroughputExceeded</td><td>WriteMaxOnDemandThroughputThrottleEvents (GSI)</td></tr>
  <tr><td rowspan="4">Account limits exceeded</td><td>TableReadAccountLimitExceeded</td><td>ReadAccountLimitThrottleEvents</td></tr>
  <tr><td>TableWriteAccountLimitExceeded</td><td>WriteAccountLimitThrottleEvents</td></tr>
  <tr><td>IndexReadAccountLimitExceeded</td><td>ReadAccountLimitThrottleEvents (GSIs)</td></tr>
  <tr><td>IndexWriteAccountLimitExceeded</td><td>WriteAccountLimitThrottleEvents (GSIs)</td></tr>
</tbody>
</table>

   For example, if you received `IndexWriteProvisionedThroughputExceeded`, at a minimum, you should monitor the `WriteProvisionedThroughputThrottleEvents` CloudWatch metric for the specific index identified in the `resource`.

1. Monitor these metrics in CloudWatch to understand the frequency and timing of the throttling events, differentiate between read and write throttling, identify time patterns when throttling increases, and track your capacity utilization trends.

   DynamoDB publishes detailed metrics for each table and global secondary index. The metrics (`ReadThrottleEvents`, `WriteThrottleEvents`, and `ThrottledRequests`) aggregate all throttling events across your table and its indexes.

#### Step 3 - Identify your throttled keys and high access rates using CloudWatch Contributor Insights (for partition-related throttling)

If you identified partition-related issues in Step 1 (such as `KeyRangeThroughputExceeded` errors), CloudWatch Contributor Insights for DynamoDB can help you diagnose which specific keys are driving your traffic and experiencing throttling events in your table or index.

1. Enable CloudWatch Contributor Insights for your throttled table or index based on your `resource`.

   You can choose the *Throttled keys* mode to focus exclusively on the most throttled keys. This mode is ideal for continuous monitoring as it only processes events when throttling occurs. Alternatively, the *Accessed and throttled keys* mode helps you look for patterns in your most accessed keys.

1. Analyze the reports to identify problematic patterns. Look for keys with disproportionately high access or throttling rates, correlate throttling and traffic patterns. You can create integrated dashboards combining Contributor Insights graphs and DynamoDB CloudWatch metrics.

1. If no individual keys show disproportionately high access or throttling rates, key-range throttling might be caused by *unbounded sequential access* across a range of keys rather than a single hot key. When you run continued `Scan` operations, rate-limit the read traffic to stay below the per-partition maximum of 3,000 read units per second for a key range. To achieve higher overall read throughput, use parallel (segmented) scans to distribute read traffic more uniformly across partitions. Similarly, writing items in the same key order in which they are returned by a `Scan` concentrates writes on one key range at a time and can cause key-range throttling when the write rate to that range exceeds 1,000 write units per second. Rate-limit writes to a single key range to stay below that limit.

For detailed information about enabling and using CloudWatch Contributor Insights, see [Using CloudWatch Contributor Insights for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/contributorinsights.html).

#### Step 4 - Determine the appropriate solution

After diagnosing the specific cause of throttling, implement recommended solution based on your specific context. The appropriate solution depends on multiple factors, including your throttling scenario, table's capacity mode, table and key design decisions, access patterns and query efficiency, global and secondary index configuration, and overall system architecture and integration points.

For detailed solutions to address your specific throttling scenarios, see the [DynamoDB throttling resolution guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/troubleshooting-throttling-diagnostics.html) section. This resource provides targeted remediation strategies customized to your particular throttling reason and capacity mode configuration.

#### Step 5 - Monitor your progress

1. Track your CloudWatch metrics that correspond to your throttling scenario.

1. Validate that your mitigation strategies are effective by observing a decrease in throttling events.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "Check the **resourceArn** field"; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (DynamoDB API model, shape `ThrottlingReason`, commit 5f67801 of 2026-11-30) shows the member name `resource` (the ARN of the throttled table or index), as do the example exceptions on https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (retrieved 2026-12-02).
- Corrected from the official docs: the source says "The impacted resourceARN is"; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (DynamoDB API model, shape `ThrottlingReason`, commit 5f67801 of 2026-11-30) shows the member name `resource` (the ARN of the throttled table or index), as do the example exceptions on https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (retrieved 2026-12-02).
- Corrected from the official docs: the source says "identified in the `ResourceArn`"; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (DynamoDB API model, shape `ThrottlingReason`, commit 5f67801 of 2026-11-30) shows the member name `resource` (the ARN of the throttled table or index), as do the example exceptions on https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (retrieved 2026-12-02).
- Corrected from the official docs: the source says "based on your `ResourceARN`"; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (DynamoDB API model, shape `ThrottlingReason`, commit 5f67801 of 2026-11-30) shows the member name `resource` (the ARN of the throttled table or index), as do the example exceptions on https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (retrieved 2026-12-02).
- Source inconsistency: the source says "The metrics (`ReadThrottleEvents`, `WriteThrottleEvents`, and `ThrottledRequests`) aggregate all throttling events across your table and its indexes."; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html (retrieved 2026-12-02) states that "The `TableName` dimension returns the `ReadThrottleEvents` for the table, but not for any global secondary indexes. To view `ReadThrottleEvents` for a global secondary index, you must specify both `TableName` and `GlobalSecondaryIndexName`." (the `WriteThrottleEvents` entry says the same for `WriteThrottleEvents`).

## Related

- [troubleshootingthrottling](./troubleshootingthrottling.md)
- [troubleshooting-throttling-diagnostics](./troubleshooting-throttling-diagnostics.md)
- [troubleshooting](./README.md)
