---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-claude-models
---

# Invoke Claude models: receive the response and code samples

Responses from Claude are processed by the class `/GOOG/CL_RESPONSE_CLAUDE`. The SDK chains the response to the requests made through the methods of `/GOOG/CL_MODEL_CLAUDE`, so you can read it in a single statement without variables for intermediate results. On-premises or any cloud edition v1.16.

## Signature / Usage

### Get text response

```abap
DATA(lv_response_text) = lo_model->generate_content( 'PROMPT'
                                )->get_text( ).
```

### Get number of tokens in the request prompt

```abap
DATA(lv_prompt_token_count) = lo_model->generate_content( 'PROMPT'
                                    )->get_prompt_token_count( ).
```

### Get number of tokens in the model's response

```abap
DATA(lv_candidates_token_count) = lo_model->generate_content( 'PROMPT'
                                        )->get_candidates_token_count( ).
```

### Get total token count (request and response)

Adapted (not in the official docs): the result variable is named `lv_total_token_count`; the official sample names it `lv_stop_reason`, which this page also declares in the next sample.

```abap
DATA(lv_total_token_count) = lo_model->generate_content( 'PROMPT'
                              )->get_total_token_count( ).
```

### Get stop reason

The source describes `GET_STOP_REASON` as returning the reason for which the model blocked response generation.

```abap
DATA(lv_stop_reason) = lo_model->generate_content( 'PROMPT'
                              )->get_stop_reason( ).
```

### Code sample: multimodal generation

Generates a response from multimodal input, such as text and an image, provided as a base64-encoded string. The system instruction is optional.

```abap
DATA:
lv_instruction TYPE string,
lv_prompt      TYPE string.

lv_instruction = 'SYSTEM_INSTRUCTIONS'.
lv_prompt      = 'PROMPT'.

TRY.
    DATA(lo_model) = NEW /goog/cl_model_claude( iv_model_key = 'MODEL_KEY' ).

    DATA(lv_response) = lo_model->set_system_instructions( lv_instruction
                            )->set_inline_data( iv_mime_type = 'MIME_TYPE'
                                                iv_data      = 'INLINE_DATA'
                            )->generate_content( lv_prompt
                            )->get_text( ).
IF lv_response IS NOT INITIAL.
      cl_demo_output=>display( lv_response ).
ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).
ENDTRY.
```

## Options / Props

| Method | Returns |
| --- | --- |
| `GET_TEXT` | Text response from the model |
| `GET_PROMPT_TOKEN_COUNT` | Number of tokens in the input prompt |
| `GET_CANDIDATES_TOKEN_COUNT` | Number of tokens in the response from the model |
| `GET_TOTAL_TOKEN_COUNT` | Total token count for both the request and response |
| `GET_STOP_REASON` | Reason the model stopped generating |

### Placeholders in the sample

| Placeholder | Meaning |
| --- | --- |
| `MIME_TYPE` | IANA standard MIME type of the file data. The twin says "By default, the MIME type is set to `application/pdf`" here, while the request section says `image/jpeg` |
| `INLINE_DATA` | Base64-encoded raw data of the image or PDF to include inline in the prompt |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-claude-models (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the default `MIME_TYPE` is `image/jpeg` in the request section ("Set raw data") and `application/pdf` in the multimodal sample's placeholder list. Both are kept as the twin writes them.
- Corrected from the official docs: the "Get total token count" sample assigns the result to `lv_stop_reason` (the same name as the stop-reason sample); renamed `lv_total_token_count` above.
- Omitted blocks: the twin's "Text-based generation" sample (the same code without `set_inline_data`; `MODEL_KEY`, `PROMPT` and `SYSTEM_INSTRUCTIONS` are the model key, text prompt and system instructions) and its "Find number of tokens" sample (`count_tokens( lv_prompt )->get_total_tokens( )`; the twin says there is no cost for the count-tokens endpoint).
- Source error left out: the twin's `GET_STOP_REASON` code block has the stray line `Replace PROMPT with your text prompt.` inside the fence; only the two valid code lines are kept.
- Edition: Claude models are not available in the SAP BTP edition (its Claude page URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Boundary: Claude on Agent Platform is covered by the gcp-agent-platform skill; the Claude API itself is the topic of the anthropic-* skills (for example anthropic-api-core).

## Related

- [claude-send-requests.md](./claude-send-requests.md)
- [gemini-responses-and-samples.md](./gemini-responses-and-samples.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
