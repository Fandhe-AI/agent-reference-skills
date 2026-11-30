---
source: https://docs.cloud.google.com/architecture/database-migration-concepts-principles-part-1
---

# Database migration: Concepts and principles, part 1 (terminology and classification)

Introduces concepts, principles, terminology and architecture of near-zero downtime database migration for cloud architects migrating databases to Google Cloud from on-premises or other clouds. It does not describe how to set up a particular migration technology. This page covers the definitions and the classification of migrations; the migration architecture, pitfalls and non-functional aspects are on the companion page. Part 2 covers setting up and executing the migration, including failure scenarios.

## Signature / Usage

### Overview

- "Database migration is the process of migrating data from one or more source databases to one or more target databases by using a database migration service." Afterwards the dataset resides fully (possibly restructured) in the targets; clients are switched over and the source databases are turned down.
- The document covers: services and technologies involved; homogeneous vs heterogeneous migration; tradeoffs and selection of a downtime tolerance; a setup architecture that supports a fallback if unforeseen errors occur.
- Generic architecture: a database migration service runs within Google Cloud and accesses both source and target databases. Variants: (a) source in an on-premises data center or remote cloud to a managed database like Spanner; (b) migration to a database on Compute Engine. The architecture and configuration are the same for managed and unmanaged targets.

### Terminology

- source database: contains data to be migrated to one or more target databases.
- target database: receives data migrated from one or more source databases.
- database migration: data migration from source to target databases with the goal of turning down the source systems afterward; the entire dataset or a subset is migrated.
- homogeneous migration: source and target are the same database management system from the same provider.
- heterogeneous migration: source and target are different database management systems from different providers.
- database migration system: software or service that connects to source and target databases and performs data migrations.
- data migration process: a configured or implemented process executed by the system to transfer data, possibly transforming it.
- database replication (database streaming): a continuous transfer of data from sources to targets without the goal of turning down the sources; an ongoing process.

### Classification of database migrations

#### Replication versus migration

- Migration: after data is completely migrated you delete the source databases and redirect clients. Sometimes sources are kept as a fallback; after targets operate reliably, sources are eventually deleted.
- Replication: continuous transfer without deleting sources; a defined starting time but typically no defined completion time; it might be stopped or become a migration. This document discusses only database migration.

#### Partial versus complete migration

A migration is understood as a complete and consistent transfer. You define the initial dataset as a complete database or a partial database (a subset) plus every change committed on the source thereafter.

#### Heterogeneous migration versus homogeneous migration

- Homogeneous: same database technology (for example MySQL to MySQL, Oracle to Oracle), including a self-hosted system such as PostgreSQL to a managed version such as Cloud SQL for PostgreSQL or AlloyDB for PostgreSQL. Schemas are likely identical; if different, data must be transformed during migration.
- Heterogeneous: different technologies (for example Oracle to Spanner), between the same data models (relational to relational) or different data models (relational to key-value).
- Different technologies don't necessarily mean different data models (Oracle, MySQL, PostgreSQL and Spanner all support the relational model; multi-model databases support several, and JSON documents can be migrated to MongoDB with little or no transformation).
- An alternative categorization by data model more accurately expresses complexity and effort (Oracle to Spanner is homogeneous when both use the relational model; heterogeneous if JSON objects in Oracle move to a relational model in Spanner). The rest of the document uses the common industry categorization by database systems.

#### Migration downtime: zero versus minimal versus significant

Switching clients involves: closing connections to sources and creating new connections to targets (ideally gracefully, without unnecessarily rolling back ongoing transactions); migrating remaining changes after connections close (called draining); and possibly testing targets and clients against their service level objectives (SLOs).

- "In a migration, achieving truly zero downtime for clients is impossible." Near-zero downtime ways: start test clients in read-only mode against targets long before switch over (testing concurrent with migration); make the data in flight as small as possible as the switch over approaches (less draining); start new clients on targets concurrently with existing clients on sources so they are ready as soon as data is drained.
- Significant downtime may be acceptable for business reasons, which simplifies the approach: for homogeneous migration, export and import or backup and restore are perfect approaches; for heterogeneous migration, the system doesn't have to deal with source updates. Establish that the acceptable downtime is long enough for the migration and follow-up testing; if it cannot be clearly established or is unacceptably long, plan a minimal-downtime migration.

#### Database migration cardinality

- 1:1 direct mapping: a source is migrated without changes to a target.
- Consolidation (n:1): several sources to fewer targets (or one), to simplify management or use a target that can scale.
- Distribution (1:n): one source to several targets, for example a large centralized database with regional data to regional targets.
- Re-distribution (n:m): several sources to several targets, for example sharded sources with shards of very different sizes, evenly redistributed.
- Migration is an opportunity to redesign the database architecture.

#### Migration consistency

Consistent means: Complete (all data specified is migrated, all data or a subset); Duplicate free (each piece migrated once, and only once); Ordered (changes applied to the target in the same order as they occurred in the source; essential for data consistency). Alternatively: after completion the data state between source and target is equivalent (for example the same tables and rows in a homogeneous direct mapping). This matters because not all migrations apply transactions sequentially (for example backup and restore when significant downtime is possible).

#### Active-passive versus active-active migration

- Active-passive: sources can be modified during the migration; targets allow only read-only access.
- Active-active: clients write into both source and target databases; conflicts can occur (the same item modified conflictingly), so you might need conflict resolution rules. "In an active-active migration, you must be able to resolve all data conflicts by using conflict resolution rules. If you cannot, you might experience data inconsistency."

## Options / Props

| Classification axis | Values | Notes |
|---|---|---|
| Replication vs migration | Replication (ongoing, sources kept); migration (sources turned down) | Document covers migration only |
| Scope | Complete; partial (subset plus every later change) | |
| Technology | Homogeneous; heterogeneous | Alternative: by data model |
| Downtime | Zero (impossible); near-zero / minimal; significant | Significant: export/import or backup/restore for homogeneous |
| Cardinality | 1:1; consolidation n:1; distribution 1:n; re-distribution n:m | |
| Consistency | Complete; duplicate free; ordered | |
| Write access | Active-passive; active-active | Active-active needs conflict resolution rules |

## Notes

- Related guides named in the source: Migrating from PostgreSQL to Spanner (https://docs.cloud.google.com/spanner/docs/migrating-postgres-spanner), Migrating from an Oracle OLTP system to Spanner (https://docs.cloud.google.com/solutions/migrating-oracle-to-cloud-spanner), Database migration guides (https://docs.cloud.google.com/solutions/database-migration), and part 2 (https://docs.cloud.google.com/solutions/database-migration-concepts-principles-part-2).
- Database Migration Service as a migration product is planned for `gcp-hybrid-migration` (planned); Cloud SQL, AlloyDB and Spanner belong to `gcp-databases-relational`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/database-migration-concepts-principles-part-1 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [database-migration-concepts-principles-part-1-architecture.md](./database-migration-concepts-principles-part-1-architecture.md)
- [database-migration-concepts-principles-part-2.md](./database-migration-concepts-principles-part-2.md)
