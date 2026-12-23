# Vision Fine-Tuning

Supervised fine-tuning (SFT) using image inputs to improve a model's understanding of images, e.g. image classification or correcting instruction-following failures on complex prompts.

> **Shut down (December 15, 2026):** the self-serve fine-tuning API and the Fine-tuning dashboard tab are no longer available; jobs can't be created or looked up (`/v1/fine_tuning/jobs` returns HTTP 410). Existing fine-tuned models keep serving inference until their base model shuts down. The procedure below is kept as historical reference. Source: https://developers.openai.com/api/docs/deprecations (retrieved 2026-12-23).

## Signature / Usage

Training examples were JSONL lines with the same message/content shape used for Responses/Chat Completions image inputs (`image_url` as HTTP URL or base64 data URL):

```json
{
  "messages": [
    {"role": "system", "content": "You are an assistant that identifies and describes artworks."},
    {"role": "user", "content": "Describe this artwork."},
    {"role": "user", "content": [
      {"type": "image_url", "image_url": {"url": "https://api.nga.gov/iiif/a2e6da57-3cd1-4235-b20e-95dcaefed6c8/full/!800,800/0/default.jpg"}}
    ]},
    {"role": "assistant", "content": "This appears to be a traditional painted artwork..."}
  ]
}
```

Upload followed the same process as standard supervised fine-tuning. `model` was `gpt-4o-2024-08-06`.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `image_url.detail` | `low` \| `high` \| `auto` | Setting `low` resizes to 512x512 and fixes cost at 85 tokens per image, which reduced training cost. |

## Image data requirements

- Max 50,000 image-containing examples per training file (not counting text-only examples).
- Max 10 images per example; each image ≤ 10 MB.
- Formats: JPEG, PNG, WEBP; RGB or RGBA mode.
- Images could not be output from `assistant`-role messages.

## Content moderation policy

Images were scanned before training; the following were excluded automatically: people, faces, children, CAPTCHAs. Also skipped were inaccessible URLs, oversized images, invalid formats.

## Safety checks

After training, the model was evaluated across 13 safety categories (harassment, hate, sexual/minors, violence, self-harm, etc.). Each category had a pass threshold; failing categories blocked deployment. Per-category results were reported as `moderation_checks` events on the fine-tuning API, which is shut down.

## Notes

- This page is specific to image-input SFT; general supervised fine-tuning mechanics (job creation, hyperparameters) are covered by the `openai-evals-tuning` skill, not here.
- Timeline (official deprecations page, retrieved 2026-12-23): creation was restricted on May 7 and July 2, 2026, and the self-serve API and dashboard shut down on December 15, 2026. Inference on fine-tuned models is disabled only when the underlying base model is deprecated.

## Related

- [image-input.md](./image-input.md)
