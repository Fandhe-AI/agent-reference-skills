---
source: https://docs.cloud.google.com/sap/docs/ai-data-integrations
---

# AI and data integrations for SAP on Google Cloud

Google Cloud provides data integration services and AI/ML tools that you can implement natively in your SAP applications. SAP systems in on-premises, other cloud providers, SAP BTP, and SAP RISE environments can stream business data and telemetry to Google Cloud. This page is the entry point to the data integration resources and also lists the Cloud Data Fusion plugins for SAP.

## Signature / Usage

### Resources in this overview

- Integrate enterprise data: replicate SAP tables in near-real-time to BigQuery. The source says that by connecting SAP workloads to over 290 Google Cloud APIs you can automate pipelines without complex middleware.
- Build generative AI applications: invoke Gemini models, orchestrate agentic database workflows, and index vector search databases natively. The ABAP Code Wizard auto-generates boilerplate code.

Data integration resources (official URLs):

- Overview of the ABAP SDK for Google Cloud: https://docs.cloud.google.com/sap/docs/abap-sdk/overview
- BigQuery Toolkit for SAP: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-overview
- Implement Cloud Storage as a content repository for SAP: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/implement-gcs-sap-content-repository
- BigQuery Connector for SAP, CDC replication through Pub/Sub: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api
- BigQuery Connector for SAP, streaming data replication: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api
- BigQuery Connector for SAP, file-based replication to Cloud Storage: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-gcs-file-replication
- Secure SAP applications with Google SecOps: https://docs.cloud.google.com/sap/docs/secops/overview
- AI and analytics tools (Vertex AI SDK for ABAP, BigQuery AI and ML SDK, Business Eventing Toolkit): https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk-overview, https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/overview, https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-overview

### Cloud Data Fusion plugins for SAP

You can integrate SAP data with data repositories on Google Cloud by creating a data pipeline with Cloud Data Fusion and one of the following plugins:

| Plugin | What it does | Plugin documentation |
| --- | --- | --- |
| SAP Ariba Batch Source | Bulk data transfers from SAP Ariba; extracts data from the reporting facts provided in the SAP Ariba Source. | https://docs.cloud.google.com/data-fusion/docs/reference/sap-ariba-batch-source-reference |
| SAP BW Open Hub Batch Source | SAP as a source for batch-based and delta-based data extraction through the BW Open Hub Service. | https://docs.cloud.google.com/data-fusion/docs/how-to/use-sap-bwoh-batch-source-plugin |
| SAP OData | Batch-based data extraction using the Open Data Protocol (OData); configure and run transfers from SAP OData Catalog Services without coding. | https://docs.cloud.google.com/data-fusion/docs/how-to/use-sap-odata-plugin |
| SAP ODP | Bulk and delta data transfers from SAP DataSources without coding. | https://docs.cloud.google.com/data-fusion/docs/how-to/use-sap-odp-plugin |
| SAP SLT Replication | Continuous, real-time replication from SAP sources into BigQuery; the source also says you can configure and run bulk data transfers from SAP Systems without coding. | https://docs.cloud.google.com/data-fusion/docs/how-to/use-sap-slt-plugin |
| SAP SuccessFactors Batch Source | Extracts data from any entity within the SAP SuccessFactors Employee Central module. | https://docs.cloud.google.com/data-fusion/docs/how-to/connect-to-sap-successfactors-batch-source |
| SAP Table Batch Source | Bulk transfers from SAP tables and views without coding. | https://docs.cloud.google.com/data-fusion/docs/how-to/use-sap-batch-source-plugin |

Sample pipelines, called accelerators, are available for the following business processes: Order to cash (https://docs.cloud.google.com/data-fusion/docs/how-to/sap-order-to-cash-accelerator) and Procure to pay (https://docs.cloud.google.com/data-fusion/docs/how-to/sap-procure-to-pay-accelerator).

### Example: a BigQuery table schema field

Snippet taken from https://docs.cloud.google.com/sap/docs/bigquery-replication-from-sap-apps (delta-load table field added to a BigQuery schema, copied verbatim; it is a fragment, not a complete schema).

```text
{
   "name": "DL_TIMESTAMP",
   "type": "TIMESTAMP",
   "mode": "REQUIRED",
   "description": "Delta load timestamp"
 },
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/ai-data-integrations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/cdf-plugin-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). That page has no code; its content is merged here. The plugin pages themselves are Cloud Data Fusion documentation: Cloud Data Fusion is covered by the `gcp-data-pipelines` skill.
- The snippet above is borrowed because neither source page has a code block; it is only an illustration of the BigQuery side of SAP replication.
- BigQuery itself is covered by the `gcp-bigquery` skill; ABAP SDK, BigQuery Connector for SAP and SecOps for SAP are other categories of this skill (`abap-sdk-*`, `bigquery-connector-*`, `secops-for-sap`).
- The source also lists training, quickstarts and samples (process documents, translate text, validate address, Quick prototyping with Gemini, Run Generative AI demos, Plan for BigQuery Connector for SAP, Plan for log ingestion, Document AI / Translation / Pub/Sub / Cloud Storage / Secret Manager ABAP samples); they are not reproduced.

## Related

- [datasphere-cds-replication.md](./datasphere-cds-replication.md)
- [datasphere-slt-replication.md](./datasphere-slt-replication.md)
- [sds-replication-setup.md](./sds-replication-setup.md)
- [sds-export.md](./sds-export.md)
