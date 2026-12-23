---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md
---

# Create, poll, and download a video

`POST /v1/videos` creates a job. Poll `GET /v1/videos/{id}` until it is `completed`, then download `GET /v1/videos/{id}/content`.

## Signature / Usage

```bash
curl https://api.meta.ai/v1/videos \
  -H "Authorization: Bearer $MODEL_API_KEY" \
  -H "Content-Type: application/json" \
  -d @body.json
# → {"id": "video_abc123", "status": "queued", ...}
curl https://api.meta.ai/v1/videos/video_abc123 -H "Authorization: Bearer $MODEL_API_KEY"
curl -L https://api.meta.ai/v1/videos/video_abc123/content \
  -H "Authorization: Bearer $MODEL_API_KEY" -o clip.mp4
```

With `requests`:

```python
def video(body, out, poll_seconds=10):
    """Send a video request body: create the job, poll it, download the MP4."""
    r = requests.post(f"{API}/videos", headers=HEADERS, json=body, timeout=60)
    _ok(r)
    job = r.json()
    started = time.time()
    while job["status"] in ("queued", "in_progress"):
        time.sleep(poll_seconds)
        r = requests.get(f"{API}/videos/{job['id']}", headers=HEADERS, timeout=60)
        if r.status_code == 404 and time.time() - started < 60:
            continue  # a brand-new job can take a few seconds to become visible
        _ok(r)
        job = r.json()
    if job["status"] != "completed":
        raise RuntimeError(f"video job ended as {job['status']}: {job.get('error')}")
    clip = requests.get(
        f"{API}/videos/{job['id']}/content", headers=HEADERS, timeout=300
    )
    _ok(clip)
    with open(out, "wb") as f:
        f.write(clip.content)
    print(f"saved {out}")
    return out
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"muse-video-2.0"` |
| `prompt` | Text prompt; names inputs `@Image1`, `@Image2` |
| `duration` | Whole seconds from 4 to 30; default 10 |
| `ratio` | `"16:9"` in every recipe |
| `resolution` | 720p, the default and only value |
| `reference_images` | Up to 20 images; see [reference images](./reference-images.md) |
| `previous_video` | A clip to continue; see [continue a video](./continue-previous-video.md) |
| `id` | Job id, such as `video_abc123` |
| `status` | `queued`, `in_progress`, or `completed`; the helper treats any other value as a failure |
| `error` | Read by the helper when a job does not complete |

## Notes

- `video()` has no overall deadline: it polls for as long as the status is `queued` or `in_progress`. Add a limit for unattended use.
- A new job can return 404 for a few seconds. The helper tolerates that for the first 60 seconds only.
- A job that was created keeps its id. Save it before polling, so that an interrupted script does not create and generate the same video again.
- A failed poll request other than that early 404 raises an error and stops the script, while the job may still be running. Poll again with the saved id.
- The helper loads the whole MP4 into memory before writing it.
- `video_abc123` is a placeholder; use the `id` from the create response. `body.json` is a request body you write.
- The clip of the 30-second recipe is 1280x720 at 24 fps, with sound.
- Listing, cancelling, and deleting videos, and how long the content stays available, are not shown in the source.
- `API`, `HEADERS`, and `_ok` are shown in [Upload a file](../files/upload.md). The `requests` and `time` imports are outside the excerpt.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/media_api.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Video from reference images](./reference-images.md)
- [Continue a previous video](./continue-previous-video.md)
- [Storyboard to video with consistent characters](../../samples/storyboard-to-video.md)
