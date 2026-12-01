---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models
---

# Invoke Gemini models: multimodal input, response MIME type and schema, token counting, content history

Gemini models accept text, image, video, documents, or a combination. With `/GOOG/CL_GENERATIVE_MODEL` you pass input either as raw data or as Cloud Storage URIs of file objects. This page also covers response MIME type, response schema, `COUNT_TOKENS` and `ADD_CONTENT_HISTORY`. Applies to the on-premises or any cloud edition v1.15 and the SAP BTP edition v1.1 except where marked.

## Signature / Usage

### Set raw data

`SET_INLINE_DATA` provides the raw data of a file with its MIME type. For video inputs, optional importing parameters `IV_VIDEO_START_OFFSET` and `IV_VIDEO_END_OFFSET` restrict the part of the video to consider.

```abap
lo_model->set_inline_data( iv_mime_type = 'MIME_TYPE'
                          iv_data      = 'RAW_DATA' ).
```

To clear the raw data of files from the model's input with the same instance of `/GOOG/CL_GENERATIVE_MODEL`:

```abap
lo_model->clear_inline_data( ).
```

### Set objects from Cloud Storage

`SET_FILE_DATA` provides the URI of a file object stored in a Cloud Storage bucket with its MIME type. The optional video offsets `IV_VIDEO_START_OFFSET` and `IV_VIDEO_END_OFFSET` apply here too.

```abap
lo_model->set_file_data( iv_mime_type = 'MIME_TYPE'
                        iv_file_uri  = 'FILE_URI' ).
```

To pass all the files present in a Cloud Storage bucket, use `SET_FILES_FROM_GCS`. If you have a separate client key for invoking the Cloud Storage API through the ABAP SDK for Google Cloud, pass the client key name in importing parameter `IV_KEY_NAME`.

Adapted (not in the official docs): ABAP needs a space between a method call's parentheses and its arguments; the source writes `'STORAGE_BUCKET_NAME')`, which does not compile, so the space is added.

```abap
lo_model->set_files_from_gcs( iv_storage_bucket_name = 'STORAGE_BUCKET_NAME' ).
```

To clear the objects set through Cloud Storage URIs:

```abap
lo_model->clear_file_data( ).
```

### Set response MIME type

If not set, the model takes `text/plain` as the response MIME type.

```abap
lo_model->set_response_mime_type( iv_mime_type = 'RESPONSE_MIME_TYPE' ).
```

### Set response schema (on-premises or any cloud edition v1.15)

With controlled generation, the generated output adheres to a specific schema. `RESPONSE_SCHEMA` is a reference to your ABAP structure following the format described in the Agent Platform "Supported schema fields" documentation.

```abap
lo_model->set_generation_config( iv_response_schema = 'RESPONSE_SCHEMA'
   iv_response_mime_type = 'application/json'
)->generate_content( lv_prompt )->get_text( ).
```

### Count number of tokens in a text prompt

```abap
DATA(lv_total_tokens) = lo_model->count_tokens( iv_prompt_text         = 'PROMPT'
                                                iv_system_instructions = 'SYSTEM_INSTRUCTIONS'
                              )->get_total_tokens( ).

DATA(lv_total_billable_characters) = lo_model->count_tokens(
                                                iv_prompt_text         = 'PROMPT'
                                                iv_system_instructions = 'SYSTEM_INSTRUCTIONS'
                                            )->get_total_billable_characters( ).
```

### Add content history (on-premises or any cloud edition v1.15)

`ADD_CONTENT_HISTORY` passes the history of a conversation; Gemini uses it as context for responding to input prompts.

Adapted (not in the official docs): ABAP needs a space between a method call's parentheses and its arguments; the source writes `generate_content('CURRENT_INPUT_PROMPT'`, which does not compile, so the space is added.

```abap
DATA:
  ls_content_history TYPE /goog/cl_generative_model=>ty_content_history,
  lt_content_history TYPE /goog/cl_generative_model=>tt_content_history.

ls_content_history-role = 'user'.
ls_content_history-text = 'HISTORICAL_INPUT_PROMPT'.
APPEND ls_content_history TO lt_content_history.
CLEAR ls_content_history.

ls_content_history-role = 'model'.
ls_content_history-text = 'HISTORICAL_MODEL_RESPONSE'.
APPEND ls_content_history TO lt_content_history.
CLEAR ls_content_history.

TRY.
    DATA(lo_model) = NEW /goog/cl_generative_model( iv_model_key = 'gemini-flash' ).
    DATA(lv_response) = lo_model->add_content_history( lt_content_history
                               )->generate_content( 'CURRENT_INPUT_PROMPT'
                               )->get_text( ).
    IF lv_response IS NOT INITIAL.
      cl_demo_output=>display( lv_response ).

    ENDIF.
  CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

## Options / Props

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `MIME_TYPE` | IANA standard MIME type of the data. By default, the MIME type is set to `application/pdf` |
| `RAW_DATA` | Base64-encoded raw data of the image, PDF, or video to include inline in the prompt |
| `FILE_URI` | URI of the file stored in a Cloud Storage bucket |
| `STORAGE_BUCKET_NAME` | Name of the Cloud Storage bucket that contains the files |
| `RESPONSE_MIME_TYPE` | Response MIME type of generated content (`GenerationConfig`) |
| `RESPONSE_SCHEMA` | Reference to your ABAP structure in the supported schema format |
| `PROMPT` | Your text prompt |
| `SYSTEM_INSTRUCTIONS` | Your system instructions to the model |
| `HISTORICAL_INPUT_PROMPT` | The historical input prompt passed to Gemini |
| `HISTORICAL_MODEL_RESPONSE` | The historical model response for the historical input prompt |
| `CURRENT_INPUT_PROMPT` | The prompt for which you want a response in context with the history |

### `LS_CONTENT_HISTORY` fields for files and function calls

Set these fields in `LS_CONTENT_HISTORY` to pass raw files, Cloud Storage file URIs, function calls and function responses as conversation history.

| Field | Sub-field | Description |
| --- | --- | --- |
| `FILE_INLINE_DATA` | `MIME_TYPE` | IANA standard MIME type of the file data |
| `FILE_INLINE_DATA` | `FILE_DATA` | Base64-encoded raw data of the file |
| `FILE_INLINE_DATA` | `VIDEO_START_OFFSET` | Video start time (only for video files) |
| `FILE_INLINE_DATA` | `VIDEO_END_OFFSET` | Video end time (only for video files) |
| `FILE_URIS` | `MIME_TYPE` | IANA standard MIME type of the file data |
| `FILE_URIS` | `FILE_URI` | URI of the file stored in a Cloud Storage bucket |
| `FILE_URIS` | `VIDEO_START_OFFSET` | Video start time (only for video files) |
| `FILE_URIS` | `VIDEO_END_OFFSET` | Video end time (only for video files) |
| `FUNCTION_CALL` | `NAME` | Name of the function that you need to call |
| `FUNCTION_CALL` | `ARGS` | Function parameters with values as reference |
| `FUNCTION_RESPONSE` | `NAME` | Name of the invoked function that produced the response |
| `FUNCTION_RESPONSE` | `RESPONSE` | Response from the model as reference |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models (on-premises or any cloud edition v1.15; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/invoke-gemini-models (SAP BTP edition v1.1; retrieved 2026-11-30)
- Edition differences: the SAP BTP edition v1.1 twin documents raw data, Cloud Storage objects, response MIME type and `COUNT_TOKENS`; it does not document the response schema or `ADD_CONTENT_HISTORY` (documented on the on-premises or any cloud edition v1.15 twin only).
- Default MIME type: the twin says "By default, the MIME type is set to `application/pdf`" for `SET_FILE_DATA` / `SET_INLINE_DATA`. The Claude page has a different default (`image/jpeg`).
- The source describes the Cloud Storage input only through the SDK; the Cloud Storage service itself is covered by the gcp-storage skill. Agent Platform itself (multimodal limits, supported models, schema fields) is covered by the gcp-agent-platform skill.
- Class reference index is not linked from this twin and is not collected.
- Corrected from the official docs: the source writes `generate_content('CURRENT_INPUT_PROMPT'` and `iv_storage_bucket_name = 'STORAGE_BUCKET_NAME')` without the spaces ABAP requires inside method-call parentheses; the spaces are added.

## Related

- [gemini-send-requests.md](./gemini-send-requests.md)
- [gemini-responses-and-samples.md](./gemini-responses-and-samples.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
