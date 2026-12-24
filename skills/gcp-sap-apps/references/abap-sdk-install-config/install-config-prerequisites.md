---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config
---

# ABAP SDK for Google Cloud: overview, prerequisites and network connection

What the SDK provides and what must be in place before installing it, for the on-premises or any cloud edition (v1.16, SAP hosts on Compute Engine, on premises, on another cloud or elsewhere) and the SAP BTP edition (v1.1, SAP BTP, ABAP environment). Intended for SAP administrators, Google Cloud administrators and SAP and Google Cloud security professionals.

## Signature / Usage

### What the SDK is

The SDK provides ABAP client libraries (classes) for Google Cloud APIs, encapsulating functions such as security, authentication, data serialization and deserialization, and error handling. Communication uses HTTPS (TLS/SSL). Supported API services include Gemini Enterprise Agent Platform, Document AI Warehouse, BigQuery, Managed Service for Apache Spark, Pub/Sub, Google Workspace APIs and Google Maps Platform. Class lists: on-premises or any cloud https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview, BTP https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview.

### Solutions and accelerators (on-premises or any cloud edition)

| Solution | What it does |
|---|---|
| Agent Platform SDK for ABAP | Interact with Google Cloud's Gemini Enterprise Agent Platform (also in the BTP edition from v1.1). |
| BigQuery AI and ML SDK for ABAP | Use Gemini on enterprise data in BigQuery, generate and manage embeddings (BigQuery as a low-cost vector database), and run vector search for similarity search or to RAG a model. |
| BigQuery Toolkit for SAP | Replicate SAP table data to BigQuery programmatically, without SAP Landscape Transformation Replication Server. |
| Business Eventing Toolkit for SAP | Event-driven integration: encode SAP events as CloudEvents and publish to Pub/Sub, Cloud Run functions, Firebase Cloud Messaging (FCM) and Integration Connectors. |
| Cloud Storage as a content repository for SAP | Store PDFs, images and archived business data in Cloud Storage. |

### Before you begin

Common to both editions: a Google Cloud account, a project with billing enabled ("Verify the billing status of your project"), and (BTP: before installing) the supported APIs enabled. The enable step with gcloud:

```bash
gcloud services enable service1 service2 service3
```

SAP BTP edition only:

1. Subscribe to the SAP BTP Landscape Portal.
2. Have a valid S-User ID associated with a customer number that has an active SAP support contract.
3. Enable the supported APIs you plan to use.

On-premises or any cloud edition only: confirm your SAP software versions are supported (next section).

### SAP software version requirements (on-premises or any cloud edition)

Install into any SAP system running SAP NetWeaver with SAP_BASIS 702 or later, including SAP ERP 6.0 (ECC), S/4HANA 1909 or later, SAP Business Warehouse (BW) and SAP BW/4HANA, SAP Landscape Transformation Replication Server (SLT), and SAP Customer Activity Repository (CAR).

The SDK uses the SAP UI Add-On to serialize ABAP data to JSON. In `SE24` check that class `/UI2/CL_JSON` has the attribute `version` with value 12 or later (SAP Note [2798102 - /UI2/CL_JSON corrections - PL12](https://me.sap.com/notes/2798102/E)). Check the software component versions in SAP GUI **System > Status**.

### Network connection to Google Cloud

SAP workloads on Google Cloud use the underlying VPC network. Elsewhere, a secure, high-bandwidth, low-latency connection is needed. Cloud APIs are reachable over the public internet; if the SAP servers have no public internet access, connect with Cloud Interconnect (recommended) or Cloud VPN and follow the instructions of the chosen connectivity product for your scenario.

## Options / Props

### Minimum SAP UI Add-On component versions

| SAP Software Component | Release | Minimum Support Pack |
|---|---|---|
| UI_700 | 200 | `SAPK-20016INUI700` |
| SAP_UI | 750 | `SAPK-75017INSAPUI` |
| SAP_UI | 750 | `SAPK-75016INSAPUI` |
| SAP_UI | 752 | `SAPK-75209INSAPUI` |
| SAP_UI | 753 | `SAPK-75306INSAPUI` |
| SAP_UI | 754 | `SAPK-75402INSAPUI` |

### Lifecycle, licensing, language and metrics

| Topic | On-premises or any cloud edition | SAP BTP edition |
|---|---|---|
| Support lifecycle | The current major version is supported and maintained for at least 12 months after a deprecation notice for the prior major version is published on the SAP on Google Cloud release notes page. | Same wording for the BTP edition. |
| Licensing | "Software" under the Google Cloud Platform agreement and Service Specific Terms; may not be modified or distributed without Google's written permission; offered at no cost; no SAP license included (other services such as Cloud Translation API and Pub/Sub API may incur cost). | Same. |
| Language | English (`EN`) only; SAP logon languages `CH`, `FR`, `DE`, `JA`, `PT`, `RU` default to `EN`; error messages are always English. | Not stated. |
| Usage metrics | Collected on every API call: authentication method, ABAP SDK version, SAP_ABA release, and (Agent Platform SDK for ABAP only) the module identifier such as Vector Search. | Authentication method, ABAP SDK version, SAP_ABA release. |

## Notes

- Source (on-premises or any cloud edition v1.16): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/install-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/services/enable (gcloud 593.0.0 help); the source enables APIs in the console. Replace the placeholder service names with the APIs you plan to use. The source also shows console click-paths (omitted).
- SAP Note 2798102 requires an SAP login to read; only the source's sentence is repeated here.
- Cloud Interconnect and Cloud VPN belong to `gcp-networking`; billing and Service Usage to `gcp-foundation`.
- Class reference pages (`reference/googcl_*`) are not collected; use the edition's reference index above.

## Related

- [install-on-premises-or-any-cloud.md](./install-on-premises-or-any-cloud.md)
- [install-btp.md](./install-btp.md)
- [config-endpoints-and-service-map.md](./config-endpoints-and-service-map.md)
