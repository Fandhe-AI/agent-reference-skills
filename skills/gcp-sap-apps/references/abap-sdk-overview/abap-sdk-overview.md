---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/overview
---

# ABAP SDK for Google Cloud overview

The ABAP SDK for Google Cloud lets you integrate Google Cloud services directly into SAP applications in ABAP, through ABAP client libraries for the full range of Google Cloud APIs. It ships built-in connectivity, security, data serialization and error handling, solutions and accelerators for Google Cloud AI and machine learning, and a code wizard that generates boilerplate code. There are two editions: the SAP BTP edition (v1.1) and the on-premises or any cloud edition (v1.15).

## Signature / Usage

### Use cases

- Build ABAP-based AI agents: integrate with Agent Platform through the Agent Platform SDK for ABAP to create ABAP-based AI agents that run inside SAP systems (finance, supply chain, HR, sales and other SAP modules).
- Ingest data to BigQuery: use the BigQuery Toolkit for SAP to ingest SAP data into BigQuery, transfer large datasets and run reports from the SAP environment.
- Make real-time business decisions with BigQuery AI and ML: load SAP data into BigQuery, create and train ML models, and serve predictions and insights back into SAP applications in real time.
- Manage content with AI: use Cloud Storage as a content repository for SAP (documents attached to business objects and archived business data), then use the BigQuery AI and ML SDK for ABAP with Gemini to analyze data, generate embeddings and run vector searches.
- Automate business processes by using Document AI: invoice processing, purchase order handling and other document-heavy workflows.
- Integrate systems using event-driven architectures: the Business Eventing Toolkit for SAP integrates SAP with Google Cloud services such as Pub/Sub in real time.
- Secure SAP systems and applications: integrate with Secret Manager and Cloud Key Management Service to store, retrieve and transmit sensitive SAP data.

### Code wizard output

The code wizard (on-premises or any cloud edition, see the developer guide in this skill) generates boilerplate such as the following, shown by the source for the `CREATE_TOPICS` method of the Pub/Sub client stub `/GOOG/CL_PUBSUB_V1`.

```abap
 DATA:
   lv_p_projects_id TYPE string,
   lv_p_topics_id   TYPE string,
   ls_input         TYPE /goog/cl_pubsub_v1=>ty_041.

 TRY.

* Open HTTP Connection
     DATA(lo_client) = NEW /goog/cl_pubsub_v1( iv_key_name = 'client_key' ).

* Populate relevant parameters
* lv_p_projects_id = 'string_value'.
* lv_p_topics_id = 'string_value'.
* ls_input = .

* Call API method
     CALL METHOD lo_client->create_topics
       EXPORTING
         iv_p_projects_id = lv_p_projects_id
         iv_p_topics_id   = lv_p_topics_id
         is_input         = ls_input
       IMPORTING
*        es_raw           =
         es_output        = DATA(ls_output)
         ev_ret_code      = DATA(lv_ret_code)
         ev_err_text      = DATA(lv_err_text)
         es_err_resp      = DATA(ls_err_resp).

     IF /goog/cl_http_client=>is_success( lv_ret_code ).
       MESSAGE 'Success' TYPE 'S'.
     ELSE.
       MESSAGE lv_err_text TYPE 'E'.
     ENDIF.

* Close HTTP Connection
     lo_client->close( ).

   CATCH /goog/cx_sdk INTO DATA(lo_exception).
     MESSAGE lo_exception->get_text( ) TYPE 'E'.
 ENDTRY.
```

## Options / Props

### Editions

| Edition | Use it in | Google Cloud APIs | Installed in |
| --- | --- | --- | --- |
| SAP BTP edition (v1.1) | SAP S/4HANA Cloud Private Edition, SAP S/4HANA Cloud Public Edition and other cloud ABAP apps | more than 70 | SAP BTP, ABAP environment; builds extensions and integrations by SAP's side-by-side extension recommendation |
| On-premises or any cloud edition (v1.15) | SAP S/4HANA, SAP ERP Central Component (ECC) and SAP S/4HANA Cloud Private Edition | more than 290 | your SAP host system on Compute Engine, any cloud virtual machines, RISE with S/4HANA Cloud Private edition, or on-premises instances; builds in-app extensions and integrations directly in the SAP application |

### Solutions and accelerators (on-premises or any cloud edition)

| Name | Purpose |
| --- | --- |
| Agent Platform SDK for ABAP | Interact with Google Cloud's Agent Platform. The SAP BTP edition also offers this tool. |
| BigQuery AI and ML SDK for ABAP | Use Gemini to analyze enterprise data in BigQuery, generate and manage embeddings (BigQuery as the vector database), and perform vector search for similarity search or Retrieval-Augmented Generation (RAG). |
| BigQuery Toolkit for SAP | Replicate data from SAP tables to BigQuery without SAP Landscape Transformation Replication Server. |
| Business Eventing Toolkit for SAP | Encode SAP events as CloudEvents and publish them to Pub/Sub, Cloud Run functions, Firebase Cloud Messaging (FCM) and Integration Connectors. |
| Cloud Storage as a content repository for SAP | Store PDFs, images and other files and archive business data in Cloud Storage. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer (on-premises or any cloud edition v1.15, section Code wizard); the block is copied unchanged.
- The source also shows feature and editions diagrams (images, omitted).
- Release notes: SAP BTP edition https://docs.cloud.google.com/sap/docs/abap-sdk/btp/whats-new ; on-premises or any cloud edition https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/whats-new
- Community resource named by the source: OpenAPI Generator for ABAP SDK for Google Cloud, which generates ABAP classes compatible with the SDK for custom or private APIs hosted on Google Cloud (https://github.com/GoogleCloudPlatform/openapi-generator-for-abap-sdk).
- Discussion: Cloud Forums https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk
- ABAP SDK class reference is not collected here: on-premises or any cloud edition https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview ; SAP BTP edition https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview
- Reference architectures for the SDK: category `abap-sdk-reference-architectures` in this skill (https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/overview). Guides per edition: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/all-guides and https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/all-guides
- BigQuery itself is covered by the gcp-bigquery skill, Agent Platform itself by gcp-agent-platform, Cloud Storage by gcp-storage, Secret Manager and Cloud KMS by gcp-security.

## Related

- [abap-sdk-getting-support-diag-info.md](./abap-sdk-getting-support-diag-info.md)
- [abap-sdk-quickstart.md](./abap-sdk-quickstart.md)
