---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-doc-processing
---

# Quickstart: process documents with Document AI

Process documents (invoices) from a source Cloud Storage bucket and store the processed document (JSON file) in a target bucket by using the batch processing capability of the Document AI API, through the client stub `/GOOG/CL_DOCUMENTAI_V1`. Applies to the on-premises or any cloud edition v1.15 (ABAP program) and the SAP BTP edition v1.1 (ABAP class).

## Signature / Usage

Before you begin (both editions): a Google Cloud account and project with billing enabled; the ABAP SDK for Google Cloud installed and configured; authentication set up; the Document AI API enabled; in the Document AI Workbench a processor with type `INVOICE_PROCESSOR`; a Cloud Storage source bucket holding the invoices; a Cloud Storage target bucket for the processed files.

Replace the following in either code block:

- `DEMO_DOC_PROCESSING`: the client key name.
- `PROJECT_ID`: the ID of the Google Cloud project (for the SAP BTP edition: the project that has the Document AI API enabled).
- `LOCATION_ID`: the processor's location.
- `PROCESSOR_ID`: the ID of the processor.
- `SOURCE_BUCKET_URI`: the URI of the Cloud Storage bucket folder where source documents are kept for processing.
- `TARGET_BUCKET_URI`: the URI of the Cloud Storage bucket where the processed document (JSON file) would be stored.

### On-premises or any cloud edition

Create an executable program in your custom namespace (for example `ZDEMO_DOCUMENT_AI`, title `Process invoices`, type `Executable Program`, saved as a **Local Object**) with transaction `SE38`, add the code below in the ABAP Editor and run it in `SE38`.

```abap
REPORT zr_qs_process_documents.

* data declarations
DATA:
  lv_p_projects_id   TYPE string,
  lv_p_locations_id  TYPE string,
  lv_p_processors_id TYPE string,
  ls_input           TYPE /goog/cl_documentai_v1=>ty_017.

TRY.

* open http connection
    DATA(lo_client) = NEW /goog/cl_documentai_v1( iv_key_name = 'DEMO_DOC_PROCESSING' ).

* populate relevant parameters
    lv_p_projects_id  = 'PROJECT_ID'.
    lv_p_locations_id = 'LOCATION_ID'.
    lv_p_processors_id = 'PROCESSOR_ID'.
    ls_input-input_documents-gcs_prefix-gcs_uri_prefix = 'SOURCE_BUCKET_URI'.
    ls_input-document_output_config-gcs_output_config-gcs_uri = 'TARGET_BUCKET_URI'.

* call api method
    CALL METHOD lo_client->batch_process_processors
      EXPORTING
        iv_p_projects_id   = lv_p_projects_id
        iv_p_locations_id  = lv_p_locations_id
        iv_p_processors_id = lv_p_processors_id
        is_input           = ls_input
      IMPORTING
        es_output          = DATA(ls_output)
        ev_ret_code        = DATA(lv_ret_code)
        ev_err_text        = DATA(lv_err_text)
        es_err_resp        = DATA(ls_err_resp).

    IF lo_client->is_success( lv_ret_code ).
      MESSAGE 'Success' TYPE 'S'.
    ELSE.
      MESSAGE lv_err_text TYPE 'E'.
    ENDIF.

* close http connection
    lo_client->close( ).

  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    MESSAGE lo_exception->get_text( ) TYPE 'E'.
ENDTRY.
```

### SAP BTP edition

Prerequisites specific to this edition: access to the SAP BTP, ABAP environment; the latest ABAP Development Tools (ADT) on the latest Eclipse platform; an ABAP Cloud Project. In ADT create the package `ZABAPSDK_TEST` (description `ABAP SDK Test Package`; skip if you already have a package) and an ABAP class named `ZCL_QS_PROCESS_DOCUMENTS` (description `Quick start for Document AI API`), then replace the default code with the following. The class name must equal the class the code defines (`zcl_qs_process_documents`); the official text names it `ZGOOG_CL_QS_DOCUMENT_AI`, which does not match the code. Save and activate, select the class and run it with **Run > Run As > ABAP Application (Console)** (or `F9`).

```abap
CLASS zcl_qs_process_documents DEFINITION
  PUBLIC FINAL
  CREATE PUBLIC.

  PUBLIC SECTION.
    INTERFACES if_oo_adt_classrun.
ENDCLASS.



CLASS ZCL_QS_PROCESS_DOCUMENTS IMPLEMENTATION.


  METHOD if_oo_adt_classrun~main.
    DATA lv_p_projects_id   TYPE string.
    DATA lv_p_locations_id  TYPE string.
    DATA lv_p_processors_id TYPE string.
    DATA ls_input           TYPE /goog/cl_documentai_v1=>ty_017.
    DATA lo_docai           TYPE REF TO /goog/cl_documentai_v1.

    TRY.

        " Open HTTP connection
        " The client key DEMO_DOC_PROCESSING is an example, replace this with actual value
        lo_docai = NEW #( iv_key_name = 'DEMO_DOC_PROCESSING' ).

        " Populate relevant parameters to be passed to API
        lv_p_projects_id  = 'PROJECT_ID'.
        lv_p_locations_id = 'LOCATION_ID'.
        lv_p_processors_id = 'PROCESSOR_ID'.
        ls_input-input_documents-gcs_prefix-gcs_uri_prefix = 'SOURCE_BUCKET_URI'.
        ls_input-document_output_config-gcs_output_config-gcs_uri = 'TARGET_BUCKET_URI'.

        " Call API method
        lo_docai->batch_process_processors( EXPORTING iv_p_projects_id   = lv_p_projects_id
                                                      iv_p_locations_id  = lv_p_locations_id
                                                      iv_p_processors_id = lv_p_processors_id
                                                      is_input           = ls_input
                                            IMPORTING
                                                      es_output          = DATA(ls_output)
                                                      ev_ret_code        = DATA(lv_ret_code)
                                                      ev_err_text        = DATA(lv_err_text)
                                                      es_err_resp        = DATA(ls_err_resp) ).

        IF lo_docai->is_success( lv_ret_code ) = abap_true.
          out->write( |API call successful| ).
        ELSE.
          out->write( |Error occurred during API call| ).
          out->write( lv_err_text ).
        ENDIF.

        " Close HTTP connection
        lo_docai->close( ).

      CATCH /goog/cx_sdk INTO DATA(lo_exception).
        " Handle exception here
    ENDTRY.
  ENDMETHOD.
ENDCLASS.
```

### Verify the result (both editions)

In the Google Cloud console open the Cloud Storage **Buckets** page and the target bucket: the processed document is stored there as a JSON file.

## Options / Props

| Item | Value |
| --- | --- |
| Processor type | `INVOICE_PROCESSOR` (Document AI Workbench) |
| Client stub / input type | `/GOOG/CL_DOCUMENTAI_V1` / `/goog/cl_documentai_v1=>ty_017` |
| Method | `BATCH_PROCESS_PROCESSORS` |
| Source folder field | `ls_input-input_documents-gcs_prefix-gcs_uri_prefix` |
| Target bucket field | `ls_input-document_output_config-gcs_output_config-gcs_uri` |
| Client key placeholder | `DEMO_DOC_PROCESSING` |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-doc-processing (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/quickstart-doc-processing (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Both code blocks omit the Apache 2.0 license-header comment shown by the source; the remaining lines are copied with the common indentation removed. The source also shows SAP GUI / ADT click-paths and Console steps (omitted).
- Source inconsistency: the SAP BTP edition source tells you to create the class `ZGOOG_CL_QS_DOCUMENT_AI`, but its code defines `zcl_qs_process_documents`.
- The Document AI API, Cloud Storage buckets and processors are Google Cloud products described in the gcp-ai-apis and gcp-storage skills; they are not described here.
- Further quickstarts: the GitHub repository GoogleCloudPlatform/google-cloud-abap, folder `abap-sdk/ZGOOG_SDK_QUICKSTART` (https://github.com/GoogleCloudPlatform/google-cloud-abap/tree/main/abap-sdk/ZGOOG_SDK_QUICKSTART).

## Related

- [quickstart-address-validation.md](./quickstart-address-validation.md)
- [quickstart-pubsub.md](./quickstart-pubsub.md)
- [quickstart-translation.md](./quickstart-translation.md)
- [quickstart-cloud-functions.md](./quickstart-cloud-functions.md)
