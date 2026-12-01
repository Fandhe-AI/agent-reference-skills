---
source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/data-ingestion-subsystem-sap
---

# Data ingestion subsystem in SAP for RAG-capable generative AI applications

Reference architecture for the data ingestion subsystem of a retrieval-augmented generation (RAG) capable generative AI application, built in SAP with the on-premises or any cloud edition of ABAP SDK for Google Cloud. The subsystem prepares SAP enterprise data, generates embeddings and stores them in a vector database on Google Cloud. Audience: ABAP developers, SAP solution architects and cloud architects familiar with Vector Search terminology and RAG.

## Signature / Usage

### Components

| # | Component | Details |
| --- | --- | --- |
| 1 | Data ingestion subsystem | Prepares and processes enterprise data to generate vector embeddings, stored in a vector database on Google Cloud; optionally stores the enterprise data on Google Cloud |
| 2 | ABAP SDK for Google Cloud | Handles communication between the subsystem and Google Cloud services |
| 3 | Data storage | Optional. BigQuery or Cloud Storage for structured and unstructured enterprise data |
| 4 | Embeddings model (Agent Platform) | AI models that generate embeddings from enterprise data sources |
| 5 | Vector Search products | Store embeddings in a vector database such as Cloud Storage or BigQuery, where you can perform semantic search |

### Prepare enterprise data

- Before the first deployment of the application, load embeddings for existing enterprise data with new or reused batch programs that read data in manageable chunks.
- After the initial load, keep the vector search index in line with new, updated and deleted records by using spots in the SAP application development framework such as Business Add-Ins (BAdIs) and RAP Event Handlers.

### Store enterprise data in Google Cloud (optional)

- Streaming structured data from SAP to BigQuery: BigQuery Connector for SAP, or the `INSERT_ALL_TABLEDATA` method of the `/GOOG/CL_BIGQUERY_V2` class.
- Unstructured data such as images and PDF documents in Cloud Storage: the `/GOOG/CL_STORAGE_V1` class. The ABAP SDK sample "Upload file to a bucket" is at https://docs.cloud.google.com/sap/docs/abap-sdk/samples/gcs-upload-file-bucket.
- Cloud Storage as a content repository for SAP: the GitHub sample "Google Cloud Storage: Content Server for SAP" (`GoogleCloudPlatform/abap-sdk-sample-archivelink-content-repository`).

If the serving subsystem is SAP, storing enterprise data outside SAP is optional. If it resides outside SAP (for example App Engine), you might need to store the data in a Google Cloud storage solution, unless the serving subsystem can make remote calls into SAP.

### Generate embeddings in SAP

Use embedding models with the Agent Platform SDK for ABAP (`/GOOG/CL_EMBEDDINGS_MODEL`) and send the result to a vector database with one of the SDK's inbuilt ingestion mechanisms (`send_struct_to_gcs`, `send_struct_to_pubsub`, `send_struct_to_bq`). Replace `SUPPLIER`, `EMBEDDING_MODEL_KEY` (the model key configured in the model generation parameters) and `BUCKET_NAME`.

Parameter conflict: the three `send_struct_to_*` calls on this page pass only the target (`iv_bucket_name`; `iv_topic_id`; `iv_dataset_id` and `iv_table_id`). The Agent Platform SDK for ABAP guide (category abap-sdk-vertex-ai-search, page generate-embeddings-send-to-datastores) also passes `iv_key` (the client key for the target API) in all three, and `iv_file_name` (the embeddings file name) in `send_struct_to_gcs`. The sources do not say whether these are optional. If a call fails for a missing client key or file name, add them as in that guide.

Structured data in SAP tables: embed one or more text columns (for example concatenate supplier name, address and phone number); descriptions in text tables and long texts linked to business transactions are good candidates. The sample stores text embeddings in a Cloud Storage bucket:

```abap
DATA(lv_supplier) = CONV i_supplier-supplier( 'SUPPLIER' ).

SELECT SINGLE
     concat_with_space( supplierfullname, phonenumber1, 1 )
       AS line
       FROM i_supplier
       WHERE supplier = @lv_supplier
       INTO @DATA(lv_search_string).

DATA(ls_embedding_template) =
  VALUE /goog/cl_embeddings_model=>ty_embeddings_template(
         id = lv_supplier
         content = lv_search_string ).

NEW /goog/cl_embeddings_model(
        iv_model_key = 'EMBEDDING_MODEL_KEY'
        )->gen_text_embeddings_by_struct(
        is_input = ls_embedding_template
        )->send_struct_to_gcs( iv_bucket_name = 'BUCKET_NAME' ).
```

Images: use multimodal embeddings to search business objects (raw materials, products, equipment) by text or visual similarity. Replace `UNIQUE_ID` (for example filename plus creation date), `CONTEXTUAL_TEXT` (optional context passed to the model), `EMBEDDING_MODEL_KEY` and `PUBSUB_TOPIC_ID`.

```abap
"Populate image data in XSTRING format
DATA(lv_image_xstring) = VALUE xstring( ).

DATA(lv_image_base64) =
   xco_cp=>xstring( lv_image_xstring
    )->as_string( xco_cp_binary=>text_encoding->base64
    )->value.

DATA(ls_image) =
  VALUE /goog/cl_embeddings_model=>ty_image(
     bytes_base64_encoded = lv_image_base64 ).

DATA(ls_embedding_template) =
  VALUE /goog/cl_embeddings_model=>ty_embeddings_template(
         id = 'UNIQUE_ID'
         content = 'CONTEXTUAL_TEXT' ).

NEW /goog/cl_embeddings_model(
        iv_model_key = 'EMBEDDING_MODEL_KEY'
        )->gen_image_embeddings_by_struct(
        iv_image = ls_image
        is_input = ls_embedding_template
        )->send_struct_to_pubsub( iv_topic_id = 'PUBSUB_TOPIC_ID' ).
```

Documents (contracts, manuals, guides, safety data sheets): implement a chunking mechanism that divides a document into smaller units such as pages or sections, so results are contextualized to an area. The sample extracts a PDF with Document AI, generates multimodal embeddings per page and sends them to a BigQuery table. Replace `DOC_AI_CLIENT_KEY`, `PROJECT_ID`, `LOCATION_ID`, `PROCESSOR_ID`, `UNIQUE_ID` (for example document name plus page number), `CONTEXTUAL_TEXT`, `EMBEDDING_MODEL_KEY`, `BIGQUERY_DATASET_ID` and `BIGQUERY_TABLE_ID`.

```abap
"Populate PDF data in XSTRING format
DATA(lv_pdf_xstring) = VALUE xstring( ).

DATA(lv_pdf_base64) =
   xco_cp=>xstring( lv_pdf_xstring
    )->as_string( xco_cp_binary=>text_encoding->base64
    )->value.

DATA(ls_document_input) = VALUE /goog/cl_documentai_v1=>ty_084(
   raw_document-content   = lv_pdf_base64
   raw_document-mime_type = 'application/pdf' ).

NEW /goog/cl_documentai_v1( iv_key_name = 'DOC_AI_CLIENT_KEY'
    )->process_processors(
      EXPORTING
       iv_p_projects_id   = 'PROJECT_ID'
       iv_p_locations_id  = 'LOCATION_ID'
       iv_p_processors_id = 'PROCESSOR_ID'
       is_input           = ls_document_input
      IMPORTING
       es_output          = DATA(ls_docai_output) ).

LOOP AT ls_docai_output-document-pages REFERENCE INTO DATA(ls_pages).

  DATA(ls_image) =
    VALUE /goog/cl_embeddings_model=>ty_image(
       bytes_base64_encoded = ls_pages->image-content ).

  DATA(ls_embedding_template) =
    VALUE /goog/cl_embeddings_model=>ty_embeddings_template(
           id = 'UNIQUE_ID'                 "Document Name + Page #
           content = 'CONTEXTUAL_TEXT' ).   "Optional Text

  NEW /goog/cl_embeddings_model(
          iv_model_key = 'EMBEDDING_MODEL_KEY'
          )->gen_image_embeddings_by_struct(
          iv_image = ls_image
          is_input = ls_embedding_template
          )->send_struct_to_bq(
          iv_dataset_id = 'BIGQUERY_DATASET_ID'
          iv_table_id   = 'BIGQUERY_TABLE_ID' ).

ENDLOOP.
```

### Generate embeddings in Google Cloud

With minimal to no coding, after storing the data in Google Cloud: for data in BigQuery run the `ML.GENERATE_EMBEDDING` function; for data in a Cloud Storage bucket develop a Cloud Run application, or use `ML.GENERATE_EMBEDDING` on an object table that represents the bucket.

## Options / Props

### Vector database choices and design considerations

| Item | Detail |
| --- | --- |
| Candidate stores | Cloud Storage; Agent Platform Vector Search; BigQuery; Agent Platform Feature Store |
| Performance | Indexing speed for new vectors, search latency, scalability, trade-off between recall and precision |
| Data characteristics | Size of embedding vectors, size of the dataset and data distribution affect cost, performance and indexing |
| Features | Distance functions (Euclidean, cosine similarity), filtering, combining keyword and vector search, approximate nearest neighbors (ANN) |
| Integration | Existing integration and ease of data ingestion from your applications |
| Cost | Pricing model, storage and query costs for the data and search volume |

Store the embeddings together with identifiers that link them back to their source data.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/data-ingestion-subsystem-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the page targets the on-premises or any cloud edition of ABAP SDK for Google Cloud. The embeddings classes belong to the Agent Platform SDK for ABAP (https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk/latest/generate-embeddings).
- Source inconsistency: the samples here omit `iv_key` and `iv_file_name`, which the generate-embeddings guide (abap-sdk-vertex-ai-search category) passes to `send_struct_to_gcs` / `send_struct_to_bq` / `send_struct_to_pubsub`. Both kept as the sources write them.
- The three ABAP samples are indented code blocks in the source (not fenced); they are fenced here with the 4-space indent removed.
- The `/GOOG/CL_BIGQUERY_V2` and `/GOOG/CL_STORAGE_V1` class references are not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_bigquery_v2 and https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_storage_v1.
- Boundaries: BigQuery and `ML.GENERATE_EMBEDDING` are covered by the gcp-bigquery skill; Vector Search, Feature Store and the embedding models by gcp-agent-platform; Pub/Sub by gcp-messaging-workflows; Cloud Storage by gcp-storage; Cloud Run by gcp-run. Document AI is covered by gcp-ai-apis. BigQuery Connector for SAP is in the bigquery-connector-* categories of this skill.
- The source also shows a diagram, which is omitted.

## Related

- [serving-subsystem-sap.md](./serving-subsystem-sap.md)
- [vector-search-for-intelligent-sap-applications.md](./vector-search-for-intelligent-sap-applications.md)
- [business-insights-with-bigquery-ml.md](./business-insights-with-bigquery-ml.md)
