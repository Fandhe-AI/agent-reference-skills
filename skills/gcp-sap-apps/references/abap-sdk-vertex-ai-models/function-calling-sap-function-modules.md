---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-function-calling
---

# SAP function calling with Agent Platform models: SAP function modules

The Agent Platform SDK for ABAP lets Agent Platform hosted models call custom logic written in SAP function modules through Function Calling. The models do not invoke the functions directly; they generate structured output naming the function and suggested arguments, and the SDK can invoke the SAP function module automatically and pass its output back to the model. The on-premises or any cloud edition v1.15 supports Gemini, Anthropic Claude and Gemma models; the SAP BTP edition v1.1 supports Gemini only (in your SAP BTP, ABAP environment).

Flow when you auto-invoke an SAP function module:

1. You provide an input prompt.
2. The SDK passes the input prompt and function declarations to the model.
3. The model reviews the prompt and declared functions to derive the function to call and suggests the parameter values.
4. If you enable automatic invocation, the SDK calls the SAP function module.
5. The SDK then invokes the model with the output of the called function.
6. The model responds to the final prompt with an answer enriched by the output of the called function.
7. The SDK returns the response to you.

If you choose not to auto-invoke, you can follow the typical Function Calling workflow with external tools such as APIs and functions, without any SAP function module invocation.

Prerequisites (install guide in category `abap-sdk-vertex-ai-setup`, https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk/latest/install-configure-vertex-ai-sdk-abap): Agent Platform API enabled; SDK installed; authentication set up. For Gemini, model generation parameters configured. For Claude, a supported Claude model enabled from the Model Garden plus Claude model generation parameters. For Gemma, the prerequisites of the Gemma page (see `gemma-setup-and-instantiate.md`).

## Signature / Usage

### Instantiate the multimodal invoker class

Pass the model key configured in the model generation parameters. Classes: Gemini `/GOOG/CL_GENERATIVE_MODEL`; Claude `/GOOG/CL_MODEL_CLAUDE`; Gemma on Agent Platform `/GOOG/CL_GEMMA_ON_VERTEXAI`; Gemma on Cloud Run or through the Gemini API `/GOOG/CL_GEMMA_ON_CLOUDRUN`.

#### Gemini

```abap
DATA(lo_model) = NEW /goog/cl_generative_model( iv_model_key = 'MODEL_KEY' ).
```

#### Claude

```abap
DATA(lo_model) = NEW /goog/cl_model_claude( iv_model_key = 'MODEL_KEY' ).
```

#### Gemma

Adapted (not in the official docs): the official sample is one block that declares `lo_model` and `lo_exception` twice; it is split into two blocks, one per class. Use one or the other, not both.

```abap
" For Gemma models deployed on Agent Platform, you use the /GOOG/CL_GEMMA_ON_VERTEXAI class.
TRY.
    DATA(lo_model) = NEW /goog/cl_gemma_on_vertexai(
      iv_model_key   = 'MODEL_KEY'
      iv_project_id  = 'PROJECT_NUMBER'
      iv_location_id = 'REGION'
      iv_endpoint_id = 'AGENT_PLATFORM_ENDPOINT_ID'
    ).
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
    RETURN.
ENDTRY.
```

```abap
" For Gemma models accessed through Cloud Run, you use the /GOOG/CL_GEMMA_ON_CLOUDRUN class.
TRY.
    DATA(lo_model) = NEW /goog/cl_gemma_on_cloudrun(
      iv_model_key = 'MODEL_KEY'
    ).
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
    RETURN.
ENDTRY.
```

### Create an SAP function module

To create an SAP function module for automatic invocation by the SDK, follow the schema in the Options / Props table. Based on the importing parameters, write your custom logic inside the function module: fetch SAP data through `SELECT` queries, or call an external API or module to get the missing information. Set `EV_FUNCTION_RESPONSE` with the information to pass to the large language model (LLM) context. You can also change the prompt text in the `CV_PROMPT` changing parameter based on your custom logic and business requirement.

### Add function declaration

Call `ADD_FUNCTION_DECLARATION` each time you need to add a function to the LLM context.

#### Gemini

```abap
DATA lt_parameters TYPE /goog/cl_generative_model=>tt_parameter_properties.
APPEND VALUE #( parameter_name = 'PARAMETER_NAME'
            type           = 'PARAMETER_TYPE'
            description    = 'PARAMETER_DESCRIPTION'
            is_required    = 'PARAMETER_IS_REQUIRED' ) TO lt_parameters.
lo_model->add_function_declaration( iv_name        = 'FUNCTION_MODULE_NAME'
                                iv_description = 'FUNCTION_MODULE_DESCRIPTION'
                                it_parameters  = lt_parameters ).
```

#### Claude

```abap
DATA lt_parameters TYPE /goog/cl_model_claude=>tt_parameter_properties.
APPEND VALUE #( parameter_name = 'PARAMETER_NAME'
            type           = 'PARAMETER_TYPE'
            description    = 'PARAMETER_DESCRIPTION'
            is_required    = 'PARAMETER_IS_REQUIRED' ) TO lt_parameters.
lo_model->add_function_declaration( iv_name        = 'FUNCTION_MODULE_NAME'
                                iv_description = 'FUNCTION_MODULE_DESCRIPTION'
                                it_parameters  = lt_parameters ).
```

#### Gemma

```abap
DATA lt_parameters TYPE /goog/cl_model_gemma_base=>tt_parameter_properties.
APPEND VALUE #( parameter_name = 'PARAMETER_NAME'
        type           = 'PARAMETER_TYPE'
        description    = 'PARAMETER_DESCRIPTION'
        is_required    = 'PARAMETER_IS_REQUIRED' ) TO lt_parameters.
lo_model->add_function_declaration( iv_name        = 'FUNCTION_MODULE_NAME'
                            iv_description = 'FUNCTION_MODULE_DESCRIPTION'
                            it_parameters  = lt_parameters ).
```

You can also declare a function without parameters, which can serve as a fallback or backup function: if a user prompt does not provide enough information to call a specific function, you can instruct the model to select it.

### Automatically invoke an SAP function module

`SET_AUTO_INVOKE_SAP_FUNCTION` with `ABAP_TRUE` in the `IV_AUTO_INVOKE` importing parameter makes the SDK invoke the function module the model selects and include its response in the LLM context to generate the final response. Define your function module by the schema below.

```abap
lo_model->set_auto_invoke_sap_function( abap_true ).
```

### Generate content with function calling

`GENERATE_CONTENT` passes the prompt text; `GET_TEXT` returns the response enriched with the function module's output.

Adapted (not in the official docs): a space is added after `iv_prompt_text =`; the source has none.

```abap
DATA(lv_response) = lo_model->generate_content( iv_prompt_text = 'PROMPT'
                           )->get_text( ).
```

### Get the selected function name and parameter values

`GET_FUNCTION_CALL` returns the function the model selected from among the declared functions and its suggested parameters. Use the information to validate, track and log the model's actions according to your enterprise security information and event management guidelines.

Adapted (not in the official docs): the two snippets below use `lo_model` (the variable from the instantiate examples above); the official snippets write `lo_model_key`. In the first, declare `lv_function_name` and `lt_function_parameters` yourself; the second declares them inline.

```abap
DATA(lo_response) = lo_model->generate_content( iv_prompt_text = 'PROMPT' ).
lo_response->get_function_call( IMPORTING ev_function_name       = lv_function_name
                                          et_function_parameters = lt_function_parameters ).
```

With automatic invocation enabled you can retrieve the name and parameters of the function the SDK selected and invoked:

Adapted (not in the official docs): `lo_model` instead of the official `lo_model_key`, as above.

```abap
DATA(lo_response) = lo_model->set_auto_invoke_sap_function( abap_true
                               )->generate_content( iv_prompt_text = 'PROMPT' ).
lo_response->get_function_call( IMPORTING ev_function_name       = DATA(lv_function_name)
                                          et_function_parameters = DATA(lt_function_parameters) ).
```

### Code sample (Gemini)

Adapted (not in the official docs): a space is added after `iv_prompt_text =`, as above.

```abap
DATA lt_parameters TYPE /goog/cl_generative_model=>tt_parameter_properties.
TRY.
DATA(lo_model) = NEW /goog/cl_generative_model( iv_model_key = 'MODEL_KEY' ).
APPEND VALUE #( parameter_name = 'PARAMETER_NAME'
                type           = 'PARAMETER_TYPE'
                description    = 'PARAMETER_DESCRIPTION'
                is_required    = 'PARAMETER_IS_REQUIRED' ) TO lt_parameters.
DATA(lv_response) = lo_model->add_function_declaration(
                                  iv_name        = 'FUNCTION_MODULE_NAME'
                                  iv_description = 'FUNCTION_MODULE_DESCRIPTION'
                                  it_parameters  = lt_parameters
                            )->set_auto_invoke_sap_function( abap_true
                            )->generate_content( iv_prompt_text = 'PROMPT'
                            )->get_text( ).
IF lv_response IS NOT INITIAL.
    cl_demo_output=>display( lv_response ).
ENDIF.
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
cl_demo_output=>display( lo_cx_sdk->get_text( ) ).
ENDTRY.
```

## Options / Props

### SAP function module interface

| Category | Parameter name | Associated type |
| --- | --- | --- |
| Importing | `IT_FUNCTION_PARAMETERS` | `/GOOG/T_FUNCTION_PARAMETERS` |
| Exporting | `EV_FUNCTION_RESPONSE` | `STRING` |
| Changing | `CV_PROMPT` | `STRING` |
| Exceptions | `/GOOG/CX_SDK` | `Exception Class` |

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `PARAMETER_TYPE` | The data type of the parameter, such as `string`, `integer`, or `boolean` |
| `PARAMETER_IS_REQUIRED` | If this parameter is mandatory for the function to operate, pass the `ABAP_TRUE` value |
| `FUNCTION_MODULE_NAME` | Name of the SAP function module |
| `PROJECT_NUMBER` / `REGION` / `AGENT_PLATFORM_ENDPOINT_ID` | Gemma on Agent Platform: project number, region and endpoint ID where the Gemma model is deployed |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-function-calling (on-premises or any cloud edition v1.15; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-function-calling (SAP BTP edition v1.1; retrieved 2026-11-30). The BTP twin has the same flow, function module schema, declaration, auto-invoke, `GET_FUNCTION_CALL` and end-to-end sample for Gemini only (`/GOOG/CL_GENERATIVE_MODEL`); its code blocks for those steps use the same API and differ from the ones above only in whitespace, so they are not repeated. The BTP-only OData variant is on `function-calling-btp-odata-service.md` and `function-calling-btp-odata-declare-invoke.md`.
- Auto-invocation runs your SAP function module with model-suggested parameter values and feeds the result back to the model. The twin recommends validating, tracking and logging the selected function name and parameters (`GET_FUNCTION_CALL`) per enterprise security guidelines; validate the suggested parameters inside the function module before running `SELECT` queries or external calls.
- Corrected from the official docs: the `GET_FUNCTION_CALL` snippets use `lo_model_key` while the instantiate examples use `lo_model`; the snippets above use `lo_model`. The first snippet does not declare `lv_function_name` / `lt_function_parameters` in the source either (left as is; see the Adapted line).
- Corrected from the official docs: the Gemma instantiate sample declares `lo_model` and `lo_exception` twice in one block; it is split into two blocks. The Gemma on Agent Platform endpoint placeholder is `AGENT_PLATFORM_ENDPOINT_ID` here and `VERTEX_ENDPOINT_ID` on gemma-setup-and-instantiate.md; both stand for the same value (the ID of the Gemma endpoint deployed on Agent Platform).
- Corrected from the official docs: the `generate_content` calls write `iv_prompt_text ='PROMPT'` without a space after `=`; the space is added.
- The two `GET_FUNCTION_CALL` snippets and the Gemma instantiate block appear in the twin as indented or untagged code; they are shown here as `abap` fences with the 4-space indent removed.
- Boundary: Function Calling itself and model availability on Agent Platform are covered by the gcp-agent-platform skill; the Claude API itself is the topic of the anthropic-* skills (for example anthropic-api-core).

## Related

- [function-calling-thought-signature-and-chaining.md](./function-calling-thought-signature-and-chaining.md)
- [function-calling-btp-odata-service.md](./function-calling-btp-odata-service.md)
- [gemini-send-requests.md](./gemini-send-requests.md)
- [claude-send-requests.md](./claude-send-requests.md)
- [gemma-setup-and-instantiate.md](./gemma-setup-and-instantiate.md)
