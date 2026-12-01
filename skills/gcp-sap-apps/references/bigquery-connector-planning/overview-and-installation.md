---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/overview
---

# BigQuery Connector for SAP: overview, replication paths and installation

The BigQuery Connector for SAP provides near real-time replication of SAP data to BigQuery (streaming data replication, or CDC replication through Pub/Sub) and to Cloud Storage (file-based replication as JSON files). It is installed into SAP Landscape Transformation Replication Server (SAP LT Replication Server) and supports all data sources that SAP LT Replication Server supports. This page also covers installing version 2.15(latest) of the connector.

## Signature / Usage

### How the connector works

Google Cloud developed the connector as an implementation of an SAP Business Add In (BAdI) for SAP LT Replication Server, following the SAP LT Replication Server SDK process (https://help.sap.com/viewer/007c373fcacb4003b990c6fac29a26e4/LATEST/en-US/2a0e4839836e4c10a01b0ca172b64c6c.html), and uses the change data capture (CDC) feature of SAP LT Replication Server. It allows only minimal data transformation, in an extract, load, transform (ELT) model rather than ETL. For BigQuery targets it suggests fields, field names and data types from the source; boolean, timestamp and hexadecimal values cannot be interpreted automatically and must be mapped manually. If the target table does not exist it is created; for CDC replication through Pub/Sub the connector also creates the Pub/Sub topic, schema and subscription. For Cloud Storage the connector's role ends when the JSON files are in the bucket. Enhancement spots allow custom enhancements (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#enhancement-exits).

Data flow common to all paths: the SAP data source; SAP LT Replication Server, which connects through RFC and extracts CDC data; the connector, which receives the data and chooses the path from the configuration.

- CDC path: the connector publishes with the Pub/Sub REST API to a Pub/Sub topic with a schema; a BigQuery subscription streams to the BigQuery CDC table, which applies updates and deletes; undeliverable messages go to a dead-letter topic for manual investigation. The connector's BAdI turns SAP change records into an Avro-compliant JSON format with `_CHANGE_TYPE` (`UPSERT` for inserts or updates, `DELETE` for deletions) and `_CHANGE_SEQUENCE_NUMBER` (a granular timestamp for ordering and conflict resolution); the BigQuery Storage Write API (gRPC) applies the changes.
- Streaming path: the connector uses the BigQuery streaming REST API to append every change as a new row to a staging table (insert-only); the most recently inserted instance of a record is its current state.
- Cloud Storage path: the connector uses the Cloud Storage JSON API to deliver JSON files; you load them into a BigQuery staging table (for example BigQuery Data Transfer Service or batch load jobs) and implement deduplication yourself.

In every path SAP LT Replication Server logs changes with database triggers into logging tables, checks them with RFC calls, and deletes replicated entries from the logging table after the connector passes back the HTTP `OK` (200) status code.

### Deployment architectures

The connector is a BAdI inside an SAP LT Replication Server instance, which can be on Google Cloud, on-premises or on another cloud provider; place it as close to the SAP data source as possible and make sure of low latency and high throughput between the source SAP system, SAP LT Replication Server and the BigQuery dataset. SAP LT Replication Server can be standalone (separate server) or embedded (in the source ABAP system). On Google Cloud the connector reaches the Pub/Sub, BigQuery or Cloud Storage endpoint directly without Cloud Interconnect or Cloud VPN; on-premises or on another cloud provider the connection is Cloud Interconnect or Cloud VPN.

### Install the connector

Download the latest installation package from the BigQuery Connector for SAP download portal (https://bq-slt-connector.appspot.com/bqconnectorforsap/); you need your Cloud Billing number. The package holds transport files. The transport contains the `/GOOG/` namespace, DDIC objects, the SLT SDK BAdI implementation and classes, report programs and more.

Warning: if you need to install the connector on a host machine where the ABAP SDK for Google Cloud (https://docs.cloud.google.com/sap/docs/abap-sdk/whats-new) is already installed, you must contact Cloud Customer Care for installation instructions for your setup before doing any of the steps below. Installing the connector without following those instructions can render the ABAP SDK for Google Cloud inoperable. Contact information: the Support overview page in the Google Cloud console (https://console.cloud.google.com/support) and https://docs.cloud.google.com/sap/docs/getting-support.

Before importing the transport files, verify that your SAP LT Replication Server version is supported by the connector, as documented in the software requirements of the planning guide (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#reqs-software; see planning-software-and-security.md).

1. Copy the transport files into the SAP LT Replication Server transport import directories `/usr/sap/trans/cofiles/KXXXXXX.GM1` and `/usr/sap/trans/data/RXXXXXX.GM1` (`XXXXXX` is the numbered filename).
2. In the SAP GUI, use transaction `STMS_IMPORT` or `STMS` to import the files.
3. Make sure all objects in the `/GOOG/SLT_SDK` package are active and consistent: transaction `SE80`, select the package, right-click it, **Check** > **Package Check** > **Objects of Package**; a green check in the **Result** column means all objects passed.

If the import shows `Requests do not match the component version of the target system`, re-import and on the **Import Transport Request** screen, **Options** tab, select **Ignore Invalid Component Version**.

Verify the installation: with `SE80` open the `/GOOG/EI_IUUC_REPL_RUNTIME_BQ` enhancement object folder, select **Enh. Implementation Elements** and under **Runtime Behavior** confirm **Implementation is active**; with the Data Browser or `SE16` display table `IUUC_REPL_APPL` and confirm the applications `/GOOG/SLT_BQ` and `ZGOOG_SLT_BQ` (the latter for use when the `/GOOG/` namespace is not registered).

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/topics/create (gcloud 593.0.0 help); the dead-letter topic of the CDC path is a standard Pub/Sub topic:

```bash
gcloud pubsub topics create mytopic
```

## Options / Props

### Choose your replication path

| Factor | CDC replication through Pub/Sub to BigQuery | Streaming data replication to BigQuery | File-based replication to Cloud Storage |
|---|---|---|---|
| How it works | Captures and applies only the changes to the BigQuery table | Inserts every change as a new record to the BigQuery table | Captures changes and delivers them as JSON files to a Cloud Storage bucket |
| BigQuery result | Single, up-to-date record by natively updating or deleting existing rows | Each change creates a new entry, leading to multiple versions of the same record | Data in a Cloud Storage bucket; the final BigQuery state depends on your ingestion and deduplication logic |
| Key benefits | High data consistency with the latest data | Basic ingestion and an audit trail | Maximum flexibility for high-volume staging and cost-effective storage |
| Ownership | Fully managed; the connector automates the journey from SAP to BigQuery | Fully managed; the connector automates the journey from SAP to BigQuery | Shared; the connector automates replication to the bucket, you manage ingestion and deduplication in BigQuery |

### Installation procedures and roles

| Procedure | Role |
|---|---|
| Install SAP LT Replication Server after validating SAP licenses (SAP instructions) | SAP administrator |
| Install the UI add-on for SAP NetWeaver if necessary | SAP administrator |
| If the SAP workload is not on Google Cloud, establish a network connection (Cloud Interconnect recommended, or Cloud VPN) | Network administrator |
| If not on Google Cloud, enable private access to the Google Cloud APIs (https://docs.cloud.google.com/vpc/docs/configure-private-google-access-hybrid) | Google Cloud network administrator |
| Download the installation package | Google Cloud billing account holder |
| Install the connector (import the transport) | SAP administrator |
| Set up authentication | Google Cloud security administrator |
| Configure the replication path (CDC through Pub/Sub, streaming, or Cloud Storage) | Data engineers or administrators |

### Installation prerequisites

| Prerequisite | Detail |
|---|---|
| Planning guide read | Options, performance considerations and field mapping |
| Google Cloud project | With billing enabled; a billing account is required to download the connector |
| SAP software | Maintenance current and compatible with each other (SAP Product Availability Matrix, https://support.sap.com/en/release-upgrade-maintenance.html#section_1969201630); versions supported by the connector |
| SAP licenses | Correct licenses to replicate data to any target through the SAP LT Replication Server SDK |
| SAP LT Replication Server | Installed |
| Source connection | RFC or database connection configured; test RFC with `SM59` and database connections with `DBACOCKPIT` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/install (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/topics/create (gcloud 593.0.0 help); the overview and install sources contain no fenced code. The transport paths above are written as the source gives them inline.
- Warning from the source: if you must install the connector on a host where the ABAP SDK for Google Cloud (https://docs.cloud.google.com/sap/docs/abap-sdk/whats-new) is already installed, contact Cloud Customer Care for instructions first; installing without them can render the ABAP SDK for Google Cloud inoperable (https://docs.cloud.google.com/sap/docs/getting-support). Importing a transport changes a production SAP system; import in a non-production system first.
- SAP licensing for replication through the SLT SDK: [SAP Note 2707835](https://launchpad.support.sap.com/#/notes/2707835).
- Depending on the SAP LT Replication Server version, some details of the procedures might differ from what you see.
- The ELT/ETL models are described at https://docs.cloud.google.com/architecture/dw2bq/dw-bq-data-pipelines#procedures_and_patterns_for_data_pipelines.
- Boundary: Cloud Interconnect, Cloud VPN and Private Google Access are covered by the gcp-networking skill; BigQuery by gcp-bigquery; Pub/Sub by gcp-messaging-workflows.

## Related

- [planning-software-and-security.md](./planning-software-and-security.md)
- [planning-networking-and-rfc-destinations.md](./planning-networking-and-rfc-destinations.md)
- [planning-performance.md](./planning-performance.md)
- [planning-target-properties-and-data-types.md](./planning-target-properties-and-data-types.md)
- [planning-transactions-language-licensing.md](./planning-transactions-language-licensing.md)
