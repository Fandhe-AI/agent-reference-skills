---
source: https://docs.cloud.google.com/transcoder/docs/concepts/config-examples
---

# Transcoder API job configuration examples

Configuration examples for encoding an input media file (an `ElementaryStream`): video streams, audio streams (basic, mapped, mixed, multi-language), text streams, and advanced setups such as audio-only output, fmp4 `MuxStream` rules and a recommended output ladder.

## Signature / Usage

### Video stream

`VideoStream` properties have no dependencies on each other; resolution, bit rate and frame rate can be set independently.

```json
{
  "videoStream": {
    "h264": {
      "profile": "high",
      "preset": "veryfast",
      "heightPixels": 360,
      "widthPixels": 640,
      "pixelFormat": "yuv420p",
      "bitrateBps": 550000,
      "rateControlMode": "vbr",
      "crfLevel": 21,
      "vbvSizeBits": 550000,
      "vbvFullnessBits": 495000,
      "gopDuration": "3s",
      "entropyCoder": "cabac",
      "bFrameCount": 3,
      "frameRate": 30,
      "aqStrength": 1
    }
  },
  "key": "video-stream0"
}
```

### Audio stream with mapping

Certain `AudioStream` properties depend on each other: `channelCount` must equal the number of layouts in the `channelLayout` array. `channelCount` is the number of output audio channels, and each `mapping` object routes one input channel (`inputTrack` / `inputChannel` of one atom) to one zero-based `outputChannel`. The example below is an input-mapped stereo `AudioStream` composed of track 1 channel 0 and track 1 channel 1, with one `mapping` object per output channel; several `mapping` objects can target the same `outputChannel` (audio mixing, or one set of entries per atom when atoms are concatenated), so the number of `mapping` objects need not equal `channelCount`.

```json
{
  "key":  "audio-stream0",
  "audioStream": {
    "codec": "aac",
    "bitrateBps": 64000,
    "channelCount": 2,
    "channelLayout": [
      "fl",
      "fr"
    ],
    "sampleRateHertz": 48000,
    "languageCode": "en-US",
    "displayName": "English",
    "mapping": [
      {
        "atomKey": "atom0",
        "inputKey": "video_and_stereo_audio",
        "inputTrack": 1,
        "inputChannel": 0,
        "outputChannel": 0,
        "gainDb": 0
      },
      {
        "atomKey": "atom0",
        "inputKey": "video_and_stereo_audio",
        "inputTrack": 1,
        "inputChannel": 1,
        "outputChannel": 1,
        "gainDb": 0
      }
    ]
  }
}
```

### MuxStream and fmp4

A `MuxStream` that uses the fmp4 container can only contain a single `ElementaryStream`; for this container, use two `MuxStreams`, one for audio and one for video:

```text
"muxStreams":[
  {
    "key": "hd3-video",
    "container": "fmp4",
    "elementaryStreams":["video-stream1"]
  },
  {
    "key": "hd3-audio",
    "container": "fmp4",
    "elementaryStreams":["audio-stream1"]
  }
],
```

## Options / Props

### Recommended video ladder (H.264 High Profile)

Add the higher frame rate step for 50/60 FPS input where it applies. Additional steps require more computing power.

| Resolution (ScanMode)/Frame rate | H.264 High Profile Bitrate (Kbps) |
|---|---|
| 170x96 p12/15 | 130 |
| 256x144 p25/30 | 240 |
| 416x234 p25/30 | 300 |
| 640x360 p25/30 | 400 |
| 768x432 p25/30 | 750 |
| 768x432 p25/30 | 1100 |
| 960x540 p25/30 | 2200 |
| 1280x720 p25/30 | 3300 |
| 1280x720 p50/60 | 5500 |
| 1920x1080 p25/30 | 6000 |
| 1920x1080 p50/60 | 9000 |

### Recommended audio bitrates

| Channels | AAC Bitrate (Kbps) |
|---|---|
| 2.0 | 64 |
| 2.0 | 160 |
| 5.1 | 384 |

## Notes

- Omitted blocks: basic audio stream, audio mixing (track 2 channels 0/2/4 and 1/3/5 into stereo), multi-language audio from a single file and from multiple audio files (HLS plus DASH manifests), text streams with one and two edit-list atoms (`cea708`), audio-only MP4/TS output, reusing streams in multiple manifests, and the full multi-profile ladder configuration (HLS `ts` and DASH `fmp4`, `rateControlMode` `crf`, `enableTwoPass`, `aac` / `aac-he` / `aac-he-v2`).
- Corrected from the official docs: the source says "This value must also equal the number of channels in a mapped input stream" and "Note that the `channelCount` property value must equal the number of objects defined under `mapping`, each with its own `outputChannel`." Its own audio mixing example sets `"channelCount": 2` with six `mapping` objects that take channels 0-5 of input track 2 (three per `outputChannel`), and the default mapping for two concatenated atoms in https://docs.cloud.google.com/transcoder/docs/concepts/stream-mappings (retrieved 2026-11-28) has four entries for a two-channel output. In the Discovery document `transcoder.v1.json`, `AudioStream.channelCount` is "Number of audio channels. Must be between 1 and 6. The default is 2." and `AudioMapping.outputChannel` is "Required. The zero-based index of the channel in the output audio stream." The prose above was corrected accordingly.
- Source: https://docs.cloud.google.com/transcoder/docs/concepts/config-examples (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The `muxStreams` block is a fragment (a top-level key with a trailing comma), so it is shown in a `text` fence unchanged.
- `TextStream` properties have no dependencies on each other; text streams may use an edit list to modify the output file, for example to provide captions.
- `JobConfig` reference: https://docs.cloud.google.com/transcoder/docs/reference/rest/v1/JobConfig

## Related

- [stream-mappings.md](./stream-mappings.md)
- [encrypt-content.md](./encrypt-content.md)
