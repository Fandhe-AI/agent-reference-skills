---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html
---

# DynamoDB throughput capacity

## Signature / Usage

This section provides an overview of the two throughput modes available for your DynamoDB table and considerations in selecting the appropriate capacity mode for your application. A table’s throughput mode determines how the capacity of a table is managed. Throughput mode also determines how you're charged for the read and write operations on your tables. In Amazon DynamoDB, you can choose between **on-demand mode** and **provisioned mode** for your tables to accommodate different workload requirements.

### On-demand mode

Amazon DynamoDB on-demand mode is a serverless throughput option that simplifies database management and automatically scales to support customers' most demanding applications. DynamoDB on-demand enables you to create a table without worrying about capacity planning, monitoring usage, and configuring scaling policies. DynamoDB on-demand offers pay-per-request pricing for read and write requests so that you only pay for what you use. For on-demand mode tables, you don't need to specify how much read and write throughput you expect your application to perform.

On-demand mode is the default and recommended throughput option for most DynamoDB workloads. DynamoDB handles all aspects of throughput management and scaling to support workloads that can start small and scale to millions of requests per second. You can read and write to your DynamoDB tables as needed without managing throughput capacity on the table. For more information, see [DynamoDB on-demand capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode.html).

### Provisioned mode

In provisioned mode, you must specify the number of reads and writes per second that you require for your application. You'll be charged based on the hourly read and write capacity you have provisioned, not how much of that provisioned capacity you actually consumed. This helps you govern your DynamoDB use to stay at or below a defined request rate in order to obtain cost predictability.

You can choose to use provisioned capacity if you have steady workloads with predictable growth, and if you can reliably forecast capacity requirements for your application. For more information, see [DynamoDB provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html).

### DynamoDB reads and writes

DynamoDB reads and writes refer to the operations that retrieve data from a table (reads) and insert, update, or delete data in a table (writes). When you work with DynamoDB, it's essential to understand the concepts of reads and writes, because they directly impact the performance and cost of your application.

This topic provides details about the different types of read consistency that apply to DynamoDB. This topic also describes the unit consumption for different read and write operations that you might perform.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```
aws dynamodb create-table \
    --table-name TestTable \
    --attribute-definitions \
        AttributeName=pk,AttributeType=N \
        AttributeName=sk,AttributeType=N \
    --key-schema \
        AttributeName=pk,KeyType=HASH \
        AttributeName=sk,KeyType=RANGE \
    --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ddb-reads-writes.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ddb-reads-writes.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "DynamoDB reads and writes" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page explains on-demand and provisioned throughput modes and the borrowed `create-table` command sets `--provisioned-throughput` for a provisioned-mode table.
- Omitted from the source: the Topics link lists are omitted.

## Related

- [overview](./README.md)
- [introduction](./introduction.md)
- [migration-guide](./migration-guide.md)
- [gettingstarteddynamodb](./gettingstarteddynamodb.md)
- [dax](./dax.md)
- [data-modeling](./data-modeling.md)
