---
source: https://antigravity.google/docs/sdk/streaming
---

# Multimodal prompts and tool media

`agent.chat(prompt)` accepts `Content`: a single primitive or a sequence combining `str`, `Image`, `Document`, `Audio`, `Video`, and `types.SlashCommand`. Custom tools can also return media.

## Signature / Usage

```python
from google.antigravity import (
    Agent,
    Audio,
    Document,
    Image,
    LocalAgentConfig,
    Video,
    from_bytes,
    from_file,
)

async with Agent(LocalAgentConfig()) as agent:
    # Auto-detect media classes from file extensions (supports ~ expansion)
    spec = from_file("~/specs/architecture.pdf", description="System design PDF")
    diagram = Image.from_file("assets/topology.png", description="Network chart")

    # Build attachments from in-memory bytes
    metrics_csv = from_bytes(
        b"service,p99_ms\napi,42\nworker,118\n",
        mime_type="text/csv",
        description="Latency sample",
    )
    changelog = Document(
        data=b'{"version": "0.1.24", "breaking": false}',
        mime_type="application/json",
    )

    response = await agent.chat([
        "Compare the diagram and latency sample against the specification:",
        spec,
        diagram,
        metrics_csv,
        changelog,
    ])
    print(await response.text())
```

### Tool returning media

```python
def capture_chart(report_name: str) -> list[object]:
    """Loads a rendered PNG chart for visual inspection."""
    return [
        f"Loaded rendered chart for {report_name}.",
        Image.from_file(f"reports/{report_name}.png"),
    ]
```

## Options / Props

### Supported MIME types

| Media class | Supported MIME types |
| --- | --- |
| `Image` | `image/bmp`, `image/jpeg`, `image/png`, `image/webp` |
| `Document` | `application/pdf`, `application/json`, `text/css`, `text/csv`, `text/html`, `text/javascript`, `text/plain`, `text/rtf`, `text/xml` |
| `Audio` | `audio/aac`, `audio/flac`, `audio/l16`, `audio/m4a`, `audio/mp3`, `audio/mp4`, `audio/mpeg`, `audio/ogg`, `audio/opus`, `audio/vnd.wave`, `audio/wav`, `audio/wave`, `audio/webm`, `audio/x-wav` |
| `Video` | `video/3gpp`, `video/avi`, `video/mp4`, `video/mpeg`, `video/mpg`, `video/quicktime`, `video/webm`, `video/wmv`, `video/x-flv` |

## Notes

- Four ways to build media: `from_file(path, description=None)` (expands `~`, infers MIME type, raises `ValueError` if unsupported); `from_bytes(data, mime_type, description=None)`; `<Media>.from_file(path, description=None)` (enforces a specific class, raising `ValueError` on a category mismatch); and direct constructors such as `Image(data=..., mime_type=..., description=None)` (frozen Pydantic models with validated `mime_type`). All media classes and both loaders are exported from `google.antigravity` and `google.antigravity.types`.
- Custom tools may return `Image`, `Document`, `Audio`, or `Video` directly or inside a `list`, `tuple`, or `dict` (including nested combinations) alongside text; media nested inside Pydantic `BaseModel` or `dataclass` return values is not extracted automatically. Returned media is delivered to the model as supplemental content in the same turn.
- On-device image analysis is possible offline with `LiteRTAgentConfig` and a vision-capable checkpoint.
- Samples: `multimodal.py` and `multimodal_pipeline.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/streaming (retrieved 2026-12-07)

## Related

- [image-generation.md](./image-generation.md)
- [custom-tools.md](./custom-tools.md)
- [local-models-litert.md](./local-models-litert.md)
