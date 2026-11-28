---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/replication
---

# Cloud Data Fusion Replication overview

Replication continuously copies data in real time from operational datastores such as SQL Server and MySQL into BigQuery. You can create a new Cloud Data Fusion instance and add the Replication app, or add the app to an existing instance. Benefits: assessment of schema incompatibilities, connectivity issues and missing features before starting; log-based replication into BigQuery from Microsoft SQL Server (SQL Server CDC) and MySQL (MySQL binary log); change data capture that minimizes outbound data charges on production systems; zero-downtime snapshot for the initial load followed by high-throughput continuous replication; dashboards for replication performance and data delivery SLAs; support for data residency, CMEK and VPC Service Controls.

## Signature / Usage

Add Replication to an existing instance by enabling the Replication (CDC) accelerator (example from the enable-replication page):

Adapted (not in the official docs): the URL is quoted; the body field is `acceleratorType`, the `datafusion` v1 Discovery name, instead of the source's `accelerator_type` (see Notes).

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://datafusion.googleapis.com/v1/projects/PROJECT_NAME/locations/LOCATION/instances/INSTANCE_NAME?updateMask=accelerators" \
    -X PATCH \
    -d '{ "accelerators":[{"acceleratorType":"CDC", "state":"ENABLED"}]} '
```

## Options / Props

### Replication entities

| Entity | Description |
|---|---|
| Replication | Replication is a capability of Cloud Data Fusion that makes it possible to replicate data continuously at low-latency from operational datastores into analytical data warehouses. Create a replication job by configuring a source and a target with optional transformations. |
| Source | Reads database, table, or column change events and makes them available for further processing in a replication job. A replication job contains one source, which relies upon a change capture solution to provide the changes. There can be multiple sources for a database, each with a different change capture solution. A source is a pluggable module built using the plugin architecture of CDAP. If a source is not available to meet your needs, you can build your own by implementing the source interface, and then upload it to CDAP or Cloud Data Fusion. |
| Target | Writes changes received from a source into a target database. A replication job contains one target. A target is a pluggable module built using the plugin architecture of CDAP. If a target is not available to meet your needs, you can build your own by implementing the target interface then upload it to CDAP or Cloud Data Fusion. |
| Source properties | Configures the source, including connection details, source database and table names, credentials, and other properties. |
| Target properties | Configures the target, including connection details, target database and table names, credentials, and other properties. |
| Replication job properties | Configures replication job including failure thresholds, staging areas, notifications, and validation settings. |
| Draft | A saved, partially completed replication job. When the replication job definition is complete, it can be started. |
| Events | Change events in the source to be replicated to the target. Events include inserts, updates, deletes, and DDL (Data Definition Language) changes. |
| Insert | Addition of new records in the source. |
| Update | Update to existing records in the source. |
| Delete | Removal of existing records in the source. |
| DDL change | An event that contains a schema change, such as a change in the data type or name. |
| Logs | The operational logs of a replication job. |
| Replication job detail | A detail page with replication job information, such as its current state, operational metrics, historical view over time, validation results, and its configuration. |
| Dashboard | A page that lists the state of all change data capture activities, including throughput, latency, failure rates, and validation results. |

### Actions

| Actions | Description |
|---|---|
| Deploy | Creating a new replication job by following a web interface flow to specify a source, target, and their configuration. |
| Save | Saving a partially created replication job to resume creation later. |
| Delete | Deleting an existing replication job. Only stopped pipelines can be deleted. |
| Start | Starting a replication job. If there are changes to be processed, the replication job enters the `active` state; otherwise, it enters the `waiting` state. |
| Stop | Stopping a replication job. The replication job stops processing changes from the source. |
| View logs | Viewing logs of a replication job for debugging or other analysis. |
| Search | Searching for a replication job by its name, description, or other replication job metadata. |
| Assess | Assessing the impact of replication prior to starting replication. Assessing a replication job generates an assessment report that flags schema incompatibilities and missing features. |

### Replicator states

| Replicator states | Description |
|---|---|
| Deployed | The replication job is deployed, but not started. In this state, a replication job does not replicate events. |
| Starting | The replication job is initializing, and is not ready to replicate changes. |
| Running | The replication job is started, and is replicating changes. |
| Stopping | The replication job is stopping. |
| Stopped | The replication job is stopped. |
| Failed | The replication job failed due to fatal errors. |

### Table states

| Concept | Description |
|---|---|
| Snapshotting | The replication job is taking a snapshot of the current state of the table prior to replicating changes. |
| Replicating | The replication job is replicating changes from the source table into the destination table. |
| Failing | The replication job is failing to replicate changes from the source table due to error. |

### Metrics

| Concept | Description |
|---|---|
| Inserts | The number of inserts applied to the target in the selected time period. |
| Updates | The number of updates applied to the target in the selected time period. |
| Deletes | The number of deletes applied to the target in the selected time period. |
| DDLs | The number of DDL changes applied to the target in the selected time period. |
| Throughput | The number of events and the number of bytes replicated to the target in the selected time period. |
| Latency | The latency at which data is replicated to the target in the selected time period. |

### Components

| Component | Description |
|---|---|
| Service | Oversees the end-to-end orchestration of replication jobs, and provides capabilities for designing, deploying, managing, and monitoring replication jobs. It runs inside the Cloud Data Fusion tenant project (the tenant project is hidden from the user). Its status is displayed on the **System Admin** page of the Cloud Data Fusion web interface. |
| State Management | The service manages the state of each replication job in a Cloud Storage bucket in the customer project. The bucket can be configured when the replication job is created. It stores the current offsets and replication state of each replication job. |
| Execution | Managed Service for Apache Spark clusters provide the execution environment of replication jobs, which run in your project. replication jobs execute using CDAP workers. The size and characteristics of the execution environment are configured with Compute Engine profiles. |
| Source database | Your production operational database that replicates into your target database. This database can be located on-premises or on Google Cloud. Cloud Data Fusion Replication supports MySQL, Microsoft SQL Server, and Oracle source databases. |
| Change tracking solution | Instead of running on an agent that runs on the source database, Cloud Data Fusion relies on a change tracking solution to read changes in the source database. The solution can be a component of the source database or a separately licensed, third-party solution. In the latter case, the change tracking solution runs on-premises, colocated with the source database, or on Google Cloud. Each source must be associated with a change tracking solution. 1. **SQL Server** - **Supported solution:** SQL Server CDC (change tracking tables) - **Additional software:** No - **License/cost:** N/A - **Comments:** Available SQL Server 2016 and later 2. **MySQL** - **Supported solution:** MySQL binary log - **Additional software:** No - **License/cost:** N/A - **Comments:** N/A 3. **Oracle** - **Supported solution:** Oracle LogMiner - **Additional software:** No - **License/cost:** N/A - **Comments:** See the versions supported by Datastream |
| Target database | The destination location for replication and analysis. Cloud Data Fusion supports the BigQuery target database. |
| Authentication | Authentication mechanisms vary according to the source database or change tracking software. When using the built-in capabilities of source databases, such as SQL Server and MySQL, database logins are used for authentication. When using change tracking software, the authentication mechanism of the software is used. |

### Connectivity

| From | To | Optional | Protocol | Network | Auth Security | Purpose |
|---|---|---|---|---|---|---|
| Service (Tenant Project) | Source DB | Yes | Depends on Replication source. JDBC for direct database connection. | Peering + Firewall rules + VPN/Interconnect + Router | DB Login | Needed at design, not execution, time Functions: Table listing, Assessment (optional steps; replication can continue without them) |
| Service (Tenant Project) | Cloud Storage | No | Cloud API | VPC-SC | IAM | State Management: Offsets, Replication states |
| Managed Service for Apache Spark (your project) | Source DB | No | Depends on source. JDBC for direct DB connection. | Peering + Firewall rules + VPN/Interconnect + Router | DB Login | Needed at execution time, for reading changes from source DB to replicate to target |
| Managed Service for Apache Spark (your project) | Cloud Storage | No | Cloud API | VPC-SC | IAM | State Management: Offsets, Replication states |
| Managed Service for Apache Spark (your project) | BigQuery | No | Cloud API | VPC-SC | IAM | Needed at execution time to apply changes from the source DB to the target |

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/replication (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the request bodies send `"accelerator_type":"CDC"`; the `datafusion` v1 Discovery document names the `Accelerator` fields `acceleratorType` and `state`, and the bodies use `"acceleratorType":"CDC"`.
- Adapted from the official docs: the source passes the URL `https://datafusion.googleapis.com/v1/projects/PROJECT_NAME/locations/LOCATION/instances/INSTANCE_NAME?updateMask=accelerators` without quotes; the `?` is a glob character in the shell (zsh stops with "no matches found"), so the URL is quoted.
- Pricing: while Replication runs you are charged for the Managed Service for Apache Spark (formerly Dataproc) cluster and incur BigQuery processing costs. The source strongly recommends BigQuery flat rate pricing; see the Cloud Data Fusion pricing page.
- Replication inherits Cloud Data Fusion networking and security capabilities: Private IP, VPC-SC and CMEK.
- The Oracle change tracking solution (Oracle LogMiner) points to the versions supported by Datastream; Datastream is covered by the datastream pages of this skill.
- The source has no code block of its own. Placeholders and the labels caution for the borrowed request are on the enable-replication page.
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/how-to/enable-replication

## Related

- [enable-replication.md](./enable-replication.md)
- [replication-ref.md](./replication-ref.md)
- [manage-compute-profiles.md](./manage-compute-profiles.md)
