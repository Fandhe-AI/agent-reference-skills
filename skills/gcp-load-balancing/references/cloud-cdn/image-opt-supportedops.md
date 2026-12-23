---
source: https://docs.cloud.google.com/cdn/docs/image-opt-supportedops
---

# Image optimization operations (Cloud CDN)

Operations of the `imop` query parameter, their processing order, C2PA behavior and caching. Names and values are case-insensitive.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/cdn/docs/image-opt-use-cases:

```text
https://www.example.com/image.jpg?imop=Resize,width=200;Crop,left=0.5
```

```text
https://www.example.com/image.jpg?imop=Crop,left=0.5;Resize,width=200
```

On a 1000×1000 source the first yields 100×200, the second 200×400: geometric and filter operations run left to right.

## Options / Props

| Operation | Attributes | Constraints |
|---|---|---|
| `Resize` | `width`, `height` (1–8192), `scaling` (`proportional`, `stretch`) | `width` × `height` ≤ 67,108,864; downscale only unless `scaling` is set; `stretch` needs both dimensions |
| `Scale` | `ratio` (0 < ratio ≤ 1, 2 decimals) | Must be first; downscale only; exclusive with `Resize` and `Crop` |
| `Crop` | `shape` (`rectangle` default, `circle`), `left`, `right`, `top`, `bottom` (0.0–1.0, 3 decimals), `snap_to_x`, `snap_to_y` (≥ 0) | At least one of `left`, `right`, `top`, `bottom`; invalid `shape` returns `400` |
| `Canvas` | `width`, `height` (1–8192), `gravity` (default `center`), `background_color` (3, 4 or 6 hex digits, default `000000`) | Must be last; max 67,108,864 pixels |
| `Rotate` | `degrees` (`90`, `180`, `270`) | Clockwise |
| `Mirror` | `flip` (`h`, `v`, `hv`) | — |
| `Compress` | `strength` (`very_weak`, `weak`, `medium`, `strong`, `very_strong`) | JPEG, AVIF, WebP only; exclusive with `Quality` |
| `Quality` | `level` (1–100) | JPEG, WebP, AVIF only; exclusive with `Compress` |
| `Convert` | `format` (`jpeg`, `png`, `webp`, `avif`, `gif`) | `406` on conflict with `Accept` |
| `Metadata` | `preserve` (`none`, `copyright` default, `max`, `c2pa`) | See C2PA table |
| `Tone` | `brightness`, `contrast`, `saturation` (-100–100) | At least one required; saturation -100 is grayscale |
| `Sharpen` | `strength` (0–100) | — |
| `Blur` | `strength` (0–100) | Drops C2PA |
| `Freeze` | `frame` (0–100) | Extracts one frame of an animated image |

### Processing order

| Order | Operations | Rule |
|---|---|---|
| 1 | `Freeze`, `Scale` | `Scale` first in the string; `Freeze` at the start or right after `Scale` |
| 2 | `Crop`, `Rotate`, `Mirror`, `Resize`, `Blur`, `Tone`, `Sharpen` | Run in query order |
| 3 | `Convert`, `Compress`, `Quality`, `Metadata` | Encoding |
| 4 | `Canvas` | Always last |

### C2PA Content Credentials

| `Metadata` setting | EXIF / IPTC / XMP | C2PA manifest |
|---|---|---|
| Default (no `Metadata` operation) or `preserve=copyright` | Only `Author`, `Copyright`, `Caption` | Preserved and updated |
| `preserve=c2pa` | Stripped | Preserved and updated |
| `preserve=max` | All, except EXIF orientation and ICC profiles baked into pixels | Preserved and updated |
| `preserve=none` | Stripped | Stripped |

## Notes

- C2PA is best-effort (fail-open): if the manifest can't be updated or re-signed, the image is served without it. `Blur` and `Canvas` never preserve it. No manifest is added when the origin image has none.
- Manifests are re-signed with a Google-managed certificate without a trusted timestamp. If you depend on validation, set cache TTLs (`defaultTtl`, `clientTtl`, `maxTtl`) or origin `max-age` below 30 days (< 2,592,000 s).
- Each unique parameter combination is a separate cache entry; parameter order doesn't matter for the cache key. Invalidating the base image path (for example `/images/my-picture.jpg`) also purges its variants. Cache tags are recommended.
- Source inconsistency: the use cases page says cache keys group identical transformation parameters regardless of their order, but it also shows that reordering `Resize` and `Crop` changes the output (see Signature / Usage). Don't assume reordered operations are interchangeable.
- The `transformationList` field in Cloud Logging can list attributes and operations in a normalized order that differs from the request.
- Source inconsistency: the configure page applies `Freeze` to animated GIF, WebP and AVIF/HEIF, while the use cases page mentions only animated GIF.
- `Freeze` after `Blur`, `Tone` or `Sharpen` returns `500`. EXIF orientation and ICC profiles are applied to the pixels before transformations.
- Source: https://docs.cloud.google.com/cdn/docs/image-opt-supportedops (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/cdn/docs/image-opt-use-cases (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cdn/docs/configure-image-optimization (ordering rules, retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cdn/docs/image-opt-limitations (C2PA, retrieved 2026-12-24)

## Related

- [configure-image-optimization.md](./configure-image-optimization.md)
- [cache-invalidation-overview.md](./cache-invalidation-overview.md)
