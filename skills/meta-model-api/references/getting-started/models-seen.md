---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/README.md
---

# Models seen in the cookbook

Model IDs from seven cookbook READMEs (the root, `05_muse_image/01_image_api_fundamentals/`, `06_muse_voice/01_voice_api_fundamentals/`, `07_sam/01_api_basics/`, `08_muse_ember/`, `09_muse_image_video/`, and `10_muse_realtime_voice/04_livekit_and_pipecat/`); this is neither every ID in the cookbook nor the list of models the API serves.

## Signature / Usage

```python
response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Hello, world!"}],
)
```

```bash
# Images: generate. To edit or combine, send a body with `images` to /v1/images/edits instead.
# The image comes back as base64 in data[0].b64_json.
curl https://api.meta.ai/v1/images/generations \
  -H "Authorization: Bearer $MODEL_API_KEY" \
  -H "Content-Type: application/json" \
  -d @body.json | jq -r '.data[0].b64_json' | base64 --decode > image.webp
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Model ID | Use in the source |
| --- | --- |
| `muse-spark-1.3` | Muse Spark, the default model of the cookbook |
| `muse-ember-1.0` | Muse Ember, for high-volume, repeated work |
| `muse-ember-1.1` | Muse Ember that can also plan and coordinate a job |
| `muse-image-1.0` | Image model used through the Responses API |
| `muse-image-2.0` | Image model used through `/v1/images/*` (`MUSE_IMAGE_MODEL` default) |
| `muse-video-2.0` | Video model (`MUSE_VIDEO_MODEL` default) |
| `muse-voice-transcribe-1.0` | Speech to text, over WebSocket and HTTP |
| `muse-realtime-voice-1.0` | Speech-to-speech sessions over WebSocket |
| `sam-3.1` | Image and video segmentation through the Responses API |

## Notes

- At the pinned commit the cookbook README states a 1,048,576-token context window for `muse-spark-1.3` and that the preview is free. Both can change.
- No GA or preview status is assigned to individual models here.
- The `body.json` in the cURL example is a request body you write yourself; see [Images generations endpoint](../images/generations.md) for its fields.
- To check what a key can use, call [List models](./list-models.md).
- Other recipe READMEs name further model IDs that are not in this table.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/01_image_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/08_muse_ember/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [List models](./list-models.md)
- [Client setup](./client-setup.md)
