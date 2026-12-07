---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-migrating-kcl.html
---

# Migrating from KCL 1.x to KCL 3.5.x\+

## Signature / Usage

### Overview

This guide provides instructions for migrating your consumer application from KCL 1.x to KCL 3.5.x\+. Due to architectural differences between KCL 1.x and KCL 3.5.x\+, migration requires updating several components to ensure compatibility.

KCL 1.x uses different classes and interfaces compared to KCL 3.5.x\+. You must migrate the record processor, record processor factory, and worker classes to the KCL 3.5.x\+ compatible format first, and follow the migration steps for KCL 1.x to KCL 3.5.x\+ migration.

> [!NOTE]
> KCL 3.5.x\+ is supported with [Amazon DynamoDB Streams Kinesis Adapter](https://github.com/awslabs/dynamodb-streams-kinesis-adapter) version 2.4.x\+ on the GitHub website.

### Migration steps

#### Step 1: Migrate the record processor

The following example shows a record processor implemented for KCL 1.x DynamoDB Streams Kinesis adapter:

**To migrate the RecordProcessor class**

1. Change the interfaces from `com.amazonaws.services.kinesis.clientlibrary.interfaces.v2.IRecordProcessor` and `com.amazonaws.services.kinesis.clientlibrary.interfaces.v2.IShutdownNotificationAware` to `com.amazonaws.services.dynamodbv2.streamsadapter.processor.DynamoDBStreamsShardRecordProcessor` as follows:

1. Update import statements for the `initialize` and `processRecords` methods:

1. Replace the `shutdownRequested` method with the following new methods: `leaseLost`, `shardEnded`, and `shutdownRequested`.

The following is the updated version of the record processor class:

> [!NOTE]
> DynamoDB Streams Kinesis Adapter now uses SDKv2 Record model. In SDKv2, complex `AttributeValue` objects (`BS`, `NS`, `M`, `L`, `SS`) never return null. Use `hasBs()`, `hasNs()`, `hasM()`, `hasL()`, `hasSs()` methods to verify if these values exist.

#### Step 2: Migrate the record processor factory

The record processor factory is responsible for creating record processors when a lease is acquired. The following is an example of a KCL 1.x factory:

**To migrate the `RecordProcessorFactory`**
- Change the implemented interface from `com.amazonaws.services.kinesis.clientlibrary.interfaces.v2.IRecordProcessorFactory` to `software.amazon.kinesis.processor.ShardRecordProcessorFactory`, as follows:

The following is an example of the record processor factory in 3.5.x\+:

#### Step 3: Migrate the worker

In version 3.5.x\+ of the KCL, a new class, called **Scheduler**, replaces the **Worker** class. The following is an example of a KCL 1.x worker:

**To migrate the worker**

1. Change the `import` statement for the `Worker` class to the import statements for the `Scheduler` and `ConfigsBuilder` classes.

1. Import `StreamTracker` and change import of `StreamsWorkerFactory` to `StreamsSchedulerFactory`.

1. Choose the position from which to start the application. It can be `TRIM_HORIZON` or `LATEST`.

1. Create a `StreamTracker` instance.

1. Create the `AmazonDynamoDBStreamsAdapterClient` object.

1. Create the `ConfigsBuilder` object.

1. Create the `Scheduler` using `ConfigsBuilder` as shown in the following example:

> [!NOTE]
> KCL 3.5.x\+ migration uses three phases:
>
> **Phase 1** (`CLIENT_VERSION_CONFIG_COMPATIBLE_WITH_2X_PHASE1`): Pure KCL 1.x compatible mode. No migration-specific metadata is written to the lease table. Safe rollback to KCL v1 by redeploying previous code. Use this phase to validate stability.
>
> **Phase 2** (`CLIENT_VERSION_CONFIG_COMPATIBLE_WITH_2X`): Starts the migration. Writes `WORKER_METRIC_STATS` and `Migration3.0` entries to the lease table. KCL auto-transitions to full 3.x load balancing when all workers are ready. Rollback to Phase 1 is supported (through the KCL Migration Tool). Rollback to KCL v1 is no longer possible.
>
> **Phase 3** (`CLIENT_VERSION_CONFIG_3X`): Full KCL 3.x functionality. Explicitly set by the customer or used as default when the config is removed. Terminal state, no rollback.
>
> These settings maintain compatibility between DynamoDB Streams Kinesis Adapter for KCL v3 and KCL v1, not between KCL v2 and v3.

> [!IMPORTANT]
> You must start the migration with `CLIENT_VERSION_CONFIG_COMPATIBLE_WITH_2X_PHASE1` (Phase 1). Phase 1 is backward compatible with KCL v1 and does not write any migration-specific entries to the lease table, allowing safe rollback to your previous KCL version by simply redeploying your previous code. After thorough bake testing in Phase 1, you can proceed to Phase 2 (`CLIENT_VERSION_CONFIG_COMPATIBLE_WITH_2X`) to start the full migration. If you skip Phase 1 and start directly with Phase 2, non-lease entries are written to the lease table immediately, permanently preventing rollback to KCL v1 without manual DynamoDB cleanup.

#### Step 4: KCL 3.5.x\+ configuration overview and recommendations

For a detailed description of the configurations introduced post KCL 1.x that are relevant in KCL 3.5.x\+ see [KCL configurations](https://docs.aws.amazon.com/streams/latest/dev/kcl-configuration.html) and [KCL migration client configuration](https://docs.aws.amazon.com/streams/latest/dev/kcl-migration.html#client-configuration).

> [!IMPORTANT]
> Instead of directly creating objects of `checkpointConfig`, `coordinatorConfig`, `leaseManagementConfig`, `metricsConfig`, `processorConfig` and `retrievalConfig`, we recommend using `ConfigsBuilder` to set configurations in KCL 3.5.x\+ and later versions to avoid Scheduler initialization issues. `ConfigsBuilder` provides a more flexible and maintainable way to configure your KCL application.

##### Configurations with update default value in KCL 3.5.x\+

`billingMode`

In KCL version 1.x, the default value for `billingMode` is set to `PROVISIONED`. However, with KCL version 3.5.x\+, the default `billingMode` is `PAY_PER_REQUEST` (on-demand mode). We recommend that you use the on-demand capacity mode for your lease table to automatically adjust the capacity based on your usage. For guidance on using provisioned capacity for your lease tables, see [Best practices for the lease table with provisioned capacity mode](https://docs.aws.amazon.com/streams/latest/dev/kcl-migration-lease-table.html).

`idleTimeBetweenReadsInMillis`

In KCL version 1.x, the default value for `idleTimeBetweenReadsInMillis` is set to is 1,000 (or 1 second). KCL version 3.5.x\+ sets the default value for `idleTimeBetweenReadsInMillis` to 1,500 (or 1.5 seconds), but Amazon DynamoDB Streams Kinesis Adapter overrides the default value to 1,000 (or 1 second).

##### New configurations in KCL 3.5.x\+

`leaseAssignmentIntervalMillis`

This configuration defines the time interval before newly discovered shards begin processing, and is calculated as 1.5 × `leaseAssignmentIntervalMillis`. If this setting isn't explicitly configured, the time interval defaults to 1.5 × `failoverTimeMillis`. Processing new shards involves scanning the lease table and querying a global secondary index (GSI) on the lease table. Lowering the `leaseAssignmentIntervalMillis` increases the frequency of these scan and query operations, resulting in higher DynamoDB costs. We recommend setting this value to 2000 (or 2 seconds) to minimize the delay in processing new shards.

`shardConsumerDispatchPollIntervalMillis`

This configuration defines the interval between successive polls by the shard consumer to trigger state transitions. In KCL version 1.x, this behavior was controlled by the `idleTimeInMillis` parameter, which was not exposed as a configurable setting. With KCL version 3.5.x\+, we recommend setting this config to match the value used for` idleTimeInMillis` in your KCL version 1.x setup.

#### Step 5: Migrate from KCL 2.x to KCL 3.5.x\+

To ensure a smooth transition and compatibility with the latest Kinesis Client Library (KCL) version, follow steps 5-8 in the migration guide's instructions for [upgrading from KCL 2.x to KCL 3.5.x\+](https://docs.aws.amazon.com/streams/latest/dev/kcl-migration-from-2-3.html#kcl-migration-from-2-3-worker-metrics).

For common KCL 3.5.x\+ troubleshooting issues, see [Troubleshooting KCL consumer applications](https://docs.aws.amazon.com/streams/latest/dev/troubleshooting-consumers.html).

### Migration to single table format for KCL 3.5.x\+

Starting with KCL 3.5, you can consolidate all DynamoDB metadata into a single lease table using the **single table format**. By default, KCL 3.x creates three DynamoDB tables for each application: the lease table, the worker metrics table, and the coordinator state table. The single table format reduces these three tables to one, which helps you avoid DynamoDB account-level table limits.

#### How single table format works

In single table format, KCL stores worker metrics and coordinator state entries in the lease table alongside lease entries. Each item includes an `entityType` attribute that distinguishes between the different record types.

Worker metrics and coordinator state items use the same primary key structure as the lease table but include a distinct `entityType` value. This attribute allows KCL to identify each item's purpose during table scans.

Each component of KCL filters out the entries it requires for its business logic based on the `entityType` attribute. For example, the Lease Assignment Manager (LAM) filters for lease and worker metrics entries to perform lease assignment.

#### Configure single table format

How you enable single table format depends on your current KCL version:
- **If you are on KCL 2.x:** Follow the updated migration guide to upgrade to KCL 3.5. Single table format is used by default for new migrations from 2.x to 3.5.
- **If you are on KCL 3.0–3.4:** You must perform a two-phase deployment to migrate to single table format. See the following configuration and migration steps.

For existing KCL 3.x customers, set the `migrateAllEntitiesToLeaseTable` configuration option in `CoordinatorConfig`. This option controls whether KCL stores all metadata entity types in the lease table.

**Configuration values for `migrateAllEntitiesToLeaseTable`**

| Value | Default | Effect |
| --- | --- | --- |
| false | Yes | KCL uses separate tables for worker metrics and coordinator state. The application code supports single table format but does not activate it. |
| true | No | KCL begins writing worker metrics and coordinator state data into the lease table. Set this value on the Phase 2 deployment after the `TableMigrationStatus` reaches `DEPLOYED` and you have baked for no regressions. |

Migrating from KCL 3.x to single table format requires a two-phase deployment:

1. **Phase 1:** Deploy the updated KCL 3.5 code with `migrateAllEntitiesToLeaseTable` set to `false` (the default). This installs the new code that supports single table format but does not activate the migration.

1. **Phase 2:** After all workers run the new code and the `TableMigrationStatus` reaches `DEPLOYED`, and you have verified that there are no regressions, deploy again with `migrateAllEntitiesToLeaseTable` set to `true` to begin the migration.

#### Migration states

The `TableMigrationStateMachine` manages the transition from multi-table format to single table format. KCL tracks the current migration state in a separate coordinator state entry called `TableMigration3.5` in the coordinator state table. For the complete list of states, transitions, and descriptions, see [KCL single table migration states](https://github.com/awslabs/amazon-kinesis-client/blob/master/amazon-kinesis-client/src/main/java/software/amazon/kinesis/coordinator/migration/TableMigrationStatus.java) on the GitHub website.

**Single table format migration states**

| State | Description | Transition condition |
| --- | --- | --- |
| INIT | Initial state. All workers are emitting the minimum support code in worker metric stats. Workers continue to emit worker metrics into the legacy table and read worker metrics and coordinator state from both the legacy and lease tables. Functionally, there is no difference between INIT and DEPLOYED. | All workers emit the minimum support code steadily for the bake time. The application is ready to move to Phase 2 deployment. |
| DEPLOYED | All workers have been deployed with the new code (Phase 1 complete). The application supports single table format but has not activated it. | Phase 2 deployment begins with `migrateAllEntitiesToLeaseTable` set to `true`. |
| PENDING | All workers run the new code. KCL migrates data from the worker metrics and coordinator state tables into the lease table. | A 24-hour default bake time elapses after migration completes. |
| COMPLETE | Migration is complete. KCL uses the lease table exclusively for all reads and writes. The old worker metrics and coordinator state tables are no longer used. | Terminal state. No further transitions occur. |

For detailed information about each state, transition conditions, and the complete state machine behavior, see [KCL single table migration state machine](https://github.com/awslabs/amazon-kinesis-client/blob/master/amazon-kinesis-client/src/main/java/software/amazon/kinesis/coordinator/migration/TableMigrationStatus.java) on the GitHub website.

> [!NOTE]
> The default bake time between the PENDING and COMPLETE states is 24 hours, but you can configure it up to one week. During this period, KCL uses the lease table for all reads and writes but does not delete the old tables. You must manually delete the old worker metrics and coordinator state tables after you confirm the migration is successful. KCL does not delete these tables automatically.

#### Migration metrics

With KCL, you can monitor the progress and health of the single table migration using CloudWatch metrics. Use these metrics to confirm that workers have adopted the new code and to track the migration as it moves through its states. You can also detect DynamoDB read, write, or delete faults during the migration. The following tables group the metrics by the KCL operation (metric dimension) that emits them and by when each metric is emitted.

The elected leader worker continuously emits the following metrics, regardless of whether a migration is in progress:

**Metrics emitted by the leader at all times**

| Operation | Metric | Unit | Description |
| --- | --- | --- | --- |
| `TableMigration` | `StatusOrdinal` | None | Ordinal of the current DynamoDB migration status: `0` = UNKNOWN, `1` = INIT, `2` = DEPLOYED, `3` = PENDING, `4` = COMPLETE. |
| `WorkerMetrics` | `FleetMinSupportCode` | None | Minimum support code across all lease-owning workers in the fleet. |

The elected leader worker emits the following metrics only while a migration is in progress:

**Metrics emitted by the leader during migration**

| Operation | Metric | Unit | Description |
| --- | --- | --- | --- |
| `TableMigration` | `Phase1Worker` | Count | Number of workers that support operating with a single DynamoDB table but have not yet migrated to using the single table. |
| `TableMigration` | `Phase2Worker` | Count | Number of workers that have migrated to writing to the single table. These workers might still read from multiple tables until the table migration completes. |
| `TableMigration` | `PrePhase1Worker` | Count | Number of workers on a version prior to 3.5 that cannot support operating on a single DynamoDB table. |
| `TableMigration` | `WriteFault` | Count | `1` on a DynamoDB write failure, `0` on success. |
| `TableMigration` | `DeleteFault` | Count | `1` on a DynamoDB delete failure, `0` on success. |
| `TableMigration` | `CompletionFault` | Count | `1` when the transactional write of the `COMPLETE` status fails, `0` on success. |
| `TableMigrationAsyncMove` | `Success` | Count | `1` on a successful transactional move of CoordinatorState entries, `0` on failure. |
| `TableMigrationAsyncMove` | `Time` | Milliseconds | Duration of the async move operation. |
| `TableMigrationAsyncMove` | `BatchCount` | Count | Number of batches that were successfully moved. |

All workers emit the following metrics while a migration is in progress:

**Metrics emitted by all workers during migration**

| Operation | Metric | Unit | Description |
| --- | --- | --- | --- |
| `TableMigration` | `ReadFault` | Count | `1` on failure to read the `TableMigrationState` from DynamoDB, `0` on success. |
| `TableMigration` | `Time` | Milliseconds | Duration of the state machine run. |
| `TableMigrationInitialize` | `Success` | Count | `1` on a successful initialize, `0` on failure. |
| `TableMigrationInitialize` | `Time` | Milliseconds | Duration of the initialize operation. |

Use these metrics to decide when to advance the migration. When `StatusOrdinal` is consistently `2` (DEPLOYED) and `PrePhase1Worker` is `0`, all workers support the single table format, and you can move to phase 2 of the table migration deployment. After `StatusOrdinal` reaches `4` (COMPLETE), you can safely delete the legacy tables.

#### Rollback considerations

Rollback support depends on the current `TableMigrationStatus`:
- **During Phase 1** (`TableMigrationStatus` is `DEPLOYED` or not yet set): You can safely roll back to the previous version. The new code runs in a backward-compatible mode and no data has been written to non-lease entries in the lease table.
- **During Phase 2** (`TableMigrationStatus` is `DEPLOYED` or `PENDING`): You can roll back to Phase 1. Workers revert to using the legacy tables (multi-table format) for worker metrics and coordinator state. The migration is undone.
- **After COMPLETE state**: Rollback is not supported. KCL only uses the lease table for all entities. Even if the code rolls back to Phase 1, the worker continues using the lease table for all entities and the configuration is ignored.

> [!WARNING]
> After the migration reaches the COMPLETE state, the application operates exclusively in single table mode. The `migrateAllEntitiesToLeaseTable` configuration is ignored, and KCL does not revert to using separate tables. Make sure the bake time before moving to COMPLETE is sufficient, because after that even a code rollback does not switch back to multiple tables.

#### Best practices

Follow these best practices when you adopt single table format:
- After Phase 1 deployment, verify that the coordinator state entry `TableMigration3.5` reaches `DEPLOYED` status. Make sure that there are no regressions before proceeding to Phase 2.
- Monitor the `TableMigrationStatus` in the `TableMigration3.5` coordinator state entry to track progress through the DEPLOYED, PENDING, and COMPLETE states. The status is stored in the coordinator state table as a separate entry (not in the lease table) until the migration reaches COMPLETE.
- Make sure the bake time before moving to COMPLETE is sufficient, because after that even a code rollback does not switch back to multiple tables. The application functions only in single table mode.
- After the migration reaches COMPLETE, manually delete the old worker metrics and coordinator state tables. KCL does not delete these tables automatically—it only stops using them.
- If you have configured `CoordinatorConfig.coordinatorStateTableConfig` or `LeaseManagementConfig.workerUtilizationAwareAssignmentConfig.workerMetricsTableConfig`, you can remove these configurations after migration completes. These configurations are deprecated in KCL 3.5 and later.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/kcl-migration-rollback.html

```bash
python3 ./KclMigrationTool.py --region {{region}} --mode rollback [--application_name {{applicationName}}] [--lease_table_name {{leaseTableName}}]
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-migrating-kcl.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-migrating-kcl.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/kcl-single-table-format.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/kcl-single-table-format.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Migration to single table format for KCL 3.5.x\+" (decision 2026-12-02).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only). The `java` code blocks and the untagged Java code blocks of the migration steps were removed; the prose, callouts and configuration tables are kept.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/kcl-migration-rollback.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the page describes Phase 2 of the KCL 3.5.x\+ migration, and the borrowed command is the KCL Migration Tool command that rolls a Phase 2 application back to Phase 1.
- Caution: the KCL Migration Tool that the borrowed command runs is a script that the source links to on the `master` branch of the amazon-kinesis-client repository on GitHub (not pinned to a release); it changes the lease table (in rollback mode it removes the `LeaseOwnerToLeaseKeyIndex` global secondary index), so read the script and run it only against the lease table of your own KCL application.
- Caution: the DynamoDB Streams Kinesis Adapter version differs between the pages of this skill: the Maven and Gradle dependency of streams-kcladapter-walkthrough-completeprogram.md uses `dynamodb-streams-kinesis-adapter` 2.1.0, streams-migrating-kcl.md says that KCL 3.5.x\+ is supported with adapter version 2.4.x\+, and the timestamp section of streams.md requires adapter version 2.5.0 or later; use the adapter version that matches the KCL version and the feature that you need.
- Omitted: the "Topics" link list of the source page; the category README lists the pages.

## Related

- [working-with-streams](./README.md)
- [streams-kcladapter](./streams-kcladapter.md)
- [kcl-migration-rollback](./kcl-migration-rollback.md)
- [kcl-migration-rollforward](./kcl-migration-rollforward.md)
- [streams-kcladapter-walkthrough-completeprogram](./streams-kcladapter-walkthrough-completeprogram.md)
