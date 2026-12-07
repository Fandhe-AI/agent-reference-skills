---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/models

List all models available to the authenticating API key, including model names (ID), creation times, and pricing.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "data": [
    {
      "id": "latest",
      "aliases": [],
      "context_length": 131072,
      "created": 1776556800,
      "object": "model",
      "owned_by": "xai",
      "prompt_text_token_price": 12500,
      "cached_prompt_text_token_price": 2000,
      "prompt_image_token_price": 12500,
      "completion_text_token_price": 25000
    },
    {
      "id": "grok-420-reasoning",
      "aliases": [],
      "context_length": 256000,
      "created": 1768003200,
      "object": "model",
      "owned_by": "xai",
      "prompt_text_token_price": 20000,
      "cached_prompt_text_token_price": 2000,
      "prompt_image_token_price": 0,
      "completion_text_token_price": 80000,
      "prompt_text_token_price_long_context": 40000,
      "completion_text_token_price_long_context": 160000,
      "long_context_threshold": 128000,
      "capabilities": {
        "reasoning_effort": [
          "low",
          "medium",
          "high",
          "xhigh"
        ],
        "default_reasoning_effort": "high"
      }
    },
    {
      "id": "grok-imagine-image",
      "aliases": [],
      "context_length": 1024,
      "created": 1769472000,
      "object": "model",
      "owned_by": "xai",
      "image_price": 200000000
    }
  ],
  "object": "list"
}
```

## Options / Props

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `data` | array\<object> | required | A list of models with with minimalized information. |
| `data[].aliases` | array\<string> | required | Alias ID(s) of the model that user can use in a request's model field. |
| `data[].cached_prompt_text_token_price` | integer \| null | — | Price of a prompt text token (in USD cents per 100 million tokens) that was cached previously. |
| `data[].cached_prompt_text_token_price_long_context` | integer \| null | — | Price of the cached prompt text token for long context requests (USD cents per 100 million tokens). |
| `data[].capabilities` | object | — | — |
| `data[].capabilities.default_reasoning_effort` | string \| null | — | Model-wide default when effort is omitted; aliases may have their own defaults. |
| `data[].capabilities.reasoning_effort` | array\<string> | required | The values the model accepts for `reasoning_effort` or `reasoning.effort`. |
| `data[].completion_text_token_price` | integer \| null | — | Price of the completion text token in USD cents per 100 million tokens. |
| `data[].completion_text_token_price_long_context` | integer \| null | — | Price of the completion text token for long context requests (USD cents per 100 million tokens). |
| `data[].context_length` | integer \| null | — | The maximum context length supported by the model, in tokens. |
| `data[].created` | integer | required | Model creation time in Unix timestamp. |
| `data[].id` | string | required | Model ID. Obtainable from <https://console.x.ai/team/default/models> or <https://docs.x.ai/docs/models>. |
| `data[].image_price` | integer \| null | — | Price per image in USD cents (image generation models). The default tier: medium quality at the default (1k) resolution. See `pricing` for the full quality/resolution matrix. |
| `data[].long_context_threshold` | integer \| null | — | Token count at or above which the long context prices apply. |
| `data[].object` | string | required | The object type, which is always `"model"`. |
| `data[].owned_by` | string | required | Owner of the model. |
| `data[].pricing` | array\<object> | — | Per-image prices by (quality, resolution) tier (image generation models). Omitted when the model prices all qualities identically (see `image_price`). |
| `data[].pricing[].price_per_image` | integer | required | Price per generated image, in 1/100,000,000ths of a USD cent. |
| `data[].pricing[].quality` | string | required | Quality tier this price applies to: `"low"`, `"medium"`, or `"high"`. Medium is the default quality a request serves at when it leaves `quality` unset. |
| `data[].pricing[].resolution` | string | required | Output resolution this price applies to: `"1k"`, `"1.5k"`, or `"2k"`. 1k is the default when a request leaves `resolution` unset. |
| `data[].prompt_image_token_price` | integer \| null | — | Price of the prompt image token in USD cents per 100 million tokens. |
| `data[].prompt_text_token_price` | integer \| null | — | Price of the prompt text token in USD cents per 100 million tokens. |
| `data[].prompt_text_token_price_long_context` | integer \| null | — | Price of the prompt text token for long context requests (USD cents per 100 million tokens). |
| `object` | string | required | The object type of `data` field, which is always `"list"`. |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service. Model IDs and prices in the examples are reproduced as published and are not normalized.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)
- See also: video-generation-models-list.md (https://docs.grok.com/developers/rest-api-reference/inference/models)

## Related

- [models-get.md](./models-get.md)
- [language-models-list.md](./language-models-list.md)
- [image-generation-models-list.md](./image-generation-models-list.md)
