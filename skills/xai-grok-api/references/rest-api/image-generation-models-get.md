---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/image-generation-models/{model_id}

Get full information about an image generation model with its model_id.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/image-generation-models/grok-imagine-image-2.0 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "id": "grok-imagine-image",
  "fingerprint": "fp_ca78641a52",
  "max_prompt_length": 1024,
  "created": 1737961600,
  "object": "model",
  "owned_by": "xai",
  "version": "1.0.0",
  "prompt_text_token_price": 100000,
  "prompt_image_token_price": 100000,
  "generated_image_token_price": 100000,
  "aliases": []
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
| `created` | integer | required | Model creation time in Unix timestamp. |
| `fingerprint` | string | required | Fingerprint of the xAI system configuration hosting the model. |
| `id` | string | required | Model ID. |
| `image_price` | integer | required | Price of a single image in USD cents. The default tier: medium quality at the default (1k) resolution. See `pricing` for the full quality/resolution matrix. |
| `input_modalities` | array\<string> | required | The input modalities supported by the model. |
| `max_prompt_length` | integer | required | — |
| `object` | string | required | The object type, which is always `"model"`. |
| `output_modalities` | array\<string> | required | The output modalities supported by the model. |
| `owned_by` | string | required | Owner of the model. |
| `pricing` | array\<object> | — | Per-image prices by (quality, resolution) tier. One entry per combination the model serves; omitted when the model prices all qualities identically (see `image_price`). |
| `pricing[].price_per_image` | integer | required | Price per generated image, in 1/100,000,000ths of a USD cent. |
| `pricing[].quality` | string | required | Quality tier this price applies to: `"low"`, `"medium"`, or `"high"`. Medium is the default quality a request serves at when it leaves `quality` unset. |
| `pricing[].resolution` | string | required | Output resolution this price applies to: `"1k"`, `"1.5k"`, or `"2k"`. 1k is the default when a request leaves `resolution` unset. |
| `version` | string | required | Version of the model. |

## Notes

- The official response example contains price fields not in the documented schema; the example is reproduced as published.
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)

## Related

- [image-generation-models-list.md](./image-generation-models-list.md)
