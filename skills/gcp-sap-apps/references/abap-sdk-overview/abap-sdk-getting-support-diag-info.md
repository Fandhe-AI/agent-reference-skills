---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/getting-support-diag-info
---

# Diagnostic information for ABAP SDK support cases

Items to provide to Cloud Customer Care when you open a case for a problem with the ABAP SDK for Google Cloud. The list differs by edition: SAP BTP edition v1.1 and on-premises or any cloud edition v1.15.

## Signature / Usage

### Find the SDK version (on-premises or any cloud edition)

1. In SAP GUI, execute transaction code `/GOOG/SDK_IMG`, or execute `SPRO` and click **SAP Reference IMG**.
2. Click **ABAP SDK for Google Cloud > Utilities > Get Product Version**.

### Capture the raw error response

The `es_raw` parameter holds the JSON response. The source's code snippet for displaying the API response in case of an error:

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

## Options / Props

### Information to provide

| Item | SAP BTP edition v1.1 | On-premises or any cloud edition v1.15 |
| --- | --- | --- |
| Detailed description of the problem | Complete description, including the SDK version and the date and time of the problem | Same; the version is read through **Get Product Version** (see above) |
| Error message | Error messages encountered in the SAP BTP edition | Error messages encountered in the ABAP SDK for Google Cloud |
| API class and method name | Client API class name, for example `/GOOG/CL_PUBSUB_V1`; client API method name, for example `PUBLISH_TOPICS` | Same |
| Configuration details | Client key configurations and communication map entries maintained in the **Google SDK: Main Configuration** Fiori app (use **Export Table** to download them) | Tables `/GOOG/CLIENT_KEY` (client key), `/GOOG/SERVIC_MAP` (service mapping), `/GOOG/LOG_CONFIG` (logging) and `/GOOG/SDK_PARAM` (advanced settings parameters) |
| SAP system environment details | Not listed | Whether the SAP system is hosted on Google Cloud or outside it; `SAP_BASIS` component version and installed product version; SAP logon language and language of background mode |
| Logs | Application logs (see View logs in the BTP edition troubleshooting guide) | ABAP SDK for Google Cloud logs (see Logging in the troubleshooting guide), `ST22` dumps and `SLG1` logs if available |

## Notes

- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/getting-support-diag-info (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/getting-support-diag-info (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer (section Handle errors returned by Google Cloud APIs); the source writes `DATA lv_response  TYPE string,` and `lo_translate->translate_translations EXPORTING ... es_err_resp = ls_err_resp.`; corrected here to a period and a parenthesized call so the snippet compiles. The other variables (`lo_translate`, `ls_input`, `ls_output`, `lv_ret_code`, `lv_err_text`, `ls_err_resp`, `lo_exception`) are not declared in the source.
- Troubleshooting guides: SAP BTP edition https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/troubleshooting ; on-premises or any cloud edition https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting
- Community: Cloud Forums https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk . Contacting Customer Care: https://docs.cloud.google.com/sap/docs/getting-support
- Support case handling for SAP on Google Cloud infrastructure is covered by the gcp-sap skill.

## Related

- [abap-sdk-overview.md](./abap-sdk-overview.md)
- [abap-sdk-quickstart.md](./abap-sdk-quickstart.md)
