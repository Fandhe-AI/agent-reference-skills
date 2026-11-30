---
source: https://docs.cloud.google.com/architecture/database-migration-concepts-principles-part-1
---

# Database migration: Concepts and principles, part 1 (architecture, pitfalls, non-functional aspects)

The database migration architecture: deployment architecture, the three approaches (database migration system, DBMS replication, custom functionality), data extraction (CDC vs differential querying), data modification, target addressing, persistence of in-transit data, verification, and the non-functional aspects and pitfalls.

## Signature / Usage

### Deployment architecture

- Sources and targets can be in any environment (on-premises, different clouds), each in a different environment. In the example, DB1 and DB2 are sources, DB3 and Spanner are targets, across two clouds and two on-premises data centers; the migration service invokes the interfaces of all sources and targets.
- A special case not discussed: migrating from a database into the same database (the system is used for transformation only).
- Three approaches: a database migration system; DBMS replication functionality; custom database migration functionality.

### Database migration system

The core: extracts data from sources, transports it to targets, and optionally modifies it in transit. Examples named: Database Migration Service, Striim, Debezium, tcVision, Cloud Data Fusion.

- Data migration process: specified by a developer; defines sources, targets and any modification logic. One or more processes can run sequentially or concurrently (independent databases can run in parallel).

#### Data extraction and insertion

Changes (insertions, updates, deletions) are detected via database-supported change data capture (CDC) based on a transaction log, or differential querying.

- CDC based on a transaction log (for example the binary log in MySQL): contains changes in the correct order and is continuously read, so each change is migrated without loss and in order. "CDC is the preferred approach for capturing changes in a database management system": built into the database, with the least load impact.
- Differential querying: when no DBMS feature observes all changes in order. Each data item gets a timestamp or sequence number; a polling algorithm reads items changed since its last run and records its state. Deletes need care because a deleted item can't be detected afterward: use a logical delete flag, or collect deleted items in tables the poller reads. "Differential querying is the least preferred approach because it involves schema and functionality changes", and adds a query load unrelated to client logic.
- Adapter and agent: adapters encapsulate access (simplest: a JDBC driver; more complex: an adapter running in the target's environment, an "agent", accessing log files; or an agent that interfaces with another system such as Oracle GoldenGate). The source adapter implements the CDC or differential interface; the system is unaware which was used.

#### Data modification

- Straight-through migrations (unmodified) are typically homogeneous. Modification is needed for schema differences, value differences or cleanup in transit.
- Data transformation: data type transformation (for example timestamp to string); data structure transformation (split one table into two, denormalize several via join, 1:n to Spanner parent and child, decompose documents into relational rows); data value transformation (for example local time zone to UTC, five-digit zip code to ZIP+4).
- Data enrichment and correlation: correlation combines data (for example customer and order data from two source databases); enrichment adds reference data (static, such as zip code to city name, or dynamic, such as a list of known customers).
- Data reduction and filtering: reduction removes attributes from an item (sometimes kept for history); filtering removes an item altogether (for example canceled orders).
- Combination or recombination: for example customers and orders in two source databases become a 1:n relationship in target databases partitioned by region.

#### Target database addressing

With more than one target, each item must reach the right one: schema-based addressing (by schema, for example all customer rows to the customer target) and content-based routing (by data values, for example Latin America customers to one target). Both can be used at once; the target must have the correct schema in place.

#### Persistence of in-transit data

Systems or environments can fail and in-transit data can be lost; on restart the system must identify the last successfully migrated item, so it keeps internal state. Ways: store all extracted items before modification and remove them once stored in the target; keep references (primary keys or unique IDs plus a status attribute); query source and target after a failure to determine the difference; or source-specific (for example track transaction log entries fetched and inserted, restarting from the last successful insert). Other reasons for persistence: source data may not be re-queryable (for example a queue whose messages were removed); large-window processing (for example numbering items per day from zero); repeatability of modifications when sources can't be accessed again (re-execute with different rules and compare, to track inconsistencies caused by an incorrect modification).

#### Completeness and consistency verification

Verify each item migrated only once, datasets identical, migration complete. Because items may be extracted but legitimately not inserted (modification rules), directly comparing source and target "is not a solid approach"; if the system tracks filtered-out items, compare source and target together with the filtered items.

### Replication feature of the database management system

For a homogeneous migration where the target is a copy (same schema and values, 1:1 mapping), use the DBMS built-in replication.

- Logical replication: transfers changes by replication identifiers (usually primary keys); flexible, granular, customizable; sometimes works across engine versions; many engines support filters. Disadvantages: some performance overhead, usually higher latency than physical.
- Physical replication: disk block level; better performance and lower latency; more straightforward and efficient for large datasets, especially non-relational structures; not customizable and highly dependent on engine version.
- Examples: MySQL replication, PostgreSQL replication (see also pglogical), Microsoft SQL Server replication. If data modification is required or cardinality isn't a direct mapping, a migration system's capabilities are needed.

### Custom database migration functionality

Reasons: full control over every detail; reuse of the capabilities; reduced costs or simpler technology footprint. Building blocks:

- Export and import: if downtime isn't a factor, for homogeneous migrations; requires quiescing the source to prevent updates, otherwise the target won't be an exact copy.
- Backup and restore: also incurs downtime (quiesce the source; downtime lasts until restore completes).
- Differential querying: extend the schema with a last-change timestamp and a logical delete flag; a poller applies changes since its last run.
- A custom solution gives the most flexibility and control but "requires constant maintenance to address bugs, scalability limitations, and other issues".

### Additional considerations of database migration

- Error handling: failures must not cause data loss or out-of-order changes; integrity must be preserved whatever the cause (bug, network interruption, VM crash, zone failure). Data loss occurs when data is retrieved from sources but not stored in targets; the completeness and consistency verification flags it.
- Scalability: time-to-migrate is important; in minimal-downtime migrations the transfer rate must be significantly faster than the source update rate. Quiesced sources, or homogeneous backup and restore / export and import, can be fast because file transfer scales.
- High availability and disaster recovery: sources and targets are generally HA (a primary with a read replica promoted on failure). After a zone failure the migration system must reconnect to the newly promoted primaries and recover to ensure completeness and consistency, determining the last consistent transfer to resume. If the migration system itself fails: cold restart in an operational zone (must determine the last consistent transfer), or an HA-enabled system that fails over. Disaster recovery is similar, with reconnection to databases in a failover region and failing the system over to another region.

### Pitfalls

- Order violation: scaling out runs parallel transfer processes whose varying speeds can change order; data must be inserted into targets in the order received from sources (changes are ordered by committed transactions).
- Consistency violation: with differential queries, inserts into targets must be timestamp consistent (all changes with the same timestamp in the same insert, update or upsert transaction), otherwise the target may be temporarily inconsistent (it matters if targets are used for testing). Also, because of transaction commit dependencies a transaction with an earlier timestamp might become visible after one with a later timestamp; a differential query executed between the two won't see the earlier one, causing inconsistency.
- Missing or duplicate data: after a failover where some data wasn't replicated to the failover replica but was already migrated to the target, the promoted primary is behind the target (called flashback); the system must recognize and recover so source and target return to a consistent state.
- Local transactions: having clients write to both source and target instead of using a migration system has pitfalls: two writes are separate transactions (a failure between them causes inconsistency), clients are uncoordinated and don't know the source commit order, so they can change the order. Unless all access goes through coordinated clients that ensure the target transaction order, this "can lead to an inconsistent state".
- Best way to find problems: a complete failure analysis iterating all failure scenarios; with concurrency, examine all possible execution orders; with HA or DR, all failure combinations.

## Options / Props

| Approach | When it fits | Trade-offs |
|---|---|---|
| Database migration system | Data modification is required, or any cardinality other than a direct mapping | Examples: Database Migration Service, Striim, Debezium, tcVision, Cloud Data Fusion |
| DBMS replication | Homogeneous migration where the target is a copy: same schema and values, 1:1 mapping | Logical: flexible, higher latency; physical: faster, not customizable, version dependent |
| Custom functionality | Full control, reuse, lower cost or simpler footprint | Constant maintenance; building blocks: export/import, backup/restore, differential querying |

| Change detection | Preference | Notes |
|---|---|---|
| CDC (transaction log) | Preferred | Built in; least load impact; no loss and in order |
| Differential querying | Least preferred | Needs schema changes (timestamp / sequence, logical delete flag); extra query load |

## Notes

- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Database Migration Service as a migration product is planned for `gcp-hybrid-migration` (planned); Cloud Data Fusion belongs to `gcp-data-pipelines`.
- Source: https://docs.cloud.google.com/architecture/database-migration-concepts-principles-part-1 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [database-migration-concepts-principles-part-1.md](./database-migration-concepts-principles-part-1.md)
- [database-migration-concepts-principles-part-2.md](./database-migration-concepts-principles-part-2.md)
