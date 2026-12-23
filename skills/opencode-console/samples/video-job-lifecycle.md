---
source: https://opencode.ai/docs/console/api/videos/
---

# Video Job Lifecycle

Create an xAI video job, poll it until it is `done`, and download the result.

```bash
curl -X POST "https://opencode.ai/inference/xai/v1/videos/generations" \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-video-1.5",
    "prompt": "A red balloon drifts over a calm lake at sunrise",
    "duration": 6,
    "resolution": "720p",
    "aspect_ratio": "16:9"
  }'
```

```json
{ "request_id": "req-9f2c1a8b" }
```

```bash
curl "https://opencode.ai/inference/xai/v1/videos/req-9f2c1a8b" \
  -H "Authorization: Bearer $OPENCODE_API_KEY"
```

While the job runs, the poll reports progress:

```json
{ "status": "running", "progress": 37, "model": "grok-imagine-video-1.5" }
```

When `status` is `done`, set `VIDEO_URL` to `video.url` and download it:

```bash
curl -L "$VIDEO_URL" -o clip.mp4
```

## Notes

- Poll every few seconds until `done`, `failed`, or `expired`. The video URL is time-limited; download it promptly or poll again for a fresh one.
- xAI jobs cannot be cancelled. The gateway stops tracking a job after 24 hours, reports it failed (`task_stale`), and does not charge it.
- Each create starts a separate billable job; retry the poll, not the create.
- MiniMax, OpenRouter and Google use other paths, statuses and result shapes; see the Videos API reference page.
