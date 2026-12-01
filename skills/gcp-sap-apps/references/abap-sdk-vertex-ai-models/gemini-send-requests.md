---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models
---

# Invoke Gemini models: instantiate, prompt, system instructions, safety, generation config, thinking

The Agent Platform SDK for ABAP provides the class `/GOOG/CL_GENERATIVE_MODEL` to invoke Gemini models with text and multimodal prompts (text, image, video, audio, documents) from an SAP system. This page covers the on-premises or any cloud edition v1.15 and the SAP BTP edition v1.1 (the twin pages are the same unless the Notes table says otherwise). Use cases named by the source: summarizing free-form text, describing or interpreting media assets, translating between languages. No ML expertise, dataset or model training is needed.

Prerequisites (each links to the Agent Platform SDK for ABAP install guide, category `abap-sdk-vertex-ai-setup`, https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk/latest/install-configure-vertex-ai-sdk-abap):

- Agent Platform API enabled in your Google Cloud project.
- Agent Platform SDK for ABAP installed in your SAP environment.
- Authentication set up to access the Agent Platform API.
- Model generation parameters configured (they define the model key).

## Signature / Usage

### Instantiate the Gemini multimodal invoker class

Pass the model key configured in the model generation parameters.

```abap
DATA(lo_model) = NEW /goog/cl_generative_model( iv_model_key = 'MODEL_KEY' ).
```

### Generate content with a prompt

```abap
lo_model->generate_content( 'PROMPT' ).
```

### Provide system instructions to the model

```abap
lo_model->set_system_instructions( 'SYSTEM_INSTRUCTIONS' ).
```

### Add safety settings

Use `ADD_SAFETY_SETTINGS` to impose safety guidelines on the model to block unsafe content. With each method call, the specified safety settings are added to the model's input.

```abap
lo_model->add_safety_settings( iv_harm_category        = 'HARM_CATEGORY'
                        iv_harm_block_threshold = 'HARM_BLOCK_THRESHOLD'
                        iv_harm_block_method    = 'HARM_BLOCK_METHOD' ).
```

### Set generation configuration for the model

The generation configuration for the models is maintained in the table `/GOOG/AI_CONFIG`. `SET_GENERATION_CONFIG` overrides it for a particular call: if you set the import parameter for a generation property, the passed value takes effect.

#### SAP BTP edition

```abap
lo_model->set_generation_config( iv_response_mime_type = 'RESPONSE_MIME_TYPE'
                                iv_temperature        = 'TEMPERATURE'
                                iv_top_p              = 'TOP_P'
                                iv_top_k              = 'TOP_K'
                                iv_candidate_count    = 'CANDIDATE_COUNT'
                                iv_max_output_tokens  = 'MAX_OUTPUT_TOKENS'
                                iv_presence_penalty   = 'PRESENCE_PENALTY'
                                iv_frequency_penalty  = 'FREQUENCY_PENALTY' ).
```

#### On-premises or any cloud edition

Adapted (not in the official docs): a space is added before the closing parenthesis after `'THINKING_LEVEL'`, which ABAP requires.

```abap
lo_model->set_generation_config( iv_response_mime_type = 'RESPONSE_MIME_TYPE'
                                iv_temperature        = 'TEMPERATURE'
                                iv_top_p              = 'TOP_P'
                                iv_top_k              = 'TOP_K'
                                iv_candidate_count    = 'CANDIDATE_COUNT'
                                iv_max_output_tokens  = 'MAX_OUTPUT_TOKENS'
                                iv_presence_penalty   = 'PRESENCE_PENALTY'
                                iv_frequency_penalty  = 'FREQUENCY_PENALTY'
                                iv_include_thoughts   = abap_true
                                iv_thinking_budget    = 'THINKING_BUDGET'
                                iv_thinking_level     = 'THINKING_LEVEL' ).
```

### Control randomness of model's output (on-premises or any cloud edition v1.15)

Set the `seed` parameter to encourage the same response for identical requests. This is a best-effort result and is not guaranteed; changing other parameters, such as temperature, still causes the output to vary.

Adapted (not in the official docs): ABAP needs a space between a method call's parentheses and its arguments; the source writes `iv_seed = SEED_VALUE)`, which does not compile, so the space is added.

```abap
lo_model->set_generation_config( iv_seed = SEED_VALUE ).
```

### Set thinking configuration for the model (on-premises or any cloud edition v1.15)

The thinking configuration only works with supported Gemini models (see the Agent Platform thinking documentation: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/thinking#supported-models).

Include model thoughts in the response:

```abap
lo_model->set_generation_config( iv_include_thoughts = abap_true ).
```

Control the thinking budget, the maximum number of tokens the model can use for its internal reasoning before the final response. This setting overrides the default limit of 8,192 tokens:

```abap
lo_model->set_generation_config( iv_thinking_budget = 'THINKING_BUDGET' ).
```

Control the thinking level:

```abap
lo_model->set_generation_config( iv_thinking_level = 'THINKING_LEVEL' ).
```

## Options / Props

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `MODEL_KEY` | Model key name configured in the model generation parameters |
| `PROMPT` | Your text prompt |
| `SYSTEM_INSTRUCTIONS` | Your system instructions to the model |
| `HARM_CATEGORY` | The harm category to apply (`HarmCategory`) |
| `HARM_BLOCK_THRESHOLD` | The probability-based threshold level to apply (`HarmBlockThreshold`) |
| `HARM_BLOCK_METHOD` | The harm block method to apply (`SafetySetting#HarmBlockMethod`) |
| `SEED_VALUE` | Integer value for the seed |
| `THINKING_BUDGET` | Integer value for the thinking budget |
| `THINKING_LEVEL` | A valid thinking level value, such as `high`, `medium`, `low`, or `minimal` |

### `SET_GENERATION_CONFIG` parameters

| Placeholder | Description |
| --- | --- |
| `RESPONSE_MIME_TYPE` | Response MIME type for the model |
| `TEMPERATURE` | Randomness temperature |
| `TOP_P` | Top-P sampling |
| `TOP_K` | Top-K sampling |
| `CANDIDATE_COUNT` | Number of candidates to generate |
| `MAX_OUTPUT_TOKENS` | Maximum number of output tokens per message |
| `PRESENCE_PENALTY` | Positive penalties |
| `FREQUENCY_PENALTY` | Frequency penalties |
| `INCLUDE_THOUGHTS` | Set to `abap_true` to include the model's internal reasoning process in the response (on-premises or any cloud edition) |
| `THINKING_BUDGET` | Maximum tokens for internal reasoning (on-premises or any cloud edition) |
| `THINKING_LEVEL` | Intensity of the model's thinking process (on-premises or any cloud edition) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models (on-premises or any cloud edition v1.15; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/invoke-gemini-models (SAP BTP edition v1.1; retrieved 2026-11-30)
- Edition differences on this page:

| Item | SAP BTP edition v1.1 | On-premises or any cloud edition v1.15 |
| --- | --- | --- |
| `SET_GENERATION_CONFIG` parameters | `iv_response_mime_type` to `iv_frequency_penalty` only | Adds `iv_include_thoughts`, `iv_thinking_budget`, `iv_thinking_level` and `iv_seed` |
| Seed, thinking configuration | Not on the BTP twin | Documented |

- Product naming: the twin says "Agent Platform SDK for ABAP"; the prerequisite links point to the install guide whose URL still contains `vertex-ai-sdk`. Agent Platform itself (models, thinking, safety enums) is covered by the gcp-agent-platform skill; model availability is not listed on these pages.
- The twin gives no model IDs or regions on this page; the only model key written is `gemini-flash` in the content-history sample (see the multimodal page).
- Install, authentication and model generation parameters (category `abap-sdk-vertex-ai-setup`): on-premises or any cloud edition https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk/latest/install-configure-vertex-ai-sdk-abap; SAP BTP edition https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap
- The ABAP class reference index is not linked from this twin and is not collected.
- Corrected from the official docs: the source writes `set_generation_config( iv_seed = SEED_VALUE)` without the space ABAP requires before the closing parenthesis; the space is added.
- Corrected from the official docs: the on-premises `set_generation_config` sample ends with `iv_thinking_level = 'THINKING_LEVEL').` without the space before the closing parenthesis; the space is added.

## Related

- [gemini-multimodal-and-history.md](./gemini-multimodal-and-history.md)
- [gemini-responses-and-samples.md](./gemini-responses-and-samples.md)
- [claude-send-requests.md](./claude-send-requests.md)
- [gemma-setup-and-instantiate.md](./gemma-setup-and-instantiate.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
