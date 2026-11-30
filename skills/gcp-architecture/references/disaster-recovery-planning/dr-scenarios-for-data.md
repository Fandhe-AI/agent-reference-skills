---
source: https://docs.cloud.google.com/architecture/dr-scenarios-for-data
---

# Disaster recovery scenarios for data

Third part of the DR series: scenarios for backing up and recovering data and databases when production is on premises, on Google Cloud, or on another cloud, with Google Cloud as (or alongside) the recovery site.

## Signature / Usage

### Data vs database backups

- Data backups: copying a discrete amount of data from one place to another, either to recover from corruption by restoring a known good state directly in production, or to restore data in the DR environment if production is down. Typically a small to medium RTO and a small RPO.
- Database backups: more complex because they typically involve recovering to a point in time. Besides backup and restore, ensure the recovery database mirrors the production configuration (same version, mirrored disk configuration) and back up transaction logs. During recovery, restore database functionality, apply the latest database backup, then the transaction logs backed up after it. Because of complications such as matching versions between production and recovery systems, "adopting a high-availability-first approach" to minimize recovery time lets you achieve smaller RTO and RPO values.

### Production environment is on-premises (Google Cloud is the recovery site)

#### Data backup, solution 1: scheduled task to Cloud Storage

- Building block: Cloud Storage. Automate with the `gcloud storage` command or Cloud Storage client libraries.

```bash
gcloud storage cp -r SOURCE_DIRECTORY gs://BUCKET_NAME
```

- Replace `SOURCE_DIRECTORY` with the path to the source directory and `BUCKET_NAME` with a bucket name that meets the bucket name requirements.
- Steps: (1) install the gcloud CLI on the on-premises machine that uploads the data; (2) create a bucket as the backup target; (3) create a service account; (4) create an IAM policy restricting who can access the bucket and its objects, including that service account; (5) use service account impersonation so your local Google Cloud user (or service account) impersonates the new service account, or create a new user for this purpose; (6) test upload and download in the target bucket; (7) schedule the upload script (Linux `crontab`, Windows Task Scheduler); (8) configure a recovery process using `gcloud storage` to recover data to the DR environment on Google Cloud.
- `gcloud storage rsync` performs incremental syncs: it makes the bucket contents the same as the source directory by copying missing or changed files. If the data changed between backups is small relative to the whole, it can be more efficient than `gcloud storage cp`, enabling a more frequent schedule and lower RPO.

Adapted (not in the official docs): removed the stray space after `gs://` (the source writes `gcloud storage rsync -r SOURCE_DIRECTORY gs:// BUCKET_NAME `), matching the `gs://BUCKET_NAME` form of the `cp` example above.

```bash
gcloud storage rsync -r SOURCE_DIRECTORY gs://BUCKET_NAME
```

#### Data backup, solution 2: Transfer service for on-premises data

- Building blocks: Cloud Storage, Transfer service for on-premises data. Developing custom scripts that are scalable, reliable and maintainable is non-trivial; "Custom scripts can often lead to lowered RPO values and even increased risks of data loss." For moving large volumes see the "Move or back up data from on-premises storage" guidance: https://docs.cloud.google.com/storage-transfer/docs/transfer-options#move_or_back_up_data_from_on-premises_storage

#### Data backup, solution 3: partner gateway

- Building blocks: Cloud Interconnect, Cloud Storage tiered storage. On-premises applications are often integrated with third-party solutions that use a tiered storage pattern (recent backups on faster storage, older ones moved to cheaper, slower storage); on Google Cloud the storage classes are the slower tier.
- A partner gateway between on-premises storage and Google Cloud manages the transfer from the on-premises NAS appliance or SAN to Cloud Storage over a dedicated interconnection.
- On failure, the backed-up data must be recovered to the DR environment, which serves production traffic until you revert; how depends on the application and the partner solution.
- Managed Google Cloud databases can also be DR destinations: for example Cloud SQL for SQL Server supports transaction log imports (export logs from on-premises SQL Server, upload to Cloud Storage, import into Cloud SQL for SQL Server).

#### Database backup, solution 1: recovery server on Google Cloud

- Setup: (1) create a database backup with the DBMS's built-in mechanism; (2) connect on-premises and Google Cloud networks; (3) create a Cloud Storage bucket as the backup target; (4) copy backup files with `gcloud storage` or a partner gateway; (5) copy transaction logs to the recovery site (keeps RPO small).
- Recovery sequence: (1) create a custom image of your database server on Google Cloud with the same configuration as the on-premises server; (2) implement a process to copy backup and transaction log files to Cloud Storage; (3) start a minimally sized instance from the custom image and attach needed persistent disks; (4) set the auto delete flag to false for the persistent disks; (5) apply the latest backup file; (6) apply the latest transaction log files; (7) replace the minimal instance with a larger one that can accept production traffic; (8) switch clients to the recovered database.
- Return to production, once it can support workloads: (1) back up the database running on Google Cloud; (2) copy the backup file to production; (3) apply it to the production database; (4) prevent clients from connecting to the database in Google Cloud (for example by stopping the service) - from this point the application is unavailable until the production restore finishes; (5) copy and apply remaining transaction log files in production; (6) redirect client connections to production.

#### Database backup, solution 2: replication to a standby server on Google Cloud

- To reach very small RTO and RPO, replicate (not just back up) data and in some cases database state in real time to a replica.
- Setup: connect the networks; create a custom image of the database server with the same configuration as on premises; start an instance from it and attach persistent disks; set the persistent disks' auto delete flag to false; configure replication per the database software's instructions; in normal operation clients point to the on-premises server. In a disaster, switch clients to the standby on Google Cloud.
- After production is back, resynchronize the production database server with the Google Cloud server, then switch clients back.

### Production environment is Google Cloud

#### Data backup and recovery

- Common pattern: tiered storage. Building blocks: Cloud Storage tiered storage classes (Nearline, Coldline, Archive). Data moves to lower-cost tiers because access is less likely. Nearline, Coldline and Archive have additional retrieval costs for data or metadata and minimum storage durations that are charged (see the Cloud Storage pricing page, https://cloud.google.com/storage/pricing).

#### Self-managed database backup and recovery

- With a self-managed database (for example MySQL, PostgreSQL or SQL Server on Compute Engine) the same operational concerns apply as on premises, without managing the underlying infrastructure. Backup and DR Service is a centralized, cloud-native backup and recovery solution for cloud and hybrid workloads; it has pages for MySQL, PostgreSQL and Microsoft SQL Server.
- Alternatively set up HA configurations with DR building block features to keep RTO small, and design the database configuration so recovery gets as close as possible to the pre-disaster state (keeps RPO small).

##### Recovering a database server without synchronizing state

- Building blocks: Compute Engine, managed instance groups, Cloud Load Balancing (internal load balancing). Reacts automatically to failure without manual recovery.
- Configure: (1) create a VPC network; (2) create a custom image configured with the database server: write database and log files to an attached standard persistent disk; create a snapshot of that disk; configure a startup script to create a persistent disk from the snapshot and mount it; create a custom image of the boot disk; (3) create an instance template using the image; (4) configure a managed instance group from the template with a target size of 1; (5) configure health checking using Cloud Monitoring metrics; (6) configure internal load balancing using the managed instance group; (7) configure a scheduled task for regular snapshots of the persistent disk.
- When a replacement instance is needed this automatically: brings up another database server of the correct version in the same zone; attaches a persistent disk with the latest backup and transaction log files; minimizes client reconfiguration; ensures the same Google Cloud security controls (IAM policies, firewall settings) apply because the instance comes from the template.
- The internal load balancer keeps the same IP address; the template and custom image keep configuration identical; snapshot frequency dictates the RPO; the latest transaction log files written to the disk are also restored automatically. The managed instance group provides HA in depth; a target size of one ensures only one active instance serves traffic.
- Standard persistent disks are zonal, so after a zonal failure snapshots are required to re-create disks. Snapshots are also available across regions, so you can restore in the same or a different region. Variation: regional persistent disks in place of standard ones (then no snapshot restore is needed in recovery). The choice is dictated by budget and RTO and RPO values.

##### Recovering from partial corruption in very large databases

- Persistent Disk Asynchronous Replication offers block storage replication with low RPO and low RTO for cross-region active-passive DR; manages replication for Compute Engine workloads at the infrastructure level rather than the workload level.
- For petabyte-scale databases an outage may affect only part of the data; minimize the data you restore. Strategies: store data in different tables for specific time periods (restore only a subset into a new table); store the original data on Cloud Storage so you can create a new table and reload the uncorrupted data, then point applications at it. Note: this gives good availability with only a small interruption, but unless application-level controls prevent access to the corrupted data it "can result in inaccurate results during later analysis".
- If your RTO permits, keep applications offline until the uncorrupted data has been restored to a new table.

#### Managed database services on Google Cloud

- Managed databases are designed for scale, so traditional RDBMS backup and restore mechanisms are usually not available; as with self-managed petabyte-scale databases, minimize the data to restore. Per product:
- Bigtable: replication (higher availability than a single cluster, additional read throughput, higher durability and resilience to zonal or regional failures); managed backups (copy of a table's schema and data, restore to a new table); export as Hadoop sequence files to Cloud Storage and import into another Bigtable instance; replicate asynchronously across zones within a region.
- BigQuery: long term storage - if a table is not edited for 90 consecutive days its storage price automatically drops by 50 percent with no degradation of performance, durability, availability or functionality; editing reverts to regular pricing and restarts the 90 day countdown. BigQuery is replicated to two zones in a single region, "but this won't help with corruption in your tables", so plan recovery: if corruption is caught within 7 days, query the table at a past point in time using snapshot decorators; export data and create a new table excluding the corrupted data; store data in different tables per time period; make copies of datasets at specific times (for corruption beyond what a point-in-time query captures, for example more than 7 days ago; a dataset can also be copied to another region for regional failures); store the original data on Cloud Storage and reload.
- Firestore: managed export and import service using a Cloud Storage bucket; build a process to recover from accidental deletion.
- Cloud SQL: enable automated backups and binary logging to allow point-in-time recovery into a fresh Cloud SQL instance; configure HA and cross-region replicas to maximize uptime in zonal or regional failure. If near-zero downtime planned maintenance is enabled, you can simulate such events on Cloud SQL for MySQL and PostgreSQL to evaluate impact. For Cloud SQL Enterprise Plus edition, advanced disaster recovery simplifies recovery and fallback "with zero data loss after you perform a cross-regional failover".
- Spanner: Dataflow templates for full export to Avro files in Cloud Storage and a template to re-import into a new database; the Dataflow connector for more controlled backups (read speed depends on configured nodes, which directly affects RTO); commit timestamp for incremental backups (select only rows added or modified since the last full backup); Spanner Backup and Restore creates consistent backups retained for up to 1 year, with lower RTO than export because restore directly mounts the backup; for small RTO a warm standby Spanner instance with the minimum nodes required for storage and read/write throughput; point-in-time recovery (PITR) recovers from a past point up to a maximum of 7 days.
- Managed Airflow: schedule regular backups of multiple Google Cloud databases with a DAG (for example daily) that copies data to another project, dataset or table, or exports to Cloud Storage, using Cloud Platform operators. Examples: export a BigQuery table to Cloud Storage with `BigQueryToCloudStorageOperator`; export Firestore in Datastore mode with `DatastoreExportOperator`; export MySQL tables with `MySqlToGoogleCloudStorageOperator`; export Postgres tables with `PostgresToGoogleCloudStorageOperator`.

### Production environment is another cloud

- Data: Storage Transfer Service is compatible with Amazon S3 and is "the recommended way to transfer objects from Amazon S3 to Cloud Storage". Transfer jobs schedule periodic synchronization with filters on file creation dates, filename filters and times of day.
- To achieve the RPO consider: rate of change (higher rate needs more resources per incremental period); transfer performance (bandwidth for large files; QPS can be limiting for many small files - schedule multiple concurrent jobs if bandwidth suffices; measure with a representative subset of real data); frequency (data freshness equals the last scheduled transfer, so intervals must not exceed the RPO - for a 1 day RPO, schedule at least once a day); monitoring and alerts (subscribe to Storage Transfer Service Pub/Sub notifications to handle unexpected failures or changed completion times).
- Databases: built-in backup mechanisms and other clouds' techniques are out of scope. For non-managed databases on compute services use your production provider's HA facilities, extend them to an HA deployment on Google Cloud, or use Cloud Storage as the ultimate destination for cold storage of database backup files.

## Options / Props

### Scenario summary

| Production location | Data approach | Database approach |
| --- | --- | --- |
| On-premises | Scheduled `gcloud storage` task; Transfer service for on-premises data; partner gateway over Cloud Interconnect | Recovery server on Google Cloud (backup + transaction logs); replication to a standby server |
| Google Cloud | Tiered storage (Nearline, Coldline, Archive) | Self-managed: Backup and DR Service or MIG of size 1 with internal load balancing; managed: per-product backup, export, replication, PITR |
| Another cloud | Storage Transfer Service (Amazon S3 to Cloud Storage) | Provider HA extended to Google Cloud, or Cloud Storage for cold backups |

### Managed database recovery options named in the source

| Product | Mechanisms named |
| --- | --- |
| Bigtable | Replication; backups; export as Hadoop sequence files |
| BigQuery | Snapshot decorators (within 7 days); export; per-period tables; dataset copies; originals on Cloud Storage |
| Firestore | Managed export and import via Cloud Storage |
| Cloud SQL | Automated backups + binary logging (PITR); HA; cross-region replicas; advanced DR (Enterprise Plus) |
| Spanner | Dataflow export/import (Avro); Dataflow connector; commit timestamp; Backup and Restore (up to 1 year); warm standby; PITR (up to 7 days) |

## Notes

- Source inconsistency: the source says "If the corruption is caught within 7 days"; the BigQuery documentation (https://docs.cloud.google.com/bigquery/docs/time-travel, retrieved 2026-11-30) states that the time travel window is configurable from 2 to 7 days at the dataset or project level, with a default of 7 days. With a shorter window a point-in-time query cannot recover older corruption, so check the configured window and use dataset copies or table snapshots when needed. BigQuery is covered by gcp-bigquery.
- Source inconsistency: the source says advanced disaster recovery gives "zero data loss after you perform a cross-regional failover"; the Cloud SQL documentation (https://docs.cloud.google.com/sql/docs/postgres/intro-to-cloud-sql-disaster-recovery, retrieved 2026-11-30) states that a replica failover promotes the DR replica immediately and can lose data if the replica lags (replication is asynchronous, so the cross-region failover RPO is likely non-zero), while a switchover waits until the DR replica catches up to zero lag and requires both the primary and the DR replica to be online. Do not assume a zero RPO for the failover itself; the zero-data-loss claim applies to the switchover and the fallback after it. Cloud SQL is covered by gcp-databases-relational.
- Source inconsistency: the source says Persistent Disk Asynchronous Replication "offers block storage replication with low RPO and low RTO" under recovery from partial corruption; the Compute Engine data protection documentation (https://docs.cloud.google.com/compute/docs/disks/data-protection, retrieved 2026-11-30) states that replication protects against infrastructure failure, not against data corruption, user error or malicious attacks. Do not rely on Asynchronous Replication to recover from corruption; use snapshots or backups. Persistent Disk replication is covered by gcp-compute.
- Source: https://docs.cloud.google.com/architecture/dr-scenarios-for-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `rsync` example is written `gcloud storage rsync -r SOURCE_DIRECTORY gs:// BUCKET_NAME ` (a space after `gs://`); it is written as `gcloud storage rsync -r SOURCE_DIRECTORY gs://BUCKET_NAME` here to match the `gcloud storage cp` example. Both commands keep the source's `gcloud storage` form; they were not checked against gcloud 593.0.0 help.
- Product-level setup belongs to gcp-storage (Cloud Storage, Backup and DR), gcp-databases-relational (Cloud SQL, Spanner), gcp-databases-nosql (Bigtable, Firestore), gcp-bigquery, gcp-data-pipelines (Managed Airflow, Dataflow), gcp-compute and gcp-load-balancing.
- Managed Service for Apache Airflow (formerly Cloud Composer): the source says "Managed Airflow".
- The tables in Options / Props summarize the source's prose; the source has no such tables.

## Related

- [dr-scenarios-planning-guide.md](./dr-scenarios-planning-guide.md)
- [dr-scenarios-building-blocks.md](./dr-scenarios-building-blocks.md)
- [dr-scenarios-for-applications.md](./dr-scenarios-for-applications.md)
