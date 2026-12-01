---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models
---

# Invoke Gemini models: receive the response and code samples

Responses are captured by the class `/GOOG/CL_MODEL_RESPONSE`. The SDK chains it to the requests made through the methods of `/GOOG/CL_GENERATIVE_MODEL`, so you can read the response in a single statement without variables for intermediate results. Applies to the on-premises or any cloud edition v1.15; the SAP BTP edition v1.1 has the same getters except `GET_MODEL_THOUGHTS`.

## Signature / Usage

### Get text response

```abap
DATA(lv_response_text) = lo_model->generate_content( 'PROMPT'
                                )->get_text( ).
```

### Get model thoughts (on-premises or any cloud edition v1.15)

Returns the model's internal thoughts or reasoning behind the final response.

```abap
DATA(lt_model_thoughts) = lo_model->generate_content( 'PROMPT'
                                )->get_model_thoughts( ).
```

### Get safety rating

```abap
DATA(lt_safety_ratings) = lo_model->generate_content( 'PROMPT'
                                )->get_safety_rating( ).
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

### Get block reason and block reason message

```abap
DATA(lv_block_reason) = lo_model->generate_content( 'PROMPT'
                              )->get_block_reason( ).
```

```abap
DATA(lv_block_reason_message) = lo_model->generate_content( 'PROMPT'
                                      )->get_block_reason_message( ).
```

### Code sample: multimodal input with safety settings

Combines Cloud Storage URI and raw file data of an image, video, or document with a text prompt, and adds safety settings. On-premises or any cloud edition v1.15.

```abap
DATA:
  lv_instruction TYPE string,
  lv_prompt      TYPE string.

lv_instruction = 'SYSTEM_INSTRUCTIONS'.
lv_prompt      = 'PROMPT'.

TRY.
    DATA(lo_model) = NEW /goog/cl_generative_model( iv_model_key = 'MODEL_KEY' ).

    DATA(lv_response) = lo_model->set_system_instructions( lv_instruction
                              )->set_file_data( iv_mime_type = 'MIME_TYPE'
                                                iv_file_uri  = 'FILE_URI'
                              )->set_inline_data( iv_mime_type = 'MIME_TYPE'
                                                  iv_data      = 'INLINE_DATA'
                              )->add_safety_settings( iv_harm_category        = 'HARM_CATEGORY'
                                                      iv_harm_block_threshold = 'HARM_BLOCK_THRESHOLD'
                                                      iv_harm_block_method    = 'HARM_BLOCK_METHOD'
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
| `GET_MODEL_THOUGHTS` | The model's internal thoughts or reasoning (on-premises or any cloud edition v1.15 twin only) |
| `GET_SAFETY_RATING` | List of ratings for the safety of the model's response |
| `GET_PROMPT_TOKEN_COUNT` | Number of tokens in the input prompt |
| `GET_CANDIDATES_TOKEN_COUNT` | Number of tokens in the response from the model |
| `GET_BLOCK_REASON` | Reason for which the model blocked response generation |
| `GET_BLOCK_REASON_MESSAGE` | Readable reason message for blocking response generation |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models (on-premises or any cloud edition v1.15; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/invoke-gemini-models (SAP BTP edition v1.1; retrieved 2026-11-30)
- Placeholders (`PROMPT`, `MODEL_KEY`, `SYSTEM_INSTRUCTIONS`, `MIME_TYPE`, `FILE_URI`, `INLINE_DATA`, `HARM_*`) are explained on the other Gemini pages of this category.
- SAP BTP edition samples: the BTP twin has four samples, but as rendered the BTP blocks are syntactically incomplete (for example `)out->write( lv_response ).` in place of `)->get_text( ).`). They are left out. The BTP twin writes output with `out->write( ... )` where the on-premises samples use `cl_demo_output=>display( ... )`.
- Omitted blocks: the on-premises "Text-based generation" sample (the same code without `set_file_data`, `set_inline_data` and `add_safety_settings`), the "Multimodal generation" sample (the same code without `add_safety_settings`) and the "Find number of tokens and billable characters" sample (`count_tokens( lv_prompt )->get_total_tokens( )` and `->get_total_billable_characters( )`).
- Boundary: Agent Platform itself (safety ratings, block reasons, billable characters) is covered by the gcp-agent-platform skill.

## Related

- [gemini-send-requests.md](./gemini-send-requests.md)
- [gemini-multimodal-and-history.md](./gemini-multimodal-and-history.md)
- [claude-receive-response-and-samples.md](./claude-receive-response-and-samples.md)
