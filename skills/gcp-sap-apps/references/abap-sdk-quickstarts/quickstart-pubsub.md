---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-pubsub
---

# Quickstart: publish messages to Pub/Sub

Create an ABAP program (on-premises or any cloud edition v1.15) or an ABAP class (SAP BTP edition v1.1) that publishes a "Hello World!" message to a Pub/Sub topic by using the Pub/Sub API, through the client stub `/GOOG/CL_PUBSUB_V1`.

## Signature / Usage

Before you begin (both editions): a Google Cloud account and project with billing enabled; the SDK installed and configured; authentication set up; the service account granted the IAM role `roles/pubsub.publisher`; the Pub/Sub API enabled; a Pub/Sub topic `SAMPLE_TOPIC_01` with a pull subscription `SAMPLE_SUB_TOPIC_01`.

### On-premises or any cloud edition

Create an executable program with transaction `SE38` (for example `ZDEMO_PUBSUB`, **Local Object**) and add the code below. Replace `DEMO_PUBSUB` with the client key name, then run it in `SE38`.

```abap
REPORT zr_qs_publish_messages.

* Data Declaration
DATA:
  lv_p_projects_id TYPE string,
  lv_p_topics_id   TYPE string,
  ls_input         TYPE /goog/cl_pubsub_v1=>ty_023.

TRY.
* Instantiate the client stub
    DATA(lo_pubsub) = NEW /goog/cl_pubsub_v1( iv_key_name = 'DEMO_PUBSUB' ).

* Pass the relevant input parameters
    lv_p_topics_id = 'SAMPLE_TOPIC_01'.
    lv_p_projects_id = lo_pubsub->gv_project_id.
    APPEND VALUE #( data = cl_http_utility=>encode_base64( 'Hello World!' ) ) to ls_input-messages.

* Call the API
    CALL METHOD lo_pubsub->publish_topics
      EXPORTING
        iv_p_projects_id = lv_p_projects_id
        iv_p_topics_id   = lv_p_topics_id
        is_input         = ls_input
      IMPORTING
        es_output        = DATA(ls_output)
        ev_ret_code      = DATA(lv_ret_code)
        ev_err_text      = DATA(lv_err_text)
        es_err_resp      = DATA(ls_err_resp).

* Handle the output
    IF lo_pubsub->is_success( lv_ret_code ).
      MESSAGE 'Message was published!' TYPE 'S'.
    ELSE.
      MESSAGE 'Message was not published!' TYPE 'E'.
    ENDIF.

* Close the HTTP Connection
    lo_pubsub->close( ).

  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    MESSAGE lo_exception->get_text( ) TYPE 'E'.
ENDTRY.
```

### SAP BTP edition

Prerequisites specific to this edition: access to the SAP BTP, ABAP environment; the latest ADT on the latest Eclipse platform; an ABAP Cloud Project. In ADT create the package `ZABAPSDK_TEST` (skip if you already have one) and an ABAP class named `ZCL_QS_PUBLISH_MESSAGES` (description `Quick start for Pub/Sub API`), and replace the default code with the following. The class name must equal the class the code defines (`zcl_qs_publish_messages`); the official text names it `ZGOOG_CL_QS_PUBSUB`, which does not match the code. Replace `DEMO_PUBSUB` with the client key name.

```abap
CLASS zcl_qs_publish_messages DEFINITION
  PUBLIC FINAL
  CREATE PUBLIC.

  PUBLIC SECTION.
    INTERFACES if_oo_adt_classrun.
ENDCLASS.



CLASS ZCL_QS_PUBLISH_MESSAGES IMPLEMENTATION.


  METHOD if_oo_adt_classrun~main.

    DATA ls_input         TYPE /goog/cl_pubsub_v1=>ty_023.
    DATA lo_pubsub        TYPE REF TO /goog/cl_pubsub_v1.
    DATA lv_p_projects_id TYPE string.
    DATA lv_p_topics_id   TYPE string.

    TRY.
        " Open HTTP connection
        " The client key DEMO_PUBSUB is an example, replace this with actual value
        lo_pubsub = NEW /goog/cl_pubsub_v1( iv_key_name = 'DEMO_PUBSUB' ).

        " Pass the relevant input parameters
        " The value shown below is an example. Replace it with actual value
        lv_p_topics_id = 'SAMPLE_TOPIC_01'.

        lv_p_projects_id = lo_pubsub->gv_project_id.
        APPEND VALUE #( data = cl_http_utility=>encode_base64( 'Hello World!' ) )
               TO ls_input-messages.

        " Call the API
        lo_pubsub->publish_topics( EXPORTING iv_p_projects_id = lv_p_projects_id
                                             iv_p_topics_id   = lv_p_topics_id
                                             is_input         = ls_input
                                   IMPORTING
                                             es_output        = DATA(ls_output)
                                             ev_ret_code      = DATA(lv_ret_code)
                                             ev_err_text      = DATA(lv_err_text)
                                             es_err_resp      = DATA(ls_err_resp) ).

        " Handle the output
        IF lo_pubsub->is_success( lv_ret_code ).
          out->write( 'Message was published!' ).
        ELSE.
          out->write( 'Message was not published!' ).
        ENDIF.

        " Close the HTTP Connection
        lo_pubsub->close( ).

      CATCH /goog/cx_sdk INTO DATA(lo_exception).
        " Handle exception here
    ENDTRY.
  ENDMETHOD.
ENDCLASS.
```

Save and activate, select the class and run it with **Run > Run As > ABAP Application (Console)** (or `F9`).

### Verify the result (both editions)

In the Google Cloud console go to **Pub/Sub**, select the subscription `SAMPLE_SUB_TOPIC_01`, open the **Messages** tab and use PULL to check that the "Hello World!" message was published to the topic.

## Options / Props

| Item | Value |
| --- | --- |
| IAM role for the service account | `roles/pubsub.publisher` |
| Topic / subscription | `SAMPLE_TOPIC_01` / `SAMPLE_SUB_TOPIC_01` (pull) |
| Client key placeholder | `DEMO_PUBSUB` |
| Input type | `/goog/cl_pubsub_v1=>ty_023` |
| Method | `PUBLISH_TOPICS`; the message data is Base64-encoded with `cl_http_utility=>encode_base64` |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-pubsub (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/quickstart-pubsub (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Both code blocks omit the Apache 2.0 license-header comment shown by the source; the remaining lines are copied with the common indentation removed. The source also shows SAP GUI / ADT click-paths (omitted).
- Source inconsistency: the SAP BTP edition source tells you to create the class `ZGOOG_CL_QS_PUBSUB`, but its code defines `zcl_qs_publish_messages`.
- `roles/pubsub.publisher` belongs to Pub/Sub, covered by the gcp-messaging-workflows skill; Pub/Sub itself is not described here.
- Publishing SAP events through a configured toolkit is in the category `abap-sdk-eventing-toolkit` of this skill.

## Related

- [quickstart-address-validation.md](./quickstart-address-validation.md)
- [quickstart-doc-processing.md](./quickstart-doc-processing.md)
- [quickstart-translation.md](./quickstart-translation.md)
- [quickstart-cloud-functions.md](./quickstart-cloud-functions.md)
