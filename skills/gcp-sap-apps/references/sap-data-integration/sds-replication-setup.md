---
source: https://docs.cloud.google.com/sap/docs/bigquery-replication-from-sap-apps
---

# Replicating SAP data to BigQuery through SAP LT Replication Server and SAP Data Services: architecture and setup

Near-real-time replication from SAP applications (such as SAP S/4HANA or SAP Business Suite) to BigQuery by using SAP Landscape Transformation (LT) Replication Server and SAP Data Services (DS). It can back up SAP data or consolidate it with data from other systems in BigQuery. The instructions are for SAP system administrators with basic experience of SAP Basis, SAP LT Replication Server, SAP DS and Google Cloud. This page covers architecture, components, prerequisites, the ODQ, datastores, schema and tables; the data flow and loads are in `sds-replication-data-flow.md`.

## Signature / Usage

### Architecture

SAP LT Replication Server acts as a data provider for the SAP NetWeaver Operational Data Provisioning (ODP) framework. It receives data from connected SAP systems and stores it in an Operational Delta Queue (ODQ) of the SAP LT Replication Server system; the ODP framework exposes it as ODP objects that correspond to the source tables. Subscribers (here SAP DS) retrieve the data from the delta queue. Replication happens as soon as a subscriber requests data through an ODP context; several subscribers can use the same ODQ. It uses the changed-data capture (CDC) support of SAP Data Services 4.2 SP1 or later.

Flow: SAP applications update the source system; SAP LT Replication Server stores the changes in the ODQ; SAP DS (a subscriber) periodically polls the queue, transforms the data to BigQuery format and starts the load job; the data is available in BigQuery. The source system, SAP LT Replication Server and SAP Data Services can run on or off Google Cloud.

### Configure the Operational Delta Queue (ODQ)

1. In SAP LT Replication Server, use transaction `SM59` to create an RFC destination for the SAP application system that is the data source.
2. In SAP LT Replication Server, use transaction `LTRC` to create a configuration. The target for data transfer using ODP is SAP LT Replication Server itself. For the source enter the RFC destination. For the target enter NONE as the RFC connection, choose ODQ Replication Scenario for RFC communication and assign a queue alias. The queue alias is used in SAP Data Services for the datasource ODP context setting.

### SAP Data Services configuration

- Project: Designer > File > New > Project; set Project name and Data Services Repository.
- Source datastore: Project Explorer > New > Datastore (example name `DS_SLT`); Datastore type SAP Applications; Application server name = the instance name of the SAP LT Replication Server; Advanced tab, ODP Context = `SLT~ALIAS` where ALIAS is the queue alias.
- Target datastore: New > Datastore (example `BQ_DS`); Datastore type Google BigQuery; the Web Service URL is completed with the default BigQuery web service URL; Advanced options follow the SAP "Datastore option descriptions" for BigQuery. It uses the service account key file.
- Import ODP objects: expand the source datastore, External Metadata, ODP objects node (the list might take a long time), Search with External data and ODP object, select and Import; fill Name of Consumer and Name of project; Extraction mode = Changed-data capture (CDC).

### Create a schema file

Create a data flow (example `DF_BQ`; in Project Explorer right-click the project, Project > New > Data flow, enter a Name, Finish). Then right-click the source datastore for initial load in Project Explorer and select Refresh Object Library; this updates the list of datasource database tables that you can use in your data flow. Build the data flow with the source tables imported as Source and an XML_Map transform (Batch Load); connect the tables to the XML Map; complete input and output schema; right-click the XML_Map node in Schema Out and choose Generate Google BigQuery Schema; save. SAP Data Services generates a schema file with the .json extension. Then remove the data flow from the Project Explorer.

### Create the BigQuery tables

Create one table for the initial load (example `BQ_INIT_LOAD`) and one for delta loads (example `BQ_DELTA_LOAD`) in the BigQuery dataset, using Edit as text and pasting the schema file contents. In the delta-load table schema, right before the field definition of the DI_SEQUENCE_NUMBER field, add the DL_TIMESTAMP field, which stores the timestamp of each delta load execution.

```text
{
   "name": "DL_TIMESTAMP",
   "type": "TIMESTAMP",
   "mode": "REQUIRED",
   "description": "Delta load timestamp"
 },
```

Then import both tables into SAP Data Services: open the BigQuery datastore, External Metadata, right-click the table and Import.

## Options / Props

### Core solution components

| Component | Required versions | Notes |
| --- | --- | --- |
| SAP application server stack | Any ABAP-based SAP System starting with R/3 4.6C. SAP_Basis (minimum): 730 SP10 or SP5-9 + Note 1817467; 731 SP8 or SP3-7 + Note 1817467; 740 SP4 or SP0-3 + Note 1817467. PI_Basis (minimum): 730 SP10 or SP8-9 + Note 1848320; 731 SP9 or SP5-8 + Note 1848320; 740 SP4 or SP2-3 + Note 1848320 | Application and database server together are the "source system". Define an RFC user with appropriate authorization. Optional: separate table space for logging tables |
| Database (DB) system | Any DB version listed as supported in the SAP Product Availability Matrix (PAM), subject to NetWeaver stack restrictions in the PAM (service.sap.com/pam) | |
| Operating system | Any OS version listed as supported in the SAP PAM, subject to NetWeaver stack restrictions | |
| SAP Data Migration Server (DMIS) | DMIS 2011 SP6 or later; DMIS 2011 SP3/SP4/SP5 + Note 1863476; DMIS 2010 SP8/SP9 + Note 1863476; DMIS add-on: DMIS 2011 SP6 or later add-on | |
| SAP Landscape Transformation Replication Server | SAP LT Replication Server 2.0 or later | Requires an RFC connection to the source system. Sizing depends on the amount of data stored in the ODQ and the planned retention periods |
| SAP Data Services | SAP Data Services 4.2 SP1 or higher | |
| BigQuery | N/A | Billable; use the Pricing Calculator for a cost estimate |

### Google Cloud prerequisites

| Item | Detail |
| --- | --- |
| Assumption | SAP application server, database server, SAP LT Replication Server and SAP Data Services are already installed and configured |
| Project and API | A Google Cloud project with the BigQuery API enabled |
| Private access | For SAP workloads outside Google Cloud, after you establish a network connection enable private access to the Google Cloud APIs (https://docs.cloud.google.com/vpc/docs/private-access-options) |
| Service account roles | BigQuery > BigQuery Data Editor and BigQuery > BigQuery Job User; create a JSON key and save it to a secure location; the key file authenticates SAP DS to BigQuery |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bigquery-replication-from-sap-apps (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `DL_TIMESTAMP` block is a fragment of a BigQuery schema (trailing comma, so it is tagged `text`).
- The source also shows the Google Cloud console, Designer and Management Console click-paths and screenshots; they are summarized as prose.
- SAP Notes (1817467, 1848320, 1863476) are copied as written; they need an S-user login and were not checked.
- Credentials: the service account key file is used later when creating the target datastore; the source says to save it to a secure location. The BigQuery Data Editor and Job User roles give write access to datasets in the project.
- Boundary: BigQuery itself is covered by the `gcp-bigquery` skill; IAM roles by `gcp-foundation` and `gcp-bigquery`.

## Related

- [sds-replication-data-flow.md](./sds-replication-data-flow.md)
- [sds-export.md](./sds-export.md)
- [data-integration-overview.md](./data-integration-overview.md)
