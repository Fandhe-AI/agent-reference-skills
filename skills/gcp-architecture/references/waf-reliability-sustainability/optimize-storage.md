---
source: https://docs.cloud.google.com/architecture/framework/sustainability/optimize-storage
---

# Optimize data and storage for sustainability

This principle in the sustainability pillar provides recommendations to optimize the energy efficiency and carbon footprint of storage resources in Google Cloud.

## Signature / Usage

### Principle overview

- Stored data isn't a passive resource: energy is consumed and carbon emissions occur throughout the data lifecycle, and every gigabyte requires continuously powered, cooled, and managed physical infrastructure. Treat data as a valuable but environmentally costly asset and prioritize proactive data governance.
- Decisions on retention, quality, and location can substantially reduce cloud costs and energy consumption: minimize stored data, optimize where and how you store it, and implement automated deletion and archival.

### Prioritize high-value data

Unused, duplicated, or obsolete stored data continues to consume energy.

- **Identify and eliminate duplication**: establish policies to prevent needless replication of datasets across projects or services; use central repositories like BigQuery datasets or Cloud Storage buckets as single sources of truth and grant appropriate access.
- **Remove shadow data and dark data**: *dark data* is data whose utility or owner is unknown; *shadow data* means unauthorized copies. Scan storage with a data discovery and cataloging solution like Knowledge Catalog, audit findings regularly, and archive or delete as appropriate.
- **Minimize the data volume for AI workloads**: store only the features and processed data required for training and serving; use data sampling, aggregation, and synthetic data generation where possible.
- **Integrate data quality checks**: implement automatic data validation and cleaning pipelines at ingestion with services like Managed Service for Apache Spark, Dataflow, or Knowledge Catalog. Low-quality data wastes storage and causes unnecessary energy consumption in later analytics or AI training.
- **Review the value density of data**: periodically review high-volume datasets like logs and IoT streams to determine whether data can be summarized, aggregated, or down-sampled to maintain the required information density and reduce the physical storage volume.
- **Critically evaluate the need for backups**: assess backups of data that can be regenerated with minimal effort (intermediate ETL results, ephemeral caches, training data derived from a stable, permanent source). Retain backups only for data that is unique or expensive to recreate.

### Optimize storage lifecycle management

Automate the lifecycle so that when data's utility declines it moves to an energy-efficient storage class or is retired.

- **Select an appropriate Cloud Storage class**: automate transitions to lower-carbon classes by access frequency with Object Lifecycle Management. Use Standard storage only for actively used datasets (such as current production models); move older AI training datasets or less-frequently accessed backups to Nearline or Coldline; for long-term retention use Archive storage, which is optimized for energy efficiency at scale.
- **Implement aggressive data lifecycle policies**: define clear, automated time to live (TTL) policies for non-essential data (log files, temporary model artifacts, outdated intermediate results) and use lifecycle rules to delete it after a defined period.
- **Mandate resource tagging**: mandate consistent tags and labels on all Cloud Storage buckets, BigQuery datasets, and persistent disks indicating data owner, purpose, and retention period. Use Organization Policy Service constraints to ensure required tags such as retention period are applied. Tags let you automate lifecycle management, create granular FinOps reports, and produce carbon emissions reports.
- **Right-size and deprovision compute storage**: regularly audit persistent disks attached to Compute Engine instances for over-provisioning; use snapshots only when necessary for backup and delete old, unused snapshots; for databases use data retention policies to reduce the size of the underlying persistent disks.
- **Optimize the storage format**: for analytics storage, prefer compressed, columnar formats like Parquet or optimized Avro over row-based formats like JSON or CSV, reducing disk space and improving read efficiency (and the associated compute and I/O energy).

### Optimize regionality and data movement

Physical location and movement of data affect network resource consumption and storage energy.

- **Select low-carbon storage regions**: depending on compliance requirements, store data in regions with a higher percentage of carbon-free energy (CFE) or lower grid carbon intensity. Restrict creation of storage buckets in high-carbon regions with the resource locations Organization Policy constraint.
- **Minimize replication**: replicate across regions only to meet mandatory disaster recovery (DR) or high-availability (HA) requirements. Cross-region and multi-region replication significantly increase energy cost and carbon footprint.
- **Optimize data processing locations**: deploy compute-intensive workloads like AI training and BigQuery processing in the same region as the data source to reduce network transfer energy.
- **Optimize data movement for your partners and customers**: for large volumes across services, locations, and providers, encourage partners and customers to use Storage Transfer Service or data-sharing APIs; avoid mass data dumps. For public datasets, use Requester Pays buckets to shift transfer and processing costs and environmental impact to end users.

## Options / Props

| Technique | Storage class / mechanism named |
|-----------|---------------------------------|
| Actively used datasets | Standard storage |
| Older AI training datasets, less-frequently accessed backups | Nearline or Coldline |
| Long-term retention | Archive storage |
| Automating class transitions and deletion | Object Lifecycle Management; lifecycle rules with TTL |
| Analytics storage formats | Parquet or optimized Avro (preferred over JSON or CSV) |

## Notes

- Source inconsistency: the source says to automate transitions "to lower-carbon storage classes based on access frequency by using Object Lifecycle Management". Object Lifecycle Management conditions in the Cloud Storage documentation (https://docs.cloud.google.com/storage/docs/lifecycle, retrieved 2026-11-30) are `age`, `createdBefore`, `customTimeBefore`, `daysSinceCustomTime`, `daysSinceNoncurrentTime`, `isLive`, `matchesPrefix` / `matchesSuffix`, `matchesStorageClass`, `noncurrentTimeBefore`, `numNewerVersions`, and `sizeAboveBytes` / `sizeBelowBytes`; none is based on access. For transitions by access, the Autoclass documentation (https://docs.cloud.google.com/storage/docs/autoclass, retrieved 2026-11-30) states that "The Autoclass feature automatically transitions objects in your bucket to appropriate storage classes based on each object's access pattern." Use Autoclass for access-based transitions and Object Lifecycle Management for age-based or other condition-based transitions. Cloud Storage is covered by gcp-storage.
- Source inconsistency: the source says "For databases, use data retention policies to reduce the size of the underlying persistent disks." Deleting data reduces the amount of data stored, not the provisioned disk size. The Compute Engine documentation (https://docs.cloud.google.com/compute/docs/disks/resize-persistent-disk, retrieved 2026-11-30) states that "You can't directly decrease the size of a Persistent Disk. If the provisioned size of a Persistent Disk volume is too large, then you must replace the disk with a new, smaller disk." For Cloud SQL, the documentation (https://docs.cloud.google.com/sql/docs/mysql/instance-settings, retrieved 2026-11-30) states that "Automatic storage increases are permanent, but you can manually shrink your storage capacity if it becomes larger than your application needs." Provisioned disks are billed by size, so after deleting data, move to a smaller disk or shrink the Cloud SQL storage to lower the bill. Persistent Disk is covered by gcp-compute; Cloud SQL by gcp-databases-relational.
- Source inconsistency: the source lists "columnar formats like Parquet or optimized Avro". The BigQuery documentation (https://docs.cloud.google.com/bigquery/docs/loading-data-cloud-storage-parquet, retrieved 2026-11-30) states that "Parquet is an open-source, column-oriented data format". Avro is not columnar: the Apache Avro specification (https://avro.apache.org/docs/1.12.0/specification/, retrieved 2026-11-30) states that "A file data block consists of: A long indicating the count of objects in this block." and stores "The serialized objects. If a codec is specified, this is compressed by that codec." Each block holds whole records, so reading a few columns still reads every field. Choose Parquet (or another columnar format) when you need column pruning; Avro offers compression and an embedded schema, not columnar reads. The "Parquet or optimized Avro" row in the table above restates the source. BigQuery is covered by gcp-bigquery.
- Product how-to belongs to `gcp-storage`, `gcp-bigquery`, `gcp-knowledge-catalog`, `gcp-data-pipelines`, and `gcp-foundation` (Organization Policy).
- Links named by the source: Object Lifecycle Management https://docs.cloud.google.com/storage/docs/lifecycle ; Knowledge Catalog https://docs.cloud.google.com/knowledge-catalog/docs/introduction ; resource locations constraint https://docs.cloud.google.com/organization-policy/restrict-locations ; Storage Transfer Service https://docs.cloud.google.com/storage-transfer/docs/overview ; Requester Pays https://docs.cloud.google.com/storage/docs/requester-pays ; Carbon-free energy for Google Cloud regions https://cloud.google.com/sustainability/region-carbon
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/sustainability/optimize-storage (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sustainability.md](./sustainability.md)
- [low-carbon-regions.md](./low-carbon-regions.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
