---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/README.md
---

# Continue a previous video

`previous_video` takes an uploaded clip and generates what comes next. The result holds only the new footage.

## Signature / Usage

Request body (prompt shortened with … in the source):

```json
{
  "model": "muse-video-2.0",
  "prompt": "Hard cut to inside the warm, cozy tea shop, after Pip has carried Wren in through the door in the previous video. Wren from @Image2, … sits on the wooden counter next to a tiny teacup. Pip from @Image1, … lifts a small teapot and pours steaming tea into the cup, the first cup of the day. Wren looks up at Pip.\n\nStop-motion animation of handmade felt puppets on a miniature set, … No speech. No music. Only soft natural sounds: a kettle and tea pouring.\n\n… References:\n@Image1: character sheet of Pip, the felt hedgehog puppet.\n@Image2: character sheet of Wren, the felt sparrow puppet.",
  "previous_video": {"file_id": "file-ghi789"},
  "reference_images": [
    {"file_id": "file-abc123"},
    {"file_id": "file-def456"}
  ],
  "duration": 8,
  "ratio": "16:9"
}
```

Replace the end of a take: cut the tail of the part you keep, upload it, and generate the rest.

```python
def repair(seconds, gain_db):
    """Keep the take up to `seconds`, regenerate the rest as a continuation, join them."""
    ids = sheets_and_take_from_out()
    end = round(seconds * FPS)  # frames kept from the take: 528 for 22 s
    frames = min(end, TAIL_SECONDS * FPS) // 8 * 8  # whole 8-frame groups
    start = end - frames  # 48 for 22 s: the tail is seconds 2 to 22
    duration = math.ceil(TAKE_SECONDS - end / FPS)  # 8 s for 22 s

    # 6. The tail to continue from: the end of the kept opening, at most 20 seconds.
    cut_tail(start, end)
    tail_id = upload(TAIL)

    # 7. The new ending, a continuation of the tail, with the same two sheets.
    video(
        {
            "model": VIDEO_MODEL,
            "prompt": ENDING,
            "previous_video": {"file_id": tail_id},
            "reference_images": sheet_refs(ids),
            "duration": duration,
            "ratio": "16:9",
        },
        ENDING_MP4,
    )

    # 8. The kept opening and the new ending, joined into one film.
    join(end, duration, gain_db)
```

Cut the tail (`cut_tail` for a cut at 22 s):

```bash
# 5. The tail: frames 48 to 527 (seconds 2 to 22) of the take
ffmpeg -i out/pips_tea.mp4 -filter_complex "[0:v]trim=start_frame=48:end_frame=528,setpts=PTS-STARTPTS[v];[0:a]atrim=start=2:end=22,asetpts=PTS-STARTPTS[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 12 -pix_fmt yuv420p -r 24 \
  -colorspace smpte170m -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -ac 2 -ar 48000 -movflags +faststart out/pips_tea_tail.mp4
```

Join the kept opening and the new ending:

```bash
# 7. The join: 22 s of the take, then the 8 s ending with its sound lowered by 3.4 dB
ffmpeg -i out/pips_tea.mp4 -i out/pips_tea_ending.mp4 -filter_complex "[0:v]trim=start_frame=0:end_frame=528,setpts=PTS-STARTPTS[v0];[1:v]setpts=PTS-STARTPTS[v1];[0:a]atrim=start=0:end=22,asetpts=PTS-STARTPTS,afade=t=out:st=21.99:d=0.01[a0];[1:a]atrim=start=0:end=8,asetpts=PTS-STARTPTS,volume=-3.4dB,afade=t=in:st=0:d=0.01[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -r 24 \
  -colorspace smpte170m -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -ac 2 -ar 48000 -movflags +faststart out/pips_tea_repaired.mp4
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `previous_video` | `{"file_id": "…"}` of an uploaded clip |
| `reference_images` | The same sheets as the first take, in the same order |
| `duration` | Length of the new footage: `8` and `5` in the recipes, whole seconds from 4 to 30 |
| `ratio` | `"16:9"` |

## Notes

- Join the new footage to the kept part yourself; the API does not return the combined film.
- The recipe sends at most the last 20 seconds before the cut (`TAIL_SECONDS = 20`), in whole 8-frame groups at 24 fps.
- `file-abc123`, `file-def456`, and `file-ghi789` are placeholder ids.
- The recipe accepts a cut between 1 and 26 seconds for a 30-second take, because a continuation is at least 4 seconds long.
- `duration` is rounded up, so for a cut that is not on a whole second the joined film can be longer than the original take.
- Watch the take first, and cut at a quiet moment in the sound.
- `run.py` calls ffmpeg with `-y`, which overwrites earlier output files. The commands above omit `-y`, so ffmpeg asks first.
- The `-3.4dB` value is the loudness correction of the source's own run; set it for your clips.
- `upload()` is in [Upload a file](../files/upload.md) and `video()` in [Create, poll, and download](./create-poll-download.md). `sheets_and_take_from_out`, `sheet_refs`, `join`, `ENDING`, and the constants are defined elsewhere in `run.py`.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/run.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Create, poll, and download a video](./create-poll-download.md)
- [Video from reference images](./reference-images.md)
- [Storyboard to video with consistent characters](../../samples/storyboard-to-video.md)
