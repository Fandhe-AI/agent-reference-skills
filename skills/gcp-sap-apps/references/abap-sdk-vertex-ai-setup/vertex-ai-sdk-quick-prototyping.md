---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/quick-prototyping-with-gemini
---

# Quick prototyping with Gemini (Agent Platform SDK for ABAP)

Prototype Gemini calls from ABAP through the Generative Language API (Gemini API) with an API key generated in Google AI Studio, without setting up Agent Platform infrastructure or deploying models. This page covers both editions: on-premises or any cloud edition v1.15 and SAP BTP edition v1.1. You generate the API key once, store it behind a client key, and then run a sample (BTP: an ABAP class run in Eclipse; on-premises: the AI Studio demo program).

## Signature / Usage

### Generate an API key (both editions)

1. In Google AI Studio, open the **API keys** page (https://aistudio.google.com/app/apikey) and click **Create API key**.
2. If shown, read and acknowledge the legal notice and the safety setting reminder.
3. Select **Create API key in new project** or **Create API key in existing project**.
4. Copy the key string and keep it secure; copy the project number of the Google Cloud project where the key is generated.

### SAP BTP edition v1.1: custom authentication class

You can keep the API key in a custom authentication class, or use an API key stored in Secret Manager (https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/authentication#auth_scm_use_apikey).

1. In Eclipse, create the class `ZCL_TEST_GEMINI_API` (description `Authentication Class for testing Gemini API`) with superclass `/GOOG/CL_AUTH_BASE`, select or create a transport request, and replace the editor code with the following. Replace `API_KEY` with the key from Google AI Studio, as a quoted string literal. Do not transport a class that contains the real key; use the Secret Manager option above when the class would leave your development system.

Adapted (not in the official docs): `ev_token = API_KEY.` is written `ev_token = 'API_KEY'.` so the placeholder is a string literal, as in the on-premises snippet below; the official sample has it unquoted.

```abap
CLASS zcl_test_gemini_api DEFINITION
    PUBLIC
    INHERITING FROM /goog/cl_auth_base FINAL
    CREATE PUBLIC.
    PUBLIC SECTION.
        CONSTANTS: BEGIN OF c_com_scn_sdk,
                                wif     TYPE /goog/comm_scenario VALUE '/GOOG/COM_SDK_WIF',
                                apik_sm TYPE /goog/comm_scenario VALUE '/GOOG/COM_SDK_APIKSM',
                                END OF c_com_scn_sdk.
        METHODS get_access_token REDEFINITION.
PROTECTED SECTION.
PRIVATE SECTION.
ENDCLASS.
CLASS zcl_test_gemini_api IMPLEMENTATION.
    METHOD get_access_token.
        ev_auth_type = CONV #( apikey_sm ).
        ev_token = 'API_KEY'.
    ENDMETHOD.
ENDCLASS.
```

2. Activate the class; in its properties open the **API State** tab and release the API with the contract state `C1`.
3. In the SAP Fiori launchpad of the BTP ABAP system, open the **Google SDK: Main Configuration** app, click **Create**, enter the values below, and save. Note the client key.

### On-premises or any cloud edition v1.15: SAP SSF or custom class

- Store the key in SAP SSF and configure a client key with the SSF authentication class: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-api-keys#ssf-store-api-key and https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-api-keys#ssf-configure-client-key.
- Or create a `Z` class (for example `Z_TEST_GEMINI_API`, saved as a Local Object or in a Transport Request) in transaction `SE24` implementing the interface `/GOOG/IF_AUTH`, activate it, and put this code in the method `/GOOG/IF_AUTH~GET_ACCESS_TOKEN`. Replace `API_KEY` with the key from Google AI Studio.

```abap
ev_auth_type = /goog/if_auth=>c_auth_type_apik_ssf.
cv_token = 'API_KEY'.
GET TIME STAMP FIELD ev_logtime.
```

- Custom class option only (the SSF option configures its client key through the second link above, not through this step): create the client key in `/GOOG/SDK_IMG` (alternatively `SPRO`, then **SAP Reference IMG**) click **ABAP SDK for Google Cloud > Basic Settings > Configure Client Key**, click **New Entries**, enter the values below, and save. Note the client key.

### Run the sample

On-premises or any cloud edition v1.15: in `/GOOG/SDK_IMG` go to **ABAP SDK for Google Cloud > Demos**, open **Agent Platform SDK: Demo: Prototyping with Generative Language API**, enter the **Client key**, the **Model ID** (such as `gemini-2.5-flash`), optional generation parameters (**Max output tokens**, **Response Mime type**, **Temperature**, **TopK**, **TopP**), **Enter system instructions** and **Enter prompt**, then run the program; the **Response from LLM** area shows the output.

SAP BTP edition v1.1: in Eclipse create the class `ZCL_INVOKE_LLM` (description `Sample class for testing Gemini API`), replace the editor code with the following, activate the class and run it.

Adapted (not in the official docs): the source continues to `generate_content_models` after the constructor of `/goog/cl_generativelang_v1beta` raised `/goog/cx_sdk`, which calls a method on an unbound reference; the sample returns in that `CATCH` block, as it already does after the API call.

```abap
CLASS zcl_invoke_llm DEFINITION
PUBLIC FINAL
CREATE PUBLIC.
PUBLIC SECTION.
    INTERFACES if_oo_adt_classrun.
ENDCLASS.
CLASS zcl_invoke_llm IMPLEMENTATION.
METHOD if_oo_adt_classrun~main.
    DATA lv_sys_instruction TYPE string.
    DATA lv_client_key      TYPE /goog/keyname.
    DATA lv_model_id        TYPE string.
    DATA lv_max_tokens      TYPE int4.
    DATA lv_resp_mime_type  TYPE string.
    DATA lv_prompt          TYPE string.
    DATA lv_temperature     TYPE /goog/num_float.
    DATA lv_top_k           TYPE int4.
    DATA lv_top_p           TYPE /goog/num_float.
    DATA ls_input           TYPE /goog/cl_generativelang_v1beta=>ty_045.
    DATA ls_output          TYPE /goog/cl_generativelang_v1beta=>ty_046.
    DATA ls_part            TYPE /goog/cl_generativelang_v1beta=>ty_068.
    DATA lt_parts           TYPE /goog/cl_generativelang_v1beta=>ty_t_068.
    DATA ls_content         TYPE /goog/cl_generativelang_v1beta=>ty_018.
    DATA lv_msg             TYPE string.
    DATA ls_raw             TYPE string.
    DATA lv_err_msg         TYPE string.
    DATA lo_cx_sdk          TYPE REF TO /goog/cx_sdk.

    " TODO Developer: Set values for Mandatory Fields
    lv_model_id = 'gemini-2.5-flash'.  " You can also change the Model ID of your choosing
    lv_client_key = 'GEMINI_QUICK_TEST'.    " Client key configured

    " TODO Developer: Set values for Optional Fields, if required
    " lv_temperature =
    " lv_top_k =
    " lv_top_p =
    " lv_max_tokens =

    " TODO Developer: (Optional) Set the System Instruction
        lv_sys_instruction  = 'You are an Italian Chef in a 5 Star Restaurant'.

    " TODO Developer: (Mandatory) Set the Prompt
        lv_prompt = 'Give me a recipe to make Margarita Pizza'.
    IF lv_temperature IS NOT INITIAL.
        ls_input-generation_config-temperature = lv_temperature.
    ENDIF.
    IF lv_top_k IS NOT INITIAL.
        ls_input-generation_config-top_k = lv_top_k.
    ENDIF.
    IF lv_top_p IS NOT INITIAL.
        ls_input-generation_config-top_p = lv_top_p.
    ENDIF.
    IF lv_max_tokens IS NOT INITIAL.
        ls_input-generation_config-max_output_tokens = lv_max_tokens.
    ENDIF.
    IF lv_sys_instruction IS NOT INITIAL.
        ls_input-system_instruction-role = 'system'.
        ls_part-text = lv_sys_instruction.
        APPEND ls_part TO ls_input-system_instruction-parts.
        CLEAR ls_part.
    ENDIF.
    ls_content-role = 'user'.
    IF lv_prompt IS NOT INITIAL.
        ls_part-text = lv_prompt.
        APPEND ls_part TO ls_content-parts.
        CLEAR ls_part.
    ENDIF.
    APPEND ls_content TO ls_input-contents.
    CLEAR ls_content.
    TRY.
            DATA(lo_llm_invoker) = NEW /goog/cl_generativelang_v1beta( iv_key_name = lv_client_key ).
        CATCH /goog/cx_sdk INTO lo_cx_sdk.
            lv_err_msg = lo_cx_sdk->get_text( ).
out->write( |Exception occurred, reason: { lv_err_msg }| ).
            RETURN.
    ENDTRY.
    TRY.
            lo_llm_invoker->generate_content_models( EXPORTING iv_p_models_id = lv_model_id
                                                                                                                    is_input       = ls_input
                                                                                                IMPORTING es_raw         = ls_raw
                                                                                                                    es_output      = ls_output
                                                                                                                    ev_ret_code    = DATA(lv_ret_code)
                                                                                                                    ev_err_text    = DATA(lv_err_text)
                                                                                                                    es_err_resp    = DATA(ls_err_resp) ).
        CATCH /goog/cx_sdk INTO lo_cx_sdk.
            lv_err_msg = lo_cx_sdk->get_text( ).
            out->write( |Exception occurred, reason: { lv_err_msg }| ).
            RETURN.
    ENDTRY.
    IF lo_llm_invoker->is_success( lv_ret_code ) = abap_true.
        ASSIGN ls_output-candidates[ 1 ] TO FIELD-SYMBOL(<ls_candidate>).
        IF sy-subrc = 0.
            lt_parts = <ls_candidate>-content-parts.
            ASSIGN lt_parts[ 1 ] TO FIELD-SYMBOL(<ls_part>).
            IF sy-subrc = 0.
                DATA(lv_response) = <ls_part>-text.
                out->write( lv_response ).
            ELSE.
                out->write( |Model stopped generating response due to finish reason: { <ls_candidate>-finish_reason }| ).
                out->write( |Read more about finish reason in the below link:| ).
                out->write( |https://cloud.google.com/vertex-ai/generative-ai/docs/reference/rest/v1/GenerateContentResponse#FinishReason| ).
            ENDIF.
        ENDIF.
    ELSE.
        out->write( |Error occurred, reason: { lv_ret_code }:{ lv_err_text }| ).
    ENDIF.
ENDMETHOD.
ENDCLASS.
```

You can then build prototype SAP applications with the classes `/GOOG/CL_GENERATIVELANGUAGE_V1` and `/GOOG/CL_GENERATIVELANG_V1BETA` shipped with the SDK, using the client key you created.

## Options / Props

### Client key fields: SAP BTP edition v1.1 (Google SDK: Main Configuration app)

| Field | Value |
| --- | --- |
| Google Cloud Key Name | A name for the client key configuration, such as `GEMINI_QUICK_TEST` |
| Google Cloud Service Account Name | Leave blank |
| Google Cloud Scope | Leave blank |
| Google Cloud Project Identifier | Project ID of the Google Cloud project where you created the API key |
| Google Cloud Project Number | Project number of the Google Cloud project where you created the API key |
| Authentication Type | Select `Z` |
| Authentication Class | Select the `ZCL_TEST_GEMINI_API` class you created |

### Client key fields: on-premises or any cloud edition v1.15 (Configure Client Key; custom class option only)

| Field | Value |
| --- | --- |
| Google Cloud Key Name | A name for the client key configuration, such as `TEST_GEMINI_API` |
| Google Cloud Service Account Name | Leave blank |
| Google Cloud Scope | Leave blank |
| Google Cloud Project Identifier | Project number of the Google Cloud project where the API key is stored |
| Command name | Leave blank |
| Authorization Class | The `Z` class you created, such as `Z_TEST_GEMINI_API` |
| Token Caching | Leave blank |
| Token Refresh Seconds | Leave blank |
| Authorization Parameter 1 | Leave blank |
| Authorization Parameter 2 | Leave blank |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/quick-prototyping-with-gemini (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/quick-prototyping-with-gemini (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the custom authentication class code, Secret Manager option, Eclipse class and `ZCL_INVOKE_LLM` sample are SAP BTP edition v1.1 only. The SAP SSF option, `SE24` class, client key IMG step and the AI Studio demo program are on-premises or any cloud edition v1.15 only.
- Credentials: both custom-class samples put the API key inline in ABAP code (`API_KEY` is a placeholder). The source warns: "Remember to use your API keys securely. Don't share them or embed them in code the public can view" (https://ai.google.dev/gemini-api/docs/api-key#security). The source's stored alternatives are SAP SSF (on-premises) and Secret Manager (SAP BTP); Secret Manager itself is covered by the gcp-security skill.
- Source inconsistency (suspected, left verbatim): in the BTP authentication class the constant is declared as `apik_sm` but the method uses `CONV #( apikey_sm )`.
- Adapted from the official docs: the BTP sample returns when creating `/goog/cl_generativelang_v1beta` raises `/goog/cx_sdk`, instead of calling `generate_content_models` on the unbound `lo_llm_invoker`.
- Adapted from the official docs: the BTP twin writes `ev_token = API_KEY.` (unquoted identifier); the on-premises twin writes `cv_token = 'API_KEY'.`. The BTP snippet above quotes the placeholder, following the on-premises form.
- Source inconsistency: the BTP client key table asks for both the project ID and the project number, while the on-premises table asks only for the project number under "Google Cloud Project Identifier".
- Model variants: https://ai.google.dev/gemini-api/docs/models/gemini#model-variations. Generation parameters: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values.
- Source detail: the twin links finish reasons at https://cloud.google.com/vertex-ai/generative-ai/docs/reference/rest/v1/GenerateContentResponse#FinishReason (inside the sample's output string).
- API state release: https://help.sap.com/docs/abap-cloud/abap-development-tools-user-guide/setting-api-release-state. Google AI Studio and the Gemini API are separate from Agent Platform; Agent Platform itself is covered by the gcp-agent-platform skill and the Gemini Developer API by the google-gemini-api skill.
- Omitted: the Console / Eclipse / SAP GUI click paths beyond the steps above are summarised.
- Authentication details (API keys, Secret Manager, SSF) are in the abap-sdk-authentication category of this skill (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-api-keys).

## Related

- [vertex-ai-sdk-overview.md](./vertex-ai-sdk-overview.md)
- [install-configure-on-premises-or-any-cloud.md](./install-configure-on-premises-or-any-cloud.md)
- [install-configure-btp.md](./install-configure-btp.md)
- [vertex-ai-sdk-demos.md](./vertex-ai-sdk-demos.md)
