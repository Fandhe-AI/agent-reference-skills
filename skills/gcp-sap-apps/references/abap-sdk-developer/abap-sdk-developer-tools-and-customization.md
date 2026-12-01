---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer
---

# ABAP SDK developer tools: code wizard, demo programs and custom JSON transformation

Developer aids shipped with the ABAP SDK for Google Cloud: the Code wizard and the demo programs (on-premises or any cloud edition v1.15 only), the BAdIs for custom serialization / deserialization of API requests and responses (both editions), and the reserved namespace.

## Signature / Usage

### Code wizard (on-premises or any cloud edition)

Code wizard generates a code frame for every public method of the API client stubs; it is similar to the ABAP `pattern` option but also generates all required data declarations, placeholders for the method importing parameters, basic response and exception handling, lets you choose ABAP 7.5 syntax, add or remove the blocks that open and close HTTP connections, and gives a copy option. It supports both SAP S/4HANA and SAP ECC syntax; you modify the generated frame to your requirements. To open it: in SAP GUI run transaction `/GOOG/SDK_IMG` (or `SPRO`, then **SAP Reference IMG**) and go to **ABAP SDK for Google Cloud > Utilities > Code Wizard**.

The following boilerplate is created for the Pub/Sub client stub `/GOOG/CL_PUBSUB_V1`, API method `CREATE_TOPICS`:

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

### Demo programs (on-premises or any cloud edition)

Demo programs in the package `/GOOG/DEMO` show how to consume Google services with the SDK (Document AI, Pub/Sub, Cloud Translation, Cloud Storage, Secret Manager) and can be used to test your configuration; the program documentation with demos has details for each. To access them: in SAP GUI run `/GOOG/SDK_IMG` (or `SPRO`, then **SAP Reference IMG**) and go to **ABAP SDK for Google Cloud > Demos**.

### Custom serialization and deserialization

By default the SDK marshals and unmarshals API requests and responses; each API class has embedded ABAP types for the inputs and outputs. To transform them yourself use the enhancement spot `/GOOG/ES_TRANSFORM_JSON` with the BAdI definitions:

- `/GOOG/BADI_SERIALIZE_JSON`: custom serialization logic (API requests).
- `/GOOG/BADI_DESERIALIZE_JSON`: custom deserialization logic (API responses).

The BAdI interfaces have `IV_METHOD_NAME` as the importing parameter; use it to separate the logic of each API and API method in `IF...ENDIF` blocks, and set the exporting parameter `EV_HANDLED` to `X` in your implementation. Steps:

1. Create an enhancement implementation of `/GOOG/BADI_SERIALIZE_JSON` (requests) and/or `/GOOG/BADI_DESERIALIZE_JSON` (responses) with an implementation class.
2. Determine the method ID: the value of the class attribute constant `C_SERVICE_NAME`, the character `#`, and the description of the API class method. For publishing messages to a Pub/Sub topic: `pubsub:v1#pubsub.projects.topics.publish`.
3. In the BAdI method implementation write the transformation under an `IF....ENDIF block` for the method ID and set `EV_HANDLED` to `X`. If `EV_HANDLED` is not `X`, the SDK's default marshalling and unmarshalling applies.
4. SAP BTP edition only: mark the `API State` of the implementing class as `Use System-Internally (Contract C1)`.

When custom transformation is used, the SDK's default serialization and deserialization logic is skipped.

## Options / Props

| Item | Value |
| --- | --- |
| Reserved namespace | `/GOOG/` (all Google provided code) |
| Client stub package | `/GOOG/CLIENT` |
| Demo package | `/GOOG/DEMO` (on-premises or any cloud edition) |
| IMG transaction | `/GOOG/SDK_IMG` (alternatively `SPRO`, **SAP Reference IMG**) |
| Enhancement spot | `/GOOG/ES_TRANSFORM_JSON` |
| BAdIs | `/GOOG/BADI_SERIALIZE_JSON`, `/GOOG/BADI_DESERIALIZE_JSON` |
| BAdI importing / exporting parameters | `IV_METHOD_NAME` / `EV_HANDLED` (set to `X`) |
| Method ID format | `C_SERVICE_NAME` + `#` + description of the API class method |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/developer (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition differences: the Code wizard and the demo programs appear only in the on-premises or any cloud source; step 4 (API State `Use System-Internally (Contract C1)`) appears only in the SAP BTP source. The BAdI description is otherwise the same in both.
- Custom BAdI code is your responsibility. The source states: "You assume the responsibility for any custom code written within the implementation of these BAdIs. We strongly recommend that you test your custom code thoroughly in a non-production environment before deploying it to production. Google Cloud does not provide support for custom features."
- The Code wizard output keeps the `*` comment lines and the empty `ls_input = .` placeholder exactly as the source shows; they are placeholders to fill in.
- Reference architectures for the ABAP SDK (integration with Agent Platform, BigQuery, Pub/Sub, Cloud Storage and more): https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/overview (category `abap-sdk-reference-architectures` of this skill).
- Getting support: troubleshooting guides https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/troubleshooting; diagnostic information https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/getting-support-diag-info (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/getting-support-diag-info); Cloud Customer Care https://docs.cloud.google.com/sap/docs/getting-support; community https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk.
- The source also shows illustrations and SAP GUI click-paths beyond those summarized above (omitted).

## Related

- [abap-sdk-developer-code-constructs.md](./abap-sdk-developer-code-constructs.md)
- [abap-sdk-developer-errors-and-logging.md](./abap-sdk-developer-errors-and-logging.md)
- [implement-gcs-sap-content-repository.md](./implement-gcs-sap-content-repository.md)
