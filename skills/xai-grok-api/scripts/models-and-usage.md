---
source: https://docs.grok.com/developers/rest-api-reference/inference/models
---

# Models and Cost Inspection

List models available to your key and read the per-request cost from a response.

## Signature / Usage

### List models

```bash
curl -s https://api.x.ai/v1/models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Get a model

```bash
curl -s https://api.x.ai/v1/models/grok-4.7 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### List language models

```bash
curl -s https://api.x.ai/v1/language-models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Get a language model

```bash
curl -s https://api.x.ai/v1/language-models/grok-4.7 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### List image generation models

```bash
curl -s https://api.x.ai/v1/image-generation-models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Get an image generation model

```bash
curl -s https://api.x.ai/v1/image-generation-models/grok-imagine-image-2.0 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### List video generation models

```bash
curl -s https://api.x.ai/v1/video-generation-models \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Get a video generation model

```bash
curl -s https://api.x.ai/v1/video-generation-models/grok-imagine-video-1.5 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Read the cost of a Responses API request

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Say hello"
  }' | jq '.usage.cost_in_usd_ticks'
```

### Read the cost of an image generation request

```bash
# Image generation
curl https://api.x.ai/v1/images/generations \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A cat on a rocket"
  }' | jq '.usage.cost_in_usd_ticks'
# => 400000000 ($0.04)
```

## Notes

- `cost_in_usd_ticks` is expressed in ticks where 1 USD = 10,000,000,000 ticks (10^10).
- The source documents the model-listing endpoints but this collection has no rate-limit inspection command; `rate-limits.md` in the source contains no shell fences.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/models (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/cost-tracking (retrieved 2026-12-07)

## Related

- [management-api](./management-api.md)
- [batch](./batch.md)
