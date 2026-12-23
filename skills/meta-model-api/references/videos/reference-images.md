---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/03_single_image_product_ad/README.md
---

# Video from reference images

`reference_images` gives a video job up to 20 images: sheets that keep a subject consistent, or keyframes for given moments.

## Signature / Usage

Product references plus an opening and a closing keyframe, by file id:

```python
    end_card = upload(end_card_png)
    opening = upload(opening_png)
    video(
        {
            "model": VIDEO_MODEL,
            "prompt": AD,
            "reference_images": [
                {"file_id": product},
                {"file_id": sheet},
                {"file_id": opening},
                {"file_id": end_card},
            ],
            "duration": 20,
            "ratio": "16:9",
        },
        OUT / "brightwater_ad.mp4",
    )
```

How the prompt assigns a role to each reference (from the `AD` prompt):

```python
    "References: @Image1 is the product photo of the can; @Image2 shows the same "
    "can from three angles; @Image3 is the first frame; @Image4 is the final end "
    "card frame."
```

Keyframes along a timeline, by URL (prompt shortened with … in the source):

```json
{
  "model": "muse-video-2.0",
  "prompt": "A 20-second split-screen explainer animation with no speech and no music, one continuous shot with no cuts and a locked-off static camera. It animates between the four stage drawings in order: it starts exactly on the stage drawing in @Image1, passes through the stage drawing in @Image2 at about 8 seconds and the stage drawing in @Image3 at about 15 seconds, and ends on the stage drawing in @Image4. … Left, moka pot: the left burner under the moka pot keeps burning with blue flames from the first frame to the last. … Throughout the clip the water in the bottom chamber only goes down and the coffee in the top chamber only goes up. … Right, siphon: … At 12 seconds the right burner under the siphon switches off and its blue flame goes out; it is the only burner that goes out. … Labels: six labels in dark-gray sans-serif type with thin leader lines, already printed on the background before the shot begins and unchanged throughout. … No speech, no music. … References: @Image1 is stage 1 and the first frame; @Image2 is stage 2, at about 8 seconds; @Image3 is stage 3, at about 15 seconds; @Image4 is stage 4 and the last frame.",
  "reference_images": [
    {"image_url": "https://example.com/stage1_start.png"},
    {"image_url": "https://example.com/stage2_rising.png"},
    {"image_url": "https://example.com/stage3_burner_off.png"},
    {"image_url": "https://example.com/stage4_end.png"}
  ],
  "duration": 20,
  "ratio": "16:9"
}
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `reference_images` | Up to 20 objects: `{"image_url": "…"}` (URL or data URL) or `{"file_id": "…"}` |
| `prompt` | Refers to them as `@Image1`, `@Image2`, counting from 1 in the order sent |
| `duration` | `20` in both recipes |
| `ratio` | `"16:9"` |

## Notes

- Tags are case-sensitive, and a tag beyond the number of inputs returns a 400 error.
- There is no separate first-frame or last-frame field in the source. The prompt says which image is the first frame, the last frame, or the frame at a given second.
- Make every reference agree. The explainer edits each stage from the one before, so the layout and labels stay the same.
- Put words that must appear in quotes, and say which surface they are on.
- Read the lettering in a keyframe before you send it to the video job.
- The `example.com` URLs are placeholders. The API receives the prompt as written, so replace the shortened prompt too.
- `upload()`, `video()`, and the ids `product` and `sheet` come from the recipe; see [Upload a file](../files/upload.md) and [Create, poll, and download](./create-poll-download.md).
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/03_single_image_product_ad/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/03_single_image_product_ad/run.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/02_stage_by_stage_explainer/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Create, poll, and download a video](./create-poll-download.md)
- [Images edits endpoint](../images/edits.md)
- [Storyboard to video with consistent characters](../../samples/storyboard-to-video.md)
