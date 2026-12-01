---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-cloud-functions
---

# Quickstart: invoke Cloud Run functions

Create an ABAP program that invokes a 2nd gen HTTP Cloud Run function (`cf-gen2-hello-with-args`) which builds a message from the arguments it receives, using the Cloud Run functions API through the client stubs `/GOOG/CL_CLOUDFUNC_V2` and `/GOOG/CL_CLOUDFUNC_INVOKER`. This quickstart exists for the on-premises or any cloud edition v1.15 only; the SAP BTP edition has no counterpart page in the collected set.

## Signature / Usage

Before you begin: a Google Cloud account and project with billing enabled; the on-premises or any cloud edition of ABAP SDK for Google Cloud installed and configured; the Cloud Run functions API enabled; authentication for invoking Cloud Run functions set up for the environment where your SAP system is hosted; and two client keys: `DEMO_CF` (to access the Cloud Run function endpoint) and `DEMO_CF_INVOKER` (to invoke the Cloud Run function); these underscore names are the ones the code below uses (the source's prerequisite text writes them with hyphens).

### The function

In the Google Cloud console write a 2nd gen HTTP function `cf-gen2-hello-with-args` that publishes a message using the provided arguments:

```javascript
  exports.helloWorld = (req, res) => {
  let name = req.body.name || req.query.name;
  let full_name = `${req.body.firstname} ${req.body.lastname}`;
  res.status(200).send(`Hello ${name}! Full Name: ${full_name}`);
};
```

### The ABAP program

Create an executable program in your custom namespace (for example `ZDEMO_CLOUDFUNC_INVOKER`, title `Invoke Cloud Function using Cloud Function Invoker`, type `Executable Program`, saved as a **Local Object**) with transaction `SE38`, add the code below in the ABAP Editor and run it in `SE38`. Replace `DEMO_CF` with the name of the client key used to access the Cloud Run function endpoint and `DEMO_CF_INVOKER` with the name of the client key used to invoke the Cloud Run function.

```abap
REPORT zr_qs_cfinvoker.

DATA(lv_cf_name)  = CONV string( 'cf-gen2-hello-with-args' ).
DATA(lv_msg)      = CONV string( '{"firstname": "John", "lastname" : "Doe"}' ).


TRY.
    " Create a Client API stub for Cloud Functions
    DATA(lo_cloudfunc_client) = NEW /goog/cl_cloudfunc_v2( iv_key_name   = 'DEMO_CF' ).
    " Create a Client API stub for Cloud Function Invoker.
    " Internally this uses the Cloud Function instance to fetch the cloud function HTTP endpoint
    DATA(lo_cfinvoker_client) = NEW /goog/cl_cloudfunc_invoker( iv_key_name   = 'DEMO_CF_INVOKER' ).

    " Send additional query parameters as inputs to the cloud function.
    lo_cfinvoker_client->add_common_qparam( iv_name  = 'name'
                                            iv_value = 'Johnny' ).

    lo_cfinvoker_client->invoke(
      EXPORTING
        iv_cf_name      = lv_cf_name            "Cloud Function Name
        iv_cf_location  = 'us-central1'         "Location where the Cloud Function is hosted
        io_cf_instance  = lo_cloudfunc_client   "Instance of cloud Function Client API Stub
        iv_body         = lv_msg                "Input payload to the Cloud Function
        iv_content_type = 'application/json'
        iv_method       = 'POST'
      IMPORTING
        es_output       = DATA(lv_output)
        ev_ret_code     = DATA(lv_ret_code)
        ev_err_text     = DATA(lv_err_text)
        es_err_resp     = DATA(ls_err_resp)
    ).

    IF lo_cfinvoker_client->is_success( iv_code = lv_ret_code ).
      WRITE: / 'HTTP Return Code:', lv_ret_code.
      WRITE: / 'Response:', lv_output. "Output of cloud function
    ELSE.
      WRITE: / 'HTTP Return Code:', lv_ret_code.
      WRITE: / 'Error:', lv_err_text.
    ENDIF.

  CATCH /goog/cx_sdk INTO DATA(lo_exp).
    WRITE: / lo_exp->get_text( ).
ENDTRY.
```

If successful, the following output displays:

```text
HTTP Return Code:        200
Response: Hello Johnny! Full Name: John Doe
```

## Options / Props

| Item | Value |
| --- | --- |
| Function | `cf-gen2-hello-with-args` (2nd gen HTTP), location `us-central1` in the sample |
| Client keys (prerequisite text) | `DEMO_CF` (endpoint access), `DEMO_CF_INVOKER` (invocation) |
| Client key placeholders (code) | `DEMO_CF`, `DEMO_CF_INVOKER` |
| Client stubs | `/GOOG/CL_CLOUDFUNC_V2`, `/GOOG/CL_CLOUDFUNC_INVOKER` |
| Invoke parameters | `iv_cf_name`, `iv_cf_location`, `io_cf_instance`, `iv_body`, `iv_content_type`, `iv_method` |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-cloud-functions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The ABAP block omits the Apache 2.0 license-header comment shown by the source and is copied with the common indentation removed. The JavaScript block is copied with the common indentation of the source's code block removed (the first four lines keep the source's own two-space offset relative to the closing `};`). The source also shows SAP GUI click-paths (omitted).
- Source inconsistency: the prerequisites name the client keys `DEMO-CF` and `DEMO-CF-INVOKER` (hyphens), but the code and the "Replace the following" list use `DEMO_CF` and `DEMO_CF_INVOKER` (underscores).
- Authentication for invoking Cloud Run functions is described in the source's authentication page for the on-premises or any cloud edition: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-cloud-functions (category `abap-sdk-authentication` of this skill).
- Cloud Run functions themselves are covered by the gcp-run skill; how to write HTTP functions: https://docs.cloud.google.com/functions/docs/writing.

## Related

- [quickstart-address-validation.md](./quickstart-address-validation.md)
- [quickstart-pubsub.md](./quickstart-pubsub.md)
- [quickstart-doc-processing.md](./quickstart-doc-processing.md)
- [quickstart-translation.md](./quickstart-translation.md)
