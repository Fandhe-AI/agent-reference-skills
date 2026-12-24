---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-global-table-design.html
---

# Using DynamoDB global tables

## Signature / Usage

Global tables build on Amazon DynamoDB’s global footprint to provide you with a fully managed, multi-Region, and multi-active database that can deliver fast and local, read and write performance for massively scaled, global applications. Global tables replicate your DynamoDB tables automatically across your choice of AWS Regions. No application changes are required because global tables use existing DynamoDB APIs. There are no upfront costs or commitments for using global tables, and you pay only for the resources you use.

This guide explains how to use DynamoDB global tables effectively. It provides key facts about global tables, explains the feature’s primary use cases, describes the two consistency modes, introduces a taxonomy of three different write models you should consider, walks through the four main request routing choices you might implement, discusses ways to evacuate a Region that’s live or a Region that’s offline, explains how to think about throughput capacity planning, and provides a checklist of things to consider when you deploy global tables.

This guide fits into a larger context of AWS multi-Region deployments, as covered in the [AWS Multi-Region Fundamentals](https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-multi-region-fundamentals/introduction.html) whitepaper and the [Data resiliency design patterns with AWS](https://www.youtube.com/watch?v=7IA48SOX20c) video.

### Key facts about DynamoDB global table design
- There are two versions of global tables: the current version [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) (sometimes called "V2"), and [Global tables version 2017.11.29 (Legacy)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.V1.html) (sometimes called "V1"). This guide focuses exclusively on the current version.
- DynamoDB (without global tables) is a Regional service, which means that it is highly available and intrinsically resilient to failures of infrastructure, including the failure of an entire Availability Zone. A single-Region DynamoDB table is designed for 99.99% availability. For more information, see the [DynamoDB service-level agreement](https://aws.amazon.com/dynamodb/sla/) (SLA).
- A DynamoDB global table replicates its data between two or more Regions. A multi-Region DynamoDB table is designed for 99.999% availability. With proper planning, global tables can help create an architecture that is resilient to Regional failures.
- DynamoDB doesn’t have a global endpoint. All requests are made to a Regional endpoint that accesses the global table instance that’s local to that Region.
- Calls to DynamoDB should not go across Regions. The best practice is for an application that is homed to one Region to directly access only the local DynamoDB endpoint for its Region. If problems are detected within a Region (in the DynamoDB layer or in the surrounding stack), end user traffic should be routed to a different application endpoint that’s hosted in a different Region. Global tables make sure that the application homed in every Region has access to the same data.

#### Consistency modes

When you create a global table, you configure its consistency mode. Global tables support two consistency modes: multi-Region eventual consistency (MREC) and multi-Region strong consistency (MRSC) which was introduced in June 2025.

If you don't specify a consistency mode when you create a global table, the global table defaults to MREC. A global table can't contain replicas that are configured with different consistency modes. You can't change a global table's consistency mode after its creation. Multi-account global tables support MREC only.

### Key facts about MREC
- Global tables that use MREC employ an active-active replication model. From the perspective of DynamoDB, the table in each Region has equal standing to accept read and write requests. After receiving a write request, the local replica table replicates the write operation to other participating remote Regions in the background.
- Items are replicated individually. Items that are updated within a single transaction might not be replicated together.
- Each table partition in the source Region replicates its write operations in parallel with every other partition. The sequence of write operations within a remote Region might not match the sequence of write operations that happened within the source Region. For more information about table partitions, see the blog post [Scaling DynamoDB: How partitions, hot keys, and split for heat impact performance](https://aws.amazon.com/blogs/database/part-3-scaling-dynamodb-how-partitions-hot-keys-and-split-for-heat-impact-performance/).
- A newly written item is usually propagated to all replica tables within a second. Nearby Regions tend to propagate faster.
- Amazon CloudWatch provides a `ReplicationLatency` metric for each Region pair. It is calculated by looking at arriving items, comparing their arrival time with their initial write time, and computing an average. Timings are stored within CloudWatch in the source Region. Viewing the average and maximum timings can be useful for determining the average and worst-case replication lag. There is no SLA on this latency.
- If an individual item is updated at about the same time (within this `ReplicationLatency` window) in two different Regions, and the second write operation happens before the first write operation was replicated, there’s a potential for write conflicts. Global tables that use MREC resolve such conflicts by using a last writer wins mechanism, based on the timestamp of the write operations. The first operation “loses” to the second operation. These conflicts aren’t recorded in CloudWatch or AWS CloudTrail.
- Each item has a last write timestamp held as a private system property. The last writer wins approach is implemented by using a conditional write operation that requires the incoming item’s timestamp to be greater than the existing item’s timestamp.
- A global table replicates all items to all participating Regions. If you want to have different replication scopes, you can create multiple global tables and assign each table different participating Regions.
- The local Region accepts write operations even if the replica Region is offline or `ReplicationLatency` grows. The local table continues to attempt replicating items to the remote table until each item succeeds.
- In the unlikely event that a Region goes fully offline, when it comes back online later, all pending outbound and inbound replications will be retried. No special action is required to bring the tables back in sync. The *last writer wins* mechanism ensures that the data eventually becomes consistent.
- You can add a new Region to a DynamoDB MREC table at any time. DynamoDB handles the initial sync and ongoing replication. You can also remove a Region (even the original Region), and this will delete the local table in that Region.

### Key facts about MRSC
- Global tables that use MRSC also employ an active-active replication model. From the perspective of DynamoDB, the table in each Region has equal standing to accept read and write requests. Item changes in an MRSC global table replica are **synchronously** replicated to at least one other Region before the write operation returns a successful response.
- Strongly consistent read operations on any MRSC replica always return the latest version of an item. Conditional write operations always evaluate the condition expression against the latest version of an item. Updates always operate against the latest version of an item.
- Eventually consistent read operations on an MRSC replica might not include changes that recently occurred in another Region, and might not even include changes that very recently occurred in the same Region.
- A write operation fails with a `ReplicatedWriteConflictException` exception when it attempts to modify an item that is already being modified in another Region. Write operations that fail with the `ReplicatedWriteConflictException` exception can be retried and will succeed if the item is no longer being modified in another Region.
- With MRSC, latencies are higher for write operations and for strongly consistent read operations. These operations require cross-Region communication. This communication can add latency that increases based on the round-trip latency between the Region being accessed and the nearest Region participating in the global table. For more information, see the AWS re:Invent 2024 presentation, [Multi-Region strong consistency with DynamoDB global tables](https://www.youtube.com/watch?v=R-nTs8ZD8mA). Eventually consistent read operations experience no extra latency.
- Items are replicated individually. Global tables using MRSC do not support the transaction APIs.
- A MRSC global table must be deployed in exactly three Regions. You can configure a MRSC global table with three replicas, or with two replicas and one witness. A witness is a component of an MRSC global table that contains recent data written to global table replicas. A witness provides an optional alternative to a full replica while supporting MRSC's availability architecture. You can't perform read or write operations on a witness. A witness doesn't incur storage or write costs. A witness is located within a different Region from the two replicas.
- To create an MRSC global table, you add one replica and a witness, or add two replicas to an existing DynamoDB table that contains no data. You cannot add additional replicas to an existing MRSC global table. You can't delete a single replica or a witness from an MRSC global table. You can delete two replicas, or delete one replica and a witness, from an MRSC global table. The second scenario converts the remaining replica to a single-Region DynamoDB table.
- You can determine whether an MRSC global table has a witness configured, and which Region in which it's configured, from the output of the DescribeTable API. The witness is owned and managed by DynamoDB and doesn't appear in your AWS account in the Region where it's configured.
- Time to Live (TTL) isn't supported for MRSC global tables.
- Local secondary indexes (LSIs) aren't supported for MRSC global tables. Global secondary indexes (GSIs) are supported, and reads from a GSI are eventually consistent.
- CloudWatch Contributor Insights information is only reported for the Region in which an operation occurred.
- The local Region accepts all read and write operations as long as there is a second Region that hosts a replica or witness to establish quorum. If a second Region isn't available, the local Region can only service eventually consistent reads.
- In the unlikely event that a Region goes fully offline, when it comes back online later, it will automatically catch up. Until it's caught up, write operations and strongly consistent read operations *only* to the catching up Region will return errors while requests to other Regions will continue to perform normally. Eventually consistent read operations to the catching up Region will return the data that has so far been propagated into the Region, with usual local consistency behavior between the leader node and local replicas. No special action is required to bring the tables back in sync.

### MREC DynamoDB global table use cases

MREC global tables provides these benefits:
- **Lower-latency read operations.** Place a copy of the data closer to the end user to reduce network latency during read operations. The data is kept as fresh as the `ReplicationLatency` value.
- **Lower-latency write operations.** You can write to a nearby region to reduce network latency and the time taken to achieve the write. The write traffic must be carefully routed to ensure no conflicts. Techniques for routing are discussed in more detail in [Routing strategies in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-global-table-design.prescriptive-guidance.request-routing.html).
- **Seamless Region migration.** You can add a new Region and delete the old Region to migrate a deployment from one Region to another without downtime at the data layer.

MREC and MRSC global tables both provide this benefit:
- **Increased resiliency and disaster recovery.** If a Region has degraded performance or a full outage, you can evacuate it. To evacuate means moving away some or all requests going to that Region. Using global tables increases the [DynamoDB SLA](https://aws.amazon.com/dynamodb/sla/) for monthly uptime percentage from 99.99% to 99.999%. Using MREC supports a recovery point objective (RPO) and recovery time objective (RTO) measured in seconds. Using MRSC supports an RPO of zero.

  For example, Fidelity Investments presented at re:Invent 2022 on how they use DynamoDB global tables for their order management system. Their goal was to achieve reliably low latency processing at a scale they couldn't achieve with on-premises processing while also maintaining resilience to Availability Zone and Regional failures.

If your goal is resiliency and disaster recovery, MRSC tables have higher write latencies and higher strongly consistent read latencies, but support an RPO of zero. MREC global tables support an RPO equal to the replication delay between replicas, usually a few seconds depending on the replica Regions.

### Key facts about multi-account global tables

With DynamoDB global tables, you can replicate data between tables in different AWS accounts. You can use multi-account global tables when security or governance controls require isolating workload Regions into separate AWS accounts. Accounts are a hard boundary, and separating a workload across multiple accounts reduces potential impact in account compromise scenarios. Your account can replicate data only to and from replicas in other accounts. You cannot delete those replicas or modify their point-in-time recovery (PITR) or backup settings.

Accounts also provide a hard boundary for cost allocation. Each account pays only for the resources and requests used by its own replica—reads, writes, storage, and data transfer. DynamoDB global tables don't charge for replication data transfer between Regions. If a different team uses the replica, a separate account provides clearer cost separation than tags alone.
- Multi-account global tables support only MREC.
- Conflict resolution uses the same last-writer-wins mechanism as same-account MREC global tables.
- Every replica in a multi-account global table **must** be in a different AWS account **and** Region. DynamoDB doesn't support same-Region replication.
- Because every replica must have a unique AWS account, a table must be single-Region before you add the first cross-account replica. To migrate from a same-account global table, you can disassociate an MREC replica.
- All replicas in the replication group must have a resource-based policy that allows the DynamoDB replication service principal (`replication.dynamodb.amazonaws.com`) to read and write data between replicas. Add this policy to the source replica before adding a new replica. You can use the DynamoDB console, the , an AWS SDK, or an infrastructure-as-code tool. For an example resource policy, see [Setting up multi-account global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA.tutorial.html).
- DynamoDB doesn't replicate point-in-time recovery (PITR) settings. For full resiliency in all accounts, enable PITR on every replica. This provides a recovery path if one account is compromised and malicious writes or deletes replicate to other accounts.
- If the source replica is encrypted with an [AWS KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk), you must update the key policy to allow the DynamoDB replication service principal (`replication.dynamodb.amazonaws.com`) permission to `kms:Decrypt`, `kms:ReEncrypt*`, `kms:GenerateDataKey*`, and `kms:DescribeKey`. You don't need these permissions when you use an AWS owned key. Multi-account global tables don't support AWS managed keys.
- To create a replica from the console, initiate the action in the destination account and destination Region.
- Encryption key management modes don't need to match between replicas.
- You can create replicas with AWS owned encryption keys through the console. Use the or an AWS SDK if you need to create a replica with a customer managed key.
- You cannot delete the source replica for the first 24 hours after creating a multi-account global table. Otherwise, you can delete your replica from the replication group or change your replica's non-replicated settings at any time. You cannot, however, delete or modify replicas in other accounts.

### Conclusion and resources

DynamoDB global tables have very few controls but still require careful consideration. You must determine your write mode, routing model, and evacuation processes. You must instrument your application across every Region and be ready to adjust your routing or perform an evacuation to maintain global health. The reward is having a globally distributed dataset with low-latency read and write operations that is designed for 99.999% availability.

For more information about DynamoDB global tables, see the following resources:
- [Global tables - multi-active, multi-Region replication](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html)
- [Amazon Application Recovery Controller](https://aws.amazon.com/application-recovery-controller/)
- [Readiness check in ARC](https://docs.aws.amazon.com/r53recovery/latest/dg/recovery-readiness.html) (AWS documentation)
- [Route 53 routing policies](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html)
- [AWS Global Accelerator](https://aws.amazon.com/global-accelerator/)
- [DynamoDB service-level agreement](https://aws.amazon.com/dynamodb/sla/)
- [AWS Multi-Region Fundamentals](https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-multi-region-fundamentals/introduction.html) (AWS whitepaper)
- [Data resiliency design patterns with AWS](https://www.youtube.com/watch?v=7IA48SOX20c) (AWS re:Invent 2022 presentation)
- [How Fidelity Investments and Reltio modernized with Amazon DynamoDB](https://www.youtube.com/watch?v=QUpV5MDu4Ys&t=706s) (AWS re:Invent 2022 presentation)
- [Multi-Region design patterns and best practices](https://www.youtube.com/watch?v=ilgpzlE7Hds&t=1882s) (AWS re:Invent 2022 presentation)
- [Disaster Recovery (DR) Architecture on AWS, Part III: Pilot Light and Warm Standby](https://aws.amazon.com/blogs/architecture/disaster-recovery-dr-architecture-on-aws-part-iii-pilot-light-and-warm-standby/) (AWS blog post)
- [Use Region pinning to set a home Region for items in an Amazon DynamoDB global table](https://aws.amazon.com/blogs/database/use-region-pinning-to-set-a-home-region-for-items-in-an-amazon-dynamodb-global-table/) (AWS blog post)
- [Monitoring Amazon DynamoDB for operational awareness](https://aws.amazon.com/blogs/database/monitoring-amazon-dynamodb-for-operational-awareness/) (AWS blog post)
- [Scaling DynamoDB: How partitions, hot keys, and split for heat impact performance](https://aws.amazon.com/blogs/database/part-3-scaling-dynamodb-how-partitions-hot-keys-and-split-for-heat-impact-performance/) (AWS blog post)
- [Multi-Region strong consistency with DynamoDB global tables](https://www.youtube.com/watch?v=R-nTs8ZD8mA)(AWS re:Invent 2024 presentation)

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html

```bash
# Step 4: View the list of replicas created using describe-table
aws dynamodb describe-table \
    --table-name MusicTable \
    --region us-east-2 \
    --query 'Table.{TableName:TableName,TableStatus:TableStatus,MultiRegionConsistency:MultiRegionConsistency,Replicas:Replicas[*].{Region:RegionName,Status:ReplicaStatus}}'
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-global-table-design.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-global-table-design.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the last sentence of the paragraph on multi-account global tables ("Therefore, if credentials in one account are compromised, only that account's replica of the data is affected."), because the same page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-global-table-design.html, retrieved 2026-12-02) states that "malicious writes or deletes replicate to other accounts".
- Caution: in the source the sentences "You can use the DynamoDB console, the , an AWS SDK, or an infrastructure-as-code tool." and "Use the or an AWS SDK if you need to create a replica with a customer managed key." lost the words "AWS CLI" in the Markdown twin (a link text was dropped); read them as "the AWS CLI".
- Corrected from the official docs: the source says "wins *mechanism"; the space inside the emphasis marker was moved outside it (MD037).
- Omitted: the two "Key facts about MRSC" list items on Region sets ("MRSC global tables are available in the following Region sets" with its US / EU / AP sub-list, and "MRSC global tables can't span Region sets"), because https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.html (retrieved 2026-12-24; `../working-with-global-tables/global-tables-mrsc.md` in this skill) lists 15 Regions and states that "You can select any three of the following 15 Regions, including combinations that span continents."
- Corrected from the official docs: the source says "An existing single-account global table must delete its replicas before becoming a multi-account global table."; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA_HowItWorks.html (retrieved 2026-12-08) shows "To migrate from a same-account global table, you can disassociate an MREC replica. Disassociation preserves the table and its data."
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html (retrieved 2026-12-02): the page is about global tables design, and the donor snippet lists the replicas of a global table with `describe-table`.
- Source inconsistency: the source says "an existing DynamoDB table that contains no data"; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.html (retrieved 2026-12-24; `../working-with-global-tables/global-tables-mrsc.md` in this skill) says a single-Region table can be converted to MRSC "whether it is empty or contains data". The source sentence is kept as is.

## Related

- [bp-query-scan](./bp-query-scan.md)
- [bp-global-table-design-prescriptive-guidance-writemodes](./bp-global-table-design-prescriptive-guidance-writemodes.md)
- [best-practices](./README.md)
