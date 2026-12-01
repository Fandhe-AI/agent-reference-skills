---
source: https://docs.cloud.google.com/sap/docs/sap-datasphere-slt-replication-bigquery
---

# SAP S/4HANA to BigQuery through SAP Datasphere: SLT-based replication

With the Replication Flow feature of SAP Datasphere you can replicate data from SAP S/4HANA to BigQuery using SAP LT Replication Server (SLT)-based replication. SAP Datasphere writes to BigQuery with the BigQuery Storage Write API (gRPC) in near-real time. For the choice between SLT-based and CDS-based replication see the comparison in the CDS page of this category.

## Signature / Usage

### High-level steps

1. Connect SAP Datasphere to the SAP S/4HANA source system.
2. Connect SAP Datasphere to the Google Cloud project that contains the target BigQuery dataset.
3. Create a replication flow.
4. Run the replication flow.
5. Validate the replicated data in BigQuery.

### Resources for the SAP Cloud Connector (SLT)

For accessing data based on tables with SAP LT Replication Server, specify these resources in the SAP Cloud Connector: `LTAMB_` (prefix), `LTAPE_` (prefix) and `RFC_FUNCTION_SEARCH`.

### Create a mass transfer configuration

In the SAP GUI run transaction `LTRC`, click Create configuration, and follow the wizard. Create an RFC destination in transaction `SM59` that points to the SAP S/4HANA system first. Make a note of the three-digit ID in the Mass Transfer column; it is used when you create the replication flow.

### Service account and key

The source does this in the Google Cloud console only; the gcloud examples below are borrowed.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/create (gcloud 593.0.0 help)

Adapted (not in the official docs): the account name `some-account-name` is a placeholder; creating the account does not grant it any role. After creating it, grant it BigQuery Data Owner and BigQuery Job User on the project (see the Datasphere connections table below).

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

### Prerequisites

| Prerequisite | Detail |
| --- | --- |
| Premium Outbound Integration blocks | Enable them on the Tenant Configuration page of the SAP Datasphere tenant |
| SAP Note 3297105 | "Important considerations for SAP Datasphere Replication Flows" (https://me.sap.com/notes/3297105) |
| SAP Note 2890171 | "SAP Data Intelligence / SAP Datasphere - ABAP Integration" (https://me.sap.com/notes/2890171) |
| Embedded SLT | The SLT that is embedded in SAP S/4HANA is supported by SAP Datasphere replication flows only starting from SAP S/4HANA 2022. For an earlier SAP S/4HANA version or an older NetWeaver-based application such as SAP ECC, consider a standalone SLT server |
| Google Cloud | Account, project, billing enabled, BigQuery API enabled |

### SAP Cloud Connector

Same conditions as the CDS-based setup: required for on-premises, any-cloud hosted systems and SAP S/4HANA Cloud Private Edition (pre-installed there); not needed for SAP S/4HANA Cloud Public Edition. In the Cloud Connector UI (example `http://localhost:8443`) the first login uses the default credentials `Administrator` / `manage`; change the default password before proceeding.

### Mass transfer configuration (LTRC wizard)

| Panel | Setting |
| --- | --- |
| Name | Configuration Name and Description |
| Source System Connection Details | RFC Connection; RFC Destination = the RFC connection to the SAP S/4HANA source system; select Allow Multiple Usage and Read from Single Client as appropriate |
| Target System Connection Details | Other; Scenario = SAP Data Intelligence (Replication Management service) |
| Specify Transfer Settings | Initial Load Mode = Performance Optimized; enter starting values for Number of Data Transfer Jobs, Number of Initial Load Jobs, Number of Calculation Jobs; Replication Options = Real Time |

### Datasphere connections and replication flow

| Area | Step |
| --- | --- |
| Source connection | Data Builder > New Connection; type SAP ABAP; Protocol RFC; SAP Logon Connection Type Application Server; Use Cloud Connector = True; Validate Connection |
| Service account | Roles BigQuery Data Owner and BigQuery Job User; JSON key uploaded to SAP Datasphere |
| TLS certificates | Upload all Google Trust Services root CA certificates under System > Configuration > Security; update the root certificate store every six months |
| ODBC driver | Upload the BigQuery ODBC driver under System > Configuration > Data Integration > Third-Party Drivers, then Sync |
| BigQuery connection | Type Google BigQuery; Project ID in lowercase; Location; upload the JSON key |
| Replication flow | Source: the SAP ABAP connection, container SLT-SAP LT Replication Server plus the mass transfer ID; load type Initial only or Initial and delta; target: BigQuery connection and dataset; mappings; Save; Deploy |
| Run and validate | Run; monitor under Data Integration Monitor > Flows; check Preview and Details of the BigQuery table |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-datasphere-slt-replication-bigquery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-datasphere-replication-bigquery-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). The overview is merged into this page and `datasphere-cds-replication.md`.
- The source has no code block; the gcloud examples are borrowed from the gcloud 593.0.0 help for the same task. The source also shows the Console click-paths.
- Adapted from the official docs: the borrowed gcloud examples use placeholder names; the key command must use the email of the service account created in the previous step, and the BigQuery Data Owner / BigQuery Job User roles must still be granted (no gcloud command for the grant is given in the source).
- SAP Notes are copied as the source writes them; they need an S-user login and were not checked.
- Credentials: the Cloud Connector default login is kept only with the source's instruction to change the default password. The JSON key can authenticate as the service account; the source says to store it securely (https://docs.cloud.google.com/iam/docs/keys-create-delete). BigQuery Data Owner is a broad data role.
- Boundary: BigQuery itself is covered by the `gcp-bigquery` skill; IAM roles by `gcp-foundation` and `gcp-bigquery`.

## Related

- [datasphere-cds-replication.md](./datasphere-cds-replication.md)
- [data-integration-overview.md](./data-integration-overview.md)
