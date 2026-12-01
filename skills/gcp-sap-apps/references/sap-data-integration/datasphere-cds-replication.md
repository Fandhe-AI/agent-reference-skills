---
source: https://docs.cloud.google.com/sap/docs/sap-datasphere-cds-replication-bigquery
---

# SAP S/4HANA to BigQuery through SAP Datasphere: overview and CDS-based replication

With the Replication Flow feature of SAP Datasphere you can replicate data from SAP S/4HANA to BigQuery. SAP Datasphere offers data transformation capabilities and uses the BigQuery Storage Write API (gRPC) to write the data to the BigQuery dataset in near-real time. This page covers the choice between the two replication methods and the steps for CDS (Core Data Services)-based replication.

## Signature / Usage

### Replication methods

To read data from the SAP S/4HANA source system you can use CDS-based replication (CDS views, semantically rich predefined models of business data) or SLT-based replication (direct replication of the underlying database tables, typically using SAP Landscape Transformation as the replication technology; the tables can be the data foundation for Google Cloud Cortex Framework).

### Choose your replication method

- Business requirements: standard business data and quick setup suggest CDS-based replication; specialized data or heavily customized tables suggest SLT-based replication.
- Cortex Framework compatibility: use SLT-based replication.
- Technical expertise: CDS-based replication is easier for people with SAP Basis or data replication expertise.
- Data volume and complexity: for multi-terabyte data or complex table relationships, SLT-based replication might be more scalable.
- You can set up replication using both methods and run the one that fits the use case.

### High-level steps (CDS)

1. Connect SAP Datasphere to the SAP S/4HANA source system.
2. Connect SAP Datasphere to the Google Cloud project that contains the target BigQuery dataset.
3. Create a replication flow.
4. Run the replication flow.
5. Validate the replicated data in BigQuery.

### Resources for the SAP Cloud Connector (CDS)

In the SAP Cloud Connector, for CDS view extraction you must specify these resources: `DHAMB_` (prefix), `DHAPE_` (prefix) and `RFC_FUNCTION_SEARCH`.

### Service account and key

The source creates the service account and key in the Google Cloud console only. The equivalent gcloud examples are borrowed (see Notes).

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/create (gcloud 593.0.0 help)

Adapted (not in the official docs): the account name `some-account-name` is a placeholder; creating the account does not grant it any role. After creating it, grant it BigQuery Data Owner and BigQuery Job User on the project (the source does this in the console panel "Grant this service account access to project").

```bash
gcloud iam service-accounts create some-account-name \
    --display-name="My Service Account"
```

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/keys/create (gcloud 593.0.0 help)

Adapted (not in the official docs): the `--iam-account` email is the one of the service account you just created, `NAME@PROJECT_ID.iam.gserviceaccount.com`; `my-iam-account@my-project...` is a placeholder from the help.

```bash
gcloud iam service-accounts keys create key.json \
    --iam-account=my-iam-account@my-project.iam.gserviceaccount.com
```

## Options / Props

### Comparison of the two methods

| Feature | CDS-based replication | SLT-based replication |
| --- | --- | --- |
| Data representation | Business-oriented data views, often combining data from multiple tables | Direct access to raw table structures; appropriate for granular control or custom tables |
| Ease of use | Easier if you use the pre-delivered CDS views in SAP Datasphere | Might require more technical configuration, especially initial SLT setup and table dependencies |
| Flexibility | Less flexible for custom tables or tables not exposed through standard CDS views | Can replicate any table, including custom-developed ones |
| Performance | Extra CPU consumption on the production database due to business logic and delta calculations; less data transferred because of possible pre-aggregations | Entire tables replicated: more network traffic (networking-intensive), less database CPU; more data transferred |
| Cortex Framework compatibility | Use the community-developed utility at https://github.com/GoogleCloudPlatform/professional-services/tree/main/examples/sap-bigquery-cds-generator to generate extractor-enabled CDS views | Fully compatible with pre-delivered technical accelerators |

### Prerequisites

| Prerequisite | Detail |
| --- | --- |
| Premium Outbound Integration blocks | Enable them on the Tenant Configuration page of the SAP Datasphere tenant (SAP documentation "Configure the Size of Your SAP Datasphere Tenant") |
| SAP Note 3297105 | "Important considerations for SAP Datasphere Replication Flows" (https://me.sap.com/notes/3297105) |
| SAP Note 2890171 | "SAP Data Intelligence / SAP Datasphere - ABAP Integration": required SAP software versions, recommended landscape, supported source objects (https://me.sap.com/notes/2890171) |
| CDS views | The CDS views you plan to use are enabled for extraction |
| Google Cloud | Account, project, billing enabled, BigQuery API enabled |

### SAP Cloud Connector

| Source system | Cloud Connector |
| --- | --- |
| On-premises or hosted on any cloud environment | Install and configure SAP Cloud Connector on your OS |
| SAP S/4HANA Cloud Private Edition | Required, but pre-installed as part of the SAP S/4HANA setup; skip installation |
| SAP S/4HANA Cloud Public Edition | Not needed |

### Setup steps

| Area | Step |
| --- | --- |
| Cloud Connector UI | Open the administration UI (example `http://localhost:8443`); first login uses the default credentials `Administrator` / `manage`; change the default password before proceeding |
| Cloud Connector | Connect to the SAP BTP subaccount (subaccount name, region, subaccount user, location ID), add the system mapping (internal host and virtual host), specify the resources above, save |
| Datasphere source connection | Connections > your space > local connection of type SAP S/4HANA On-Premise; use the virtual host details; Validate Connection |
| Service account roles | BigQuery Data Owner and BigQuery Job User; create a JSON key and upload it to SAP Datasphere |
| BigQuery dataset | Choose a location; after the dataset is created the location can't be changed |
| TLS certificates | Download all root CA certificates from the Google Trust Services repository (https://pki.goog/repository/); upload under System > Configuration > Security > Add Certificate; update the root certificate store every six months |
| ODBC driver | Download the BigQuery ODBC driver (https://docs.cloud.google.com/bigquery/docs/reference/odbc-jdbc-drivers); upload under System > Configuration > Data Integration > Third-Party Drivers; click Sync |
| BigQuery connection | Connection type Google BigQuery; Project ID in lowercase; Location; upload the JSON key; Validate Connection |
| Replication flow | Data Builder > New Replication Flow; source container CDS_EXTRATION - CDS Views Enabled for Data Extraction (spelled so in the source); target is the BigQuery dataset; define mappings; Save; Deploy |
| Run and monitor | Select the flow and click Run; monitor under Data Integration Monitor > Flows |
| Validate | In BigQuery Explorer open the table; Preview shows replicated data, Details shows size and row count |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-datasphere-cds-replication-bigquery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-datasphere-replication-bigquery-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). Its content is merged into this page and into `datasphere-slt-replication.md`.
- The source has no code block. The two gcloud examples are borrowed from the gcloud 593.0.0 help for the same task (service account and JSON key). The source does these steps in the Google Cloud console only.
- Adapted from the official docs: the borrowed gcloud examples use placeholder names; the key command must use the email of the service account created in the previous step, and the BigQuery Data Owner / BigQuery Job User roles must still be granted (no gcloud command for the grant is given in the source).
- SAP Notes are copied as the source writes them; they need an S-user login and were not checked.
- Credentials: the Cloud Connector default login is kept only because the source says to change the default password before proceeding. The service account JSON key can authenticate as the service account; the source says to store the key file securely and links https://docs.cloud.google.com/iam/docs/keys-create-delete. BigQuery Data Owner is a broad data role on the project's datasets.
- The community utility is community-developed; the source says you assume responsibility and Google Cloud does not support it.
- The source also shows the Console click-paths for the service account, key and dataset.
- Boundary: BigQuery itself is covered by the `gcp-bigquery` skill; IAM roles by `gcp-foundation` (`iam`) and `gcp-bigquery` (`bigquery`).

## Related

- [datasphere-slt-replication.md](./datasphere-slt-replication.md)
- [data-integration-overview.md](./data-integration-overview.md)
