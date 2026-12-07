---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/video-generation-models/{model_id}

Get full information about a video generation model with its model_id.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/video-generation-models/grok-imagine-video-1.5 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "id": "grok-imagine-video",
  "fingerprint": "fp_898ae9f31c",
  "created": 1743724800,
  "object": "model",
  "owned_by": "xai",
  "version": "1.0",
  "input_modalities": [
    "text",
    "image"
  ],
  "output_modalities": [
    "video"
  ],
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
| `input_modalities` | array\<string> | required | The input modalities supported by the model (e.g. "text", "image"; "audio" for models accepting reference audio). |
| `object` | string | required | The object type, which is always `"model"`. |
| `output_modalities` | array\<string> | required | The output modalities supported by the model (e.g. "video"). |
| `owned_by` | string | required | Owner of the model. |
| `version` | string | required | Version of the model. |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)

## Related

- [video-generation-models-list.md](./video-generation-models-list.md)
