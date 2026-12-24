---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemma-models
---

# Invoke Gemma models: requests, multimodal input, responses, demo program, pricing and quotas

After instantiating `/GOOG/CL_GEMMA_ON_VERTEXAI` or `/GOOG/CL_GEMMA_ON_CLOUDRUN` (see the setup page), you send prompts with `GENERATE_CONTENT`. The method returns an instance of `/GOOG/CL_GEMMA_RESPONSE`. On-premises or any cloud edition v1.16.

## Signature / Usage

### Generate content with a prompt

```abap
TRY.
    DATA(lo_response) = lo_model->generate_content( iv_prompt_text = 'PROMPT' ).
    IF lo_response IS BOUND.
      cl_demo_output=>display( lo_response->get_text( ) ).
    ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
ENDTRY.
```

### Provide system instructions to the model

To clear the system instructions, use the `lo_model->clear_system_instructions()` method.

```abap
TRY.
    DATA(lo_response) = lo_model->set_system_instructions( 'SYSTEM_INSTRUCTIONS'
                             )->generate_content( iv_prompt_text = 'PROMPT' ).
    IF lo_response IS BOUND.
      cl_demo_output=>display( lo_response->get_text( ) ).
    ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
ENDTRY.
```

### Set generation configuration for the model

Default generation parameters are set in `/GOOG/AI_CONFIG`; `SET_GENERATION_CONFIG` overrides them for a call. To clear the overrides, use `lo_model->clear_generation_config()`. For all available options, see the method parameters in `/GOOG/CL_MODEL_GEMMA_BASE`.

```abap
TRY.
    DATA(lo_response) = lo_model->set_generation_config(
                              iv_temperature       = 'TEMPERATURE'
                              iv_top_p             = 'TOP_P'
                              iv_top_k             = 'TOP_K'
                              iv_max_output_tokens = 'MAX_OUTPUT_TOKENS'
                            )->generate_content( iv_prompt_text = 'PROMPT' ).
    IF lo_response IS BOUND.
      cl_demo_output=>display( lo_response->get_text( ) ).
    ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
ENDTRY.
```

### Pass multimodal input to the model

Gemma accepts multiple parts in a single prompt, including text and media. Add text parts with `ADD_PART_TEXT` before `GENERATE_CONTENT`:

```abap
TRY.
    DATA(lo_response) = lo_model->add_part_text( 'This is the first part of the prompt.'
                             )->add_part_text( 'This is the second part.'
                             )->generate_content( ).
    IF lo_response IS BOUND.
      cl_demo_output=>display( lo_response->get_text( ) ).
    ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
ENDTRY.
```

Add inline image data (Base64-encoded) with `ADD_PART_INLINE_DATA`:

Adapted (not in the official docs): `generate_content` is called with `iv_prompt_text`, the parameter name used by every other `GENERATE_CONTENT` call in the source; the official sample writes `iv_prompt`. ABAP also needs a space between a method call's parentheses and its arguments (the source writes `iv_prompt_text = 'PROMPT')`).

```abap
DATA lv_image_base64 TYPE string.
" ... code to load base64 image data into lv_image_base64 ...

TRY.
    DATA(lo_response) = lo_model->add_part_inline_data(
                              iv_mime_type = 'image/png'  " or image/jpeg
                              iv_data      = lv_image_base64
                            )->generate_content( iv_prompt_text = 'PROMPT' ).
    IF lo_response IS BOUND.
      cl_demo_output=>display( lo_response->get_text( ) ).
    ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
ENDTRY.
```

### Count tokens

Estimate the tokens a prompt consumes before sending it for generation:

```abap
TRY.
    DATA(lv_token_count) = lo_model->count_tokens(
                                iv_prompt_text = 'PROMPT'
                              ).
    cl_demo_output=>display( |Total Tokens: { lv_token_count }| ).
  CATCH /goog/cx_sdk INTO DATA(lo_exception).
    cl_demo_output=>display( lo_exception->get_text( ) ).
ENDTRY.
```

## Options / Props

### `/GOOG/CL_GEMMA_RESPONSE` methods

| Call | Returns |
| --- | --- |
| `lo_response->get_text()` | Text response |
| `lo_response->get_finish_reason()` | Finish reason |
| `lo_response->get_usage()` | Token usage: prompt tokens, completion tokens and total tokens |
| `lo_response->get_tool_calls()` | Tool calls (for function calling); a table of type `/GOOG/CL_MODEL_GEMMA_BASE=>TT_FUNCTION_DETAILS` |
| `lo_response->is_vertex_ai_response()` / `lo_response->is_gemini_api_response()` | Checks the response type |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemma-models (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Demo program: the ABAP SDK for Google Cloud provides the demo report `/GOOG/R_DEMO_GEMMA`, with examples for both `/GOOG/CL_GEMMA_ON_VERTEXAI` and `/GOOG/CL_GEMMA_ON_CLOUDRUN`.
- Pricing (no prices are written in the twin): Gemma on Agent Platform depends on inference endpoint usage (machine type such as `g2-standard-12`, and number and type of accelerators, such as `NVIDIA_L4`): https://cloud.google.com/vertex-ai/pricing and https://docs.cloud.google.com/vertex-ai/generative-ai/pricing. Gemma on Cloud Run depends on CPU, memory, requests and network egress (https://cloud.google.com/run/pricing), and the container likely calls the Gemini API (`generativelanguage.googleapis.com`) with its own pricing (https://ai.google.dev/pricing). Estimate with https://cloud.google.com/products/calculator.
- Quotas and limits: Gemma on Agent Platform is subject to Agent Platform quotas (https://docs.cloud.google.com/vertex-ai/quotas: prediction requests per minute, deployed models, regional resource quotas). Gemma on Cloud Run is subject to Cloud Run quotas (https://docs.cloud.google.com/run/quotas: number of services, container instances, request concurrency) and Gemini API rate limits (https://ai.google.dev/quotas, typically requests per minute). Check the Google Cloud console for the quotas of your project.
- Corrected from the official docs: the inline image sample passes `iv_prompt = 'PROMPT'` to `GENERATE_CONTENT`, while the other samples pass `iv_prompt_text`; the snippet above uses `iv_prompt_text`.
- The inline image block contains the twin's own placeholder comment line `" ... code to load base64 image data into lv_image_base64 ...`; it is not elided by this page.
- Edition: Gemma models are not available in the SAP BTP edition (its Gemma page URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Boundary: Agent Platform quotas and Gemma deployment are covered by the gcp-agent-platform skill; Cloud Run by the gcp-run skill.
- Corrected from the official docs: the source writes `generate_content( iv_prompt_text = 'PROMPT')` without the space ABAP requires before the closing parenthesis; the space is added.

## Related

- [gemma-setup-and-instantiate.md](./gemma-setup-and-instantiate.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
- [gemini-send-requests.md](./gemini-send-requests.md)
