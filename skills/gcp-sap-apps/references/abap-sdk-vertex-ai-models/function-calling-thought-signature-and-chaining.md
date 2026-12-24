---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-function-calling
---

# SAP function calling: thought signatures and automatic function chaining

Two features of SAP function calling in the on-premises or any cloud edition (documented for v1.16; thought signatures were added in version 1.13, chaining in 1.10): handling the `thoughtSignature` value that newer Gemini models require, and automatic function chaining (several SAP function modules invoked in one request). The SAP BTP edition v1.1 twin does not document either.

## Signature / Usage

### Get thought signature

To use function calls with Gemini 3.1 Pro models, the Agent Platform SDK for ABAP automatically captures and circulates the model's internal reasoning state, also known as a `thoughtSignature` value, across multiple cycles. For Gemini 3.0 and later models, passing a `thoughtSignature` value is mandatory during function calling to maintain reasoning context; if this signature is missing, the model returns a validation error (`400` status code).

In the snippets on this page `lo_model_key` is the instance of `/GOOG/CL_GENERATIVE_MODEL` created with `NEW /goog/cl_generative_model( iv_model_key = '...' )` (declared in the chaining sample below); the other function-calling pages call the same kind of variable `lo_model`. The snippets are fragments: `lv_model_response` and `lv_function_response` are not declared in them.

The SDK manages the `thoughtSignature` value for you. When you automatically invoke an SAP function, you can also retrieve the signature with `GET_FUNCTION_CALL` if your application logic requires it:

```abap
DATA(lo_response) = lo_model_key->generate_content( iv_prompt_text = 'PROMPT' ).
lo_response->get_function_call( IMPORTING ev_function_name       = DATA(lv_function_name)
                                          et_function_parameters = DATA(lt_function_parameters)
                        ev_thought_signature   =  DATA(lv_thought_signature) ).
```

If you already use function calling, you do not need to change your code; update your SDK to the latest version so ABAP-based AI agents keep working with newer models (update guide: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config#abap-sdk-update). Before you update to version 1.16 or later, remove any `cl_http_utility=>escape_url` calls on SDK path or query parameters (the SDK now encodes them, and double encoding causes HTTP 400 or 404 errors). If you use RFC destinations, also grant `S_RFC_ADM` with `ACTVT = 03` on each configured RFC destination to the dialog and background users who call Google Cloud APIs.

### Set thought signature

If you invoke function calling with Gemini 3.1 models without automatic invocation, you must capture the thought signature along with the function name and parameters by using `GET_FUNCTION_CALL`. After you execute the function, to continue the conversation and get the final response, pass the captured thought signature with `SET_FUNCTION_CALL`.

```abap
DATA(lo_response) = lo_model_key->generate_content( iv_prompt_text = 'PROMPT' ).
lo_response->get_function_call( IMPORTING ev_function_name       = DATA(lv_function_name)
                                          et_function_parameters = DATA(lt_function_parameters)
                                          ev_thought_signature   = DATA(lv_thought_signature) ).

" Call function and capture function response

lv_model_response = lo_model_key->set_function_call(
                                          iv_function_name       = lv_function_name
                                          it_function_parameters = lt_function_parameters
                                          iv_thought_signature   = lv_thought_signature
                                        )->set_function_response(
                                          iv_function_name     = lv_function_name
                                          iv_function_response = lv_function_response
                                        )->generate_content(
                                              iv_prompt_text = 'PROMPT'
                                        )->get_text( ).
```

### Automatic function chaining

Automatic function chaining lets you invoke multiple user-defined function modules to generate a response. You can use it only when automatic invocation for SAP function modules is enabled. In the Gemini sample below, for the `Get the air quality in my current location` prompt, the model first invokes the `Z_GET_CURRENT_LOCATION` function module to get the longitude and latitude, then passes them to the `Z_GET_CURRENT_AIR_QUALITY` function module to get the air quality for that location.

#### Gemini

Adapted (not in the official docs): the source reads `candidates[ 1 ]` without checking that the response has a candidate, which raises `cx_sy_itab_line_not_found` when the prompt is blocked, and calls `close( )` even when the constructor failed; the sample checks both. The source's `gv_system_instruction` literal also spans two lines, which does not compile; it is closed on each line and joined with `&&`.

```abap
gv_prompt = 'Get the air quality in my current location'.
gv_system_instruction = 'You are a helpful weather assistant bot. You can' &&
' turn find my location and get the weather information like temperature' &&
'You can also alert me about EarthQuakes and Storm.' &&
'You can also provide me information on Air Quality based on a location' &&
'Do not perform any other tasks.'.
TRY.
    DATA(lo_model_key) = NEW /goog/cl_generative_model( iv_model_key = 'gemini-flash-2' ).
    gv_final_op = lo_model_key->gs_ai_config-model_id.
    lo_model_key->add_function_declaration( iv_name        = 'Z_GET_CURRENT_LOCATION'
                                            iv_description = 'Get the current location'
                                            it_parameters  = gt_parameters ).
    CLEAR gt_parameters.
    gs_parameter-parameter_name = |Latitude|.
    gs_parameter-type = 'string'.
    gs_parameter-description = |Latitude|.
    gs_parameter-is_required = abap_true.
    APPEND gs_parameter TO gt_parameters.
    CLEAR gs_parameter.
    gs_parameter-parameter_name = |Longitude|.
    gs_parameter-type = 'string'.
    gs_parameter-description = |Longitude|.
    gs_parameter-is_required = abap_true.
    APPEND gs_parameter TO gt_parameters.
    CLEAR gs_parameter.
    lo_model_key->add_function_declaration( iv_name        = 'Z_GET_WEATHER_INFORMATION'
                                            iv_description = 'Gets weather information like temperature for a given location which is latitude and longitude'
                                            it_parameters  = gt_parameters ).
    lo_model_key->add_function_declaration( iv_name        = 'Z_GET_CURRENT_AIR_QUALITY'
                                            iv_description = 'Gets weather information like temperature for a given location which is latitude and longitude'
                                            it_parameters  = gt_parameters ).
    lo_model_key->add_function_declaration( iv_name        = 'GET_EARTHQUAKE_POSSIBILITY'
                                            iv_description = 'Gets possibility of Earthquake for a given location which is latitude and longitude'
                                            it_parameters  = gt_parameters ).
    lo_model_key->add_function_declaration( iv_name        = 'GET_STORM_POSSIBILITY'
                                            iv_description = 'Gets possibility of a STORM for a given location which is latitude and longitude'
                                            it_parameters  = gt_parameters ).
    lo_model_key->set_system_instructions(
      EXPORTING
        iv_text = gv_system_instruction
    ).
    DATA(lo_response) = lo_model_key->set_auto_invoke_sap_function( abap_true
                                  )->generate_content( iv_prompt_text = gv_prompt ).
    DATA(ls_response) = lo_response->get_response( ).
    IF ls_response-candidates IS INITIAL.
      cl_demo_output=>display( 'The response has no candidates.' ).
    ELSE.
      /ui2/cl_json=>serialize(
        EXPORTING
          data   = ls_response-candidates[ 1 ]-content-parts           " Data to serialize
        RECEIVING
          r_json = DATA(lv_json_string)                 " JSON string
      ).
      IF lv_json_string IS NOT INITIAL.
        CLEAR gv_output.
        gv_output = lv_json_string.
      ENDIF.
    ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
  cl_demo_output=>display( lo_cx_sdk->get_text( ) ).
ENDTRY.
IF lo_model_key IS BOUND.
  lo_model_key->close( ).
ENDIF.
CLEAR lo_model_key.
CLEAR lo_response.
CLEAR ls_response.
```

#### Gemma

Function chaining is not supported for Gemma models.

#### Disable chaining or list all invoked functions

To disable automatic function chaining and get only the first function's response from the LLM, call `SET_FUNCTION_CALLING_CONFIG` with `ABAP_TRUE` in the `IV_DISABLE_FUNCTION_CHAINING` parameter:

```abap
lo_model_key->set_function_calling_config( iv_disable_function_chaining = abap_true ).
DATA(lo_response) = lo_model_key->set_auto_invoke_sap_function( abap_true
                               )->generate_content( iv_prompt_text = gv_prompt ).
```

To get all the function modules invoked by the SDK and the parameters passed to them, call `GET_ALL_FUNCTION_CALLS`:

```abap
DATA(lo_response) = lo_model_key->set_auto_invoke_sap_function( abap_true
                               )->generate_content( iv_prompt_text = gv_prompt ).

DATA(ls_response) = lo_response->get_all_function_calls( ).
```

## Options / Props

| Item | Condition / value |
| --- | --- |
| `thoughtSignature` handled automatically by the SDK | Gemini 3.1 Pro models; mandatory for Gemini 3.0 and later models during function calling (missing signature: `400` validation error) |
| `SET_FUNCTION_CALL` with `IV_THOUGHT_SIGNATURE` | Required with Gemini 3.1 models when you invoke function calling without automatic invocation |
| Automatic function chaining | Only with automatic invocation enabled; not supported for Gemma |
| `IV_DISABLE_FUNCTION_CHAINING` of `SET_FUNCTION_CALLING_CONFIG` | `ABAP_TRUE` returns only the first function's response |

## Notes

- Adapted from the official docs: the automatic function chaining sample checks that `ls_response-candidates` is not empty before reading `candidates[ 1 ]`, and calls `close( )` only when `lo_model_key` is bound.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-function-calling (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (update cautions, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/whats-new (versions that added thought signatures and chaining; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Gemini 3.1 and Gemini 3.0 model names are copied exactly as the twin writes them; the thought signature reference is https://ai.google.dev/gemini-api/docs/thought-signatures. The model key `gemini-flash-2` in the chaining sample is the twin's example key and is not a model ID.
- Omitted blocks: the Claude chaining sample (same code with `/goog/cl_model_claude( iv_model_key = 'claude' )`), and the Claude and Gemma end-to-end samples on the twin's "Code sample" section (the Gemma one uses `iv_api_key = mv_api_key`, an API key variable that the twin does not define; keep API keys out of ABAP source and in the client key configuration).
- Suspected source errors left verbatim: the chaining sample uses `gt_parameters` before filling it and gives `Z_GET_CURRENT_AIR_QUALITY` the same description as `Z_GET_WEATHER_INFORMATION`; `lv_function_response` and `lv_model_response` are not declared. Corrected from the official docs: the string literal in `gv_system_instruction` spans two lines in the source; it is split into two literals joined with `&&`, with the space at the start of the second literal because `&&` ignores trailing blanks of text field literals.
- The "disable chaining" and `GET_ALL_FUNCTION_CALLS` blocks are shown without the twin's leading blank line and indentation (blocks start on their first code line).
- SAP function modules run with model-suggested parameters; chained calls run several of them in one request. Test chaining in a non-production SAP system first.
- Boundary: Gemini model versions and the thought signature behavior are Agent Platform topics (gcp-agent-platform skill); the SDK only passes the value through.

## Related

- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
- [gemini-send-requests.md](./gemini-send-requests.md)
- [gemma-setup-and-instantiate.md](./gemma-setup-and-instantiate.md)
