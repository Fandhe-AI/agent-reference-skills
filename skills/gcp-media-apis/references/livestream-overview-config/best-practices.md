---
source: https://docs.cloud.google.com/livestream/docs/best-practices
---

# Live Stream API Best Practices

Summary of best practices: prefer the SRT protocol for the source stream, and use recommended bitrates for source streams and for the output rendition ladder.

## Signature / Usage

### Use the SRT protocol if possible

When creating the input endpoint, the source stream protocol is `RTMP_PUSH` or `SRT_PUSH` (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.inputs#type). SRT is preferred over RTMP because it provides packet drop recovery, forward error correction, support for multiple audio elementary streams, and higher bandwidth. The choice requires an encoder/transcoder that provides that feature; most professional-grade encoders support SRT.

### Bitrates in a channel configuration

Each entry of the `elementaryStreams` array sets its own `bitrateBps`. This excerpt shows only the `elementaryStreams` array of the multiple bitrate channel configuration (its `inputAttachments`, `output`, `muxStreams` and `manifests` parts are left out; see [livestream-configurations-multiple-bitrates.md](./livestream-configurations-multiple-bitrates.md) for the whole configuration). The configurations page points to the recommended bitrates on this page:

```text
  "elementaryStreams": [
    {
      "key": "es_video_720p60",
      "videoStream": {
        "h264": {
          "profile": "high",
          "heightPixels": 720,
          "widthPixels": 1280,
          "bitrateBps": 5500000,
          "frameRate": 60
        }
      }
    },
    {
      "key": "es_video_360p30",
      "videoStream": {
        "h264": {
          "profile": "high",
          "heightPixels": 360,
          "widthPixels": 640,
          "bitrateBps": 400000,
          "frameRate": 30
        }
      }
    },
    {
      "key": "es_audio_160k",
      "audioStream": {
        "codec": "aac",
        "channelCount": 2,
        "bitrateBps": 160000
      }
    },
    {
      "key": "es_audio_64k",
      "audioStream": {
        "codec": "aac",
        "channelCount": 2,
        "bitrateBps": 64000
      }
    }
  ],
```

## Options / Props

### Recommended source bitrates

| Resolution (ScanMode)/Framerate | H.264 Bitrate (Mbps) | H.265 Bitrate (Mbps) |
| --- | --- | --- |
| 576i/25 and 480i/29.97 | 3 | 2.7 |
| 720p/25/30 | 8 | 7.2 |
| 720p/50/60 | 15 | 13.5 |
| 1080i/25 and 1080i/29.97 | 12 | 9 |
| 1080p/50 and 1080p/60 | 20 | 15 |
| 2160p/50 and 2160p/60 | 50 | 37.5 |

### Recommended output ladder

| Resolution (ScanMode)/Framerate | H.264 High Profile Bitrate (Kbps) |
| --- | --- |
| 416x234 p25/30 | 150 |
| 640x360 p25/30 | 400 |
| 768x432 p25/30 | 750 |
| 768x432 p25/30 | 1100 |
| 960x540 p25/30 | 2200 |
| 1280x720 p25/30 | 3300 |
| 1280x720 p50/60 | 5500 |
| 1920x1080 p25/30 | 6000 |
| 1920x1080 p50/60 | 9000 |
| 2560x1440 p25/30 | 10000 |
| 2560x1440 p50/60 | 13500 |
| 3840x2160 p25/30 | 15000 |
| 3840x2160 p50/60 | 25000 |

### Recommended audio bitrates

| Channels | AAC Bitrate (Kbps) |
| --- | --- |
| 2.0 | 64 |
| 2.0 | 160 |
| 5.1 | 384 |

## Notes

- Use the source bitrates depending on the source resolution and framerate. Higher bitrates directly correlate to higher quality.
- For the output channel resolution and bitrate, depending on the input resolution/frame rate (60 FPS), add the higher frame rate step for 60 FPS if it applies. Adding additional steps requires more computing power.
- Audio recommendations are based on the number of channels.
- Snippet taken from https://docs.cloud.google.com/livestream/docs/how-to/livestream-configurations (the source page has no code block); it is an excerpt of one block, cut to the `elementaryStreams` array, so it is a `text` fence.
- Input and output codecs supported by the API are listed in [overview.md](./overview.md).
- Source: https://docs.cloud.google.com/livestream/docs/best-practices (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [livestream-configurations-multiple-bitrates.md](./livestream-configurations-multiple-bitrates.md)
- [livestream-configurations.md](./livestream-configurations.md)
- [overview.md](./overview.md)
