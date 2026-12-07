---
source: https://docs.grok.com/developers/migration/imagine-image-quality-nov-2
---

# grok-imagine-image-quality retirement on November 2, 2026

`grok-imagine-image-2.0` covers everything `grok-imagine-image-quality` was used for, at a lower price; the old slug is redirected.

## Signature / Usage

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.x.ai/v1",
    api_key="YOUR_API_KEY",
)

response = client.images.generate(
    model="grok-imagine-image-2.0",
    prompt="A watercolor painting of a lighthouse at dawn",
    extra_body={"quality": "low"},
)

print(response.data[0].url)
```

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A watercolor painting of a lighthouse at dawn",
    "quality": "low"
  }'
```

```python
import xai_sdk

client = xai_sdk.Client()

response = client.image.sample(
    prompt="A watercolor painting of a lighthouse at dawn",
    model="grok-imagine-image-2.0",
    quality="low",
)

print(response.url)
```

## Options / Props

| Model being retired | Redirect target after November 2 |
| --- | --- |
| `grok-imagine-image-quality` | `grok-imagine-image-2.0` with `quality: "low"` |

## Notes

- **Effective November 2, 2026**, the `grok-imagine-image-quality` slug is retired from the xAI API. Its 60-day notice period began on September 2, 2026. The slug continues to resolve, so you do not need to change your code to avoid breakage. `grok-imagine-image` (1.0) is not affected.
- Starting November 2, 2026: requests on `/v1/images/generations` and `/v1/images/edits` are served by `grok-imagine-image-2.0` with `quality: "low"`. Request and response shapes are unchanged; `grok-imagine-image-2.0` additionally accepts `quality`, up to five source images for editing, and the `21:9` and `5:2` aspect ratios.
- To confirm the switch, check `usage.cost_in_usd_ticks` on responses. It reflects the `grok-imagine-image-2.0` low price: $0.04 per 1K image and $0.06 per 2K image, plus $0.01 per input image on edits. gRPC responses (xAI SDK) also report `model` as `grok-imagine-image-2.0-low`.
- Requests to `grok-imagine-image-pro`, which already redirect to `grok-imagine-image-quality`, follow it to `grok-imagine-image-2.0` at `low`.
- Pricing impact: `grok-imagine-image-2.0` at `low` quality is $0.01 per image cheaper than `grok-imagine-image-quality` at every resolution.
- Recommended replacement: switch to `grok-imagine-image-2.0` explicitly before November 2 (a one-line change to the `model` field). `low` is what the redirect uses and is the closest match in cost; `medium` spends more compute on each image for finer detail; `auto` (the default when `quality` is omitted) currently serves `low` for generation and `medium` for editing, and you are billed at the quality served. The same `model` change applies to image editing requests on `/v1/images/edits`.
- Need help? Reach out to support@x.ai.
- Source: https://docs.grok.com/developers/migration/imagine-image-quality-nov-2 (retrieved 2026-12-07)

## Related

- [Migration: May 15 retirement](./migration-may-15-retirement.md)
- [Release notes](./release-notes.md)
- [Cost tracking](./cost-tracking.md)
