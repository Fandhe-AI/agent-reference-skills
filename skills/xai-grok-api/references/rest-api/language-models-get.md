---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/language-models/{model_id}

Get full information about a chat or image understanding model with its model_id.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/language-models/grok-4.7 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "id": "latest",
  "fingerprint": "fp_156d35dcaa",
  "created": 1743724800,
  "object": "model",
  "owned_by": "xai",
  "version": "1.0.0",
  "input_modalities": [
    "text"
  ],
  "output_modalities": [
    "text"
  ],
  "prompt_text_token_price": 20000,
  "cached_prompt_text_token_price": 0,
  "prompt_image_token_price": 0,
  "completion_text_token_price": 100000,
  "aliases": [
    "grok-4",
    "grok-4-latest"
  ]
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `model_id` | string | required | ID of the model to get. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `aliases` | array\<string> | required | Alias ID(s) of the model that user can use in a request's model field. |
| `cached_prompt_text_token_price` | integer | required | Price of a prompt text token (in USD cents per 100 million tokens) that was cached previously. |
| `cached_prompt_text_token_price_long_context` | integer | required | Price of the cached prompt text token for long context requests (USD cents per 100 million tokens). When 0, falls back to cached_prompt_text_token_price. |
| `capabilities` | object | — | — |
| `capabilities.default_reasoning_effort` | string \| null | — | Model-wide default when effort is omitted; aliases may have their own defaults. |
| `capabilities.reasoning_effort` | array\<string> | required | The values the model accepts for `reasoning_effort` or `reasoning.effort`. |
| `completion_text_token_price` | integer | required | Price of the completion text token in USD cents per 100 million token. |
| `completion_text_token_price_long_context` | integer | required | Price of the completion text token for long context requests (USD cents per 100 million tokens). When 0, the standard completion_text_token_price applies. |
| `created` | integer | required | Creation time of the model in Unix timestamp. |
| `fingerprint` | string | required | Fingerprint of the xAI system configuration hosting the model. |
| `id` | string | required | Model ID. Obtainable from <https://console.x.ai/team/default/models> or <https://docs.x.ai/docs/models>. |
| `input_modalities` | array\<string> | required | The input modalities supported by the model, e.g. `"text"`, `"image"`. |
| `long_context_threshold` | integer | required | Token count at or above which the long context prices apply. When 0, the model has no long context pricing tier. |
| `object` | string | required | The object type, which is always `"model"`. |
| `output_modalities` | array\<string> | required | The output modalities supported by the model, e.g. `"text"`, `"image"`. |
| `owned_by` | string | required | Owner of the model. |
| `prompt_image_token_price` | integer | required | Price of the prompt image token in USD cents per 100 million token. |
| `prompt_text_token_price` | integer | required | Price of the prompt text token in USD cents per 100 million token. |
| `prompt_text_token_price_long_context` | integer | required | Price of the prompt text token for long context requests (USD cents per 100 million tokens). When 0, the standard prompt_text_token_price applies at all context lengths. |
| `search_price` | integer | required | Price of the search in USD cents per 100 million searches. |
| `version` | string | required | Version of the model. |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)

## Related

- [language-models-list.md](./language-models-list.md)
- [models-get.md](./models-get.md)
