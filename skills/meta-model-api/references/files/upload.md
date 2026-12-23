---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/media_api.py
---

# Upload a file

`POST /v1/files` uploads a local image or video and returns an id used as `file_id`.

## Signature / Usage

With `requests`:

```python
API = os.environ.get("MODEL_API_BASE_URL", "https://api.meta.ai/v1").rstrip("/")
IMAGE_MODEL = os.environ.get("MUSE_IMAGE_MODEL", "muse-image-2.0")
VIDEO_MODEL = os.environ.get("MUSE_VIDEO_MODEL", "muse-video-2.0")
KEY = os.environ.get("MODEL_API_KEY")
```

```python
HEADERS = {"Authorization": f"Bearer {KEY}"}
```

```python
def _ok(r):
    """Raise with the API's own error message, not just the status code."""
    if not r.ok:
        raise RuntimeError(
            f"{r.request.method} {r.url} returned {r.status_code}: {r.text[:500]}"
        )
    return r
```

```python
def upload(path):
    """Upload a local image or clip and return its file id, for {"file_id": ...} inputs and previous_video."""
    with open(path, "rb") as f:
        r = requests.post(
            f"{API}/files",
            headers=HEADERS,
            data={"purpose": "user_data"},
            files={"file": f},
            timeout=300,
        )
    _ok(r)
    return r.json()["id"]
```

With the OpenAI SDK:

```python
async def upload_video(path: Path) -> str:
    async with client() as api:
        uploaded = await api.files.create(
            file=(path.name, path.read_bytes(), media_type(path)),
            purpose="user_data",
        )
    file_id = uploaded.id
    if not isinstance(file_id, str) or not file_id.startswith("file-"):
        raise ValueError("The Files API returned an invalid file ID.")
    return file_id
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `purpose` | `"user_data"` |
| `file` | The file (SDK: a `(name, bytes, media type)` tuple or a stream) |
| `id` | Returned file id; the SAM recipe checks the `file-` prefix |

## Notes

- Listing, retrieving, deleting, and expiry of files are not shown in the cookbook.
- `media_api.py` reads `KEY` from `MODEL_API_KEY` and stops if it is unset; those lines are omitted here.
- `media_api.py` also honours `MODEL_API_BASE_URL`. Send the key only to a base URL you trust.
- `client()` and `media_type()` are defined in `sam_api.py`, which also imports `meta_sam_parser` (SAM License, not MIT).
- The `os`, `requests`, and `Path` imports are outside the excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/media_api.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/python/sam_api.py (commit a734562; retrieved 2026-12-23)

## Related

- [Document input](./document-input.md)
- [Vision input](../chat-completions/vision-input.md)
- [Images edits endpoint](../images/edits.md)
- [Create, poll, and download a video](../videos/create-poll-download.md)
- [Segment a video (SAM)](../sam/segment-video.md)
