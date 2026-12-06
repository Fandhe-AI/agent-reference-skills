# working-with-bulk-put-items

| Name | Description | Path |
| --- | --- | --- |
| Working with bulk put items | Overview of how DynamoDB bulk put items loads data from Amazon S3 into an existing table. | [bulkputitems-howitworks.md](./bulkputitems-howitworks.md) |
| Performance tiers | Bulk put items offers two performance tiers at different price points: Standard and Accelerated. | [bulkputitems-tiers.md](./bulkputitems-tiers.md) |
| Amazon S3 input formats for bulk put items | Input file formats and per-item condition expressions for DynamoDB bulk put items. | [bulkputitems-format.md](./bulkputitems-format.md) |
| Running a bulk put items operation | Learn how to start, monitor, list, and cancel DynamoDB bulk put items operations using the AWS CLI and AWS SDKs. | [bulkputitems-requesting.md](./bulkputitems-requesting.md) |
| Bulk put items output and reconciliation | Understand the DynamoDB bulk put items output report, output types, and how to reconcile results using Amazon S3 report files. | [bulkputitems-output.md](./bulkputitems-output.md) |
| Bulk put items considerations, quotas, and permissions | Learn about Amazon DynamoDB bulk put items quotas, IAM permissions, feature interactions, concurrency limits, table state requirements, and unsupported configurations. | [bulkputitems-considerations.md](./bulkputitems-considerations.md) |
| Best practices for bulk put items in DynamoDB | Follow these best practices to get faster, more reliable results when you use bulk put items to load data from Amazon S3 into an existing DynamoDB table. | [bulkputitems-bestpractices.md](./bulkputitems-bestpractices.md) |
| Improving data access with secondary indexes in DynamoDB | Overview of global and local secondary indexes for querying data by alternate keys. | [secondaryindexes.md](./secondaryindexes.md) |
| Using Global Secondary Indexes in DynamoDB | How global secondary indexes work, with alternate partition and sort keys. | [gsi.md](./gsi.md) |
| Multi-attribute keys pattern (part 1 of 2) | Use multi-attribute keys in global secondary indexes to create composite keys from multiple attributes without manual concatenation. | [gsi-designpattern-multiattributekeys-1.md](./gsi-designpattern-multiattributekeys-1.md) |
| Multi-attribute keys pattern (part 2 of 2) | Use multi-attribute keys in global secondary indexes to create composite keys from multiple attributes without manual concatenation. | [gsi-designpattern-multiattributekeys-2.md](./gsi-designpattern-multiattributekeys-2.md) |
| Managing Global Secondary Indexes in DynamoDB | Create, modify, and delete global secondary indexes online in Amazon DynamoDB. | [gsi-onlineops.md](./gsi-onlineops.md) |
| Detecting and correcting index key violations in DynamoDB | Detect and correct violations in Amazon DynamoDB secondary indexes. | [gsi-onlineops-violationdetection.md](./gsi-onlineops-violationdetection.md) |
| Local secondary indexes | How local secondary indexes provide an alternate sort key on the same partition key. | [lsi.md](./lsi.md) |
