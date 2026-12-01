---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-claude-models
---

# Invoke Claude models: send requests

The Agent Platform SDK for ABAP (on-premises or any cloud edition v1.15) provides the class `/GOOG/CL_MODEL_CLAUDE` to invoke Anthropic Claude models with text, image and document input from an SAP system. Use cases named by the source: summarizing free-form text, describing or interpreting media assets, translating between languages. Prerequisites (install guide in category `abap-sdk-vertex-ai-setup`, https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk/latest/install-configure-vertex-ai-sdk-abap): Agent Platform API enabled; a supported Claude model enabled from the Model Garden in your Google Cloud project; the SDK installed; authentication set up; model generation parameters for Claude configured.

## Signature / Usage

### Instantiate the Claude multimodal invoker class

```abap
DATA(lo_model) = NEW /goog/cl_model_claude( iv_model_key = 'MODEL_KEY' ).
```

### Generate content and provide system instructions

```abap
lo_model->generate_content( 'PROMPT' ).
```

```abap
lo_model->set_system_instructions( 'SYSTEM_INSTRUCTIONS' ).
```

### Set generation configuration for the model

The generation configuration is maintained in the table `/GOOG/AI_CONFIG`. `SET_GENERATION_CONFIG` overrides it for a particular call; if the import parameter for a generation property is set, the passed value takes effect.

```abap
lo_model->set_generation_config(
                                iv_temperature        = 'TEMPERATURE'
                                iv_top_p              = 'TOP_P'
                                iv_top_k              = 'TOP_K'
                                iv_max_output_tokens  = 'MAX_OUTPUT_TOKENS' ).
```

### Pass multimodal input to the model

Input can be text, image or documents. Images and PDFs are passed as raw data; for PDFs you can also provide a URI if the PDF is publicly accessible.

```abap
lo_model->set_inline_data( iv_mime_type = 'MIME_TYPE'
                          iv_data      = 'RAW_DATA'
                          iv_type      = 'base64' ).
```

To clear the raw data of files from the model's input with the same instance of `/GOOG/CL_MODEL_CLAUDE`:

```abap
lo_model->clear_inline_data( ).
```

### Count number of tokens in a text prompt

```abap
DATA(lv_total_tokens) = lo_model->count_tokens( iv_prompt_text         = 'PROMPT'
                                                iv_system_instructions = 'SYSTEM_INSTRUCTIONS'
                              )->get_total_tokens( ).
```

### Add stop sequences

A `stop_sequence` is a set of strings that makes Claude halt generation on encountering any of them in its response. Without a stop sequence the example prompt returns a complete JSON object; with `}` as the stop sequence the output ends before the `}` (you must add the closing `}` yourself to parse it as JSON).

```abap
DATA: lt_stop_sequences TYPE TABLE OF STRING.

lv_prompt = 'Generate a JSON object representing a person with a name, email, and phone number'.

APPEND '}' to lt_stop_sequences.

lv_response = lo_model->set_stop_sequence( lt_stop_sequences
                )->generate_content( lv_prompt
                )->get_text( ).
```

To get the `stop_reason` property that indicates why the model stopped generating text:

```abap
lv_stop_reason = lo_model->set_stop_sequence( lt_stop_sequences
                )->generate_content( lv_prompt
                )->get_stop_reason( ).
```

### Add examples (few-shot prompting)

Use `ADD_EXAMPLES` to give Claude a small set of examples through the conversation history, so its output is standardized (for example to a single word like POSITIVE, NEUTRAL, NEGATIVE, or a numeric value like 1, 0, -1). Expected output of the example below: `POSITIVE`.

```abap
lv_prompt = 'The Burger was delicious and my taste buds were on fire, too yummy!'.
lv_response = lo_model->add_examples( iv_input = |Unpopular opinion: Pickles are disgusting. Don't hate me|
        iv_output = |NEGATIVE|
        )->add_examples( iv_input = |I think my love for burgers might be getting out of hand. I just bought a burger sticker for my crocs|
        iv_output =  |POSITIVE|
        )->add_examples( iv_input = |Seriously why would anyone ever eat a brugers?  Those things are unhealthy!|
        iv_output =  |NEGATIVE|
        )->generate_content( lv_prompt
        )->get_text( ).
```

### Set assistant text

To "put words in Claude's mouth", supply an `assistant` message; Claude continues the conversation from the last `assistant` token. You still need to start with a `user` message. The source says this snippet shows the output `C) Mars`.

Adapted (not in the official docs): `set_assistant_text` is passed `lv_assistant_text` (the variable the snippet assigns); the official sample passes `lv_instruction`, which the snippet never sets.

```abap
  lv_prompt = 'The fourth nearest planet to sun is: A) Mercury B) Venus C) Mars D ) Andromeda'.
 lv_assistant_text = 'The answer is:'.
    lv_response = lo_model->set_assistant_text( lv_assistant_text
                                       )->generate_content( lv_prompt
                                       )->get_text( ).
```

### Set Anthropic version

`anthropic_version` defaults to `vertex-2023-10-16`. Change it only to access another supported Anthropic version.

```abap
lo_model->set_anthropic_version( 'ANTHROPIC_VERSION' ).
```

## Options / Props

| Placeholder | Meaning |
| --- | --- |
| `MODEL_KEY` | Model key name configured in the model generation parameters for Claude |
| `PROMPT` | Your text prompt |
| `SYSTEM_INSTRUCTIONS` | Your system instructions to the model |
| `TEMPERATURE` | Randomness temperature |
| `TOP_P` | Top-P sampling |
| `TOP_K` | Top-K sampling |
| `MAX_OUTPUT_TOKENS` | Maximum number of output tokens per message |
| `MIME_TYPE` | IANA standard MIME type of the raw data. By default, the MIME type is set to `image/jpeg` |
| `RAW_DATA` | Base64-encoded raw data of the image or PDF to include inline in the prompt |
| `ANTHROPIC_VERSION` | The Anthropic version to use |

### Supported MIME types

| Media type | Supported MIME types |
| --- | --- |
| Images | `image/jpeg`, `image/png`, `image/gif`, `image/webp` |
| Documents | `application/pdf` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-claude-models (on-premises or any cloud edition v1.15; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: only the on-premises or any cloud edition v1.15 twin is collected for this page. The twin links an SAP BTP edition v1.1 page at https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/invoke-claude-models (not collected); do not assume it matches.
- The source mentions Anthropic version documentation at https://docs.anthropic.com/en/api/claude-on-vertex-ai and the Claude model list at https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude. No model IDs or regions are written on this twin.
- Corrected from the official docs: the "Set assistant text" sample assigns `lv_assistant_text` but passes `lv_instruction` to `set_assistant_text`; the snippet above passes `lv_assistant_text`.
- The snippets are fragments: the twin does not declare `lv_prompt`, `lv_response` or `lv_stop_reason` in them.
- Omitted blocks: the sample JSON outputs (with and without the stop sequence), and the first few-shot sample without examples (it calls `generate_text`, which the twin does not otherwise use) with its sentiment output.
- Boundary: Claude on Agent Platform (model availability, enabling a partner model in Model Garden) is covered by the gcp-agent-platform skill; the Claude API itself is the topic of the anthropic-* skills (for example anthropic-api-core). Prompting techniques such as stop sequences and few-shot examples are described here only as the ABAP SDK methods expose them.

## Related

- [claude-receive-response-and-samples.md](./claude-receive-response-and-samples.md)
- [gemini-send-requests.md](./gemini-send-requests.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
