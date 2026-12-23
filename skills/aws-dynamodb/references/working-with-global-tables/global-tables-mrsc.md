---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.html
---

# Multi-Region strong consistency (MRSC)

## Signature / Usage

Amazon DynamoDB global tables with multi-Region strong consistency (MRSC) provide strongly consistent reads across AWS Regions and a recovery point objective (RPO) of zero for acknowledged writes. Your application can read from and write to any replica of the global table.

Choose MRSC when your application requires strongly consistent reads across Regions or zero RPO for acknowledged writes and can tolerate higher write and strongly consistent read latency than MREC. When you convert an existing single-Region table to MRSC, the table takes on MRSC's higher write and strongly consistent read latency within minutes of the request, and it keeps that latency after conversion completes. For capacity, settings that apply to both modes, and common management behavior, see [How DynamoDB global tables work](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html).

### Configuration options

An MRSC global table must have exactly three participating AWS Regions. You can configure either of the following:

- **Three replicas.** Each participating Region contains a replica table in your AWS account. Applications can read from and write to all three replicas.
- **Two replicas and a witness.** Two Regions contain replica tables in your account. DynamoDB owns and manages a witness in the third Region. The witness stores replicated write data, but applications cannot read from or write to it.

You choose the replica and witness Regions when creating the MRSC configuration. The witness does not appear as a table in your account. Use [`DescribeTable`](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTable.html) to see whether a witness is configured and to inspect its Region and status.

### Supported Regions

You can select any three of the following 15 Regions, including combinations that span continents.

| AWS Region | Region code |
| --- | --- |
| US East (N. Virginia) | us-east-1 |
| US East (Ohio) | us-east-2 |
| US West (Oregon) | us-west-2 |
| Canada (Central) | ca-central-1 |
| Europe (Ireland) | eu-west-1 |
| Europe (London) | eu-west-2 |
| Europe (Paris) | eu-west-3 |
| Europe (Frankfurt) | eu-central-1 |
| Europe (Stockholm) | eu-north-1 |
| Europe (Spain) | eu-south-2 |
| Asia Pacific (Tokyo) | ap-northeast-1 |
| Asia Pacific (Seoul) | ap-northeast-2 |
| Asia Pacific (Osaka) | ap-northeast-3 |
| Asia Pacific (Mumbai) | ap-south-1 |
| Asia Pacific (Singapore) | ap-southeast-1 |

### How MRSC replication works

DynamoDB synchronously replicates each item change to at least one other participating Region before returning a successful write response. Strongly consistent reads from any replica return the latest version of an item, regardless of where it was written. Conditional writes evaluate their conditions against the latest version of the item.

Reads are eventually consistent by default, even for MRSC. To request strongly consistent reads, set `ConsistentRead` to true on supported table read operations. For more information, see [DynamoDB read consistency](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html).

MRSC uses a transaction log across its participating Regions. A write is added to the log, and the log is synchronously replicated. Regions with replica tables apply changes from the log to table storage. A witness Region stores log data but does not have a replica table.

A write might fail with `ReplicatedWriteConflictException` if another Region is already modifying the same item. You can retry the write after the conflicting modification completes.

### Encryption in witness Regions

DynamoDB uses envelope encryption to protect write data in the transaction log. Data keys encrypt write data before DynamoDB appends it to the log. AWS Key Management Service (AWS KMS) keys configured for the replicas protect the hierarchy of data keys.

You configure encryption in Regions that contain replica tables. You do not configure a KMS key for the witness Region, and the KMS keys configured for the replicas are not transmitted to or stored in that Region. The witness stores encrypted log data but does not have the keys required to decrypt it.

Replicas in the global table must use the same KMS key type: AWS owned, AWS managed, or customer managed. Keep the key access needed for replication available. For details, see [DynamoDB global tables security](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-security.html).

### Latency and Regional availability

Writes and strongly consistent reads require cross-Region communication. Request latency depends on the participating Regions and network conditions between them. Greater round-trip latency can increase write and strongly consistent read latency; eventually consistent reads do not require the same additional cross-Region coordination.

An active MRSC replica can process writes and strongly consistent reads when it can communicate with at least one other participating Region containing a replica or witness. Without that communication, it can serve only eventually consistent reads. If application processing is interrupted in one Region, route traffic to another available replica.

When an unavailable Region returns, DynamoDB catches its replica up automatically. Until catch-up finishes, writes and strongly consistent reads to that replica fail with a retryable server error, while eventually consistent reads can return the data already available there. Retry those requests or route them to another replica until catch-up completes. Other healthy replicas continue serving requests normally. For more information, see [Error handling with DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.Errors.html).

### Fault injection testing

Use [AWS Fault Injection Service](https://docs.aws.amazon.com/fis/latest/userguide/) (AWS FIS) to test Regional impairments by simulating isolation of a selected replica, including pausing replication to and from that replica. For supported actions and permissions, see [DynamoDB global tables actions reference](https://docs.aws.amazon.com/fis/latest/userguide/fis-actions-reference.html#dynamodb-actions-reference).

During an MRSC experiment, eventually consistent reads remain available, but table-settings updates, such as changes to billing mode or throughput, are blocked. The CloudWatch [`FaultInjectionServiceInducedErrors`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#FaultInjectionServiceInducedErrors) metric helps identify errors caused by the experiment. For setup, see [Planning your AWS FIS experiments](https://docs.aws.amazon.com/fis/latest/userguide/getting-started-planning.html).

### Feature support and limitations

MRSC does not use DynamoDB Streams for replication, and Streams are not enabled by default. When you enable Streams, updates to the same item appear in the same order across replica streams.

The following table summarizes feature support for MRSC global tables.

| Feature | MRSC behavior |
| --- | --- |
| Time to Live (TTL) | Not supported |
| Local secondary indexes (LSIs) | Not supported |
| Transactions (TransactWriteItems, TransactGetItems) | Not supported |
| Global secondary indexes (GSIs) | Supported; reads from GSIs are eventually consistent. For more information, see [Using Global Secondary Indexes in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html). |
| Vector indexes | Supported on on-demand tables. Vector indexing is asynchronous, including on MRSC global tables. For more information, see [Using vector indexes with global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchGlobalTables.html). |

### Converting a single-Region table to MRSC

You can convert an existing single-Region DynamoDB table to an MRSC global table, whether it is empty or contains data. DynamoDB retains the original table, creates the new replicas, and copies the existing data. You do not need to create a replacement table or move application traffic.

From the original table's Region, call `UpdateTable` with `MultiRegionConsistency=STRONG` and request either two new replicas or one replica and a witness. You cannot convert an existing MREC global table directly to MRSC. To convert one of its replicas to MRSC, first return that replica to a single-Region table, then convert the single-Region table to MRSC. You cannot add replicas to an existing MRSC global table.

Adding replicas to a table that contains data incurs restore charges in the new replica Regions. Global-table writes and storage are billed in each replica Region. A witness does not incur replicated write-unit, storage, or replication data-transfer charges.

#### Before you begin

Before converting an existing single-Region table to MRSC, complete the following checks. These requirements apply whether the table is empty or contains data.

- **Table status.** Confirm that the table is `ACTIVE`.
- **Time to Live (TTL).** Confirm that TTL is disabled. MRSC does not support TTL.
- **Indexes.** Confirm that the table has no local secondary indexes (LSIs). Global secondary indexes (GSIs) are supported.
- **Transactions.** Ensure that the application does not issue `TransactWriteItems` or `TransactGetItems` requests against the table. MRSC does not support these operations. If DynamoDB detects an in-flight transaction when conversion starts, it rolls back the conversion.
- **Permissions and quotas.** Verify IAM permissions, AWS KMS key access, and throughput quotas for all participating Regions. Creating a witness also requires `dynamodb:CreateGlobalTableWitness`. See [Quotas in Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html).

**Application testing.** Before converting a production table, test the application on an MRSC configuration using the intended Regions. Include representative traffic, peak writes, timeouts, retries, downstream services, and Regional impairments. Verify that the application meets its latency and availability requirements.

#### During conversion

The original table continues serving non-transactional reads and writes. Within a few minutes after DynamoDB accepts the conversion request, the original table adopts the higher write and strongly consistent read latency of the selected MRSC configuration. This latency profile remains in effect after conversion completes.

> [!IMPORTANT]
> An early increase in latency does not mean conversion is complete. The new replicas cannot serve application requests or act as failover destinations until they are `ACTIVE`. Do not rely on the completed configuration's zero-RPO Regional failover guarantees before the replicas are ready.

DynamoDB continues copying data and preparing the new replicas. This can take hours depending on table size and write activity. Monitor application availability, end-to-end latency, timeouts, and errors throughout conversion.

Use `DescribeTable` to monitor conversion. The original table's `TableStatus` can change between `UPDATING` and `ACTIVE` while conversion is in progress, so `ACTIVE` alone does not indicate completion. Check `ReplicaStatus` for the new replicas and `WitnessStatus` under `GlobalTableWitnesses` for a witness.

#### Stopping an in-progress conversion

You can stop conversion from the start while the new replicas are `CREATING`. Use `UpdateTable` in the original table's Region to delete all newly added replicas and any witness in the same request. DynamoDB removes the new replication configuration and leaves the original single-Region table and its data intact.

If conversion fails, DynamoDB removes partially created replicas and any witness and leaves the original table regional. Resolve the underlying permissions, KMS, or other reported failure before retrying.

For console and AWS CLI instructions, including converting a table that contains data and stopping an in-progress conversion, see [Creating a global table configured for MRSC](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html#create-gt-mrsc) in [Tutorials: Creating global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html).

#### Modifying a completed MRSC configuration

You cannot add another replica to an existing MRSC global table or delete only one replica or witness. To return the original table to single-Region operation, use `UpdateTable` to delete both other replicas, or the other replica and witness. This deletes the replica tables and their data. It is separate from stopping an in-progress conversion.

#### Monitoring and replica settings

Monitor application health, DynamoDB request latency, errors, and throttling in each replica Region. MRSC does not publish the `ReplicationLatency` metric. CloudWatch Contributor Insights information is reported only in the Region where an operation occurred. For request metrics, see [DynamoDB metrics and dimensions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html).

MRSC supports provisioned and on-demand capacity modes. All replicas use the same capacity mode. Replication consumes write capacity; provisioned replicas can throttle when application and replication writes together exceed provisioned capacity. Streams settings and Contributor Insights enablement are configured per replica. Other shared and replica-specific settings are described in [How DynamoDB global tables work](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html

```bash
aws dynamodb update-table \
    --table-name MusicTable \
    --replica-updates '[{"Create": {"RegionName": "us-east-1"}}]' \
    --global-table-witness-updates '[{"Create": {"RegionName": "us-west-2"}}]' \
    --multi-region-consistency STRONG \
    --region us-east-2
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the page describes MRSC configuration and conversion, and the borrowed `update-table` command adds a replica and a witness with `--multi-region-consistency STRONG`.

## Related

- [working-with-global-tables](./README.md)
- [v2globaltables-howitworks](./v2globaltables-howitworks.md)
- [global-tables-mrec](./global-tables-mrec.md)
- [v2globaltables-tutorial](./v2globaltables-tutorial.md)
- [globaltables-security](./globaltables-security.md)
- [global-tables-billing](./global-tables-billing.md)
