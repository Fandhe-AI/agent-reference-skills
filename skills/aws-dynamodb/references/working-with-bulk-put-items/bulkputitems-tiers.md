---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Tiers.html
---

# Performance tiers

## Signature / Usage

Bulk put items offers two performance tiers at different price points. Accelerated provides a higher throughput target than Standard, which allows an operation to complete faster. You specify the tier when you start the operation by setting the [PerformanceTier](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_StartBulkPutItems.html#DDB-StartBulkPutItems-request-PerformanceTier) parameter to `STANDARD` or `ACCELERATED`. If you do not specify a tier, the operation defaults to `STANDARD`.

> [!NOTE]
> Bulk put items operations write as fast as your [table scale](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/warm-throughput.html) will accommodate, so for either performance tier, your table may need to scale further to reach optimal performance. If an operation needs more throughput to reach optimal performance, DynamoDB scales the table while it runs. As a result, the first few operations can take longer than subsequent ones. We recommend that you run multiple operations to establish a performance baseline for your given workload, which is shaped by your item size, key distribution, and indexes.

### Standard performance tier

**Standard** is the default and the right choice for most bulk put items operations. It is an option designed to optimize costs, suited to operations where completion time is flexible. Common use cases include background population of existing tables and periodic data enrichment. The Standard performance tier is available in all commercial AWS Regions and in the AWS GovCloud (US) Regions.

### Accelerated performance tier

**Accelerated** is designed for workloads where completion time is more rigid and targets higher throughput than Standard, so large operations can finish faster. Common use cases include data migrations, recovery scenarios that must finish quickly, and recurring bulk put items operations that must finish within a time window.

The Accelerated performance tier is available in the following AWS Regions: US East (N. Virginia), US East (Ohio), US West (N. California), US West (Oregon), Africa (Cape Town), Asia Pacific (Hong Kong), Asia Pacific (Tokyo), Asia Pacific (Seoul), Asia Pacific (Mumbai), Asia Pacific (Hyderabad), Asia Pacific (Singapore), Asia Pacific (Sydney), Asia Pacific (Melbourne), Canada (Central), Europe (Ireland), Europe (London), Europe (Frankfurt), Europe (Zurich), Europe (Milan), Europe (Spain), Europe (Stockholm), South America (São Paulo), AWS GovCloud (US-West).

The following table shows estimated completion times for the Accelerated performance tier in supported AWS Regions. Actual times depend on the factors described following the table.

| Number of 1 KB items written | Estimated completion time |
| --- | --- |
| 10 million | Less than 10 minutes |
| 100 million | Less than 1 hour |
| 1 billion | 2–4 hours |

These estimates assume the following conditions:
- A well-scaled table
- Writes uniformly distributed across a high-cardinality partition key space
- No global secondary indexes (GSIs) or local secondary indexes (LSIs)
- Input split across multiple similarly sized S3 objects

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Requesting.html

```
aws dynamodb start-bulk-put-items \
    --table-name MusicCollection \
    --input-s3-configuration '{
        "S3Bucket": "amzn-s3-demo-bucket",
        "S3KeyPrefix": "daily/",
        "InputFormat": "DYNAMODB_JSON",
        "InputCompressionType": "NONE"
    }' \
    --output-s3-configuration '{
        "OutputType": ["ERROR"],
        "S3Bucket": "amzn-s3-demo-bucket1",
        "S3KeyPrefix": "bulk-put-items-output/"
    }' \
    --performance-tier STANDARD
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Tiers.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Tiers.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Requesting.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it is an AWS CLI StartBulkPutItems call, the operation this page's topic belongs to.

## Related

- [working-with-bulk-put-items](./README.md)
- [bulkputitems-howitworks](./bulkputitems-howitworks.md)
- [bulkputitems-format](./bulkputitems-format.md)
- [bulkputitems-requesting](./bulkputitems-requesting.md)
- [bulkputitems-output](./bulkputitems-output.md)
- [bulkputitems-considerations](./bulkputitems-considerations.md)
- [bulkputitems-bestpractices](./bulkputitems-bestpractices.md)
- [secondaryindexes](./secondaryindexes.md)
- [gsi](./gsi.md)
- [gsi-designpattern-multiattributekeys-1](./gsi-designpattern-multiattributekeys-1.md)
- [gsi-designpattern-multiattributekeys-2](./gsi-designpattern-multiattributekeys-2.md)
- [gsi-onlineops](./gsi-onlineops.md)
- [gsi-onlineops-violationdetection](./gsi-onlineops-violationdetection.md)
- [lsi](./lsi.md)
