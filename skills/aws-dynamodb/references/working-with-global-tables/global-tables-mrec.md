---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrec.html
---

# Multi-Region eventual consistency (MREC)

## Signature / Usage

Amazon DynamoDB global tables with multi-Region eventual consistency (MREC) asynchronously replicate changes between AWS Regions. Applications can read from and write to each MREC replica independently. MREC is the default consistency mode for new global tables.

Choose MREC when your application requires lower write latency and can tolerate replication delay between Regions. For capacity, settings that apply to both modes, and common management behavior, see [How DynamoDB global tables work](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html).

### How MREC replication works

When an application writes to an MREC replica, DynamoDB asynchronously copies that change to the other replicas, typically within a second or less. If one replica becomes unavailable, changes that have not reached it are replicated after it recovers. A replica can temporarily contain an older version of an item than another replica.

If the same item is changed concurrently in different Regions, DynamoDB resolves the conflict using the item version with the latest internal timestamp (last writer wins). Conflict resolution applies to the entire item, not to individual attributes. The replicas eventually converge to the winning version, which is the write with the latest timestamp.

Strongly consistent reads return the latest item version available in the Region receiving the request. They might not include a write recently accepted in another Region. Conditional writes also evaluate their conditions against the local version of the item.

### Regions and replica management

MREC global tables can have replicas in any Region where DynamoDB is available, subject to [AWS partition](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/partitions.html) boundaries. You can add replicas to an existing MREC global table or remove replicas that are no longer needed. Adding a replica does not change the request latency profile of existing replicas.

Deleting an MREC replica removes its table and data. To stop replication without deleting the table, you can disassociate the replica and continue using it as a single-Region table. For requirements, see [Disassociating a global table replica](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html).

If you disable an AWS Region containing a global table replica, DynamoDB permanently converts the replica to a single-Region table 20 hours after that Region is disabled. Review the impact on replication before disabling a participating Region.

For instructions to create an MREC global table, see [Creating a global table configured for MREC](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html#V2creategt_mrec) in [Tutorials: Creating global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html).

### Time to Live (TTL)

MREC supports [TTL](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html) deletion. DynamoDB synchronizes the TTL setting across replicas. When TTL deletes an item in one Region, DynamoDB replicates the deletion to the other replicas. The initial TTL deletion does not consume write capacity in its source Region. Each replicated deletion consumes write capacity in the destination Region and is billed there. Provisioned replicas can throttle when application writes and replicated TTL deletions exceed provisioned write capacity.

### DynamoDB Streams

MREC uses [DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html) to replicate changes. Streams are enabled by default on each MREC replica and cannot be disabled. Changes made rapidly to one item can be combined into a single replicated write. As a result, the Streams records at different replicas might not be identical.

Stream records preserve the order of changes to the same item. The relative order of changes to different items can vary between replicas. To process changes that originate in a particular Region, you can store the originating Region in an item attribute and filter stream records based on that attribute, including with Lambda event filters.

### Transactions

MREC supports [`TransactWriteItems`](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactWriteItems.html) and [`TransactGetItems`](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactGetItems.html). A transaction is atomic in the Region where the request is submitted. Transactional writes are not replicated as one atomic group to other Regions. While replication is in progress, a read from another replica can return only some of the changes made by a committed transaction.

For example, if a transaction in US East (Ohio) modifies two items, a read in US West (Oregon) might temporarily return only one of those modifications. Both changes are replicated after the transaction commits in the source Region.

### Monitoring and Regional recovery

MREC publishes the [`ReplicationLatency`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#ReplicationLatency) CloudWatch metric for each source and destination Region pair. The metric measures the time between writing an item in one replica and that change appearing in another. Monitor replication latency with application request latency, throttling, and errors.

When replication latency increases, updates might not be reaching other replicas promptly. An isolated MREC replica can still accept local writes. If the application shifts traffic to another Region before all changes are replicated, some acknowledged writes from the original Region might not be present in the destination replica. The recovery point objective (RPO) depends on replication delay.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html

```bash
# Step 2: Create an identical MusicTable table in US East (N. Virginia)
aws dynamodb update-table --table-name MusicTable --cli-input-json \
'{
  "ReplicaUpdates":
  [
    {
      "Create": {
        "RegionName": "us-east-1"
      }
    }
  ]
}' \
--region us-east-2
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrec.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrec.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the page describes MREC replica management and the borrowed `update-table` command adds a replica to an MREC global table.

## Related

- [working-with-global-tables](./README.md)
- [v2globaltables-howitworks](./v2globaltables-howitworks.md)
- [global-tables-mrsc](./global-tables-mrsc.md)
- [v2globaltables-tutorial](./v2globaltables-tutorial.md)
- [globaltables-disassociate](./globaltables-disassociate.md)
