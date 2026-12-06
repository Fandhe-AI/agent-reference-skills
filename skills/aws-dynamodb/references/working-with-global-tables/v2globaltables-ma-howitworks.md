---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA_HowItWorks.html
---

# How DynamoDB global tables work

## Signature / Usage

Multi-account global tables extend DynamoDB global tables fully managed, serverless, multi-Region, and multi-active capabilities to span multiple AWS accounts. Multi-account global tables replicate data across AWS Regions and accounts, providing the same active-active functionality as same-account global tables. When you write to any replica, DynamoDB replicates the data to all other replicas.

Key differences from same-account global tables include:
- Multi-account replication is supported for multi-Region eventual consistency (MREC) global tables.
- You can only add replicas by starting with a single-Region table. To migrate from a same-account global table, you can disassociate an MREC replica. Disassociation preserves the table and its data. The resulting regional table can serve as the source for a new multi-account global table. For requirements and instructions, see [Disassociating a global table replica](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html).
- Each replica must reside in a separate AWS account. For a multi-account global table with *N* replicas, you must have *N* accounts.
- Multi-account global tables use unified table settings across all replicas by default. All replicas automatically share the same configuration (such as throughput mode and TTL), and unlike same-account global tables, these settings cannot be overridden per replica.
- Customers must provide replication permissions to the DynamoDB global tables service principal in their resource policies.

Multi-account global tables use the same underlying replication technology as same-account global tables. Table settings are replicated automatically across all regional replicas, and customers cannot override or customize settings per replica. This ensures consistent configuration and predictable behavior across multiple AWS accounts participating in the same global table.

Settings in DynamoDB global tables define how a table behaves and how data is replicated across Regions. These settings are configured through DynamoDB control plane APIs during table creation or when adding a new regional replica.

When creating a multi-account global table, customers must set `GlobalTableSettingsReplicationMode = ENABLED` for each regional replica. This ensures that configuration changes made in one Region propagate automatically to all other Regions that participate in the global table.

You can enable settings replication after table creation. This supports the scenario where a table is originally created as a regional table and later upgraded to a multi-account global table.

**Synchronized Settings**

The following table settings are always synchronized across all replicas in a multi-account global table:

> [!NOTE]
> Unlike same-account global tables, multi-account global tables do not allow per-Region overrides for these settings. The only exception is that overrides for read auto-scaling policies (tables and GSIs) are allowed as they are separate external resources.

- Capacity mode (provisioned capacity or on-demand)
- Table provisioned read and write capacity
- Table read and write auto scaling
- Local Secondary Index (LSI) definition
- Global Secondary Index (GSI) definition
- GSI provisioned read and write capacity
- GSI read and write auto scaling
- Streams definition in MREC mode
- Time To Live (TTL)
- Warm Throughput
- On-demand maximum read and write throughput

**Non-Synchronized Settings**

The following settings are not synchronized between replicas and must be configured independently for each replica table in each Region.
- Table Class
- Server-side Encryption (SSE) type
- Point-in-time Recovery
- Server-side Encryption (SSE) KMS Key Id
- Deletion Protection
- Disassociation protection. Manage this setting in the replica's own account and Region. For more information, see [Disassociation protection and requirements](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html#globaltables-disassociate-protection).
- Kinesis Data Streams (KDSD)
- Tags
- Resource Policy
- Table Cloudwatch-Contributor Insights (CCI)
- GSI Cloudwatch-Contributor Insights (CCI)

### Monitoring

Global tables configured for multi-Region eventual consistency (MREC) publish the [`ReplicationLatency`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#ReplicationLatency) metric to CloudWatch. This metric tracks the elapsed time between when an item is written to a replica table, and when that item appears in another replica in the global table. `ReplicationLatency` is expressed in milliseconds and is emitted for every source and destination Region pair in a global table.

Typical `ReplicationLatency` values depends on the distance between your chosen AWS Regions, as well as other variables like workload type and throughput. For example, a source replica in the US West (N. California) (us-west-1) Region has lower `ReplicationLatency` to the US West (Oregon) (us-west-2) Region compared to the Africa (Cape Town) (af-south-1) Region.

An increasing value for `ReplicationLatency` could indicate that updates from one replica are not propagating to other replica tables in a timely manner. In this case, you can temporarily redirect your application's read and write activity to a different AWS Region.

**Handling Replication Latency Issues in Multi-account Global Tables**

If `ReplicationLatency` exceeds 3 hours due to customer-induced issues on a replica table, DynamoDB sends a notification requesting the customer to address the underlying problem. Common customer-induced issues that might prevent replication include:
- Removing required permissions from the replica table's resource policy
- Opting out of an AWS Region that hosts a replica of the multi-account global table
- Denying the table's AWS KMS key permissions required to decrypt data

DynamoDB sends an initial notification within 3 hours of elevated replication latency, followed by a second notification after 20 hours if the issue remains unresolved. If the problem is not corrected within the required time window, DynamoDB will automatically disassociate the replica from the global table. The affected replica will then be converted to a regional table.

### DynamoDB multi-account global tables

Multi-account global tables automatically replicate your DynamoDB table data across multiple AWS Regions and multiple AWS accounts to improve resiliency, isolate workloads at the account level, and apply distinct security and governance controls. Each replica table resides in a distinct AWS account, enabling fault isolation at both the Region and account level. You can also align replicas with your AWS organizational structure. Multi-account global tables provide additional isolation, governance, and security benefits compared to same-account global tables.

Multi-account global tables provide the following benefits:
- Replicate DynamoDB table data automatically across your choice of AWS accounts and Regions
- Enhance security and governance by replicating data across accounts with distinct policies, guardrails, and compliance boundaries
- Improve operational resiliency and account-level fault isolation by placing replicas in separate AWS accounts
- Align workloads by business unit or ownership when using a multi-account strategy
- Simplify cost attribution by billing each replica to its respective AWS account

For more information, see [Benefits of using multiple AWS accounts](https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/benefits-of-using-multiple-aws-accounts.html). If your workloads don't require multi-account replication, or you want simpler replica management with local overrides, you can continue to use same-account global tables.

You can configure multi-account global tables with [Multi-Region eventual consistency (MREC)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html#V2globaltables_HowItWorks.consistency-modes.mrec). Global tables configured for [Multi-Region strong consistency (MRSC)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html#V2globaltables_HowItWorks.consistency-modes.mrsc) do not support the multi-account model.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA.tutorial.html

```bash
aws dynamodb create-table \
    --table-name MusicTable \
    --global-table-source-arn "arn:aws:dynamodb:us-east-2:111122223333:table/MusicTable" \
    --resource-policy file:///tmp/dest-resource-policy.json \
    --global-table-settings-replication-mode ENABLED \
    --region us-east-1
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA_HowItWorks.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA_HowItWorks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-MultiAccount.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-MultiAccount.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "DynamoDB multi-account global tables" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA.tutorial.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the page describes `GlobalTableSettingsReplicationMode` and the borrowed `create-table` command creates a replica with `--global-table-settings-replication-mode ENABLED`.
- Other key-value and NoSQL services are covered by their own skills (for example upstash for Redis and gcp-databases-nosql for Firestore / Bigtable); this skill covers DynamoDB only.

## Related

- [working-with-global-tables](./README.md)
- [globaltables](./globaltables.md)
- [v2globaltables-ma-tutorial](./v2globaltables-ma-tutorial.md)
- [globaltables-ma-security](./globaltables-ma-security.md)
- [globaltables-disassociate](./globaltables-disassociate.md)
