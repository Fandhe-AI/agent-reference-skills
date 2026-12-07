---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/models/{model_id}

Get information about a model with its model_id, including pricing.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/models/grok-4.7 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "id": "latest",
  "created": 1776556800,
  "object": "model",
  "owned_by": "xai",
  "prompt_text_token_price": 12500,
  "cached_prompt_text_token_price": 2000,
  "prompt_image_token_price": 12500,
  "completion_text_token_price": 25000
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
| `cached_prompt_text_token_price` | integer \| null | — | Price of a prompt text token (in USD cents per 100 million tokens) that was cached previously. |
| `cached_prompt_text_token_price_long_context` | integer \| null | — | Price of the cached prompt text token for long context requests (USD cents per 100 million tokens). |
| `capabilities` | object | — | — |
| `capabilities.default_reasoning_effort` | string \| null | — | Model-wide default when effort is omitted; aliases may have their own defaults. |
| `capabilities.reasoning_effort` | array\<string> | required | The values the model accepts for `reasoning_effort` or `reasoning.effort`. |
| `completion_text_token_price` | integer \| null | — | Price of the completion text token in USD cents per 100 million tokens. |
| `completion_text_token_price_long_context` | integer \| null | — | Price of the completion text token for long context requests (USD cents per 100 million tokens). |
| `context_length` | integer \| null | — | The maximum context length supported by the model, in tokens. |
| `created` | integer | required | Model creation time in Unix timestamp. |
| `id` | string | required | Model ID. Obtainable from <https://console.x.ai/team/default/models> or <https://docs.x.ai/docs/models>. |
| `image_price` | integer \| null | — | Price per image in USD cents (image generation models). The default tier: medium quality at the default (1k) resolution. See `pricing` for the full quality/resolution matrix. |
| `long_context_threshold` | integer \| null | — | Token count at or above which the long context prices apply. |
| `object` | string | required | The object type, which is always `"model"`. |
| `owned_by` | string | required | Owner of the model. |
| `pricing` | array\<object> | — | Per-image prices by (quality, resolution) tier (image generation models). Omitted when the model prices all qualities identically (see `image_price`). |
| `pricing[].price_per_image` | integer | required | Price per generated image, in 1/100,000,000ths of a USD cent. |
| `pricing[].quality` | string | required | Quality tier this price applies to: `"low"`, `"medium"`, or `"high"`. Medium is the default quality a request serves at when it leaves `quality` unset. |
| `pricing[].resolution` | string | required | Output resolution this price applies to: `"1k"`, `"1.5k"`, or `"2k"`. 1k is the default when a request leaves `resolution` unset. |
| `prompt_image_token_price` | integer \| null | — | Price of the prompt image token in USD cents per 100 million tokens. |
| `prompt_text_token_price` | integer \| null | — | Price of the prompt text token in USD cents per 100 million tokens. |
| `prompt_text_token_price_long_context` | integer \| null | — | Price of the prompt text token for long context requests (USD cents per 100 million tokens). |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)

## Related

- [models-list.md](./models-list.md)
- [language-models-get.md](./language-models-get.md)
