---
source: https://docs.cloud.google.com/architecture/database-migration-concepts-principles-part-2
---

# Database migration: Concepts and principles, part 2 (setup, execution, failure scenarios)

Setting up and executing a database migration, including failure scenarios: target schema, query migration, migration processes and fallback; the six execution phases (initial load, continuing migration, draining, switchover, source deletion, fallback); dynamic changes during migration; and failure mitigation. Part 1 introduces the concepts and terminology.

## Signature / Usage

### Database migration setup

After completing the migration and switching clients to targets, you either remove the sources or, if the migration has problems after the switchover, implement a fallback plan; a fallback helps ensure business continuity. Pay special attention to schema or data changes introduced during migration.

#### Target schema specification

- Define and create a schema for each target system. For homogeneous migrations, export the source schema into the target to create it faster.
- Naming: matching source and target schema names simplifies the client switch but could confuse users if tools connect to both simultaneously (for example to compare data). If schema names are abstracted via configuration, give targets different names to differentiate.
- Heterogeneous migrations require creating each target schema, which can take several iterations and further changes to accommodate the migration process and data modifications.
- Targets will likely be created multiple times during testing and execution, so schema creation must be repeatable (ideally installation scripts under a code management system for versioning, consistency and change history).

#### Query migration and execution semantics

- Homogeneous: queries can remain unchanged if schemas aren't modified; clients must still be tested on the targets.
- Heterogeneous: queries generally must change (for example data type mismatch; query language capabilities differ). In extreme cases one source query becomes several target queries, or several source queries combine into one.
- Semantics can differ: some systems materialize an update within a transaction immediately (a read in the same transaction returns the updated value), others wait until commit. If source logic relies on the write being materialized, the same logic on the target can cause incorrect data or failures.
- If you migrate queries, test all functionality so client behavior is the same before and after. Data-level testing "does not replace testing on the client level" because clients can be tested only at the business logic level.

#### Migration processes

- Heterogeneous: processes specify how extracted data is modified and inserted. Homogeneous with equivalent schemas: no modification; data is inserted as extracted.
- Configuration depends on the system: whether in-flight data is intermittently stored in the migration system (may slow the migration but significantly speed recovery after a failure); the type of verification (some systems query source and target to establish equivalence up to that point); failure recovery behavior.
- Test thoroughly and repeatedly: every known data item is migrated, no data modification errors, sufficient performance and throughput, and the time-to-migration can be met.

#### Fallback processes

- During migration the sources remain operational (unless planned downtime). If the migration fails you can abort and reset the target to its initial state, then restart after fixing; the operational sources are unaffected.
- Failures after switchover can affect clients. In the worst case you must switch clients back to the sources, which requires migrating all target modifications back; run as a separate migration this incurs significant downtime because clients are inoperational meanwhile.
- To avoid that downtime, start migration processes immediately after the original migration completes so every change applied to the targets is immediately applied to the sources, keeping both in sync.
- Preparing a fallback "requires a significant effort": decide whether to implement and test fallback processes or accept the consequence (significant downtime).

### Database migration execution

Five phases plus a sixth, fallback, which is an exception. This describes a near-zero downtime heterogeneous migration; if significant downtime is acceptable, combine the first three phases (initial load, continuing migration, draining) into one using backup and restore or export and import. For homogeneous migrations, DBMS replication (where supported) can migrate data while sources remain operational. Adapt the phases to your requirements.

#### Phase 1: Initial load

- Migrate all specified data from all sources; the source state changes during migration.
- Tip: note the database system time right before the first data item is extracted, so all later changes can be derived from the transaction log. The initial load must read a consistent database state across all data; you might need a short duration lock.
- Steps: note the database system time; run initial load processes querying the complete or partial dataset (in a relational model, queries such as `SELECT *` or with selection or projection), performing specified modifications.
- Result: the initial dataset is migrated, but source and target aren't synchronized because clients likely modified the sources.

#### Phase 2: Continuing migration

- Reads changes that occurred after the initial load started and transfers them to the targets: start continued processes from the recorded database system time, read the transaction log from then, apply every change, and execute any data modification.
- Changes logged after that time may already be transferred during the initial load and could be applied twice; define processes so changes are not applied twice (for example identifiers: a logged insert for an existing item needs no second insert).
- Result: targets fully or almost fully synchronized ("almost synchronized" when some change isn't migrated). Changes are usually collected and migrated in batches; smaller batches mean fewer discrepancies but possibly higher load on the source when changes are frequent. With dynamic batch size, synchronize larger batches first and gradually reduce size when almost caught up.

#### Phase 3: Draining

Draining is "the process of migrating remaining changes from the source databases to the target databases."

- Quiesce the source systems (no modifications; no new transaction log entries).
- Wait for all changes to migrate.
- After draining, back up the target databases for a defined starting point for future incremental backups.
- Result: sources and targets synchronized with no further modifications. To confirm completion, write a "last insert" item into a source; when it appears in the target, draining is complete.

#### Phase 4: Switchover

Best practices: before enabling access to the production database, test basic functionality so clients are operational (the number of test cases determines the actual downtime); back up the target databases before enabling client access so the initial state is recoverable. After switchover, the former targets are the production databases.

#### Phase 5: Source database deletion

After switchover you can delete the sources. Take a final backup of each source for a defined accessible end state; data regulations might also require final backups for compliance.

#### Phase 6: Fallback

- A fallback is like a migration in reverse (targets back to sources); more complex for heterogeneous migrations, so perform the switchover only after thoroughly testing that the migration and the applications on the targets fulfill your SLAs.
- After draining the sources and backing up all databases, enable processes that identify target changes and migrate them to the sources before the switchover. A fallback might be required days or weeks later (for example clients blocked by broken functionality that can't be fixed quickly); before switching clients back, drain all target changes into the sources.
- Special attention: design target schemas so reverse migration is possible (joins or aggregations in the forward migration make reverse non-trivial or impossible; individual data must be available in targets too); if targets lack a transaction log, reverse migration relies on differential queries prepared in the target schemas; keep the original clients available and operational, and apply any functional changes to clients on the targets also to the clients on the sources.
- "A fallback is a last resort", but implementing it is essential and "must be treated as a full database migration, which includes testing."

### Dynamic changes during migration

- Schema changes: systems with a predefined schema support schema-changing operations; control them with a change management process so dependent operations (queries, migration processes) change simultaneously. Schema-free systems can change at any time (even programmatically) and dependent operations may fail; implement change management as a convention and accepted rule rather than system enforcement.
- Data changes: values not previously stored can appear (for example enumeration values one client considers valid and others don't, which can fail a migration process keyed on enumeration values; JSON stored as a string whose structure changes undetected, which can fail processes interpreting it).
- Migration process changes: change management during a migration is difficult and can cause failures or inconsistencies. Optimally delay required changes until the end of draining. If you must change the process, keep changes minimal (several small changes rather than one complex one) and test first on test source and target instances loaded with production data. To change processes mid-migration you must be able to stop and restart the system, possibly with modified processes, without redoing the initial load; use a test migration run feature if available.
- "We recommend that you avoid changing schema, data values, or data migration processes during a data migration." If you must, consider restarting from the beginning for a defined starting state; always test using production data and back up databases before applying changes so you can reset to a consistent state.

### Migration failure mitigation

- Insufficient throughput (despite load testing; for example an unforeseen rate increase of source changes or network throttling): prepare additional resources for dynamic scaling up or out of all involved components.
- Database instability (slowed processes or intermittent access; frequent recovery): an intentional HA or DR switchover changes the machines and storage and might help; test the switchover and migration recovery so the switchover does not cause inconsistencies in targets.
- Transaction log file size exhaustion (log files with an upper limit): know which parts can be dynamically reconfigured; if not, size carefully initially.
- The more realistic and complete upfront testing is, the more likely issues are found in advance.

## Options / Props

| Phase | Purpose | Key actions |
|---|---|---|
| 1. Initial load | Migrate the initial dataset | Note database system time; consistent read (short lock if needed) |
| 2. Continuing migration | Capture and apply changes since the recorded time | Read transaction log; avoid double application with identifiers; batch sizing |
| 3. Draining | Fully synchronize | Quiesce sources; wait for changes; back up targets; "last insert" marker |
| 4. Switchover | Move clients to targets | Test basic functionality; back up targets first |
| 5. Source deletion | Remove sources | Final backup (compliance may require) |
| 6. Fallback | Reverse migration (exception) | Reverse processes; schemas must allow reverse; keep old clients operational |

## Notes

- Related guides named in the source: Migrating from PostgreSQL to Spanner (https://docs.cloud.google.com/spanner/docs/migrating-postgres-spanner), Migrating from an Oracle OLTP system to Spanner (https://docs.cloud.google.com/solutions/migrating-oracle-to-cloud-spanner), Database migration guides (https://docs.cloud.google.com/solutions/database-migration).
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Database Migration Service as a migration product is planned for `gcp-hybrid-migration` (planned).
- Source: https://docs.cloud.google.com/architecture/database-migration-concepts-principles-part-2 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [database-migration-concepts-principles-part-1.md](./database-migration-concepts-principles-part-1.md)
- [database-migration-concepts-principles-part-1-architecture.md](./database-migration-concepts-principles-part-1-architecture.md)
