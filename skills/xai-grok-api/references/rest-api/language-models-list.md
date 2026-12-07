---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/language-models

List all chat and image understanding models available to the authenticating API key with full information. Additional information compared to /v1/models includes modalities, fingerprint and alias(es).

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/language-models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "models": [
    {
      "id": "latest",
      "fingerprint": "fp_777a9f8466",
      "created": 1776556800,
      "object": "model",
      "owned_by": "xai",
      "version": "1.0",
      "input_modalities": [
        "text",
        "image"
      ],
      "output_modalities": [
        "text"
      ],
      "prompt_text_token_price": 12500,
      "cached_prompt_text_token_price": 2000,
      "prompt_image_token_price": 12500,
      "completion_text_token_price": 25000,
      "search_price": 0,
      "prompt_text_token_price_long_context": 0,
      "cached_prompt_text_token_price_long_context": 0,
      "completion_text_token_price_long_context": 0,
      "long_context_threshold": 0,
      "aliases": [
        "grok-4.3-latest"
      ]
    },
    {
      "id": "grok-420-reasoning",
      "fingerprint": "fp_5319828d69",
      "created": 1768003200,
      "object": "model",
      "owned_by": "xai",
      "version": "1.0",
      "input_modalities": [
        "text"
      ],
      "output_modalities": [
        "text"
      ],
      "prompt_text_token_price": 20000,
      "cached_prompt_text_token_price": 2000,
      "prompt_image_token_price": 0,
      "completion_text_token_price": 80000,
      "search_price": 0,
      "prompt_text_token_price_long_context": 40000,
      "cached_prompt_text_token_price_long_context": 0,
      "completion_text_token_price_long_context": 160000,
      "long_context_threshold": 128000,
      "aliases": [],
      "capabilities": {
        "reasoning_effort": [
          "low",
          "medium",
          "high",
          "xhigh"
        ],
        "default_reasoning_effort": "high"
      }
    }
  ]
}
```

## Options / Props

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `models` | array\<object> | required | Array of available language models. |
| `models[].aliases` | array\<string> | required | Alias ID(s) of the model that user can use in a request's model field. |
| `models[].cached_prompt_text_token_price` | integer | required | Price of a prompt text token (in USD cents per 100 million tokens) that was cached previously. |
| `models[].cached_prompt_text_token_price_long_context` | integer | required | Price of the cached prompt text token for long context requests (USD cents per 100 million tokens). When 0, falls back to cached_prompt_text_token_price. |
| `models[].capabilities` | object | — | — |
| `models[].capabilities.default_reasoning_effort` | string \| null | — | Model-wide default when effort is omitted; aliases may have their own defaults. |
| `models[].capabilities.reasoning_effort` | array\<string> | required | The values the model accepts for `reasoning_effort` or `reasoning.effort`. |
| `models[].completion_text_token_price` | integer | required | Price of the completion text token in USD cents per 100 million token. |
| `models[].completion_text_token_price_long_context` | integer | required | Price of the completion text token for long context requests (USD cents per 100 million tokens). When 0, the standard completion_text_token_price applies. |
| `models[].created` | integer | required | Creation time of the model in Unix timestamp. |
| `models[].fingerprint` | string | required | Fingerprint of the xAI system configuration hosting the model. |
| `models[].id` | string | required | Model ID. Obtainable from <https://console.x.ai/team/default/models> or <https://docs.x.ai/docs/models>. |
| `models[].input_modalities` | array\<string> | required | The input modalities supported by the model, e.g. `"text"`, `"image"`. |
| `models[].long_context_threshold` | integer | required | Token count at or above which the long context prices apply. When 0, the model has no long context pricing tier. |
| `models[].object` | string | required | The object type, which is always `"model"`. |
| `models[].output_modalities` | array\<string> | required | The output modalities supported by the model, e.g. `"text"`, `"image"`. |
| `models[].owned_by` | string | required | Owner of the model. |
| `models[].prompt_image_token_price` | integer | required | Price of the prompt image token in USD cents per 100 million token. |
| `models[].prompt_text_token_price` | integer | required | Price of the prompt text token in USD cents per 100 million token. |
| `models[].prompt_text_token_price_long_context` | integer | required | Price of the prompt text token for long context requests (USD cents per 100 million tokens). When 0, the standard prompt_text_token_price applies at all context lengths. |
| `models[].search_price` | integer | required | Price of the search in USD cents per 100 million searches. |
| `models[].version` | string | required | Version of the model. |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)

## Related

- [language-models-get.md](./language-models-get.md)
- [models-list.md](./models-list.md)
