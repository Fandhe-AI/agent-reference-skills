---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/troubleshooting-throttling-diagnostics.html
---

# DynamoDB throttling resolution guide

## Signature / Usage

This section provides targeted resolution guidance for each specific throttling reason that DynamoDB might return. Each entry includes suggested resolution approaches based on best practices and corresponding CloudWatch metrics to monitor.

DynamoDB implements 16 distinct throttling reasons across four main categories. Use the throttling reasons from your application's exception to navigate directly to the relevant guidance.

### Key range throughput exceeded (hot partitions)

These throttling reasons occur when individual partitions exceed their throughput limits, affecting both provisioned and on-demand modes:
- [TableReadKeyRangeThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-key-range-limit-exceeded-mitigation.html#throttling-table-read-keyrange)
- [TableWriteKeyRangeThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-key-range-limit-exceeded-mitigation.html#throttling-table-write-keyrange)
- [IndexReadKeyRangeThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-key-range-limit-exceeded-mitigation.html#throttling-index-read-keyrange)
- [IndexWriteKeyRangeThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-key-range-limit-exceeded-mitigation.html#throttling-index-write-keyrange)

### Provisioned throughput exceeded

These throttling reasons occur when consumption rates exceed provisioned capacity limits in provisioned mode:
- [TableReadProvisionedThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-provisioned-capacity-exceeded-mitigation.html#throttling-table-read-provisioned)
- [TableWriteProvisionedThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-provisioned-capacity-exceeded-mitigation.html#throttling-table-write-provisioned)
- [IndexReadProvisionedThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-provisioned-capacity-exceeded-mitigation.html#throttling-index-read-provisioned)
- [IndexWriteProvisionedThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-provisioned-capacity-exceeded-mitigation.html#throttling-index-write-provisioned)

### Account limits exceeded

These throttling reasons occur when consumption rates exceed account-level throughput quotas in your AWS Region:
- [TableReadAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-table-read-account-limit)
- [TableWriteAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-table-write-account-limit)
- [IndexReadAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-index-read-account-limit)
- [IndexWriteAccountLimitExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-account-limit-exceeded-mitigation.html#throttling-index-write-account-limit)

### On-demand maximum throughput exceeded

These throttling reasons occur when consumption rates exceed configured maximum throughput limits in on-demand mode:
- [TableReadMaxOnDemandThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-ondemand-capacity-exceeded-mitigation.html#throttling-diagnostic-table-read-max-ondemand)
- [TableWriteMaxOnDemandThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-ondemand-capacity-exceeded-mitigation.html#throttling-diagnostic-table-write-max-ondemand)
- [IndexReadMaxOnDemandThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-ondemand-capacity-exceeded-mitigation.html#throttling-diagnostic-index-read-max-ondemand)
- [IndexWriteMaxOnDemandThroughputExceeded](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-ondemand-capacity-exceeded-mitigation.html#throttling-diagnostic-index-write-max-ondemand)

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

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/troubleshooting-throttling-diagnostics.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/troubleshooting-throttling-diagnostics.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/throttling-diagnosing-workflow.html (retrieved 2026-12-02; guide Document history latest entry 2026-11-20): an example `ThrottlingReasons` exception (`IndexWriteProvisionedThroughputExceeded` on a global secondary index) from the "Diagnosing throttling" page of the same Troubleshooting category; this page has no code of its own.

## Related

- [throttling-diagnosing-workflow](./throttling-diagnosing-workflow.md)
- [throttling-key-range-limit-exceeded-mitigation](./throttling-key-range-limit-exceeded-mitigation.md)
- [troubleshooting](./README.md)
