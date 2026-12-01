---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer
---

# ABAP SDK return codes, errors, exceptions and logging

How the ABAP SDK for Google Cloud passes error information to the calling program (exporting parameters and the exception `/GOOG/CX_SDK`) and how its embedded logging framework is used. Applies to the on-premises or any cloud edition v1.15 and the SAP BTP edition v1.1; differences are marked.

## Signature / Usage

### Return code and errors

When a Google Cloud API method is called from the SDK, `ev_ret_code` holds the return code or error code of the response, `ev_err_text` the error message (if any) and `es_raw` the raw error response if the call failed. Use `IS_SUCCESS`; in general `ev_ret_code = 2XX` means success, any other value means failure.

Adapted (not in the official docs): the source writes `ELSE` without the closing period, which does not compile; `ELSE.` is used here.

```abap
IF lo_client->is_success( ev_ret_code ).
   "Success: Implement custom code
   ELSE.
   "Handle the HTTP error status code
ENDIF.
```

Some Google Maps Platform APIs return an HTTP success status `2XX` with an error message and error status when called with invalid inputs. For such APIs, in addition to `ev_ret_code`, call `IS_STATUS_OK` after the API call:

Adapted (not in the official docs): the source writes `ELSE` without the closing period, which does not compile; `ELSE.` is used here.

```abap
IF lo_client->is_status_ok( ).
  "Success: Implement custom code
  ELSE.
  "Handle the HTTP error status code
ENDIF.
```

### Capture and display the detailed error

Map the exporting parameter `es_raw` to a variable of type `String`: it holds a JSON response with detailed error messages and specific violations. View it in the ABAP debugger, or in a report program use `cl_demo_output=>display( lv_response )`; if the report runs in foreground mode use `cl_demo_output=>display_json( lv_response )`.

Adapted (not in the official docs): the source ends the `DATA` declaration with a comma and calls `translate_translations` without parentheses or `CALL METHOD`, which does not compile; the declaration ends with a period and the call uses parentheses.

```abap
DATA lv_response  TYPE string.
  TRY.
      lo_translate = NEW #( iv_key_name = 'DEMO_TRANSLATE' ).
      lo_translate->translate_translations(
        EXPORTING
          is_input    = ls_input
        IMPORTING
          es_raw      = lv_response
          es_output   = ls_output
          ev_ret_code = lv_ret_code
          ev_err_text = lv_err_text
          es_err_resp = ls_err_resp ).
      IF lo_translate->is_error( lv_ret_code ) = abap_true.
        " Display API response in case of an error
        cl_demo_output=>display_json( lv_response ).
      ENDIF.
    CATCH /goog/cx_sdk INTO lo_exception.
      lv_err_text = lo_exception->get_text( ).
  ENDTRY.
```

### Exceptions

For an unexpected error such as incorrect SDK configuration or HTTP communication failure the SDK raises an exception of type `/GOOG/CX_SDK`; catch it and write error handling logic. `get_text` returns a message in the format `/GOOG/MSG : Return_Code - Error_Message`.

### Logging with custom log objects (on-premises or any cloud edition)

Pass your own application log object and subobject when instantiating the client stub (this needs additional configuration so that the SDK uses them instead of the defaults):

```abap
TRY.
    CREATE OBJECT lo_api_class
      EXPORTING
        iv_key_name   = 'CLIENT_KEY'
        iv_log_obj    = 'ZSD'            "Application Log Object
        iv_log_subobj = 'ZSD_SALES_ORDERS'. "Subobject
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
      DATA(lv_msg) = lo_exception->get_text( ).
      MESSAGE lv_msg TYPE 'E'.
ENDTRY.
```

## Options / Props

### Fields of `es_err_resp`

| Field | Value |
| --- | --- |
| `es_err_resp-error_description` | Error message received from the API; same as `ev_err_text`. |
| `es_err_resp-error` | HTTP status description returned from the SAP HTTP client. |

### `Return_Code` in the `/GOOG/CX_SDK` message

| Value of `Return_Code` | Cause of the error | Resolution |
| --- | --- | --- |
| `461` | The SDK uses the special return code `461` to inform that a specific installation and configuration step is not done or completed incorrectly. The `Error_Message` gives more details. | Carefully review the installation and configuration instructions for the SDK and ensure they are done correctly. |
| Any other value | The last HTTP error from the standard SAP HTTP client class; the SAP ICM faced a communication issue when calling a Google REST API method. | Review your network, firewall and SAP ICM settings and make sure the configuration allows HTTP calls to Google Cloud APIs. |

### Logging objects by edition

| Item | On-premises or any cloud edition | SAP BTP edition |
| --- | --- | --- |
| Shipped log object | `ZGOOG` | `/GOOG/LOG_OBJECT` |
| Shipped log subobject | `ZABAP_SDK` | `/GOOG/LOG_SUBOBJECT` |
| Where to view logs | Configure per Application logging in the install-config guide | **Google SDK:Application Logs Display** app (see View logs in the SAP BTP troubleshooting guide) |
| Custom log object / subobject | Can be passed to the constructor (see above) | Not described in the source |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/developer (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition differences: the custom log object example and the `ZGOOG` / `ZABAP_SDK` log objects are in the on-premises source only; the SAP BTP source instead names `/GOOG/LOG_OBJECT` / `/GOOG/LOG_SUBOBJECT`, says the default log configuration is created in "Configure logging" (https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/install-config#configure_logging) and points to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/troubleshooting#view_logs. The error-handling code, tables and `461` guidance are identical in both sources.
- Corrected from the official docs: the source writes `ELSE` without a period in the `IS_SUCCESS` and `IS_STATUS_OK` examples, ends the "Capture and display" example's `DATA lv_response  TYPE string,` line with a comma before `TRY.`, and calls `lo_translate->translate_translations EXPORTING ... es_err_resp = ls_err_resp.` without `CALL METHOD` or parentheses; none of these compile, so this page uses `ELSE.`, `DATA lv_response  TYPE string.` and a parenthesized call (the same correction as `abap-sdk-getting-support-diag-info` in this skill). The "Capture and display" block calls `is_error`, while the other examples use `is_success`; this is kept verbatim. The other variables (`lo_translate`, `ls_input`, `ls_output`, `lv_ret_code`, `lv_err_text`, `ls_err_resp`, `lo_exception`) are not declared in the source.
- Source inconsistency: the source writes `ev_error_text` in its error list and `ev_err_text` in its code; this page's body uses `ev_err_text`.
- Logging configuration for the on-premises or any cloud edition is in `abap-sdk-install-config` of this skill (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config#application_logging); typical SDK error messages and their resolution are in the troubleshooting guides (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting, https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/troubleshooting).
- Google API error model: https://docs.cloud.google.com/apis/design/errors. API-specific error documentation: Pub/Sub https://docs.cloud.google.com/pubsub/docs/reference/error-codes, Document AI https://docs.cloud.google.com/document-ai/docs/error-messages, Cloud Storage https://docs.cloud.google.com/storage/docs/troubleshooting#error_codes.
- The source also shows illustrations (omitted).

## Related

- [abap-sdk-developer-code-constructs.md](./abap-sdk-developer-code-constructs.md)
- [abap-sdk-developer-tools-and-customization.md](./abap-sdk-developer-tools-and-customization.md)
