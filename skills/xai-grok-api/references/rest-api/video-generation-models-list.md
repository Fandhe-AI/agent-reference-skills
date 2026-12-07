---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# GET /v1/video-generation-models

List all video generation models available to the authenticating API key with full information.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/video-generation-models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "models": [
    {
      "id": "grok-imagine-video",
      "fingerprint": "fp_898ae9f31c",
      "created": 1743724800,
      "object": "model",
      "owned_by": "xai",
      "version": "1.0.0",
      "input_modalities": [
        "text",
        "image"
      ],
      "output_modalities": [
        "video"
      ],
      "aliases": []
    }
  ]
}
```

## Options / Props

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `models` | array\<object> | required | Array of available video generation models. |
| `models[].aliases` | array\<string> | required | Alias ID(s) of the model that user can use in a request's model field. |
| `models[].created` | integer | required | Model creation time in Unix timestamp. |
| `models[].fingerprint` | string | required | Fingerprint of the xAI system configuration hosting the model. |
| `models[].id` | string | required | Model ID. |
| `models[].input_modalities` | array\<string> | required | The input modalities supported by the model (e.g. "text", "image"; "audio" for models accepting reference audio). |
| `models[].object` | string | required | The object type, which is always `"model"`. |
| `models[].output_modalities` | array\<string> | required | The output modalities supported by the model (e.g. "video"). |
| `models[].owned_by` | string | required | Owner of the model. |
| `models[].version` | string | required | Version of the model. |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)

## Related

- [video-generation-models-get.md](./video-generation-models-get.md)
- [videos-generations-create.md](./videos-generations-create.md)
