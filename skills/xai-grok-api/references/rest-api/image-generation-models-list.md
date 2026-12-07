---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/image-generation-models

List all image generation models available to the authenticating API key with full information. Additional information compared to /v1/models includes modalities, fingerprint and alias(es).

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/image-generation-models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "models": [
    {
      "id": "grok-imagine-image",
      "fingerprint": "fp_ca78641a52",
      "max_prompt_length": 1024,
      "created": 1738961600,
      "object": "model",
      "owned_by": "xai",
      "version": "1.0.0",
      "prompt_text_token_price": 100000,
      "prompt_image_token_price": 100000,
      "generated_image_token_price": 100000,
      "aliases": []
    }
  ]
}
```

## Options / Props

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `models` | array\<object> | required | Array of available image generation models. |
| `models[].aliases` | array\<string> | required | Alias ID(s) of the model that user can use in a request's model field. |
| `models[].created` | integer | required | Model creation time in Unix timestamp. |
| `models[].fingerprint` | string | required | Fingerprint of the xAI system configuration hosting the model. |
| `models[].id` | string | required | Model ID. |
| `models[].image_price` | integer | required | Price of a single image in USD cents. The default tier: medium quality at the default (1k) resolution. See `pricing` for the full quality/resolution matrix. |
| `models[].input_modalities` | array\<string> | required | The input modalities supported by the model. |
| `models[].max_prompt_length` | integer | required | — |
| `models[].object` | string | required | The object type, which is always `"model"`. |
| `models[].output_modalities` | array\<string> | required | The output modalities supported by the model. |
| `models[].owned_by` | string | required | Owner of the model. |
| `models[].pricing` | array\<object> | — | Per-image prices by (quality, resolution) tier. One entry per combination the model serves; omitted when the model prices all qualities identically (see `image_price`). |
| `models[].pricing[].price_per_image` | integer | required | Price per generated image, in 1/100,000,000ths of a USD cent. |
| `models[].pricing[].quality` | string | required | Quality tier this price applies to: `"low"`, `"medium"`, or `"high"`. Medium is the default quality a request serves at when it leaves `quality` unset. |
| `models[].pricing[].resolution` | string | required | Output resolution this price applies to: `"1k"`, `"1.5k"`, or `"2k"`. 1k is the default when a request leaves `resolution` unset. |
| `models[].version` | string | required | Version of the model. |

## Notes

- The official response example contains price fields (`prompt_text_token_price`, `prompt_image_token_price`, `generated_image_token_price`) that are not in the documented schema; the example is reproduced as published.
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)

## Related

- [image-generation-models-get.md](./image-generation-models-get.md)
- [images-generations-create.md](./images-generations-create.md)
