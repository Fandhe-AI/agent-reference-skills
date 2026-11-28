---
source: https://docs.cloud.google.com/video-stitcher/docs/concepts/manifest-options
---

# Manifest Options

The `ManifestOptions` object, configured in the session creation request, customizes the stitched video manifest. By default the stitched manifest contains the same media renditions as the source manifest; you can filter by codec, resolution, frame rate and bitrate, and order renditions.

## Signature / Usage

### HLS source manifest used in the examples

The examples below are the HLS examples of the source; they assume this source manifest.

Adapted (not in the official docs): moved `FRAME-RATE` out of the quoted `CODECS` value so it is a separate attribute.

```text
#EXTM3U
#EXT-X-STREAM-INF:BANDWIDTH=440000,RESOLUTION=1920x1080,CODECS="avc1.42e00a,mp4a.40.2",FRAME-RATE=25.000
h264/fhd/index.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=150000,RESOLUTION=640x360,CODECS="avc1.42e00a,mp4a.40.2",FRAME-RATE=25.000
h264/sd/index.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=240000,RESOLUTION=1280x720,CODECS="avc1.42e00a,mp4a.40.2",FRAME-RATE=25.000
h264/hd/index.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=400000,RESOLUTION=1920x1080,CODECS="hvc1.1.4.L126.B0,mp4a.40.2",FRAME-RATE=50.000
h265/fhd/index.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=100000,RESOLUTION=640x360,CODECS="hvc1.1.4.L126.B0,mp4a.40.2",FRAME-RATE=50.000
h265/sd/index.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=200000,RESOLUTION=1280x720,CODECS="hvc1.1.4.L126.B0,mp4a.40.2",FRAME-RATE=50.000
h265/hd/index.m3u8
```

### Filter by codecs

Adapted (not in the official docs): removed trailing commas so the JSON is valid.

```json
{
  "manifestOptions": {
    "includeRenditions": [
      {
        "codecs": "avc1.42e00a,mp4a.40.2"
      }
    ]
  }
}
```

### Include only certain video resolutions

Adapted (not in the official docs): removed trailing commas so the JSON is valid.

```json
{
  "manifestOptions": {
    "includeRenditions": [
      {
        "videoResolution": {
          "widthPixels": 1920,
          "heightPixels": 1080
        }
      },
      {
        "videoResolution": {
          "widthPixels": 640,
          "heightPixels": 360
        }
      }
    ]
  }
}
```

### Include only certain frame rates

Adapted (not in the official docs): removed trailing commas so the JSON is valid.

```json
{
  "manifestOptions": {
    "includeRenditions": [
      {
        "frameRate": 25.0
      }
    ]
  }
}
```

### Include only certain bitrates

Adapted (not in the official docs): removed trailing commas so the JSON is valid.

```json
{
  "manifestOptions": {
    "includeRenditions": [
      {
        "bitrateBps": 150000
      },
      {
        "bitrateBps": 440000
      }
    ]
  }
}
```

### Order by bitrate

Adapted (not in the official docs): removed trailing commas so the JSON is valid.

```json
{
  "manifestOptions": {
    "bitrateOrder": "ascending"
  }
}
```

## Notes

- Corrected from the official docs (HLS source manifest): the source writes `CODECS="avc1.42e00a,mp4a.40.2,FRAME-RATE=25.000"` (H.264 renditions) and `CODECS="hvc1.1.4.L126.B0,mp4a.40.2,FRAME-RATE=50.000"` (H.265 renditions), which puts the frame rate inside the codec list. In RFC 8216 section 4.3.4.2 (EXT-X-STREAM-INF), `CODECS` is "a quoted-string containing a comma-separated list of formats" and `FRAME-RATE` is a separate attribute whose value "is a decimal-floating-point describing the maximum frame rate", so the lines were changed to `CODECS="avc1.42e00a,mp4a.40.2",FRAME-RATE=25.000` and `CODECS="hvc1.1.4.L126.B0,mp4a.40.2",FRAME-RATE=50.000`. The stitched-manifest outputs in the source (omitted here) have the same form. Source: https://www.rfc-editor.org/rfc/rfc8216 (retrieved 2026-11-28)
- Corrected from the official docs (Filter by codecs, HLS): the source writes `"codecs": "avc1.42e00a,mp4a.40.2",` then `},` / `],` / `},` with trailing commas; they were removed.
- Corrected from the official docs (Include only certain video resolutions, HLS): the source writes `"heightPixels": 1080,` / `},` and `"heightPixels": 360,` / `},` / `},` / `],` / `},` with trailing commas; they were removed.
- Corrected from the official docs (Include only certain frame rates, HLS): the source writes `"frameRate": 25.0` then `},` / `],` / `},` with trailing commas; they were removed.
- Corrected from the official docs (Include only certain bitrates, HLS): the source writes `"bitrateBps": 150000,` and `"bitrateBps": 440000,` / `},` / `],` / `},` with trailing commas; they were removed.
- Corrected from the official docs (Order by bitrate, HLS): the source writes `"bitrateOrder": "ascending",` then `},` with trailing commas; they were removed.
- Fields shown in the examples: `includeRenditions[].codecs` (for example `"avc1.42e00a,mp4a.40.2"`, `"hvc1.1.4.L126.B0"`), `includeRenditions[].videoResolution.widthPixels` / `heightPixels`, `includeRenditions[].frameRate` (for example `25.0`), `includeRenditions[].bitrateBps`, and `bitrateOrder` (`ascending` or `descending`).
- HLS and DASH stitched manifests can both be customized the same ways: filter by codecs, include only certain video resolutions, include only certain frame rates, include only certain bitrates, and order the video renditions.
- Source inconsistency: the DASH "Filter by codecs" section says "to only display H.264" but its example sets `"codecs": "hvc1.1.4.L126.B0"` and its output keeps the H.265 representations. Its DASH `bitrateOrder` example uses `"descending"`.
- The source also shows the stitched-manifest outputs for each option, a DASH source manifest (an MPD `Period` fragment with H.264 and H.265 `Representation` elements) and the matching DASH JSON examples (codecs, resolution, frame rate, bitrates, order); they are omitted here.
- Source manifests may contain renditions not every player can play, for example both H.264 and H.265.
- Some players are sensitive to the ordering of renditions.
- Options are set in the session creation request: https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-live-sessions, https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-live-sessions-gam, https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-vod-sessions, https://docs.cloud.google.com/video-stitcher/docs/how-to/managing-vod-sessions-gam
- Reference object: https://docs.cloud.google.com/video-stitcher/docs/reference/rest/v1/ManifestOptions
- Source: https://docs.cloud.google.com/video-stitcher/docs/concepts/manifest-options (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [best-practices.md](./best-practices.md)
