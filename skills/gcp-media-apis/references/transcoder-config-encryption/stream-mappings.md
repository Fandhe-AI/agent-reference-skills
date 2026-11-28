---
source: https://docs.cloud.google.com/transcoder/docs/concepts/stream-mappings
---

# Transcoder API stream mappings

The Transcoder API `JobConfig` is flexible, which can make inputs and outputs ambiguous. You can define stream mappings explicitly; if you do not, the API provides default stream mappings. The `inputs` list specifies which files to download, not how to use them (each input is paired with a `key`), and the `editList` defines a sequence of edits as a timeline for the output; the `inputs` in the `editList` determine which inputs each atom uses.

## Signature / Usage

### Default video mapping

Each atom in the `editList` must reference at least one input that contains a video track. If several inputs of an atom contain a video track, the first input in the `inputs` list is the video source (the default mapping). If none contains a video track, the job fails.

The following fragment concatenates the first 5 seconds of video track `input0.mp4` with 10 seconds of video track `input1.mov`:

```text
"inputs": [
  {
    "key": "input0",
    "uri": "gs://my-bucket/input0.mp4"
  },
  {
    "key": "input1",
    "uri": "gs://my-bucket/input1.mov"
  }
],
"editList": [
  {
    "key": "atom0",
    "inputs": ["input0"],
    "endTimeOffset": "5s",
    "startTimeOffset": "0s"
  },
  {
    "key": "atom1",
    "inputs": ["input1"],
    "endTimeOffset": "20s",
    "startTimeOffset": "10s"
  }
]
```

### Default audio mapping: concatenate multiple inputs

If an `audioStream` is defined, each atom must reference at least one input that contains an audio track; the first input with an audio track in `inputs` is the audio source. If none contains an audio track, the job fails. The API only generates a default mapping for each defined `audioStream` if the client does not specify the mapping explicitly.

Configuration with a defined `audioStream` (the `// API default` comments are in the source):

```text
"inputs": [
  {
    "key": "video_and_stereo_audio",
    "uri": "gs://my-bucket/video_and_stereo_audio.mp4"
  },
  {
    "key": "video_only",
    "uri": "gs://my-bucket/video_only.mov"
  },
  {
    "key": "stereo_audio_only",
    "uri": "gs://my-bucket/stereo_audio_only.mp3"
  }
],
"editList": [
  {
    "key": "atom0",
    "inputs": ["video_and_stereo_audio"]
  },
  {
    "key": "atom1",
    "inputs": ["video_only", "stereo_audio_only"]
  }
],
"elementaryStreams": [
  {
    "key": "output_audio",
    "audioStream": {
      "codec": "aac",
      "bitrateBps": 64000,
      "channelCount": 2, // API default
      "channelLayout": ["fl", "fr"], // API default
      "sampleRateHertz": 48000
    }
  }
]
```

The API then generates a default `mapping` in `output_audio` with four entries (`gainDb` 0 each): `atom0` / `video_and_stereo_audio` track 1 channels 0 and 1 to output channels 0 and 1, and `atom1` / `stereo_audio_only` track 0 channels 0 and 1 to output channels 0 and 1. The `audioStream` fields are not applied to `video_only`, which appears first in `inputs` but has no audio track.

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/concepts/stream-mappings (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The source labels these blocks `json`, but they are fragments (top-level keys without an enclosing object, `// API default` comments), so they are shown in `text` fences unchanged.
- N to n copy: if the input audio track has as many channels as the output `audioStream`, the input channels are copied into the output channels.
- N to 1 downmix: if the input audio track has more channels than the output `audioStream`, all input channels are copied into a single output channel; if the `audioStream` defines several output channels, that single channel is copied to each (for example, 5 input channels and 2 output channels give two channels with the exact same audio, a downmix of the 5 input channels).
- 1 to N copy: if the input audio track has fewer channels than the output `audioStream`, the first input channel is copied into each output channel.
- Default text mapping (subtitles and closed captions): if a `textStream` is defined, each atom must reference at least one input that contains a text track; the first input with a text track in `inputs` is the text source. If none contains a text track, the job fails.
- Omitted blocks: the generated-mapping output example for the concatenation case (summarized above), the N to n, N to 1 and 1 to N audio examples and the text mapping example (`webvtt` `textStream` with a `mapping` entry on `atomKey` / `inputKey` / `inputTrack`).
- `JobConfig` reference: https://docs.cloud.google.com/transcoder/docs/reference/rest/v1/JobConfig
- Concatenation how-to: https://docs.cloud.google.com/transcoder/docs/how-to/concatenate-videos

## Related

- [config-examples.md](./config-examples.md)
- [encrypt-content.md](./encrypt-content.md)
