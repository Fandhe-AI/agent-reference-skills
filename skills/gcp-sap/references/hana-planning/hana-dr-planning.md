---
source: https://docs.cloud.google.com/sap/docs/sap-hana-dr-planning-guide
---

# SAP HANA disaster recovery planning

Overview of disaster recovery (DR) options for SAP HANA systems on Google Cloud: SAP HANA system replication (with and without preload), SAP HANA backups and Persistent Disk Asynchronous Replication. The guide does not replace standard SAP documentation.

## Signature / Usage

### Preparing for disaster recovery

Prepare with SAP HANA system replication to a secondary system, SAP HANA backups, or both. For mission-critical workloads that need fast recovery, use system replication. Recovery from backups costs less but takes longer, because a new system must be created and the backups restored to the desired point in time. In either case use network-based redirection to point client applications to the replacement system's IP address (see the SAP HANA Administration Guide). Starting with SAP HANA SPS09 you can use the Python-based API to create your own HA/DR provider and integrate it with the system replication takeover process, for example to redirect client connections after a takeover ("Implementing a HA/DR Provider"). SAP restrictions, including the distance limit for synchronous replication, also apply on Google Cloud. For cross-region active-passive DR you can use PD Async Replication as an alternative to native options.

### DR using SAP HANA System Replication

- To use resources efficiently and cost-optimize, the secondary can serve non-production use cases such as development or QA; then it is not preloaded with data, so failover takes longer than with a preloaded, in-sync secondary.
- HANA 2 SPS00 supports Active/Active (read enabled) mode, so the secondary supports read access.
- Both synchronous and asynchronous replication are supported. If possible use synchronous replication, where SQL transactions are not committed on the primary until committed on the standby (zero recovery point objective); it can be used for instances in any zones in the same region. If the standby is in a different region, use asynchronous replication, which gives a recovery point objective greater than zero (you might lose small amounts of data in a disaster).
- For all replication scenarios you must manually perform a takeover on the standby system and manually redirect applications to the instance it failed over to. Choose the replication option that fits your RTO and RPO ("Replication Modes for SAP HANA System Replication").

With preload: the database is replicated to a dedicated standby Compute Engine VM with a unique hostname and its own persistent disks, with all SAP HANA data loaded into memory. Failover takes around 90 seconds because all data is preloaded ("System Replication" section in "SAP HANA -- High Availability").

Without preload: replication is to a dedicated standby VM, but data is not loaded into standby memory, so failover can take from minutes to hours depending on the dataset size. Memory requirements of the standby VM are much smaller (for sizing guidance see SAP note 1999880 - FAQ: SAP HANA System Replication, "Which rules apply for memory utilization on secondary system replication sites?", `https://launchpad.support.sap.com/#/notes/1999880`). Get the rowstore memory footprint with:

```sql
SELECT round (sum(USED_FIXED_PART_SIZE + USED_VARIABLE_PART_SIZE)/1024/1024) AS "Row Tables MB" FROM M_RS_TABLES;
```

Cost-saving options without preload:

- Use a low-memory machine type for the standby. A low-memory VM is not supported for SAP HANA in a production system, but you could use it to perform a takeover in a DR scenario and then change the machine type to one with a supported amount of memory afterwards; you must stop the VM to resize, so there is additional downtime before SAP HANA is available.
- Use a high-memory machine type for the standby and share it with development or test systems: set the global allocation limit of SAP HANA to 64 GB ("Change the Global Memory Allocation Limit") and leave the rest of the memory for other systems; when the standby is needed, shut down dev and test, perform a takeover and remove the global allocation limit.
- Synchronous and asynchronous replication can both be used without preload, but synchronous replication requires the source and target instances to be in the same Google Cloud region. An HA/DR provider can address issues such as shutting down dev or test systems on the secondary host.

Triggering a takeover: trigger the SAP HANA System Replication takeover procedure on the standby system. SAP Note 2063657 (`https://launchpad.support.sap.com/#/notes/2063657`) provides guidelines on whether takeover is the best option; follow the standard takeover process ("How To Perform System Replication for SAP HANA 2.0"). In cases of data issues or software failure there might be no automatic notification to perform the takeover; consider a custom solution to send alerts with Cloud Monitoring or HANA monitoring tools.

### DR using SAP HANA backups

When a longer RTO is acceptable and your RPO is greater than 15 minutes, you can restore from backup. Make frequent copies of backup files, especially log backups, to a Cloud Storage bucket or other long-term storage outside the region of your SAP HANA system. Document the primary system's infrastructure and create scripts that quickly create a replacement system to restore your backups to (see the "Backup and recovery" section of the SAP HANA operations guide).

### DR using PD Async Replication

PD Async Replication replicates data between two Google Cloud regions with low RPO and low RTO block-storage asynchronous replication for cross-region active-passive DR. After a regional outage you can fail over your SAP data to a secondary region and restart the workload there. It manages replication for Compute Engine-based SAP workloads at the infrastructure level instead of the SAP workload level. It replicates from a primary disk attached to a running workload to a secondary blank disk in another region.

Limitations: only balanced Persistent Disk (`pd-balanced`) and performance (SSD) Persistent Disk (`pd-ssd`) volumes in supported region pairs. Monitor and evaluate the rate of change on your workload against PD Async Replication capability using the metrics for your disk pair ("Review Persistent Disk Asynchronous Replication performance"). The metric `async_replication/sent_bytes_count` is not expected to show a constant increase in the amount of data transferred, because it represents the delta of the number of bytes sent through the cross-region network.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-dr-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the Active/Active (read enabled) statement here says "HANA 2 SPS00", while the HA planning guide says "Starting with SAP HANA 2.0 SPS1" (https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide); both are quoted as the pages write them.
- A takeover moves the production database to the standby and is a manual step; test the procedure in a non-production system first. Resizing the standby VM stops it.
- The source also shows two system replication diagrams (preload and without preload); they are omitted.
- Persistent Disk Asynchronous Replication belongs to `gcp-compute`; Cloud Storage buckets belong to `gcp-storage`; Cloud Monitoring alerts belong to `gcp-observability`.

## Related

- [hana-ha-planning-cluster.md](./hana-ha-planning-cluster.md)
- [hana-ha-planning-vip.md](./hana-ha-planning-vip.md)
- [hana-disk-storage.md](./hana-disk-storage.md)
