---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning
---

# Planning: software requirements, replication sources and security

Planning guide for replicating SAP data to Google Cloud with version 2.15(latest) of the BigQuery Connector for SAP and SAP LT Replication Server: required SAP software versions, operating systems, billing, scalability, supported sources, and the SAP and Google Cloud security controls.

## Signature / Usage

### Where to install

You can install the connector in SAP LT Replication Server on Google Cloud, on-premises, or on public clouds such as AWS and Azure. SAP LT Replication Server can be installed on its own server (standalone architecture) or within the source ABAP application system (embedded architecture). Required versions differ by installation architecture and by source system (SAP S/4HANA or SAP ECC). The connector supports any operating system supported by SAP LT Replication Server (SAP Product Availability Matrix, https://userapps.support.sap.com/sap/support/pam). The connector is offered at no cost, but a Cloud Billing account (https://docs.cloud.google.com/billing/docs/concepts#billing_account) is needed to receive the installation package.

### Scalability

For very large volumes (billions of records with millions of deltas) the connector uses SAP LT Replication Server scaling and partitioning to parallelize extraction; see the *Sizing Guide* of your SAP LT Replication Server version (https://help.sap.com/viewer/product/SAP_LANDSCAPE_TRANSFORMATION_REPLICATION_SERVER/LATEST/en-US). On the Google Cloud side the connector uses the Pub/Sub API and the Storage Write API (gRPC) for CDC replication through Pub/Sub, the BigQuery streaming API for streaming data replication, and the Cloud Storage JSON API for file-based replication.

### Supported replication sources

- Supported SAP application sources include SAP Business Suite 7, S/4HANA, and SAP applications running on SAP NetWeaver. SAP recommends against SAP LT Replication Server for SAP Business Warehouse ([SAP Note 2525755](https://launchpad.support.sap.com/#/notes/2525755)).
- SAP Cloud applications such as S/4HANA Cloud, SAP Ariba and SAP SuccessFactors are not supported.
- You can replicate only transparent or cluster tables. Replication of SAP Core Data Services (CDS) views is not supported.
- In the Information Design Tool BigQuery is supported as a data source from SAP BusinessObjects Business Intelligence 4.3; you can query stored data from tools such as SAP BusinessObjects Web Intelligence and SAP Crystal Reports for Enterprise ([SAP Note 2750723 - Support of Google BigQuery in SAP BI platform products](https://me.sap.com/notes/0002750723)).

### SAP security

Control who can configure and work with the connector with standard SAP role-based authorization. The transport installs the authorization object `ZGOOG_MTID`. Define a role with administrative access in SAP LT Replication Server, for example `ZGOOGLE_BIGQUERY_ADMIN`, holding all SAP authorizations and the `ZGOOG_MTID` authorizations needed to configure and operate replication (https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api#bqc4sap-define-authorized-sap-roles). For more, see the *Security Guide* of your SAP LT Replication Server version in the SAP Help Portal.

### Post-quantum cryptography (PQC) support

PQC for TLS connections between the connector and Google Cloud is optional; without it the connector keeps working with standard TLS/SSL, and you don't need to modify or upgrade the connector. For PQC on outbound TLS connections the SAP system needs:

- SAP Kernel 793 or later with TLS 1.3 support (SAP Note 3318423).
- CommonCryptoLib (`SAPCRYPTOLIB`) 8.6.2 or later (SAP Notes 3685428 and 1848999).
- TLS 1.3 enabled through the `ssl/client_ciphersuites` profile parameter in transaction `RZ10` (SAP Note 3346659). With CommonCryptoLib 8.6.2 or later, hybrid PQC key exchange (`EC_X25519MLKEM768`) is then enabled automatically.

### Google Cloud security

Controls: IAM permissions, roles, service accounts and keys; BigQuery controls at dataset or table level (https://docs.cloud.google.com/bigquery/docs/dataset-access-controls, https://docs.cloud.google.com/bigquery/docs/table-access-controls-intro); VPC Service Controls; Private Service Connect endpoints. VPC firewall rules do not apply to API-based interactions with BigQuery; use VPC Service Controls (https://docs.cloud.google.com/vpc-service-controls/docs/overview). If the SAP workload runs on Google Cloud define service perimeters (https://docs.cloud.google.com/bigquery/docs/data-governance#service_perimeters); if not, implement VPC Service Controls as part of Private Google Access for on-premises hosts (https://docs.cloud.google.com/vpc/docs/configure-private-google-access-hybrid).

If SAP LT Replication Server runs on a Compute Engine VM, grant the **Service Account Token Creator** role to the service account of the host VM. For example, to inspect which service account and scopes a host VM has:

Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token:

```bash
gcloud compute instances describe VM_NAME --zone=VM_ZONE --format="yaml(serviceAccounts)"
```

## Options / Props

### SAP software versions: SAP S/4HANA source

| Installation architecture | System | Supported versions |
|---|---|---|
| Standalone | Source system | **NetWeaver 7.5** or later or any version of **ABAP Platform**. SLT add-on: DMIS 2011 SP15 or later, DMIS 2018 SP00 or later, DMIS 2020 SP00 or later, DMIS 2025 SP00 or later, or any version of S4CORE |
| Standalone | SAP LT Replication Server system | **NetWeaver** 7.0 (with EHP2) or later or any version of **ABAP Platform**. SLT add-on: DMIS 2011 SP15 or later, DMIS 2018 SP00 or later, DMIS 2020 SP00 or later, or DMIS 2025 SP00 or later |
| Embedded | Source system | **NetWeaver 7.5** or later or any version of **ABAP Platform**. SLT add-on: DMIS 2011 SP15 or later, DMIS 2018 SP00 or later, DMIS 2020 SP00 or later, DMIS 2025 SP00 or later, or any version of S4CORE |

To make sure the DMIS versions on the source and target systems are compatible for the standalone source system, see [SAP Note 2577774](https://launchpad.support.sap.com/#/notes/2577774).

### SAP software versions: SAP ECC source

| Installation architecture | System | Supported versions |
|---|---|---|
| Standalone | Source system | **NetWeaver** 7.0 (with EHP2) or later. SLT add-on: DMIS 2011 SP15 or later, or DMIS 2018 SP00 or later. If the DMIS versions are compatible ([SAP Note 2577774](https://launchpad.support.sap.com/#/notes/2577774)), earlier versions of ECC can be used |
| Standalone | SAP LT Replication Server system | **NetWeaver 7.0** (with EHP2) or later. SLT add-on: DMIS 2011 SP15 or later, or DMIS 2018 SP00 or later |
| Embedded | Source system | **NetWeaver 7.0** (with EHP2) or later. SLT add-on: DMIS 2011 SP15 or later, or DMIS 2018 SP00 or later |

### User Interface (UI) Add-On (all rows of both tables)

| Item | Requirement |
|---|---|
| UI Add-On version | The most recent version compatible with your SAP NetWeaver version, as recommended by SAP |
| `/UI2/CL_JSON` | PL12 or later |
| Minimum UI Add-On version | See the "Support Package" section in [SAP Note 22798102 - /UI2/CL_JSON corrections - PL12](https://me.sap.com/notes/2798102/E) |
| Compatibility with SAP NetWeaver | [Master Guide for UI Add-On](https://help.sap.com/viewer/05410851eb894cac99df50a874e8a0b4/LATEST/en-US/21b69100cdbe4fd68fc614774eb9c97c.html); [Software Component SAP_UI](https://help.sap.com/doc/saphelp_nw74/LATEST/en-us/35/828457ed26452db8d51c840813f1bb/content.htm?no_cache=true); [SAP Note 2217489 - Maintenance and Update Strategy for SAP Fiori Front-End Server](https://launchpad.support.sap.com/#/notes/2217489); [SAP Note 2211016 - UI add-on 2.0 for SAP NetWeaver: support package stack mapping to SAP_UI 7.50 & UI5 / UI2 versions](https://launchpad.support.sap.com/#/notes/2211016) |

### IAM roles by replication path

| Replication path | Roles for the connector service account |
|---|---|
| Streaming data replication to BigQuery (insert-only) | BigQuery Data Editor; BigQuery Job User |
| CDC replication to BigQuery through Pub/Sub | BigQuery Data Editor; BigQuery Job User; Pub/Sub Editor |
| File-based replication to Cloud Storage | Storage Object Creator; Storage Object Viewer |

For file-based replication, the bucket existence check also needs `storage.buckets.get`, which neither Storage Object Creator nor Storage Object Viewer grants; add a role that grants it, such as Storage Legacy Bucket Reader (`roles/storage.legacyBucketReader`) on the target bucket, which grants `storage.buckets.get` (Storage Bucket Viewer, `roles/storage.bucketViewer`, also grants it but is in Beta).

For CDC replication through Pub/Sub the Pub/Sub service agent also needs BigQuery Data Editor, Pub/Sub Publisher and Pub/Sub Subscriber. Role references: https://docs.cloud.google.com/iam/docs/roles-permissions/bigquery#bigquery.dataEditor, https://docs.cloud.google.com/iam/docs/roles-permissions/bigquery#bigquery.jobUser, https://docs.cloud.google.com/iam/docs/roles-permissions/pubsub#pubsub.editor, https://docs.cloud.google.com/iam/docs/roles-permissions/pubsub#pubsub.publisher, https://docs.cloud.google.com/iam/docs/roles-permissions/pubsub#pubsub.subscriber, https://docs.cloud.google.com/storage/docs/access-control/iam-roles#standard-roles.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token (the planning source contains no fenced code).
- Source inconsistency: the source writes "SAP Note 22798102" but links to https://me.sap.com/notes/2798102/E.
- The SAP Notes are copied as written in the source; they need an S-user login and their content is not described here beyond the source's own sentences.
- If SAP LT Replication Server runs on premises or on another cloud platform, you also need a service account key for the connector, installed by your SAP administrator on the SAP LT Replication Server host; a key is not required when it runs on Google Cloud. Service account keys are a security risk if not managed correctly; choose a more secure alternative whenever possible (https://docs.cloud.google.com/docs/authentication#auth-decision-tree), follow Best practices for managing service account keys (https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys), and validate keys acquired from an external source (https://docs.cloud.google.com/docs/authentication/external/externally-sourced-credentials). Key creation might be disabled for your organization (https://docs.cloud.google.com/resource-manager/docs/secure-by-default-organizations).
- Private Service Connect is not supported for a connector running on a host outside Google Cloud. For more on Private Service Connect see https://docs.cloud.google.com/vpc/docs/private-service-connect.
- Further reading from the source: https://docs.cloud.google.com/iam/docs/service-accounts, https://docs.cloud.google.com/docs/authentication/production, https://docs.cloud.google.com/iam/docs/best-practices-service-accounts, https://docs.cloud.google.com/bigquery/docs/authentication, https://docs.cloud.google.com/bigquery/docs/data-governance, https://docs.cloud.google.com/compute/docs/access/service-accounts, https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances.
- Solution accelerators for SAP data modeling in BigQuery: Google Cloud Cortex Framework (https://cloud.google.com/solutions/cortex).
- Boundary: IAM roles and service accounts in general are covered by the gcp-foundation skill; BigQuery by gcp-bigquery; Pub/Sub by gcp-messaging-workflows; Cloud Storage by gcp-storage; VPC Service Controls by gcp-security; the SAP on Google Cloud version lifecycle (including BigQuery Connector for SAP 2.0 / 2.1) is in the sap-overview category of the gcp-sap skill (https://docs.cloud.google.com/sap/docs/sap-on-gc-versions).
- Corrected from the official docs: the file-based replication roles in the source (Storage Object Creator, Storage Object Viewer) do not include `storage.buckets.get`, which the connector's bucket check needs (troubleshooting page and the `storage` IAM page of the gcp-storage skill); the page adds a role that grants it.
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#pqc-support (only the PQC section was checked; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [overview-and-installation.md](./overview-and-installation.md)
- [planning-networking-and-rfc-destinations.md](./planning-networking-and-rfc-destinations.md)
- [planning-transactions-language-licensing.md](./planning-transactions-language-licensing.md)
