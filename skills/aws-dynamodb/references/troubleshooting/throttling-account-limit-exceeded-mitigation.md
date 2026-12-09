---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html
---

# 3- Account limits exceeded

## Signature / Usage

On-demand tables do not have provisioned capacity levels to manage, but DynamoDB enforces account-level throughput limits to prevent runaway execution and achieve fair resource usage across all customers. These per-table account limits serve as adjustable safeguards, set for each account and Region combination. When your read or write consumption rate exceeds these limits, DynamoDB returns an `AccountLimitExceeded` throttling reason type in the throttling exception. The default per-table account limits automatically apply when tables do not have custom maximum throughput settings configured. You can optionally configure maximum throughput settings for finer cost control and predictability, or request quota increases through the [Quotas in Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html) console if your application requirements exceed the default limits.

### Account limit exceeded mitigation measures

This section provides resolution guidance for account limit throttling scenarios. Before using this guide, make sure you have identified the specific throttling reasons from your application's exception handling, and determined the Amazon Resource Name (ARN) of the affected resource. For information on retrieving throttling reasons and identifying throttled resources, see [DynamoDB throttling diagnosis framework](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html#throttling-diagnosing).

Before diving into specific throttling scenarios, first determine if action is actually needed:
- **Evaluate performance impact:** Check if your application is still meeting its performance requirements despite the throttling. Many applications operate successfully at or near account limits, particularly during bulk operations or data migrations.
- **Review throttling patterns:** If throttling is intermittent and your application handles retries effectively, the current limits might be sufficient for your workload.

If your application performs acceptably even when occasionally hitting account limits, you might choose to simply monitor the situation rather than implementing immediate changes.

If you determine that throttling is causing unacceptable performance issues or reliability concerns, select a specific throttling reason below to find recommended mitigation options:
- [TableReadAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-table-read-account-limit)
- [TableWriteAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-table-write-account-limit)
- [IndexReadAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-index-read-account-limit)
- [IndexWriteAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-index-write-account-limit)

#### TableReadAccountLimitExceeded

**When this occurs**  
Your table's read consumption has exceeded the account-level per-table read throughput quota for your Region. You can monitor the CloudWatch metrics in [Common diagnosis and monitoring](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-exceeded-diagnosis-monitoring) to analyze your throttling event.

**Resolution approach**  
Use the following steps to resolve this throttling:
- **Request quota increases:**

  Request an increase to the per-table read throughput limit (Quota code L-CF0CBE56). For detailed steps on how to submit the request, see [Requesting per-table quota increases](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-request-per-table-quota).

#### TableWriteAccountLimitExceeded

**When this occurs**  
Your table's write consumption has exceeded the account-level per-table write throughput quota for your Region. You can monitor the CloudWatch metrics in [Common diagnosis and monitoring](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-exceeded-diagnosis-monitoring) to analyze your throttling event.

**Resolution approach**  
Use the following steps to resolve this throttling:
- **Request quota increases:** Request an increase to the per-table write throughput limit (Quota code L-AB614373). For detailed steps on how to submit the request, see [Requesting per-table quota increases](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-request-per-table-quota).

#### IndexReadAccountLimitExceeded

**When this occurs**  
The read operations directed at a Global Secondary Index (GSI) consume more throughput than your account's per-table read quota allows in your current AWS Region. The account-level per-table read throughput quota applies collectively to a table and all its GSIs combined. You can monitor the CloudWatch metrics in [Common diagnosis and monitoring](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-exceeded-diagnosis-monitoring) to analyze your throttling event.

**Resolution approach**  
Choose the appropriate resolution based on your account's capacity distribution:
- **Request quota increases:** Request an increase to the per-table read throughput limit (Quota code L-CF0CBE56). For detailed steps on how to submit the request, see [Requesting per-table quota increases](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-request-per-table-quota).
- **Optimize GSI usage:** [Review GSI design and query patterns](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-optimize-gsi-projections) to reduce unnecessary read capacity consumption.

#### IndexWriteAccountLimitExceeded

**When this occurs**  
Write operations to your base table generate corresponding updates to a GSI that collectively exceed the account-level per-table write throughput quota for your AWS Region. Every write to a base table item that contains attributes indexed by a GSI trigger a corresponding write operation to that GSI. These combined write operations count toward your per-table write throughput quota. You can monitor the CloudWatch metrics in [Common diagnosis and monitoring](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-exceeded-diagnosis-monitoring) to analyze the patterns and timing of these throttling events and identify which operations are causing the excessive GSI write activity.

**Resolution approach**  
Choose the appropriate resolution based on your account's capacity distribution:
- **Request quota increases:** Request an increase to the [per-table write throughput limit](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-request-per-table-quota) (Quota code L-AB614373) to accommodate higher GSI write traffic from base table operations. The per-table write throughput quota applies to the entire table, including all of its GSIs. For detailed steps on how to submit the request, see [Requesting per-table quota increases](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-request-per-table-quota).
- **Optimize GSI projections:** [Review GSI projections and design](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#account-limit-optimize-gsi-projections) to reduce write volume to GSIs.

### Common diagnosis and monitoring

When troubleshooting account limit exceeded throttling events, several CloudWatch metrics can help identify whether you're hitting per-table or account-wide limits and understand your capacity distribution patterns.

**Essential CloudWatch metrics**  
Monitor these key metrics to diagnose account limit throttling:
- **Account limit throttling events:** [`ReadAccountLimitThrottleEvents`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#ReadAccountLimitThrottleEvents) and [`WriteAccountLimitThrottleEvents`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#WriteAccountLimitThrottleEvents) track when requests are throttled due to account-level limits. [`ReadThrottleEvents`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#ReadThrottleEvents) and [`WriteThrottleEvents`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#WriteThrottleEvents) track when any read or write requests exceed the provisioned capacity.
- **Capacity consumption by resource:** [`ConsumedReadCapacityUnits`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#ConsumedReadCapacityUnits) and [`ConsumedWriteCapacityUnits`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#ConsumedWriteCapacityUnits) for each table and GSI show individual resource usage.
- **Account-wide consumption:** Use CloudWatch metric math expressions to sum consumed capacity across all tables and GSIs to monitor total account usage.

### Resolution procedures

#### Requesting per-table quota increases

If your applications need to operate beyond the current per-table throughput limits, you should submit a quota increase request using the procedure below. Each DynamoDB table in your AWS account (together with all its associated GSIs) is subject to these throughput quotas within a specific Region. These quotas represent the maximum read or write capacity that any individual table and its GSIs can collectively consume. They apply independently to each table rather than as an aggregate across all tables in your account.

Optionally, you can also set lower limits on a per-table or per-GSI basis by configuring their maximum on-demand throughput settings.

1. Identify the specific quota that needs to be increased:
   - **Per-table read throughput limit** (Quota code L-CF0CBE56): Default 40,000 RCUs per table
   - **Per-table write throughput limit** (Quota code L-AB614373): Default 40,000 WCUs per table

1. Use the [AWS Service Quotas console](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html) to request an increase:
   - Navigate to the DynamoDB service in Service Quotas
   - Find the appropriate quota using the quota code
   - Request an increase based on your projected peak usage

1. Provide justification for the increase, including:
   - Current usage patterns and peak traffic requirements
   - Business justification for the increased capacity
   - Timeline for when the increased capacity is needed

> [!NOTE]
> Quota increases typically take 24-48 hours to process. Plan your requests accordingly and consider temporary mitigation strategies while waiting for approval.

#### Optimizing GSI projections and design

Optimize your Global Secondary Index (GSI) projections and design to reduce capacity consumption and improve performance.

**Selective projection strategies**  
If your queries only need to access a few attributes, projecting only those attributes reduces the amount of data written to the GSI when base table items change. For details on projection types, see [Projections for Global Secondary Indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html#GSI.Projections).

1. Analyze query patterns: Review your application's query patterns to identify which attributes are actually accessed through the GSI.

1. Use selective projections: Only project attributes that are actually needed in queries to reduce write volume.

1. Consider `KEYS_ONLY`: If your queries only need the key attributes, use `KEYS_ONLY` projection to minimize write volume.

1. Balance read vs. write trade-offs: Projecting fewer attributes reduces write capacity consumption but might require additional base table reads.

**Sparse GSI implementation**  
Sparse GSIs contain only items that have the indexed attribute, rather than all items from your base table. This reduces partition density and improves performance when you frequently query specific subsets of data.

1. Design GSIs that only include items with specific attribute values.

1. Implement conditional indexing by only setting the GSI partition key attribute on items that should be indexed.

1. Use composite keys in sparse GSIs (e.g., status\#timestamp) to further distribute traffic within the subset of indexed items.

For more information about implementing these strategies, see [Best Practices for Using Secondary Indexes in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes.html).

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

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (retrieved 2026-12-02; guide Document history latest entry 2026-11-20): an example `ThrottlingReasons` exception (`IndexWriteProvisionedThroughputExceeded` on a global secondary index) from the "Diagnosing throttling" page of the same Troubleshooting category; this page has no code of its own.
- Source inconsistency: the source says the per-table quota applies to a table and all its GSIs "combined" / "collectively". The `servicequotas` page of this skill (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html, retrieved 2026-12-02) states that for on-demand tables the table-level quota is the maximum available for the table or for any individual GSI within that table, so the quota applies separately to the table and to each GSI and is not a limit on their summed consumption.

## Related

- [throttling-provisioned-capacity-exceeded-mitigation](./throttling-provisioned-capacity-exceeded-mitigation.md)
- [throttling-ondemand-capacity-exceeded-mitigation](./throttling-ondemand-capacity-exceeded-mitigation.md)
- [troubleshooting](./README.md)
