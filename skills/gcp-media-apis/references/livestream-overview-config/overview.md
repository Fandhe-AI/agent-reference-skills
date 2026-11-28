---
source: https://docs.cloud.google.com/livestream/docs/overview
---

# Live Stream API Overview

The Live Stream API transcodes mezzanine live signals into direct-to-consumer streaming formats, including Dynamic Adaptive Streaming over HTTP (DASH/MPEG-DASH) and HTTP Live Streaming (HLS), for multiple device platforms. You first create an input endpoint, then create a channel resource that transcodes the live SRT or RTMP input signal into an HLS or DASH output stream. Output streams are saved to Cloud Storage buckets, which you can then configure as a backend for Media CDN.

## Signature / Usage

### Input endpoint URI forms

An input endpoint consists of either an RTMP or SRT URI that looks like the following (`STREAM_ID` is a string such as `b8ebdd94-c8d9-4d88-a16e-b963c43a953b`):

```text
rtmp://192.0.2.1/live/STREAM_ID
```

```text
srt://192.0.2.1:4201?streamid=STREAM_ID
```

## Options / Props

### Supported input formats

| Input types | Supported formats |
| --- | --- |
| Protocols | SRT, RTMP |
| Video codecs | H.264 (AVC) |
| Audio codecs | AAC |
| Captions | Embedded CEA-608/708 (passthrough) |

### Supported output formats

| Output types | Supported formats |
| --- | --- |
| Protocols | Apple HLS with fMP4 and MPEG2-TS segments, MPEG-DASH with fMP4 segments |
| Video codecs | H.264 (AVC) |
| Audio codecs | AAC |
| Captions | Embedded CEA-608/708 (passthrough) |
| Encryption | AES-128, SAMPLE-AES, MPEG-CENC |
| Spritesheet images | JPG tiles, single images |

## Notes

- Features listed in the source: automatic infrastructure provisioning; integration with Cloud Storage, Cloud Audit Logs, and Google Cloud infrastructure; configuration of a backup input stream for redundancy; live to video on demand (VOD); content encryption; slates (image and video).
- Channel: a resource that ingests the input stream through an input endpoint, transcodes the input stream into multiple renditions, and publishes output live streams in certain formats in the specified location. You can include a primary and backup input stream in the same channel.
- Channel event: a sub-resource of a channel that executes operations on a channel resource without needing to stop the channel. Supported events: create ad break markers; mute/unmute the live stream; insert a slate into the live stream; return to program (live stream); switch the channel input.
- Encoder: a program used to send input streams, such as `ffmpeg`.
- Input endpoint: an endpoint to which your encoder sends your input stream. You can use it to specify configurations for your stream, such as input resolution, input type, and video cropping.
- Access control is based on Identity and Access Management (IAM); see [access-control.md](./access-control.md).
- The page links to the supported configurations for content encryption: https://docs.cloud.google.com/livestream/docs/how-to/encrypt-content#supported-configurations
- Media CDN is covered by the `gcp-load-balancing` skill; Cloud Storage by `gcp-storage`. The Transcoder API is a separate API in this skill.
- Source: https://docs.cloud.google.com/livestream/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [before-you-begin.md](./before-you-begin.md)
- [livestream-configurations.md](./livestream-configurations.md)
- [access-control.md](./access-control.md)
- [best-practices.md](./best-practices.md)
